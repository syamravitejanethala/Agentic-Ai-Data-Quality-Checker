import streamlit as st
import pandas as pd

st.title("Agentic AI Data Quality Checker")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    st.subheader("Duplicate Rows")
    st.write(df.duplicated().sum())

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Quality Report")

    if df.isnull().sum().sum() == 0:
        st.success("No Missing Values Found")
    else:
        st.warning("Missing Values Found")

    if df.duplicated().sum() == 0:
        st.success("No Duplicate Rows Found")
    else:
        st.warning("Duplicate Rows Found")