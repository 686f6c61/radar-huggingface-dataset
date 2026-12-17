# Daemons-Q/qsh-medical-lidc-nodule3d-ckks-square-student

## Resumen

El modelo `qsh-medical-lidc-nodule3d-ckks-square-student` es una red neuronal convolucional 3D muy pequena (22 066 parametros) disenada para clasificar nodulos pulmonares malignos frente a benignos a partir de tomografias toracicas del conjunto LIDC-IDRI. Lo desarrolla el proyecto Daemons-Q (Quantum-Daemons) como parte de la demo de orquestacion cuantica segura QSMPC-QKD-QHE-AI-Hybrid, y su rasgo distintivo es que toda la inferencia esta pensada para ejecutarse extremo a extremo bajo cifrado homomorfico CKKS, sin descifrar ninguna capa intermedia.

La arquitectura es deliberadamente minima: un bloque convolucional 3D (1 a 4 canales, kernel 3x3x3, batch norm plegada), activacion cuadratica x^2, un average pooling 2x2x2 y una capa densa de 4*14^3 a 2 salidas sobre recortes de 28x28x28 voxeles (un cubo de 28 mm a 1 mm de resolucion). Se destila con etiquetas suaves de un profesor 3D ResNet-18 no publicado.

Su relevancia actual radica en demostrar que un modelo de diagnostico asistido puede evaluarse sobre datos cifrados con profundidad multiplicativa 3 y parametros CKKS conformes al limite post-cuantico de 128 bits del estandar de HomomorphicEncryption.org, lo que abre la puerta a inferencia privada en escenarios federados y sanitarios. No obstante, es un proof of concept de investigacion, no un sistema clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D (1 bloque conv 1->4 canales, 3x3x3, batch norm plegada, activacion x^2, avg-pool 2x2x2, densa 4*14^3->2) |
| Parametros totales | 22 066 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, entrada 28x28x28 voxeles) |
| Tipos de cuantizacion | no disponible (pesos pensados para evaluacion CKKS en punto fijo/escala, sin esquemas de cuantizacion publicados) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | no disponible (no se especifica en la informacion; el pipeline es image-classification) |

## Arquitectura y entrenamiento

La red es un estudiante convolucional 3D de un solo bloque: una convolucion 3D de 1 a 4 canales con kernel 3x3x3 y batch norm plegada en los pesos, seguida de una activacion cuadratica x^2, un average pooling 2x2x2 y una capa densa que proyecta los 4*14^3 = 10 976 valores a 2 logits. La eleccion de x^2 en lugar de ReLU responde a la necesidad de mantener la profundidad multiplicativa baja bajo CKKS; en la comparacion pre-registrada de cinco semillas, la variante cuadratica obtuvo un AUC de test de 0,907 (sd 0,009) frente a 0,882 (sd 0,027) de la misma red con ReLU.

El entrenamiento usa datos de LIDC-IDRI (The Cancer Imaging Archive, 1 010 pacientes, 883 series CT de 875 pacientes con al menos un cluster de nodulo, 215 912 archivos verificados por MD5 e imagen). Se extrajo un recorte de 28 mm a 1 mm por cada cluster de marcas de los radiologos (pylidc), y la etiqueta es la mediana de las valoraciones de malignidad de los lectores: mayor que 3 maligno, menor que 3 benigno, exactamente 3 descartado. La particion es por paciente y se sorteo antes de descargar imagenes. El estudiante se destilo con etiquetas suaves del mejor de tres profesores candidatos pre-registrados, evaluados fuera de pliegue sobre los pacientes de entrenamiento: un 3D ResNet-18 entrenado desde cero (0,874), el tamano de nodulo de TotalSegmentator (0,786) y una sonda lineal de CT-FM (0,641). Gano el ResNet-18, que no se publica. La semilla exportada (5) se eligio por AUC de validacion segun el protocolo pre-registrado.

## Capacidades

- Clasificacion binaria de nodulos pulmonares 3D (maligno frente a benigno) sobre recortes de 28x28x28 voxeles a 1 mm.
- Inferencia extremo a extremo bajo cifrado homomorfico CKKS con profundidad multiplicativa 3, sin descifrar capas intermedias: el cliente cifra los 27 taps de convolucion, el evaluador convoluciona, eleva al cuadrado y aplica la capa densa sobre los cifrados, y el cliente descifra dos logits.
- Parametros CKKS conformes al limite post-cuantico de 128 bits: N=8192 con 48+34+34+34+52 bits (conjunto A2) o N=16384 con 60+40+40+40+60 bits (conjunto B).
- Ejecucion en navegador mediante Web Worker en la pagina de demostracion, con doce recortes de test reservados.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Clasificacion privada de nodulos en entornos sanitarios: el modelo permite que un evaluador procese recortes CT cifrados con CKKS y devuelva solo dos logits al cliente, de modo que los datos del paciente nunca se descifran en el servidor. Es adecuado por su baja profundidad multiplicativa y su reducido numero de parametros.
- Aprendizaje federado con agregacion segura: al ser un estudiante de 22 066 parametros, encaja en protocolos de federated learning medico donde los pesos se agregan bajo esquemas de computo multipartito o cifrado homomorfico, tal como plantea el caso `medical_fl` del proyecto.
- Demostracion de orquestacion post-cuantica: sirve como pieza de la demo QSMPC-QKD-QHE-AI-Hybrid para ilustrar un flujo completo de QKD, MPC y QHE sobre una tarea medica realista.
- Prototipado de inferencia cifrada en navegador: la ejecucion en Web Worker sobre recortes de test permite validar en el cliente la fidelidad de los logits descifrados (diferencias de 3,2e-5 con A2 y 1,6e-5 con B respecto a los logits en claro, sin cambios de decision).
- Investigacion en destilacion de conocimiento para redes compatibles con CKKS: el par profesor 3D ResNet-18 / estudiante cuadratico sirve de referencia para estudiar el compromiso entre precision y profundidad multiplicativa.
- Evaluacion academica de privacidad en imagen medica: util para comparar el coste de fidelidad de CKKS frente a inferencia en claro sobre un conjunto de 347 recortes de test de 148 pacientes reservados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC (test) | 0,892568 |
| AUC IC 95 % (inferior) | 0,847758 |
| AUC IC 95 % (superior) | 0,933242 |
| Balanced accuracy | 0,846003 |
| AUC de validacion | 0,838577 |
| n de evaluacion | 347 |
| Remuestreos bootstrap | 2 000 |
| Tasa de clase mayoritaria | 0,685879 |
| Semilla de exportacion | 5 |

Comparacion pre-registrada de cinco semillas: la variante cuadratica alcanzo un AUC de test de 0,907 (sd 0,009) frente a 0,882 (sd 0,027) de la misma red con ReLU. La semilla exportada (5) obtuvo 0,893, la mas baja de las cinco semillas cuadraticas en test.

Como contexto, la model card cita los AUC de test de la particion oficial de NoduleMNIST3D (MedMNIST v2, Yang et al., Scientific Data 10:41, 2023): ResNet-18 3D 0,863, ResNet-50 3D 0,875 y auto-sklearn 0,914. El autor aclara que no son comparables directamente porque esa particion contiene otros nodulos (1 633, reparto 7:1:2 por paciente) y etiqueta por nivel de malignidad (1 y 2 frente a 4 y 5, descartando 3) sin especificar como se combinan las valoraciones de los lectores, mientras que aqui se usa su mediana.

## Requisitos de hardware

- VRAM para inferencia en claro: practicamente despreciable; con 22 066 parametros, el modelo cabe en cualquier GPU consumer y tambien en CPU.
- VRAM para inferencia bajo CKKS: no disponible en la informacion; depende del conjunto de parametros (N=8192 o N=16384) y del motor (por ejemplo node-seal/SEAL), no del tamano del modelo.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU para la evaluacion CKKS.
- Cabe en GPU consumer: si, por tamano de pesos; la viabilidad de CKKS en GPU consumer no se detalla.
- Opciones de despliegue: evaluacion CKKS con node-seal (usado en la medicion offline del autor) y ejecucion en Web Worker en la pagina de demostracion; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUC de test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-medical-lidc-nodule3d-ckks-square-student | 22 066 | 28x28x28 (1 mm) | 0,893 (IC 95 % 0,848-0,933) | CC-BY-3.0 | Hugging Face |
| ResNet-18 3D (NoduleMNIST3D, MedMNIST v2) | no disponible | 28x28x28 | 0,863 (particion oficial, no comparable) | no disponible | MedMNIST v2 |
| ResNet-50 3D (NoduleMNIST3D, MedMNIST v2) | no disponible | 28x28x28 | 0,875 (particion oficial, no comparable) | no disponible | MedMNIST v2 |
| auto-sklearn (NoduleMNIST3D, MedMNIST v2) | no disponible | 28x28x28 | 0,914 (particion oficial, no comparable) | no disponible | MedMNIST v2 |
| Profesor 3D ResNet-18 (destilacion, no publicado) | no disponible | no disponible | 0,874 (fuera de pliegue, entrenamiento) | no disponible | no publicado |

Las cifras de MedMNIST v2 corresponden a una particion distinta y a un criterio de etiquetado distinto, por lo que el autor las cita solo como contexto y no como comparacion valida.

## Limitaciones y advertencias

- Las etiquetas son la mediana de las valoraciones de malignidad de los radiologos, no un diagnostico clinico; el modelo es solo para investigacion y demostracion, no para uso clinico.
- El profesor que genero las etiquetas suaves (3D ResNet-18 entrenado desde cero) no se publica, lo que limita la reproducibilidad completa de la destilacion.
- La semilla exportada (5) es la de menor AUC en test de las cinco semillas cuadraticas, aunque se eligio por AUC de validacion segun el protocolo pre-registrado.
- El conjunto de evaluacion es pequeno (347 recortes de test de 148 pacientes) y la tasa de clase mayoritaria es alta (0,686), por lo que las metricas agregadas pueden parecer mejores de lo que reflejan para la clase minoritaria; de ahi que se informe tambien balanced accuracy.
- No hay linea base en esta misma particion; las comparaciones con MedMNIST v2 no son directas.
- La fidelidad bajo CKKS se midio offline con node-seal sobre los 347 recortes de test; no se detallan tiempos ni coste computacional de la evaluacion cifrada.
- Licencia CC-BY-3.0: permite uso comercial con atribucion, pero el propio autor restringe el uso a investigacion y demostracion.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplica, es un modelo de imagen).
- El formato de pesos y los esquemas de cuantizacion no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-medical-lidc-nodule3d-ckks-square-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Conjunto de datos LIDC-IDRI (TCIA): https://www.cancerimagingarchive.net/collection/lidc-idri/
- Referencia de NoduleMNIST3D (MedMNIST v2): Yang et al., Scientific Data 10:41, 2023 (no se proporciona URL directa en la informacion)
- Referencia de pylidc: Hancock y Magnan, Journal of Medical Imaging 3(4), 044504, 2016 (no se proporciona URL directa en la informacion)
- Cita de LIDC-IDRI: Armato III et al., Medical Physics 38(2), 915-931 (2011), doi:10.1118/1.3528204; doi:10.7937/K9/TCIA.2015.LO9QL9SX
