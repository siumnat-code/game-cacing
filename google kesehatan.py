import requests
from bs4 import BeautifulSoup
#Tanya user apanyang mau dicari
query = input("Cari apa? ")
#Ganti spasi dengan + untuk URL
query = query.replace(" ", "+")
#URL pencarian google
url =
f"https://www.google.com/search?q"=
{query}"
#Kirim request ke google
response = requests.get(url,
 headers={"User-Agent": "Mozilla/5.0"})
#Ambil konten HTML
# soup = BeautifulSoup(response.text,
"HTML.parser")
# Ambil aemua judul hasil pencarian
for g in soup.find_all('h3'):
    print(g.text)                     