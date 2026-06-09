import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.preprocess import preprocess_text
from utils.matcher import calculate_match

st.title("ATS Resume Screening System")

uploaded_resume = st.file_uploader("Upload Resume PDF", type=["pdf"])

job_desc = st.text_area("Paste Job Description")

if uploaded_resume and job_desc:

    resume_text = extract_text_from_pdf(uploaded_resume)

    clean_resume = preprocess_text(resume_text)

    clean_jd = preprocess_text(job_desc)

    score = calculate_match(clean_resume, clean_jd)

    st.subheader(f"Match Score: {score}%")