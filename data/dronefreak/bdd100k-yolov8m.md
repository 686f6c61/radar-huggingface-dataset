# dronefreak/bdd100k-yolov8m

## Resumen

dronefreak/bdd100k-yolov8m es un detector de objetos YOLOv8m afinado sobre el conjunto de datos BDD100K, orientado a la deteccion de escenas de conduccion autonoma. Lo desarrolla el autor independiente dronefreak como parte de DetectionBench, un marco de evaluacion reproducible que entrena y evalua detectores modernos con recetas identicas sobre varios conjuntos de datos reales. El modelo resuelve la tarea de deteccion de objetos en imagenes de trafico (peatones, vehiculos, senales y semaforos) y su interes radica en ofrecer un punto de referencia reproducible para comparar detectores en el dominio de conduccion.

Arquitectura YOLOv8m (familia Ultralytics), con 25,9 millones de parametros y 78,9 GFLOPs a 640 px. Es un modelo de vision por computador puro, no un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional. Su relevancia actual esta en que forma parte de un zoo de modelos BDD100K comparados bajo la misma receta, lo que permite evaluar de forma justa alternativas como YOLO11m, YOLOv10m o YOLO26m.

El checkpoint se publica con licencia AGPL-3.0, pesa 0,1 GB en el repositorio y se distribuye en formato de pesos PyTorch (best.pt) compatible con la libreria ultralytics. Los resultados declarados por el autor sobre el split de test de BDD100K son mAP@50 de 60,89 % y mAP@50-95 de 35,47 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (familia Ultralytics, detector de una etapa con backbone CSP y cuello PAN-FPN) |
| Parametros totales | 25.895.230 (25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt); safetensors declarado en los tags del repo |
| FLOPs | 78,9 GFLOPs a 640 px |
| Tarea | Deteccion de objetos (object-detection) |
| Conjunto de datos | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Tamano del repositorio | 0,1 GB |
| Descargas | 193 |
| Fecha de creacion | 2026-10-03 |
| Ultima actualizacion | 2026-11-21 |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una sola etapa con backbone basado en bloques CSP (Cross Stage Partial) y cuello PAN-FPN, que predice cajas y clases de forma directa sobre la imagen de entrada. La variante "m" (medium) se situa en el punto medio de la familia YOLOv8 en cuanto a capacidad, con 25,9 M de parametros y 78,9 GFLOPs a resolucion de 640 px. El modelo parte de los pesos preentrenados de Ultralytics/YOLOv8 y se afina sobre BDD100K.

El entrenamiento y la evaluacion se realizan dentro de DetectionBench, un marco que aplica recetas de entrenamiento identicas y una misma canalizacion de evaluacion (detectionbench-evaluate) a todos los detectores comparados sobre BDD100K. Esto garantiza que las cifras del zoo de modelos sean comparables entre si. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de la referencia a BDD100K, ni indica si se aplicaron tecnicas de aumento de datos especificas, destilacion o ajuste fino adicional. No se menciona el uso de RLHF ni DPO, algo esperable al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: peatones, ciclistas, coches, camiones, autobuses, trenes, motos, bicicletas y semaforos.
- Localizacion con cajas delimitadoras y etiquetas de clase con puntuaciones de confianza por deteccion.
- Inferencia sobre imagenes individuales y flujos de video mediante la API `model.predict` de Ultralytics.
- Ajuste de umbral de confianza en inferencia (por ejemplo, `conf=0.25` en el ejemplo de la model card).
- Capacidades multilingues: no aplica; el modelo no procesa texto.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Modo de razonamiento o thinking: no disponible.
- Vision, audio, agentes multi-paso: unicamente vision (deteccion de objetos); sin audio ni capacidades de agente.

## Casos de uso

- Deteccion de peatones y vehiculos en sistemas ADAS: el modelo identifica personas, coches, camiones y autobuses en imagenes de trafico, lo que permite alimentar modulos de alerta de colision o de conteo de trafico en tiempo real sobre fotogramas de camara.
- Analisis de video de trafico urbano: procesando fotogramas consecutivos con `model.predict`, se pueden contar vehiculos por carril, estimar densidad de trafico o detectar retenciones en grabaciones de camaras de vigilancia.
- Deteccion de semaforos para planificacion de rutas: la clase traffic light alcanza un mAP@50 de 71,82 %, lo que lo hace util para localizar semaforos en mapas derivados de imagenes y en sistemas de navegacion aumentada.
- Anotacion asistida de nuevos datasets de conduccion: el modelo puede preetiquetar imagenes de dominios similares a BDD100K y reducir el esfuerzo de anotacion manual, revisando despues las cajas con herramientas de etiquetado.
- Punto de referencia en investigacion: al formar parte de DetectionBench, sirve como linea base reproducible para comparar nuevos detectores sobre BDD100K con la misma receta de entrenamiento y evaluacion.
- Prototipado rapido en robotica movil: integrado en un pipeline Ultralytics, permite validar rapidamente la deteccion de obstaculos en robots o vehiculos a escala de laboratorio antes de pasar a modelos mayores.
- Monitorizacion de flotas y seguridad vial: analisis de grabaciones de dashcams para detectar presencia de peatones, ciclistas o vehiculos en situaciones de riesgo y generar alertas o informes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K (no verificados de forma independiente; `verified: false` en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 60,89 |
| mAP@50-95 | 35,47 |
| Precision | 66,52 |
| Recall | 55,42 |
| F1 Score | 60,46 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| person | 72,57 | 38,71 |
| rider | 54,62 | 29,58 |
| car | 84,22 | 52,79 |
| truck | 70,40 | 51,88 |
| bus | 68,88 | 53,84 |
| train | 0,39 | 0,14 |
| motor | 52,60 | 27,01 |
| bike | 57,26 | 30,08 |
| traffic light | 71,82 | 28,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 25,9 M de parametros, la huella en memoria es reducida; en FP32 ronda los 100 MB de pesos, y en FP16 aproximadamente la mitad. La VRAM real depende del tamano de lote y de la resolucion de entrada (640 px por defecto).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060 o superior permite inferencia en tiempo real a 640 px. Para entrenamiento o lotes grandes se recomiendan RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien es posible servirlo con TorchServe o como parte de un pipeline propio en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend de exportacion.

## Comparativa con modelos similares

Comparativa dentro del zoo de BDD100K de DetectionBench (mAP@50 / mAP@50-95 / Precision / Recall, en %):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---|---|---|---|---|---|
| YOLO26m | no disponible | 61,55 | 35,88 | 77,04 | 56,05 | no disponible |
| YOLOv10m | no disponible | 61,13 | 35,63 | 76,78 | 55,65 | no disponible |
| YOLO11m | no disponible | 61,10 | 35,57 | 66,78 | 55,61 | no disponible |
| YOLOv8m (este modelo) | 25,9 M | 60,89 | 35,47 | 66,52 | 55,42 | AGPL-3.0 |
| YOLOv8s | no disponible | 57,93 | 33,25 | 75,38 | 51,63 | no disponible |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | 80,68 | 64,78 | no disponible |

YOLOv8m se situa ligeramente por debajo de YOLO26m, YOLOv10m y YOLO11m en mAP, con diferencias inferiores a un punto porcentual, y por encima de las variantes "s" y "n" de la familia. La licencia de los modelos comparados no se detalla en la informacion proporcionada; la de este checkpoint es AGPL-3.0.

## Limitaciones y advertencias

- Clase train practicamente no detectada: mAP@50 de 0,39 % y mAP@50-95 de 0,14 %, lo que refleja muy pocos ejemplos de trenes en BDD100K o una dificultad extrema para esa clase.
- Rendimiento moderado en clases minoritarias: rider, motor y bike se quedan por debajo del 60 % de mAP@50, frente al 84,22 % de car.
- Sesgo de dominio: entrenado exclusivamente sobre BDD100K (escenas de conduccion de determinadas ciudades y condiciones), por lo que puede degradarse en camaras con otros angulos, iluminacion o paises.
- Riesgo de falsos negativos y positivos: el recall del 55,42 % implica que se escapan bastantes objetos reales; no es adecuado como unico sistema de seguridad en conduccion autonoma.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el codigo fuente derivado bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Resultados no verificados: las metricas las declara el autor y no han sido validadas de forma independiente.
- Sin capacidades de texto ni de razonamiento: no es un modelo de lenguaje; no admite tool calling ni conversacion.
- No se documentan tipos de cuantizacion ni requisitos de hardware en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Documentacion de Ultralytics YOLO: https://docs.ultralytics.com
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo de detecciones (video): https://huggingface.co/dronefreak/bdd100k-yolov8m/resolve/main/assets/demo_banner.mp4
