# dronefreak/rareplanes-yolo26n

## Resumen

rareplanes-yolo26n es un modelo de deteccion de objetos aereos obtenido por ajuste fino (finetune) de Ultralytics YOLO26n sobre el conjunto de datos RarePlanes. Lo publica el usuario de Hugging Face dronefreak dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que aplica a varios modelos de la misma familia para compararlos en igualdad de condiciones sobre imagenes satelitales de WorldView-3.

El modelo resuelve la deteccion de aeronaves en tiles de 512x512 pixeles con resolucion de 0,31 a 0,40 metros por pixel, una tarea propia de teledeteccion donde los objetos son pequenos, densos y con clases muy desbalanceadas. Su relevancia practica radica en que ocupa solo 2,5 millones de parametros y alcanza 0,53 ms de latencia de red en una GPU de gama de escritorio, lo que permite desplegarlo en pipelines de analisis de imagenes aereas con requisitos de tiempo real o de procesamiento masivo.

Se distribuye como pesos PyTorch de Ultralytics (`best.pt`), con licencia AGPL-3.0 y un `model-index` que declara 70,84 de mAP@50 y 56,47 de mAP@50-95 en el split de test, medidos con NMS activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (red de deteccion de objetos de Ultralytics, variante nano) |
| Parametros totales | 2.525.522 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; ventana de inferencia de 640 px en evaluacion) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en PyTorch y se menciona exportacion a TensorRT bf16 para medir latencia |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (el dataset RarePlanes es CC BY-SA 4.0) |
| Formato de pesos | `best.pt` (Ultralytics/PyTorch); el repo tambien declara formato safetensors |
| Coste de computo | 6,1 GFLOPs a 640 px |
| Latencia declarada | 0,53 ms (1871 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |
| Libreria | ultralytics (Ultralytics 8.4.153 para la evaluacion) |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO de la generacion YOLO26 de Ultralytics, en su variante nano. La model card no detalla la topologia interna (backbone, neck, cabeza de deteccion), pero si indica que el codigo de referencia descrito en el paper de la generacion soporta una cabeza sin NMS, que en este modelo concreto obtiene un rendimiento distinto: la evaluacion publicada se hizo con NMS activado por defecto (51,05 de mAP@50-95 con `nms=False` frente a 56,47 con NMS). Esa diferencia es un dato relevante a la hora de reproducir resultados.

El ajuste fino se realizo sobre el conjunto de datos RarePlanes durante 150 epocas, con batch 16, entrada de 640 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. Los datos de entrenamiento son tiles satelitales de 512x512 pixeles procedentes de imagenes WorldView-3 en RGB, con resolucion de 0,31 a 0,40 metros por pixel. La model card indica que los tiles de entrenamiento y de test provienen de escenas distintas y que no se han probado sobre fotografias de dron ni en otras resoluciones. Los pesos publicados como `best.pt` corresponden a la ultima epoca, porque el split de validacion contiene muy pocas cajas de las clases militares raras para seleccionar una epoca mejor.

## Capacidades

- Deteccion de objetos en imagenes aereas y satelitales, con una unica clase de objeto (aeronave) y predicciones con cajas delimitadoras y confianza.
- Discriminacion entre las siete clases del dataset RarePlanes: transporte civil pequeno, medio y grande, transporte/utilitario/ AWAC militar, bombardero militar, caza/interceptor/ataque militar y entrenador militar.
- Inferencia en tiempo real: 0,53 ms por imagen de red a 640 px en TensorRT bf16 y 1871 FPS de red en una RTX 4070 SUPER.
- Integracion directa con el SDK de Ultralytics: `predict`, `show`, `val`, exportacion y demas utilidades de la libreria.
- Exportacion a TensorRT en bf16 para despliegue en GPU.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes, capacidades multilingues ni modo de razonamiento: es un modelo puramente de vision.
- No se han declarado capacidades de segmentacion, estimacion de pose, clasificacion de la escena ni deteccion en video mas alla del procesamiento cuadro a cuadro.

## Casos de uso

- Inventario de aeronaves en imagenes satelitales comerciales: procesar ortofotos WorldView-3 troceadas en tiles de 512x512 y contar y localizar aeronaves por clase, aprovechando que el modelo fue entrenado exactamente en esa escala y esas condiciones radiometricas.
- Monitorizacion periodica de bases aereas: ejecutar el detector sobre pasadas recurrentes de la misma zona y comparar las detecciones entre fechas para detectar cambios en el numero o tipo de aeronaves presentes.
- Filtrado previo en pipelines de teledeteccion: usar el modelo como primera etapa de bajo coste (6,1 GFLOPs y 0,53 ms de red) para descartar tiles sin aeronaves antes de aplicar modelos mas caros o revision humana.
- Despliegue en produccion sobre GPU de gama de escritorio: exportar a TensorRT bf16 y servir peticiones con latencia sub-milisegundo de red, con margen para sumar NMS, preprocesado y postprocesado dentro del presupuesto de tiempo.
- Investigacion comparativa de detectores: emplear los numeros y la receta de DetectionBench como linea base reproducible (150 epocas, batch 16, 640 px, SGD lr 0,01, seed 0) frente a RF-DETR y otras variantes de YOLO.
- Anotacion asistida de datasets: preetiquetar tiles con confianza moderada y revisar manualmente las detecciones, lo que reduce el coste de construir nuevos conjuntos de aeronaves etiquetadas.
- Analisis de trafico aereo en zonas remotas o de acceso restringido: detectar presencia de aeronaves donde no hay cobertura de otros sensores, con la cautela de que el modelo no caracteriza trayectorias ni identifica modelos concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de RarePlanes a 640 px, con el comando `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se dan en la confianza de mejor F1. La precision se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 | 70,84 |
| mAP@50-95 | 56,47 |
| Precision | 84,88 |
| Recall | 64,33 |
| mAP@50-95 en las 5 clases comunes | 69,9 |
| mAP@50-95 con `nms=False` | 51,05 |

Desglose por clase declarado en la model card:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 95,23 | 75,22 |
| Medium Civil Transport/Utility | 95,39 | 82,4 |
| Large Civil Transport/Utility | 93,55 | 81,66 |
| Military Transport/Utility/AWAC | 88,15 | 71,28 |
| Military Bomber | 1,77 | 0,57 |
| Military Fighter/Interceptor/Attack | 66,66 | 38,88 |
| Military Trainer | 55,13 | 45,28 |

Comparativa dentro del zoo de RarePlanes publicado por el mismo autor (misma receta y mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n (este modelo) | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px. En los modelos YOLO la latencia no incluye NMS; RF-DETR no lo necesita. "Common" es el mAP@50-95 restringido a las 5 clases con mas de 100 cajas en test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 2,6 M de parametros y entradas de 640 px, el peso en FP32 ronda los 10 MB, por lo que el consumo dominado por activaciones sera de unos pocos cientos de MB con batch pequeno.
- GPU recomendadas: la latencia publicada (0,53 ms de red, 1871 FPS) se obtuvo en una NVIDIA RTX 4070 SUPER con TensorRT bf16. Cualquier GPU con soporte bf16 y TensorRT permite un despliegue equivalente; el autor no publica medidas en A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, con amplio margen. El propio autor reporta resultados en una RTX 4070 SUPER; el tamano de pesos y el coste de 6,1 GFLOPs a 640 px son compatibles con tarjetas de gama media y baja, aunque no hay medidas publicadas en esas tarjetas.
- Opciones de despliegue: Ultralytics (PyTorch) como via principal y exportacion a TensorRT bf16, que es la ruta medida por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo. Tampoco se documenta ONNX u OpenVINO.
- Latencia y throughput: 0,53 ms por imagen de red, 1871 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS. Para el resto de configuraciones, no disponible.
- Requisitos de datos: entrada de 640 px en evaluacion, entrenado sobre tiles de 512x512. No hay datos de consumo de memoria durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (RarePlanes) | mAP@50-95 (RarePlanes) | Latencia de red (ms) | Licencia |
|---|---|---|---:|---:|---:|---|
| rareplanes-yolo26n (este) | 2,6 M | no aplica; 640 px en eval | 70,84 | 56,47 | 0,53 | AGPL-3.0 |
| YOLO26s | no disponible | no aplica; 640 px | 81,8 | 63,08 | 0,85 | AGPL-3.0 (familia Ultralytics) |
| YOLOv8n | no disponible | no aplica; 640 px | 65,56 | 52,92 | 0,44 | AGPL-3.0 (familia Ultralytics) |
| YOLO11n | no disponible | no aplica; 640 px | 62,76 | 50,11 | 0,46 | AGPL-3.0 (familia Ultralytics) |
| RF-DETR Nano | no disponible | no aplica; 640 px | 84,96 | 63,04 | 2,32 | no disponible |

La comparativa se limita al zoo RarePlanes del mismo autor, que aplica una receta identica y el mismo split de test. Frente a los otros modelos nano de la familia Ultralytics (YOLOv8n y YOLO11n), este modelo gana entre 5 y 8 puntos de mAP@50 y entre 3,5 y 6,4 puntos de mAP@50-95, con una latencia de red apenas superior. Frente a los RF-DETR Nano y Small, pierde entre 4 y 14 puntos de mAP@50 pero es entre cuatro y cinco veces mas rapido en red. Los refuerzos mayores de la familia YOLO26 (s y m) mejoran el mAP a costa de entre 1,6 y 3,3 veces mas latencia.

## Limitaciones y advertencias

- Clases raras con rendimiento casi nulo: Military Bomber obtiene 1,77 de mAP@50 con solo 4 cajas en test y Military Trainer 55,13 con 10 cajas. Cada una de las siete clases pesa un septimo del mAP global, de modo que la metrica agregada esta muy condicionada por clases con muy pocos ejemplos.
- Pesos de la ultima epoca: `best.pt` no es el mejor checkpoint por validacion, sino el de la ultima epoca, porque el split de validacion tiene solo 5 cajas para tres de las clases militares combinadas.
- Dominio muy restringido: entrenado y evaluado solo con tiles satelitales WorldView-3 RGB de 512x512 a 0,31-0,40 m por pixel. No se ha probado en fotografias de dron, en otra resolucion ni en otros sensores.
- Recorte en bordes: las aeronaves que caen en el borde del tile aparecen cortadas y el autor no documenta tratamiento especifico para ese caso.
- Sensibilidad al postprocesado: con la cabeza sin NMS (`nms=False`) el mAP@50-95 baja de 56,47 a 51,05, por lo que los resultados dependen de la version de Ultralytics (evaluado con 8.4.153) y de la configuracion de NMS.
- Recall moderado: 64,33 de recall en el mejor F1, con precision de 84,88. Para aplicaciones donde una aeronave no detectada tenga coste alto, conviene bajar el umbral de confianza y asumir mas falsos positivos, o usar un modelo mayor del zoo.
- Diferencia entre metrica y motor: la precision se midio en PyTorch y la latencia en TensorRT bf16, de modo que no hay una evaluacion de exactitud sobre el motor cuantizado.
- Licencia AGPL-3.0: uso comercial sujeto a obligaciones de copyleft del codigo derivado; conviene revisar el impacto antes de integrarlo en productos propietarios.
- Obligaciones sobre los datos: RarePlanes es CC BY-SA 4.0, por lo que hay que citar a los autores del dataset y compartir los datos adaptados bajo la misma licencia.
- Sin garantias de generalizacion a escenas no vistas: los tiles de entrenamiento y test vienen de escenas distintas, pero no hay evaluacion fuera del dataset ni estudio de sesgos por region, hora o condiciones atmosfericas.
- Riesgo de alucinacion en sentido estricto no aplica (no es un modelo generativo de texto), pero si existe riesgo de falsos positivos y de detecciones duplicadas segun la configuracion de NMS.
- Repositorio practicamente vacio en cuanto a traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolo26n
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper de RarePlanes (WACV 2021, DOI): https://doi.org/10.1109/WACV48630.2021.00025
- Demo (video): https://huggingface.co/dronefreak/rareplanes-yolo26n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/rareplanes-yolo26n/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/rareplanes-yolo26n/blob/main/confusion_matrix_normalized.png
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
