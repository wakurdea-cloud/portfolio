import streamlit as st
import pandas as pd
import joblib

model = joblib.load("mumbai_local_model.pkl")

st.set_page_config(page_title="Mumbai Local Prediction")

st.title("🚆 Mumbai Local Ridership Prediction")

station = st.selectbox("Station",['Churchgate' ,'Marine Lines', 'Charni Road', 'Grant Road', 'Mumbai Central',
 'Mahalakshmi' ,'Lower Parel', 'Prabhadevi', 'Dadar', 'Matunga Road',
 'Mahim Jn', 'Bandra', 'Khar Road' ,'Santacruz' ,'Vile Parle' ,'Andheri',
 'Jogeshwari', 'Ram Mandir', 'Goregaon' ,'Malad', 'Kandivali', 'Borivali',
 'Dahisar', 'Mira Road' ,'Bhayander' ,'Naigaon', 'Vasai Road', 'Nalla Sopara',
 'Virar' ,'Vaitarna', 'Saphale', 'Kelve Road' ,'Palghar', 'Umroli Road',
 'Boisar', 'Vangaon', 'Dahanu Road', 'CSMT' ,'Masjid' ,'Sandhurst Road',
 'Byculla', 'Chinchpokli', 'Currey Road', 'Parel', 'Matunga', 'Sion', 'Kurla',
 'Vidhyavihar', 'Ghatkopar', 'Vikhroli', 'Kanjur Marg', 'Bhandup', 'Nahur',
 'Mulund', 'Thane', 'Kalva', 'Mumbra', 'Diva Jn', 'Kopar', 'Dombivli', 'Thakurli',
 'Kalyan', 'Vithalwadi', 'Ulhas Nagar', 'Ambernath', 'Badalpur', 'Vangani',
 'Shelu', 'Neral', 'Bhivpuri Road', 'Karjat', 'Palasdhari', 'Kelavli', 'Dolavli',
 'Lowjee', 'Khopoli', 'Shahad', 'Ambivli', 'Titwala', 'Khadavli', 'Vasind',
 'Asangaon', 'Atagaon', 'Thansit', 'Khardi' ,'Umbermali', 'Kasara',
 'Dockyarad Road', 'Reay Road', 'Cotton Green', 'Sewri', 'Vadala Road',
 'GTB Nagar', 'Chunabhatti', 'Tilaknagar', 'Chembur', 'Govandi', 'Mankhurd',
 'Vashi', 'Sanpada', 'Juinagar', 'Nerul', 'Seawood Darave', 'Belapur CBD',
 'Kharghar', 'Mansarovar', 'Khandeshwar', 'Panvel', 'Airoli', 'Rabale',
 'Ghansoli', 'Koparkhairane', 'Turbhe', 'Bamandongri', 'Kharkopar', 'Dativali',
 'Nilje', 'Taloja Panchanand', 'Navade Road', 'Kalamboli', 'Somtane',
 'Rasayani' ,'Apta', 'Jite', 'Hamarapur', 'Pen' ,'Kasu', 'Nagothane', 'Nidi',
 'Roha', 'Kelva Road', 'Juchandra Road', 'Kaman Road', 'Kharbao',
 'Bhiwandi Road', 'Jumapatti', 'Waterpipe', 'Aman Lodge', 'Matheran'])

line = st.selectbox(
    "Line",
    ["Western", "Central", "Harbour", "Trans Harbour"]
)

distance = st.number_input("Distance KM", 0.0)

time_min = st.number_input("Time Min", 0)

platforms = st.number_input("Platforms", 1)

tracks = st.number_input("Tracks", 1)

month = st.selectbox("Month", list(range(1,13)))

weekday = st.selectbox(
    "Weekday",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

peak = st.selectbox(
    "Peak Hour",
    ["Yes","No"]
)

if st.button("Predict"):

    data = pd.DataFrame({
        "Station":[station],
        "Line":[line],
        "Distance KM":[distance],
        "Time Min":[time_min],
        "Platforms":[platforms],
        "Tracks":[tracks],
        "Month":[month],
        "Weekday":[weekday],
        "Peak Hour":[peak]
    })

    prediction = model.predict(data)

    st.success(f"Estimated Ridership : {int(prediction[0]):,} passengers")