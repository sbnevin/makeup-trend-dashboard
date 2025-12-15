
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Makeup Trend Dashboard", layout="wide")

st.title("Makeup Trend Dashboard")
st.caption("Digital behavioral data from Google Trends (normalized interest 0–100)")

df = pd.read_csv("trends.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

keywords = [c for c in df.columns if c not in ["date", "isPartial"]]

st.sidebar.header("Controls")
selected = st.sidebar.multiselect("Select topics", keywords, default=keywords[:2])

st.subheader("Latest Interest Levels")
latest = df.iloc[-1]
cols = st.columns(len(selected))
for i, k in enumerate(selected):
    cols[i].metric(label=k, value=int(latest[k]))

st.subheader("Trends Over Time")
plot_df = df[["date"] + selected].melt("date", var_name="Topic", value_name="Interest")
fig = px.line(plot_df, x="date", y="Interest", color="Topic")
fig.update_layout(yaxis_title="Interest (0–100)", xaxis_title="Date")
st.plotly_chart(fig, use_container_width=True)

st.subheader("How to Read This Dashboard")
st.write(
    "This dashboard shows relative search interest over time using Google Trends data. "
    "Values are normalized on a scale from 0 to 100, meaning the data reflects relative popularity rather than absolute search volume."
)

st.subheader("Limitations")
st.write(
    "- Search data does not explain why users are searching.\n"
    "- Results only reflect Google users.\n"
    "- Keyword choice affects interpretation."
)
