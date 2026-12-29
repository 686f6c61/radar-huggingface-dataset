# dronefreak/hituav-rfdetr-small

## Resumen

El modelo `dronefreak/hituav-rfdetr-small` es un detector de objetos basado en RF-DETR (Real-Time Detection Transformer) y ajustado por el usuario dronefreak sobre el conjunto de datos HIT-UAV, formado por imagenes termicas infrarrojas capturadas por un vehiculo aereo no tripulado (UAV) a altitudes de entre 60 y 130 metros. Derivado del modelo base `Roboflow/rf-detr-small`, el objetivo es detectar personas, coches, bicicletas y otros vehiculos sobre imagenes termicas con una precision elevada y una latencia reducida, en un contexto de vision aerea para drones.

El problema que resuelve es la deteccion en tiempo real de objetivos sobre camaras termicas de drones, donde los objetos son muy pequenos (el objeto mediano mide unos 20 pixeles de ancho) y la imagen carece de informacion de color. El modelo se presenta como una alternativa "transformer" a las arquitecturas YOLO habituales, sin necesidad de aplicar NMS y con una licencia permisiva Apache 2.0. Su relevancia actual reside en que forma parte de un zoo de modelos HIT-UAV optimizados con DetectionBench, lo que facilita la comparacion homogenea con YOLO y con otras variantes de RF-DETR.

El modelo tiene 32,1 millones de parametros, opera a 640 px de resolucion y alcanza, segun el autor, 87,22 de mAP@50 y 57,54 de mAP@50-95 sobre el split de test de HIT-UAV, con 2,38 ms de latencia (420 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es un modelo puramente de vision, sin capacidad de generacion de texto ni de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (DETR) en tiempo real; backbone basado en DINOv2 segun la model card |
| Parametros totales | 32,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | No disponible como lista; la model card mide latencia con TensorRT en bf16 |
| Idiomas soportados | No disponibles (modelo de deteccion de imagenes, sin modalidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); tags de Hugging Face indican safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `Roboflow/rf-detr-small`, una arquitectura RF-DETR (Real-Time Detection Transformer) descrita en el articulo ICLR 2026 de Robinson et al. (arXiv:2511.09554). RF-DETR emplea un enfoque de deteccion transformer en tiempo real que, segun la model card, no requiere NMS (Non-Maximum Suppression) en post-procesado, y cuyo backbone se apoya en caracteristicas de DINOv2 (arXiv:2304.07193). La card proporciona 32,1 millones de parametros y anota los FLOPs como "N/A".

El entrenamiento se realizo con DetectionBench sobre el dataset HIT-UAV: 60 epocas maximo (detenido en la epoca 33), paciencia 15, batch de 9, resolucion de 640 px, optimizador AdamW con lr 0,0001 y semilla 42. El dataset de entrenamiento contiene 17.518 cajas y el de test 4.780, repartidas en cuatro clases (Person, Car, Bicycle y OtherVehicle), donde OtherVehicle es muy minoritaria (102 cajas en entrenamiento y 34 en test). No se detalla en la informacion disponible si hubo etapas de RLHF, DPO o similares, algo por otra parte ajeno a un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes termicas infrarrojas capturadas por UAV a 60-130 m de altitud.
- Deteccion de cuatro clases: Person, Car, Bicycle y OtherVehicle.
- Inferencia en tiempo real: 2,38 ms por imagen (420 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER.
- Salida sin NMS, lo que simplifica el post-procesado en despliegue.
- Entrada a 640 px de resolucion (resolucion de entrenamiento).
- Integracion en Python mediante la libreria `rfdetr` y el metodo `predict`.
- No soporta tool calling, generacion de texto, agentes ni capacidades de lenguaje; es exclusivamente un modelo de deteccion.

## Casos de uso

- Vigilancia aerea con drones: deteccion de personas y vehiculos sobre imagenes termicas de UAV en operaciones nocturnas o con baja visibilidad, aprovechando que el modelo esta entrenado especificamente sobre HIT-UAV a 640 px y objetivo ~20 px.
- Busqueda y rescate: localizacion de personas en imagenes termicas aereas capturadas a 60-130 m, con 91,11 de recall en el umbral de mejor F1 segun el autor.
- Monitorizacion de trafico desde dron: conteo y localizacion de coches y bicicletas; la clase Car obtiene 73,49 de mAP@50-95, la mejor del modelo.
- Integracion en pipelines de analisis sobre video aereo: a 420 FPS en TensorRT y sin NMS, el modelo puede procesar streams de video en tiempo real sobre hardware consumer como una RTX 4070 SUPER.
- Investigacion y benchmarking en deteccion termica: el modelo forma parte de un zoo con receta comun de DetectionBench, util como referencia reproducible frente a YOLO y otras variantes RF-DETR.
- Prototipado de sistemas de seguridad perimetral con camaras termicas embarcadas en UAV, siempre que la camara y la altitud se ajusten al dominio de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HIT-UAV a 640 px (Supervision mAP; precision y recall en el umbral de confianza que maximiza F1, IoU 0,5; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS; la accuracy se midio en PyTorch, no sobre el engine bf16).

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| **RF-DETR Small** | **87,22** | **57,54** | **91,93** | **91,11** | **2,38** |
| YOLOv8s | 87,19 | 57,70 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,50 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,20 | 86,22 | 1,94 |
| YOLO11n | 86,40 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Desglose por clase de este modelo:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| Person | 94,16 | 51,35 |
| Car | 97,46 | 73,49 |
| Bicycle | 94,10 | 58,06 |
| OtherVehicle | 63,15 | 47,26 |

Ninguno de los resultados esta verificado por el propietario de la plataforma (`verified: false`).

## Requisitos de hardware

- El modelo tiene 32,1 millones de parametros; la VRAM estimada para inferencia no se ha publicado en la informacion disponible, y no debe inferirse a partir del recuento de parametros no verificado.
- Latencia medida por el autor: 2,38 ms (420 FPS) con TensorRT en bf16, batch 1, sobre una RTX 4070 SUPER, solo red y sin NMS.
- Cabe en GPU consumer: la medicion de referencia se realizo sobre una RTX 4070 SUPER, por lo que se confirma su viabilidad en GPU de gama media/alta.
- Opciones de despliegue: la model card documenta inferencia en PyTorch con la libreria `rfdetr` y mediciones con TensorRT en bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son frameworks para modelos de lenguaje y no aplican a este detector).
- Throughput estimado: 420 FPS en la configuracion TensorRT bf16 citada; no se han publicado estimaciones para otras GPU.

## Comparativa con modelos similares

Alternativas de la misma tarea y tamano, segun el zoo HIT-UAV elaborado por el autor con la misma receta de DetectionBench:

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| RF-DETR Small (este) | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 | Apache 2.0 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 | Apache 2.0 (base Roboflow) |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 | No disponible en la informacion |
| YOLOv8s | 87,19 | 57,70 | 88,23 | 85,42 | 0,79 | No disponible en la informacion |

Frente a YOLO26s y YOLOv8s, RF-DETR Small presenta una latencia notablemente mayor (2,38 ms frente a 0,87 y 0,79 ms) pero una precision y un recall superiores, y no requiere NMS. Frente a RF-DETR Nano, Small mejora en todas las metricas de precision/recall y mAP con una latencia casi identica.

## Limitaciones y advertencias

- El conjunto de entrenamiento es exclusivamente de imagenes termicas infrarrojas tomadas por un UAV a 60-130 m; no se ha probado sobre imagenes RGB ni sobre otras camaras termicas.
- El objeto mediano mide unos 20 px de ancho, por lo que el rendimiento puede degradarse con objetos mas grandes o con resoluciones distintas.
- OtherVehicle es una clase muy rara (102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test) pero representa una cuarta parte del mAP; pequenas diferencias de mAP entre modelos pueden deberse solo a esta clase.
- El split oficial reparte fotogramas de los mismos vuelos entre entrenamiento y test, por lo que las puntuaciones en vuelos nuevos seran previsiblemente inferiores.
- El video de demostracion utiliza dos clips publicados por los autores de HIT-UAV, algunos de cuyos fotogramas estan en el conjunto de entrenamiento.
- El dataset HIT-UAV es CC BY 4.0: hay que acreditar a los autores del dataset al utilizarlo.
- La licencia del modelo es Apache 2.0, permisiva para uso comercial, aunque se recomienda revisar las condiciones del modelo base (`Roboflow/rf-detr-small`) en su repositorio.
- Los resultados declarados no estan verificados por la plataforma; la precision se midio en PyTorch, no sobre el engine bf16 de TensorRT.
- No hay datos sobre sesgos, robustez frente a cambios de dominio ni comportamiento con imagenes de otras regiones geograficas.
- El repositorio no tiene descargas ni likes en el momento de la consulta (0 y 0), y el pipeline de la plataforma es object-detection.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-rfdetr-small
- Dataset HIT-UAV (copia en Hugging Face): https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper HIT-UAV (Suo et al., Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
- Demo banner (poster y video en el repo del modelo): https://huggingface.co/dronefreak/hituav-rfdetr-small/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/hituav-rfdetr-small/resolve/main/assets/demo_banner.mp4
