print(" --- HỆ THỐNG GỪI EMAIL THƯỜNG TẾT -- ")

# Vòng Lặp chạy dúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân vien số", employee_number, "___")

# Yêu cầu kế toán nhập dữ liệu
working_days = int(input ("Nhập số ngày công trong thang: "))

# Kiểm tra diều kiện
if working_days == 0:
    print ("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")

else:
    bonus_amount = working_days * 200000
    print("-> Đã gui Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiên thưởng!")
    print("------------------------------------------\n")
    print("Đa hoan tat qua trinh duyet thuởng cho 3 nhan vien!")

# Khi nhập số ngày công bằng 0, chương trình vẫn tiếp tục chạy xuống phần tính thưởng và gửi email vì các lệnh đó nằm ngoài câu lệnh if
# Do đó dù đã in cảnh báo, hệ thống vẫn tính thưởng bằng 0 và gửi email.

# Để sửa lỗi, đưa phần tính thưởng và gửi email vào nhánh else. Khi số ngày công bằng 0, chương trình chỉ in cảnh báo và không xét thưởng.