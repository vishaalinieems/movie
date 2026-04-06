import streamlit as st

# Title
st.title("🎬 Movie Ticket Booking System")

# Input fields
customer_name = st.text_input("Enter Customer Name")

movie_title = st.selectbox(
    "Select Movie",
    ["Avangers", "Kung Fu Panda", "Frozen"]
)

show_time = st.selectbox(
    "Select Show Time",
    ["10:00 AM", "2:00 PM", "8:00 PM"]
)

seat_type = st.radio(
    "Select Seat Type",
    ["Standard", "Premium"]
)

# Button
if st.button("Book Ticket"):
    try:
        # Validation
        if customer_name.strip() == "":
            raise ValueError("Customer name cannot be empty!")

        # Display booking info
        st.success("✅ Booking Successful!")
        st.write("### 🎟 Booking Details")
        st.write(f"👤 Name: {customer_name}")
        st.write(f"🎬 Movie: {movie_title}")
        st.write(f"⏰ Show Time: {show_time}")
        st.write(f"💺 Seat Type: {seat_type}")

    except ValueError as ve:
        st.error(f"❌ Error: {ve}")

    except Exception as e:
        st.error("⚠️ Unexpected error occurred!")