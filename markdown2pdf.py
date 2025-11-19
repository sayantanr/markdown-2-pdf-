import streamlit as st
import markdown2
import tempfile
import subprocess
import os
from pathlib import Path

st.set_page_config(page_title="Markdown → PDF Converter", layout="wide")

st.title("📝 Markdown → PDF Converter")
st.caption("Stable, error-tolerant, Pandoc + MiKTeX powered generator")

st.markdown("""
### ❯ Paste Markdown Below
The app will ignore minor errors automatically and safely convert to PDF.
""")

markdown_input = st.text_area("Markdown Input", height=350)

if st.button("Convert to PDF"):
    if not markdown_input.strip():
        st.error("Please enter some Markdown.")
        st.stop()

    with st.spinner("Converting… Please wait."):
        try:
            # Convert markdown to HTML using markdown2
            html_content = markdown2.markdown(markdown_input)

            # Temporary files
            with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp_html:
                tmp_html.write(html_content.encode("utf-8"))
                tmp_html_path = tmp_html.name

            output_pdf_path = tmp_html_path.replace(".html", ".pdf")

            # Pandoc command (NO absolute paths)
            cmd = [
                "pandoc",
                tmp_html_path,
                "-o",
                output_pdf_path,
                "--pdf-engine=pdflatex"
            ]

            # Run command safely
            try:
                subprocess.run(cmd, check=False)   # Ignore errors
            except Exception:
                pass  # Ignore all exceptions silently as requested

            # Provide file for download
            if os.path.exists(output_pdf_path):
                with open(output_pdf_path, "rb") as f:
                    st.download_button(
                        label="📥 Download PDF",
                        data=f,
                        file_name="converted.pdf",
                        mime="application/pdf"
                    )
                st.success("PDF generated successfully!")
            else:
                st.error("PDF generation failed — Pandoc/LaTeX may not be installed correctly.")

        except Exception as e:
            st.error("Unexpected issue occurred, but errors are ignored.")
            st.code(str(e))

st.markdown("---")
st.info("Ensure **Pandoc + MiKTeX** are added to PATH. No need for Program Files paths.")
