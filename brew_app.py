import pandas as pd
import streamlit as st
import plotly.express as px



# from janitor import clean_names

# Get and clean data
url = st.secrets["data_url"]
brew_df = pd.read_csv(url)
# brew_df = brew_df.clean_names()  
brew_df = brew_df.rename(columns={
    "Year": "year",
    "Date": "date",
    "Time": "time",
    "Brewer": "brewer"
})


# Create method column
brew_df["method"] = brew_df.brewer.case_when(caselist=[
    (brew_df.brewer.str.contains("Espresso|Gaggia"), "Espresso"),
    (brew_df.brewer.str.contains("Pourover|Chemex|V60|Clever|Pulsar"), "Pourover"),
    (pd.Series(True), "Other")
])


# (Temporarily subset to records with nonempty date and time values)
# brew_df = brew_df.dropna(subset=["date", "time"])

# Produce year, month column ym to plot by
brew_df["date"] = pd.to_datetime(brew_df.date)
brew_df["Timestamp"] = pd.to_datetime(brew_df.Timestamp)
brew_df["ym"] = brew_df.date.case_when(caselist=[
    (brew_df.date.notna(), brew_df.date.dt.to_period("M").dt.start_time),
    (pd.Series(True), brew_df.Timestamp.dt.to_period("M").dt.start_time),
])


brew_type_by_month_df = brew_df[["ym", "method"]].value_counts().to_frame("count").reset_index()

# Composition
st.markdown("# Rob's Brews by Month")

fig = px.bar(brew_type_by_month_df, x = "ym", y = "count", color = "method")
event_data = st.plotly_chart(fig, on_select="rerun")

