# dronefreak/bdd100k-yolo26s

## Resumen

YOLO26s finetuneado sobre BDD100K es un modelo de deteccion de objetos en 2D para escenas de conduccion, desarrollado por el usuario dronefreak sobre la arquitectura Ultralytics YOLO26 en su variante "s" (small). El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ajusta con el pipeline DetectionBench sobre el dataset BDD100K, orientado a deteccion de trafico (peatones, vehiculos, senales y semaforos) en imagenes de camara de coche.

Con 9.993.588 parametros (aproximadamente 10,0M) y 51,3 GFLOPs a 960 px, ocupa un punto intermedio de la familia YOLO26: mas preciso que las variantes nano (YOLO26n, 52,25 mAP@50) pero por debajo de las medianas (YOLO26m, 61,55 mAP@50). Su relevancia actual radica en que ofrece un punto de partida listo para usar en tareas de percepcion automotriz con anotaciones de 10 clases, evaluado de forma reproducible con el framework DetectionBench y comparable con otras familias (YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR) bajo la misma receta.

El modelo se distribuye en formato PyTorch (`best.pt`) con licencia AGPL-3.0 y un tamano de repositorio de 0,1 GB, lo que facilita su despliegue en entornos con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante small ("s"), detector de objetos en 2D |
| Parametros totales | 9.993.588 (aproximadamente 10,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio tambien incluye `safetensors` segun los tags del Hub |
| Entrada | Imagenes RGB; evaluado a 960 px |
| Coste computacional | 51,3 GFLOPs a 960 px |
| Clases | 10: person, rider, car, truck, bus, train, motor, bike, traffic light, traffic sign |
| Dataset de entrenamiento | dronefreak/BDD100K (etiquetas de deteccion 2D, vintage 2018) |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26 de Ultralytics, una arquitectura de deteccion en una sola etapa (single-stage) basada en red convolucional con cabeza de prediccion densa. La variante "s" (small) cuenta con 9.993.588 parametros y un coste de 51,3 GFLOPs por imagen a 960 px de resolucion. No se dispone de detalles adicionales sobre la arquitectura interna (bloques, atencion, etc.) en la informacion proporcionada.

El ajuste fino se realizo con el framework DetectionBench sobre el dataset BDD100K, con la siguiente receta: 50 epocas, paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0.01 y semilla 0. El conjunto de evaluacion denominado "test" corresponde a la particion oficial de validacion de BDD100K (10.000 imagenes), ya que el split de test oficial no tiene etiquetas publicas; ademas, se reservo un 15% (con semilla fija) del split oficial de train para validacion. Las etiquetas de deteccion utilizadas son la release original de 2018, no la publicacion del paper de 2020.

## Capacidades

- Deteccion de objetos en 2D en escenas de conduccion para 10 clases: persona, ciclista (rider), coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.
- Deteccion de objetos pequenos: la mediana de las cajas ocupa solo el 0,09% del fotograma de 1280x720, con semaforos y senales de aproximadamente 16 px y 21 px en resolucion nativa.
- Inferencia sobre imagenes individuales y, presumiblemente, sobre video (el autor muestra un video demo con detecciones sobre clips de test de BDD100K), aunque no se documenta explicitamente el soporte de tracking.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza, integrable con la API de Ultralytics (`model.predict`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision.
- No incluye anotaciones de lineas de carril ni de area transitable: BDD100K las descarta en este pipeline, por lo que el modelo cubre exclusivamente deteccion de objetos 2D.

## Casos de uso

- Percepcion en vehiculos autonomos y ADAS: el modelo detecta coches, camiones, autobuses, peatones y ciclistas en imagenes de camara frontal, con 82,84 mAP@50 en la clase `car` y 69,2 mAP@50 en `person`, lo que lo hace util como componente de un pipeline de percepcion en prototipos de conduccion asistida.
- Deteccion de semaforos y senales de trafico: con 71,46 mAP@50 en `traffic light` y 75,08 mAP@50 en `traffic sign`, puede emplearse en sistemas de reconocimiento de senalizacion vial, aunque la resolucion de entrada (960 px) es critica dado el pequeno tamano de estos objetos.
- Analisis de trafico urbano a partir de video: al procesar fotogramas de camaras de trafico, permite contar vehiculos y peatones por clase, generar estadisticas de flujo y detectar situaciones de congestion.
- Anotacion asistida de datasets: como modelo preentrenado, puede generar pre-etiquetas automaticas sobre nuevas imagenes de conduccion para acelerar el etiquetado manual en proyectos de vision por computador.
- Monitorizacion de seguridad en flotas: integrado en un sistema embebido con camara, puede alertar de la presencia de peatones o ciclistas en el entorno del vehiculo, aprovechando su bajo coste computacional (51,3 GFLOPs a 960 px).
- Investigacion comparativa en deteccion: gracias a DetectionBench y a la zoo de modelos BDD100K publicada por el autor, sirve como baseline reproducible para comparar familias YOLO y RF-DETR bajo la misma receta de entrenamiento y evaluacion.
- Prototipado rapido con Ultralytics: la API de Ultralytics permite cargar `best.pt` con `hf_hub_download` y ejecutar `model.predict` en pocas lineas, adecuado para validar ideas en entornos de investigacion con GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de test descrito (validacion oficial de BDD100K, 10.000 imagenes, 960 px, Ultralytics `val` con conf 0.001 e IoU 0.7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 58,76 |
| mAP@50-95 | 33,86 |
| Precision | 75,49 |
| Recall | 53,07 |
| Parametros | 10,0M |
| FLOPs | 51,3B a 960 px |

Comparativa dentro de la zoo BDD100K del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| **YOLO26s** | **58,76** | **33,86** | **75,49** | **53,07** |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 69,20 | 36,18 |
| rider | 50,54 | 25,90 |
| car | 82,84 | 51,82 |
| truck | 67,60 | 49,95 |
| bus | 66,94 | 52,46 |
| train | 0,36 | 0,14 |
| motor | 50,44 | 26,06 |
| bike | 53,12 | 27,11 |
| traffic light | 71,46 | 28,23 |
| traffic sign | 75,08 | 40,76 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con aproximadamente 10M de parametros y 51,3 GFLOPs a 960 px, la huella de memoria es reducida (del orden de cientos de MB en FP32), pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. Por el coste computacional (51,3 GFLOPs a 960 px), el modelo es compatible con GPU consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4090) y con aceleradores de datacenter (A100, H100), aunque no se documentan mediciones concretas.
- Cabe en GPU consumer: si, por el reducido numero de parametros y FLOPs, aunque no se aportan cifras de latencia ni throughput.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict`), con carga de pesos via `huggingface_hub.hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO, TFLite ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0M | No aplica | 58,76 | 33,86 | AGPL-3.0 | Hugging Face (dronefreak/bdd100k-yolo26s) |
| YOLO26m | No disponible | No aplica | 61,55 | 35,88 | AGPL-3.0 (Ultralytics) | Zoo BDD100K del autor |
| YOLOv8s | No disponible | No aplica | 57,93 | 33,25 | AGPL-3.0 (Ultralytics) | Zoo BDD100K del autor |
| YOLO11s | No disponible | No aplica | 57,63 | 33,10 | AGPL-3.0 (Ultralytics) | Zoo BDD100K del autor |
| RF-DETR Nano | No disponible | No aplica | 56,90 | 31,58 | No disponible | Zoo BDD100K del autor |

YOLO26s se situa por encima de las variantes small de YOLOv8, YOLOv10 y YOLO11 (entre 0,8 y 1,1 puntos de mAP@50) y de RF-DETR Nano (1,86 puntos), pero por debajo de las variantes medium de la misma familia (YOLO26m, 61,55). RF-DETR Nano obtiene mayor precision (80,68) y recall (64,78) que YOLO26s, aunque menor mAP.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas, mientras que `rider` (0,4%), `motor` (0,2%) y especialmente `train` (unas 150 cajas en todo el dataset) son raras; el rendimiento en `train` (0,36 mAP@50) es practicamente ruido.
- Objetos pequenos: la mediana de las cajas cubre solo el 0,09% del fotograma de 1280x720 y semaforos y senales miden aproximadamente 16 px y 21 px en resolucion nativa, por lo que las puntuaciones dependen fuertemente de la resolucion de entrada.
- Evaluacion no comparable con el leaderboard oficial de BDD100K: el split de test oficial no tiene etiquetas publicadas; el "test" aqui es la validacion oficial (10.000 imagenes) y se reservo un 15% del train oficial para validacion.
- Condiciones no desglosadas: las imagenes cubren clima, hora del dia y escenarios diversos, pero las metricas estan agregadas; la generalizacion fuera de las escenas viales de EE. UU. que cubre BDD100K no ha sido probada.
- Solo deteccion de objetos 2D: se descartan las anotaciones de lineas de carril y area transitable de BDD100K.
- Etiquetas de 2018: las anotaciones de deteccion corresponden a la release original de 2018, no a la publicacion del paper de 2020, y provienen de un espejo de Kaggle en dos saltos.
- Licencia AGPL-3.0 para el modelo, con implicaciones copyleft para uso en red; ademas, la licencia de los datos BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro, y el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en clases raras y objetos pequenos; la precision (75,49) y el recall (53,07) indican un recall moderado.
- No se documentan sesgos demograficos ni geograficos especificos mas alla de la cobertura geografica de BDD100K (escenas de EE. UU.).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26s
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper BDD100K (arXiv): https://arxiv.org/abs/2606.03748
- Demo (video): https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/assets/demo_banner_poster.jpg
