import streamlit as st
import streamlit.components.v1 as components
import os

# Set page config
st.set_page_config(page_title="Meta Ads Dashboard", layout="wide")

# Hide streamlit header and footer
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# Path to the HTML file
html_file_path = os.path.join(os.path.dirname(__file__), "index_standalone.html")

# Read the standalone HTML file
if os.path.exists(html_file_path):
    with open(html_file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # Render the HTML component
    components.html(html_content, height=1200, scrolling=True)
else:
    st.error("Archivo index_standalone.html no encontrado. Por favor asegúrate de que el archivo existe en el mismo directorio.")
