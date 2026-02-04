catatan = []
target_harian = 0  # Target belajar per hari dalam menit

def tambah_catatan():
    print("\n--- Tambah Catatan Belajar ---")
    
    # Minta input dari pengguna
    mapel = input("Masukkan nama mapel: ")
    topik = input("Masukkan topik belajar: ")
    durasi = input("Masukkan durasi belajar (menit): ")
    
    # Validasi input durasi (harus angka)
    try:
        durasi = int(durasi)
    except ValueError:
        print("❌ Durasi harus berupa angka!")
        return
    
    # Buat catatan baru sebagai dictionary
    catatan_baru = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    
    # Simpan ke dalam list
    catatan.append(catatan_baru)
    print("✅ Catatan berhasil ditambahkan!")

def lihat_catatan():
    print("\n--- Daftar Catatan Belajar ---")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print("📝 Belum ada catatan. Mulai tambahkan catatan Anda!")
        return
    
    # Tampilkan semua catatan dengan format rapi
    for i, c in enumerate(catatan, 1):
        print(f"\n{i}. Mapel: {c['mapel']}")
        print(f"   Topik: {c['topik']}")
        print(f"   Durasi: {c['durasi']} menit")

def total_waktu():
    print("\n--- Total Waktu Belajar ---")
    
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print("📝 Belum ada catatan untuk dihitung.")
        return
    
    # Hitung total durasi dari semua catatan
    total = 0
    for c in catatan:
        total += c['durasi']
    
    # Konversi ke jam dan menit (opsional)
    jam = total // 60
    menit = total % 60
    
    # Tampilkan hasil
    print(f"⏱️  Total waktu belajar: {total} menit")
    if jam > 0:
        print(f"📊 Atau setara dengan: {jam} jam {menit} menit")

def set_target_harian():
    print("\n--- Set Target Harian ---")
    
    target_input = input("Berapa target belajar per hari? (menit): ")
    
    # Validasi input
    try:
        global target_harian
        target_harian = int(target_input)
        
        if target_harian <= 0:
            print("❌ Target harus lebih dari 0 menit!")
            target_harian = 0
            return
        
        print(f"✅ Target harian berhasil diatur: {target_harian} menit")
    except ValueError:
        print("❌ Target harus berupa angka!")

def cek_progress():
    print("\n--- Cek Progress Target ---")
    
    if target_harian == 0:
        print("⚠️  Target harian belum diatur. Silakan set target terlebih dahulu.")
        return
    
    # Hitung total waktu belajar
    total = 0
    for c in catatan:
        total += c['durasi']
    
    # Hitung persentase progress
    persentase = (total / target_harian) * 100 if target_harian > 0 else 0
    sisa = target_harian - total
    
    print(f"🎯 Target harian: {target_harian} menit")
    print(f"⏱️  Waktu belajar hari ini: {total} menit")
    print(f"📊 Progress: {persentase:.1f}%", end="")
    
    if total >= target_harian:
        print(" ✅ TARGET TERCAPAI!")
    else:
        print(f"\n🔥 Sisa target: {sisa} menit")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Cek progress target")
    print("6. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        cek_progress()
    elif pilihan == "6":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")