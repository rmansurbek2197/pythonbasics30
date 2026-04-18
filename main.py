class Doctor:
    def __init__(self, name, specialization):
        self.name = name
        self.specialization = specialization
        self.appointments = []

    def add_appointment(self, appointment):
        self.appointments.append(appointment)

    def view_appointments(self):
        for appointment in self.appointments:
            print(f"Date: {appointment.date}, Time: {appointment.time}, Patient: {appointment.patient.name}")

class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.appointments = []

    def add_appointment(self, appointment):
        self.appointments.append(appointment)

    def view_appointments(self):
        for appointment in self.appointments:
            print(f"Date: {appointment.date}, Time: {appointment.time}, Doctor: {appointment.doctor.name}")

class Appointment:
    def __init__(self, date, time, doctor, patient):
        self.date = date
        self.time = time
        self.doctor = doctor
        self.patient = patient

    def __str__(self):
        return f"Date: {self.date}, Time: {self.time}, Doctor: {self.doctor.name}, Patient: {self.patient.name}"

class Hospital:
    def __init__(self, name):
        self.name = name
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def add_patient(self, patient):
        self.patients.append(patient)

    def add_appointment(self, appointment):
        self.appointments.append(appointment)
        appointment.doctor.add_appointment(appointment)
        appointment.patient.add_appointment(appointment)

    def view_doctors(self):
        for doctor in self.doctors:
            print(f"Name: {doctor.name}, Specialization: {doctor.specialization}")

    def view_patients(self):
        for patient in self.patients:
            print(f"Name: {patient.name}, Age: {patient.age}")

    def view_appointments(self):
        for appointment in self.appointments:
            print(appointment)

hospital = Hospital("City Hospital")
doctor1 = Doctor("John Smith", "Cardiologist")
doctor2 = Doctor("Jane Doe", "Neurologist")
patient1 = Patient("Bob Johnson", 35)
patient2 = Patient("Alice Brown", 25)
appointment1 = Appointment("2024-09-16", "10:00", doctor1, patient1)
appointment2 = Appointment("2024-09-17", "11:00", doctor2, patient2)
hospital.add_doctor(doctor1)
hospital.add_doctor(doctor2)
hospital.add_patient(patient1)
hospital.add_patient(patient2)
hospital.add_appointment(appointment1)
hospital.add_appointment(appointment2)
hospital.view_doctors()
hospital.view_patients()
hospital.view_appointments()
doctor1.view_appointments()
patient1.view_appointments()