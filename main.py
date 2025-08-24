import pyautogui
import pytesseract
from PIL import Image
import os
import datetime

# Set tesseract path if needed (Windows default install path)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def capture_screenshot():
    """Capture screenshot and save it as a temporary image."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    image = pyautogui.screenshot()
    image.save(filename)
    return filename

def extract_text(image_path):
    """Extract text from image using pytesseract."""
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text

def main():
    print("📸 Taking screenshot...")
    img_path = "image.png" #capture_screenshot()
    print(f"✅ Screenshot saved as {img_path}")

    print("🔍 Extracting text...")
    text = extract_text(img_path)

    output_file = "output.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ Extracted text saved to {output_file}")
    print("📝 Extracted text:")
    print(text)

if __name__ == "__main__":
    main()
