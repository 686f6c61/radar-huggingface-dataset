# dronefreak/hituav-yolo11n

## Resumen

HIT-UAV YOLO11n es un detector de objetos YOLO11 en su variante nano (2,6 millones de parametros) afinado por el autor dronefreak sobre el conjunto de datos HIT-UAV, una coleccion de imagenes termicas infrarrojas capturadas por drones a alta altitud. El modelo resuelve la deteccion de personas y vehiculos en escenarios aereos con luz visible nula o degradada, un caso de uso relevante para vigilancia, busqueda y rescate y analisis de trafico aereo no tripulado.

El modelo se distribuye en Hugging Face a traves de la libreria Ultralytics y esta pensado como referencia ligera dentro de un zoo de detectores entrenados con la misma receta (DetectionBench). Su relevancia practica radica en que ofrece un rendimiento competitivo (86,4 % de mAP@50 sobre el split de test) con un coste computacional minimo de 6,6 GFLOPs a 640 px, lo que permite inferencia en tiempo real en GPUs de gama media y en plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), CNN de deteccion en una etapa |
| Parametros totales | 2.605.996 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible en la model card; compatible con la exportacion a TensorRT bf16 empleada en la latencia reportada |
| Idiomas soportados | no aplica (modelo de vision; sin idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso descarga `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

YOLO11 es una arquitectura de deteccion de objetos en una etapa basada en red neuronal convolucional, con las mejoras estructurales introducidas en la familia YOLO11 de Ultralytics (modulos C3k2 y C2PSA, cabezal de deteccion desacoplado). La variante nano (n) reduce el ancho y la profundidad de la red hasta 2,6 millones de parametros y 6,6 GFLOPs para una entrada de 640 px.

El ajuste fino se realizo con la receta de DetectionBench sobre el conjunto HIT-UAV: 150 epocas (detenido en la 140), paciencia 30, batch de 16, imagenes a 640 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. El conjunto contiene 17.518 cajas de entrenamiento y 4.780 de test, con cuatro clases (Person, Car, Bicycle y OtherVehicle), en imagenes termicas infrarrojas capturadas por un dron a 60-130 m de altitud, donde el objeto mediano mide unos 20 px de ancho. No se reporta el uso de datos adicionales ni de tecnicas de alineacion como RLHF, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes termicas infrarrojas aereas en cuatro clases: Person, Car, Bicycle y OtherVehicle.
- Localizacion mediante cajas delimitadoras y etiquetas de clase con puntuaciones de confianza.
- Inferencia en tiempo real: 0,46 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER (red sin NMS).
- Integracion directa con la API de Ultralytics (`YOLO(...).predict`) y descarga via `huggingface_hub`.
- Soporte de entrenamiento y evaluacion con la receta de DetectionBench para reproducir el modelo o reentrenarlo.
- Deteccion de objetos pequenos (mediana de unos 20 px) en condiciones de baja visibilidad.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades agenticas ni multilingues.

## Casos de uso

- Vigilancia perimetral nocturna con drones: el modelo detecta personas y vehiculos en imagenes termicas cuando la luz visible no es suficiente, con una latencia de red de 0,46 ms que permite procesar video en tiempo real a bordo.
- Busqueda y rescate: la deteccion de personas a 60-130 m de altitud con objetos de ~20 px encaja con misiones de localizacion de personas extraviadas, usando la clase Person, que obtiene 92,26 % de mAP@50.
- Monitorizacion de trafico aereo no tripulado: la clase Car alcanza 96,48 % de mAP@50, lo que permite contar y localizar vehiculos en calzadas o aparcamientos desde un UAV.
- Analisis de movilidad urbana: la combinacion de clases Car y Bicycle (91,66 % de mAP@50) sirve para estudios de ocupacion viaria y uso de carriles bici.
- Inspeccion de infraestructuras criticas: despliegue en drones de vigilancia perimetral de instalaciones industriales, detectando intrusiones de personas y vehiculos en horario nocturno.
- Desarrollo de pipelines de vision aerea en investigación: el modelo sirve como linea base ligera (2,6 M de parametros) para comparar recetas de aumento de datos o arquitecturas alternativas dentro de DetectionBench.
- Prototipado en plataformas embebidas: su reducido coste (6,6 GFLOPs) permite ejecutarlo en GPUs de consumo y en dispositivos de borde, facilitando pruebas rapidas antes de desplegar modelos mayores del zoo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HIT-UAV a 640 px con la validacion de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 86,4 |
| mAP@50-95 | 56,95 |
| Precision (mejor F1) | 87,92 |
| Recall (mejor F1) | 81,66 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS) | 0,46 ms (2169 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Person | 92,26 | 50,39 |
| Car | 96,48 | 71,8 |
| Bicycle | 91,66 | 58,11 |
| OtherVehicle | 65,2 | 47,48 |

## Requisitos de hardware

- VRAM para inferencia: no se especifica en la model card; con 2,6 M de parametros el modelo es muy ligero y cabe en cualquier GPU con pocos cientos de MB de VRAM en precision bf16/FP16, y en CPU para procesamiento por lotes.
- GPU recomendadas: RTX 4070 SUPER es la GPU empleada para medir la latencia (0,46 ms en TensorRT bf16); el modelo es adecuado para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100, aunque estas ultimas estan sobredimensionadas.
- Cabe en GPU de consumo: si, con margen amplio; tambien en plataformas embebidas tipo Jetson por su bajo numero de parametros.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (la empleada para la latencia reportada), y otras rutas de exportacion ofrecidas por Ultralytics (ONNX, OpenVINO, entre otras; no se detallan en la model card).
- Latencia y throughput: 0,46 ms por imagen y 2169 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, sin incluir NMS; la precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Comparativa tomada del zoo HIT-UAV del autor, misma receta y split de test. Latencia en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px; NMS no incluido para los YOLO.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n (este modelo) | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Las diferencias entre modelos se ven muy influidas por la clase OtherVehicle, que apenas tiene 102 cajas de entrenamiento y 34 de test de un total de 17.518 y 4.780, pero pesa alrededor de una cuarta parte del mAP.

## Limitaciones y advertencias

- Solo se ha evaluado con imagenes termicas infrarrojas tomadas por un UAV a 60-130 m; no hay pruebas con imagenes RGB ni con otras camaras termicas.
- El split oficial de HIT-UAV coloca fotogramas del mismo vuelo en entrenamiento y test, por lo que las puntuaciones caeran al evaluar en vuelos nuevos.
- La clase OtherVehicle es extremadamente escasa (102 cajas de entrenamiento, 34 de test) y presenta el peor rendimiento (65,2 % de mAP@50 frente a 92-96 % de Person, Car y Bicycle).
- Riesgo de falsos positivos y negativos en objetos muy pequenos (mediana de ~20 px) o parcialmente ocultos, dado el bajo recall global (81,66 %).
- Precision medida en PyTorch y latencia en TensorRT bf16; no se ha verificado la exactitud directamente sobre el motor bf16.
- Licencia AGPL-3.0: exige distribuir el codigo fuente de las modificaciones y puede restringir el uso comercial cerrado; revisar implicaciones antes de integrarlo en productos propietarios.
- El conjunto de datos HIT-UAV es CC BY 4.0, por lo que es obligatorio acreditar a sus autores al usar el modelo.
- El video de demostracion incluido procede de dos clips publicados por los autores de HIT-UAV (acelerados 2x) y algunos de sus fotogramas estan en el conjunto de entrenamiento, por lo que no son validos como evaluacion independiente.
- Numero de descargas y likes del repositorio muy bajo (0 en el momento de la consulta), lo que implica poca validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/hituav-yolo11n
- Dataset: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Codigo de la receta: https://github.com/dronefreak/DetectionBench
- Video de demostracion: https://huggingface.co/dronefreak/hituav-yolo11n/resolve/main/assets/demo_banner.mp4
- Articulo del dataset: https://doi.org/10.1038/s41597-023-02066-6
- Analisis arquitectonico de YOLO11: https://arxiv.org/abs/2410.17725
