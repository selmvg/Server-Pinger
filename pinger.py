import requests
import time


TARGET_URL = "https://brightminds-backend.onrender.com/api/stories"
SLEEP_TIME_MINUTES = 10 



HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}


SLEEP_TIME_SECONDS = SLEEP_TIME_MINUTES * 60

print("="*50)
print(f"--- 🚀 Starting Server-Pinger ---")
print(f"Target URL: {TARGET_URL}")
print(f"Ping Interval: {SLEEP_TIME_MINUTES} minutes")
print("="*50)

while True:
    try:
        print(f"[{time.ctime()}] Pinging {TARGET_URL}...")
        
      
        response = requests.get(TARGET_URL, headers=HEADERS) 
        
        
        if response.status_code == 200:
            print(f"[{time.ctime()}] Success! App is awake. Status: 200 (OK)")
        else:
            print(f"[{time.ctime()}] Warning. App responded with status: {response.status_code}")
            
    except Exception as e:
        print(f"[{time.ctime()}] An error occurred: {e}")
    
    # Wait for the next ping
    print(f"[{time.ctime()}] Sleeping for {SLEEP_TIME_MINUTES} minutes...")
    time.sleep(SLEEP_TIME_SECONDS)