# dronefreak/bdd100k-yolo11s

## Resumen

`dronefreak/bdd100k-yolo11s` es un modelo de deteccion de objetos YOLO11s (variante *small* de Ultralytics) afinado sobre el conjunto de datos BDD100K para escenas de conduccion. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores reentrenados con una receta comun y una evaluacion homogenea sobre el mismo split de test. El modelo resuelve la tarea de deteccion 2D de diez clases relevantes para conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico.

Arquitectonicamente es un detector de una sola etapa basado en la familia YOLO11 de Ultralytics, con 9,46 millones de parametros y un coste de 48,8 GFLOPs a 960 px. Se distribuye en formato PyTorch (`best.pt`) y `safetensors`, con licencia AGPL-3.0. Su relevancia practica radica en que ofrece un punto de partida listo para usar en pipelines de vision para vehiculos, con metricas publicadas y comparables frente a otras variantes de YOLO y RF-DETR Nano bajo la misma receta.

El modelo esta pensado para inferencia en tiempo real sobre imagenes de trafico, no para tareas generativas ni de lenguaje: no procesa texto, no soporta tool calling y no tiene capacidades multimodales mas alla de la vision por computador clasica de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 9.461.646 (9,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; cuantizacion a FP16/INT8 via exportacion de Ultralytics, no documentada en la model card) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |
| Libreria | ultralytics |
| Tamano del repositorio | 0,1 GB |
| Coste computacional | 48,8 GFLOPs a 960 px |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/BDD100K |

## Arquitectura y entrenamiento

El modelo es un YOLO11s, detector de una etapa de la familia Ultralytics, con backbone y cabeza de deteccion disenados para equilibrio entre precision y coste computacional. Se parte de los pesos preentrenados de `Ultralytics/YOLO11` y se afina sobre BDD100K con la receta de DetectionBench: 50 epocas, paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se realiza con el comando `val` de Ultralytics a 960 px, con confianza 0,001 e IoU 0,7; precision y recall se reportan en el umbral de mejor F1.

El split de test utilizado no es el test oficial de BDD100K (cuyas etiquetas no son publicas), sino el conjunto de validacion oficial de 10.000 imagenes, con un 15% del split de entrenamiento oficial reservado como validacion adicional. Las etiquetas de deteccion corresponden a la version de 2018 del dataset. El entrenamiento cubre solo deteccion 2D de objetos: las anotaciones de marcas viales y area transitable de BDD100K se descartan.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion en diez clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras, clases y puntuaciones de confianza, configurable con umbrales de confianza e IoU.
- Deteccion de objetos pequenos a resolucion de entrada de 960 px, relevante para semaforos y senales de trafico.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni procesamiento de audio.

## Casos de uso

- Asistencia a la conduccion en tiempo real: el modelo detecta coches, peatones, ciclistas y senales a 960 px con 48,8 GFLOPs, un coste compatible con GPUs de gama media en vehiculo o en servidor edge para sistemas de aviso de colision y deteccion de peatones.
- Analisis de trafico a partir de grabaciones de camaras: procesar videos de trafico urbano para contar vehiculos por clase (`car`, `truck`, `bus`, `motor`) y estimar ocupacion de carriles, aprovechando la ventana de contexto visual de cada fotograma.
- Auditoria de senalizacion viaria: las clases `traffic light` y `traffic sign` alcanzan 69,56 y 73,48 de mAP@50 respectivamente, lo que permite inventariar senales y semaforos en imagenes de carretera para mantenimiento de infraestructura.
- Etiquetado asistido y preanotacion de datasets: usar el modelo como generador de cajas iniciales sobre imagenes nuevas de conduccion y revisar manualmente, reduciendo el coste de anotacion en proyectos de vision.
- Prototipado de sistemas de conduccion autonoma en investigacion: el modelo sirve como baseline reproducible con metricas publicadas y comparables frente a otras variantes de YOLO y RF-DETR Nano bajo la misma receta, util para validar pipelines antes de escalar a modelos mayores.
- Monitorizacion de accesos y zonas restringidas: detectar personas, bicicletas y motos en imagenes de camaras fijas para alertas de intrusion o control de flujo, con la ventaja de que el modelo es ligero (9,5 M de parametros) y cabe en dispositivos con recursos limitados.
- Clasificacion y filtrado de imagenes de flotas: descartar o priorizar imagenes que contengan clases de interes (por ejemplo, `bus` o `truck`) en grandes volumenes de capturas de vehiculos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test descrito (validacion oficial de BDD100K, 10.000 imagenes, a 960 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 57,63 |
| mAP@50-95 | 33,10 |
| Precision (mejor F1) | 74,31 |
| Recall (mejor F1) | 52,42 |
| Parametros | 9,5 M |
| FLOPs | 48,8 B a 960 px |

Comparativa dentro del zoo de BDD100K de DetectionBench (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| **YOLO11s (este)** | **57,63** | **33,10** | **74,31** | **52,42** |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,04 | 35,42 |
| rider | 48,69 | 25,05 |
| car | 82,48 | 51,56 |
| truck | 67,33 | 49,54 |
| bus | 66,07 | 51,25 |
| train | 0,20 | 0,12 |
| motor | 48,18 | 24,03 |
| bike | 52,33 | 26,59 |
| traffic light | 69,56 | 27,52 |
| traffic sign | 73,48 | 39,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; con 9,5 M de parametros y 48,8 GFLOPs a 960 px, el modelo es muy ligero y en FP16 ocupa menos de 100 MB de pesos, por lo que la VRAM necesaria viene dominada por las activaciones a 960 px y el tamano del lote.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento o lotes grandes, A100/H100 o RTX 4090 son adecuadas por margen amplio; para inferencia en tiempo real, RTX 3060/4060 o GPUs integradas en plataformas edge son suficientes dado el bajo coste computacional.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna con CUDA; tambien es viable en CPU para inferencia por lotes o de baja frecuencia.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de 48,8 GFLOPs a 960 px sugiere latencias de milisegundos en GPU de gama media, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s (este) | 9,5 M | 960 px | 57,63 | AGPL-3.0 | Hugging Face |
| YOLOv8s | no disponible | 960 px | 57,93 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv10s | no disponible | 960 px | 57,64 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO26s | no disponible | 960 px | 58,76 | no disponible | Hugging Face / Ultralytics |
| RF-DETR Nano | no disponible | 960 px | 56,90 | no disponible | Hugging Face / Roboflow |

Dentro de la misma receta de DetectionBench, YOLO11s queda en la parte media del grupo de modelos *small*: por debajo de YOLO26s, YOLOv8s y YOLOv10s en mAP@50, pero por encima de RF-DETR Nano en mAP@50 y mAP@50-95. Frente a los modelos *nano* (YOLO11n, YOLOv8n, YOLOv10n, YOLO26n), YOLO11s gana con claridad en precision y recall a cambio de mayor coste computacional.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas, mientras que `rider` (0,4%), `motor` (0,2%) y sobre todo `train` (unas 150 cajas en todo el dataset) son muy raras. El mAP@50 de 0,20 en `train` es practicamente ruido y no debe interpretarse como capacidad real de deteccion de trenes.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma de 1280x720, y los semaforos y senales tienen medianas de unos 16 px y 21 px a resolucion nativa; su rendimiento depende criticamente de la resolucion de entrada.
- Solo deteccion 2D de objetos: no se entrenan las anotaciones de marcas viales ni de area transitable de BDD100K.
- Condiciones no desglosadas: las metricas se agregan sobre clima, hora del dia y escenas sin separar, y la generalizacion fuera de las escenas viales de EE. UU. que cubre BDD100K no ha sido evaluada.
- Sesgo geografico y de dominio: el dataset es de carreteras estadounidenses; el rendimiento en senalizacion europea o en condiciones no representadas puede degradarse.
- Riesgo de alucinacion: como detector, puede producir falsos positivos en clases raras o con objetos pequenos, especialmente a baja resolucion; conviene calibrar el umbral de confianza por caso de uso.
- Licencia AGPL-3.0 del modelo: tiene implicaciones copyleft para uso en servicios en red; ademas, la licencia de los datos BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro, y el uso comercial requiere permiso separado de UC Berkeley.
- Etiquetas de 2018: las anotaciones de deteccion corresponden a la version de 2018 del dataset, no a la publicacion de 2020.
- No comparable con el leaderboard oficial de BDD100K: el split de test usado es la validacion oficial mas un 15% del entrenamiento, no el test oficial (sin etiquetas publicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11s
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de BDD100K (arXiv): https://arxiv.org/abs/2410.17725
- Demo en video (assets del repo): https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/assets/demo_banner.mp4
