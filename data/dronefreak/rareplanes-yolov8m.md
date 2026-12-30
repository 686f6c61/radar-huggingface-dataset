# dronefreak/rareplanes-yolov8m

## Resumen

rareplanes-yolov8m es un modelo de deteccion de objetos YOLOv8m (25,9 millones de parametros) afinado por el usuario dronefreak sobre el conjunto de datos RarePlanes, orientado a la deteccion de aeronaves en imagenes satelitales de tipo overhead (WorldView-3, RGB, 0,31-0,40 m por pixel). Se distribuye a traves de Hugging Face con la libreria Ultralytics y pesos en formato PyTorch (`best.pt`), y forma parte de una "zoo" de modelos comparados bajo una misma receta de entrenamiento y evaluacion (DetectionBench).

El problema que resuelve es la localizacion y clasificacion de aeronaves civiles y militares en recortes de imagen aerea de 512x512 pixels, una tarea clasica de teledeteccion con aplicaciones en vigilancia, analisis de trafico aereo y monitorizacion de infraestructuras. El modelo reporta 74,53 de mAP@50 y 62,21 de mAP@50-95 en el split de test, con una latencia de red de 1,94 ms (515 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual reside en que se publica junto a una comparativa homogenea frente a RF-DETR, YOLO26, YOLO11 y otras variantes de YOLOv8, lo que facilita la seleccion de arquitectura para pipelines de deteccion aerea. La licencia es AGPL-3.0 y el conjunto de datos de origen, RarePlanes, es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, familia Ultralytics) |
| Parametros totales | 25.893.493 (~25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 640 px en evaluacion, tiles de 512x512 px en entrenamiento) |
| Tipos de cuantizacion | No disponible de forma explicita; el autor reporta inferencia con TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors como tag del repositorio |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa de la familia YOLOv8 de Ultralytics, con backbone y cabeza de deteccion convolucionales y asignacion de etiquetas sin anchors. El modelo parte de los pesos preentrenados `Ultralytics/YOLOv8` y se afina sobre RarePlanes mediante la receta de DetectionBench. La evaluacion reportada usa `val` de Ultralytics con confianza 0,001 e IoU 0,7 a 640 px, y la latencia se mide con TensorRT bf16, batch 1, en una RTX 4070 SUPER, considerando solo la red (sin NMS). El coste computacional declarado es de 78,9 GFLOPs a 640 px.

El entrenamiento se realizo durante 150 epocas, con batch 16, imagenes de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. Los datos de entrenamiento son teselas satelitales de 512x512 px de WorldView-3 en RGB con resolucion de 0,31-0,40 m por pixel, con siete clases de aeronaves (civiles pequenas, medianas y grandes; transporte/utilidad/AWAC militar; bombardero militar; caza/interceptor/ataque militar; y entrenador militar). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo de vision. El autor indica que `best.pt` contiene los pesos de la ultima epoca, ya que el split de validacion tiene solo 5 cajas para tres de las clases militares combinadas, insuficiente para seleccionar una mejor epoca.

## Capacidades

- Deteccion de objetos en imagenes aereas y satelitales de tipo overhead (WorldView-3, RGB).
- Clasificacion de aeronaves en siete categorias civiles y militares.
- Localizacion con cajas delimitadoras (bounding boxes) en teselas de 512x512 px.
- Inferencia de red a 1,94 ms (515 FPS) con TensorRT bf16 en RTX 4070 SUPER, sin NMS.
- Integracion con la libreria Ultralytics (`YOLO(...)`, `model.predict(...)`) y descarga via `huggingface_hub`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Monitorizacion de trafico aereo en imagenes satelitales: el modelo detecta y clasifica aeronaves en teselas de 512x512 px, adecuado para inventarios de flota en aeropuertos a partir de imagenes WorldView-3 a 0,31-0,40 m por pixel.
- Analisis de bases militares: las clases militares (transporte/AWAC, bombardero, caza, entrenador) permiten inventariar activos en instalaciones, con la advertencia de que la clase bombardero tiene muy bajo rendimiento (10,27 mAP@50).
- Procesamiento por lotes en pipelines de teledeteccion: la latencia de 1,94 ms por imagen en TensorRT bf16 (sin NMS) permite procesar grandes volumenes de teselas en servidores con GPU consumer.
- Integracion en aplicaciones Ultralytics existentes: al usar la API de Ultralytics, se sustituye el peso por `best.pt` descargado de Hugging Face sin reescribir el pipeline de inferencia.
- Investigacion comparativa de detectores: el modelo forma parte de una zoo con receta y evaluacion comunes frente a RF-DETR, YOLO26, YOLO11 y otras variantes YOLOv8, util para seleccionar arquitectura en estudios de deteccion aerea.
- Deteccion en escenarios con clases civiles: con 95,58-96,31 mAP@50 en las clases civiles (pequena, mediana y grande), es adecuado para inventariado de aviacion civil en imagenes de la misma resolucion y sensor.
- Prototipado en GPU consumer: al requerir 25,9 M de parametros y reportar 515 FPS en una RTX 4070 SUPER, permite pruebas rapidas en estaciones de trabajo sin hardware de centro de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test de RarePlanes, 640 px, Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 74,53 |
| mAP@50-95 (%) | 62,21 |
| Precision (%) | 69,03 |
| Recall (%) | 75,81 |
| Parametros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |
| Latencia | 1,94 ms (515 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa de la zoo RarePlanes publicada por el autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| **YOLOv8m** | **74,53** | **62,21** | **69,03** | **75,81** | **74,6** | **1,94** |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Resultados por clase de YOLOv8m:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 95,58 | 78,44 |
| Medium Civil Transport/Utility | 96,31 | 86,23 |
| Large Civil Transport/Utility | 95,48 | 85,53 |
| Military Transport/Utility/AWAC | 86,19 | 74,4 |
| Military Bomber | 10,27 | 5,79 |
| Military Fighter/Interceptor/Attack | 69,51 | 48,62 |
| Military Trainer | 68,34 | 56,46 |

Nota del autor: la metrica "Common" es el mAP@50-95 sobre las cinco clases con mas de 100 cajas en test; en esas cinco clases YOLOv8m obtiene 74,6. Los datos de la model card son declarados por el autor y no estan verificados por el Hub (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros en bf16/fp16 el peso ocupa aproximadamente decenas de MB (el repositorio completo ocupa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU de referencia del autor: RTX 4070 SUPER, con TensorRT bf16, batch 1, latencia de 1,94 ms (515 FPS) sin NMS.
- Cabe en GPU consumer: si, con 25,9 M de parametros es apto para GPUs consumer de gama media y alta (la latencia medida corresponde a una RTX 4070 SUPER).
- Opciones de despliegue: Ultralytics (`YOLO(...)`) en PyTorch; el autor reporta mediciones con TensorRT en bf16. Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no aplican ni estan documentadas para este tipo de modelo.
- Latencia y throughput: 1,94 ms y 515 FPS por imagen en TensorRT bf16, batch 1, solo red (NMS no incluido); la precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 (RarePlanes test) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8m (este modelo) | 25,9 M | 512x512 px (entreno), 640 px (eval) | 74,53 | 62,21 | AGPL-3.0 | Hugging Face (`dronefreak/rareplanes-yolov8m`) |
| YOLO26m | No disponible | No disponible en la informacion | 75,02 | 62,47 | No disponible | Zoo RarePlanes del autor |
| YOLO26s | No disponible | No disponible en la informacion | 81,8 | 63,08 | No disponible | Zoo RarePlanes del autor |
| RF-DETR Medium | No disponible | No disponible en la informacion | 85,12 | 64,05 | No disponible | Zoo RarePlanes del autor |
| YOLOv8s | No disponible | No disponible en la informacion | 68,08 | 55,7 | No disponible | Zoo RarePlanes del autor |

En la comparativa de la zoo, YOLOv8m queda por detras de YOLO26m, RF-DETR Large, RF-DETR Small, RF-DETR Nano, RF-DETR Medium y YOLO26s en mAP@50, y por delante de YOLO26n, YOLOv8s, YOLOv8n y YOLO11n. Su precision (69,03) es la mas baja del grupo, mientras que el recall (75,81) es intermedio. En latencia (1,94 ms sin NMS) es similar a YOLO26m (1,74 ms) y notablemente mas lento que YOLO26s (0,85 ms) y YOLO26n (0,53 ms).

## Limitaciones y advertencias

- Riesgo de alucinacion entendido como falsos positivos/negativos: la precision de 69,03% y el recall de 75,81% indican un margen apreciable de detecciones erroneas y omitidas, especialmente en clases raras.
- Rendimiento muy bajo en la clase Military Bomber: 10,27 mAP@50 y 5,79 mAP@50-95, con solo 4 cajas en test; la clase Military Trainer tiene 10 cajas y 68,34 mAP@50. Estas clases raras cuentan cada una un septimo del mAP global.
- `best.pt` contiene los pesos de la ultima epoca: el split de validacion tiene solo 5 cajas para tres clases militares combinadas, por lo que no se selecciono la mejor epoca por validacion.
- Dominio restringido: entrenado con teselas satelitales de 512x512 px de WorldView-3 RGB a 0,31-0,40 m/pixel; no se ha probado con fotos de dron ni con otras resoluciones.
- Efectos de borde: las aeronaves cortadas en los bordes de la tesela no se detectan correctamente.
- Dependencia del sensor y la resolucion: cambios en el sensor o en la escala de pixel pueden degradar el rendimiento no medido.
- Licencia AGPL-3.0: implica obligaciones de copyleft (distribucion del codigo fuente de la obra derivada) para uso comercial, y la dataset RarePlanes es CC BY-SA 4.0, por lo que exige atribucion a los autores del dataset y compartir datos adaptados bajo la misma licencia.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false` y corresponden al autor.
- Sin informacion sobre cuantizacion, idiomas ni sesgos sociales; al ser un modelo de vision no tiene capacidades linguisticas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dronefreak/rareplanes-yolov8m
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- Paper RarePlanes: Shermeyer et al., "RarePlanes: Synthetic Data Takes Flight", WACV 2021, doi:10.1109/WACV48630.2021.00025
- Demo en la model card: https://huggingface.co/dronefreak/rareplanes-yolov8m/resolve/main/assets/demo_banner.mp4
