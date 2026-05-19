print("EMERGENCY TRIAGE SYSTEM")
heart_rate= int(input("Enter patient's heart rate (bpm): "))
# Hệ thống phân loại ưu tiên
if heart_rate > 100:
    print("Priority: YELLOW Abnormal. Monitor closely.")
elif heart_rate > 120:
    print("Priority: RED Critical condition! Immediate action required.")
elif heart_rate < 60: print("Priority: BLUE Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN Stable. Please wait in the lobby.")
print("Triage process completed.")

# Khi test với heart_rate = 135
# hệ thống tin ra Priority: YELLOW Abnormal. Monitor closely.
# Hệ thống sẽ chạy câu lệnh if else từ trên xuống và  kiểm tra điều kiện
# nếu đúng hệ thống sẽ bỏ qua các câu lệnh elif else đằng sau
# nêu sai thì hệ thống sẽ chạy tiếp câu lệnh elif hoặc else
 
# kiểm tra điều kiện của if heart_rate > 100 (135 > 100) , điều kiện đúng
# => hệ thông sẽ in ra YELLOW và bỏ qua các câu lệnh elif đằng sau vì vậy nên khối lệnh RED bị bỏ qua  

# Sửa code 
print("EMERGENCY TRIAGE SYSTEM")
heart_rate= int(input("Enter patient's heart rate (bpm): "))
# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED Abnormal. Monitor closely.")
elif heart_rate > 100:
    print("Priority: YELLOW Critical condition! Immediate action required.")
elif heart_rate > 60: 
    print("Priority: BLUE Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN Stable. Please wait in the lobby.")
print("Triage process completed.")
