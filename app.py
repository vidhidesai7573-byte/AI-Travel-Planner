import streamlit as st
import google.generativeai as genai

# Gemini API Key
genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Travel Planner", page_icon="🌍")

st.title("🌍 AI Travel Planner for Students")

# User Inputs
destination = st.text_input("Enter Destination")

budget = st.number_input(
    "Enter Budget (₹)",
    min_value=100
)

days = st.number_input(
    "Number of Days",
    min_value=1,
    value=3
)

travel_style = st.selectbox(
    "Travel Style",
    ["Adventure", "Nature", "Food", "Relaxation"]
)

travel_mode = st.selectbox(
    "Travel Mode",
    ["Bus", "Train", "Flight"]
)

travel_group = st.selectbox(
    "Who are you travelling with?",
    ["Solo", "Friends", "Family", "Couple"]
)

people_count = st.number_input(
    "Number of People",
    min_value=1,
    value=1
)

trip_month = st.selectbox(
    "When are you planning to travel?",
    [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
)

food_preference = st.selectbox(
    "Food Preference",
    ["Vegetarian", "Non-Vegetarian", "Vegan", "No Preference"]
)

hotel_preference = st.selectbox(
    "Stay Preference",
    ["Hostel", "Budget Hotel", "Hotel", "Resort"]
)

must_visit_places = st.text_area(
    "Any places you already know and want to include in your trip? (Optional)",
    placeholder="Example: Solang Valley, Rohtang Pass, Hidimba Temple"
)

# Generate Button
if st.button("Generate AI Travel Plan"):

    prompt = f"""
    Create a detailed {days}-day travel itinerary for a student.

    Destination: {destination}
    Budget: ₹{budget}
    Travel Style: {travel_style}
    Travel Mode: {travel_mode}
    Travel Group: {travel_group}
    Number of People: {people_count}
    Travel Month: {trip_month}
    Food Preference: {food_preference}
    Stay Preference: {hotel_preference}

    Must Visit Places:
    {must_visit_places}

    Requirements:
    - Create a day-wise itinerary
    - Include tourist attractions
    - Include food recommendations based on food preference
    - Include hotel recommendations based on stay preference
    - Include estimated total trip cost
    - Include detailed cost breakdown
    - Include transportation suggestions
    - Include packing checklist
    - Include best time to visit
    - Include student discounts and money-saving tips
    - Suggest hotel booking websites
    - Suggest travel booking websites based on travel mode
    - Make sure all must-visit places are included if provided
    - Present the answer in a neat and structured format
    """

    with st.spinner("Generating your AI travel plan..."):

        response = model.generate_content(prompt)

        st.subheader("✈️ Your Personalized Travel Plan")

        st.write(response.text)