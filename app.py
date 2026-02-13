import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-pro")

# App title
st.set_page_config(page_title="LearnSphere", page_icon="🧠")
st.title("🧠 LearnSphere")
st.subheader("Generative AI–Powered Machine Learning Learning System")

# Sidebar for personalization
st.sidebar.header("🎯 Personalize Your Learning")

learning_style = st.sidebar.selectbox(
    "Select Learning Style",
    ["Text Explanation", "Code Example", "Visual Explanation", "Audio Style Lesson"]
)

difficulty = st.sidebar.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

topic = st.text_input("📘 Enter Machine Learning Topic")

generate = st.button("Generate Learning Content")

if generate and topic:

    with st.spinner("Generating personalized learning content..."):

        prompt = f"""
        You are an expert Machine Learning tutor.

        Topic: {topic}
        Difficulty Level: {difficulty}
        Learning Style: {learning_style}

        Provide structured explanation.
        Make it clear and educational.
        If code is required, provide Python code with comments.
        If visual explanation is selected, describe diagrams clearly.
        If audio style lesson is selected, explain conversationally like a podcast.
        """

        try:
            response = model.generate_content(prompt)
            st.success("Content Generated Successfully!")
            st.markdown(response.text)

        except Exception as e:
            st.error("Error generating content. Check API key.")
            st.write(e)

# Footer
st.markdown("---")
st.markdown("🚀 Built with Streamlit + Gemini AI")
