# dronefreak/rdd2022-yolov8s

## Resumen

`dronefreak/rdd2022-yolov8s` es un detector de objetos YOLOv8s (variante small) ajustado con fine-tuning sobre el conjunto de datos RDD2022 de daños en la carretera. Lo publica el usuario `dronefreak` en Hugging Face como parte de su proyecto DetectionBench, una receta reproducible de entrenamiento y evaluacion de modelos de deteccion. El modelo resuelve la tarea de localizar y clasificar cuatro tipos de deterioro del firme: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.

Arquitectura YOLOv8 de Ultralytics, con 11.157.180 parametros y un coste de 28,6 GFLOPs a 640 px. Se distribuye en formato PyTorch (`best.pt`, compatible con `ultralytics`), con pesos en safetensors segun los metadatos del Hub. El contexto de entrada es una imagen a resolucion configurable (entrenado y evaluado a 640 px).

Su relevancia actual radica en que ofrece una linea base ligera y rapida para inspeccion automatizada de infraestructura viaria, con una comparativa publicada frente a alternativas de la misma receta (RF-DETR, YOLOv8n/m, YOLO26s/m). La latencia declarada es de 0,79 ms por imagen (1262 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, lo que lo hace apto para procesamiento en tiempo real o en lotes masivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics, red convolutional de una etapa) |
| Parametros totales | 11.157.180 (11,2 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (deteccion sobre imagen de entrada; entrenado/evaluado a 640 px) |
| Tipos de cuantizacion | No disponible en la model card; exportable a TensorRT bf16 segun la latencia reportada |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors (tag del Hub) |

## Arquitectura y entrenamiento

YOLOv8 es un detector de una etapa basado en una red troncal CSP (CSPDarknet) con cuello PAN/FPN y cabeza de deteccion ancla-libre (anchor-free). La variante small (s) equilibra 11,2 M de parametros con 28,6 GFLOPs a 640 px. La tarea es de deteccion de objetos multi-clase sobre imagenes de carretera, con cuatro clases de daño.

El fine-tuning se realizo con la receta de DetectionBench: 50 epocas, paciencia de 10, batch 16, resolucion 640 px, optimizador Adam con learning rate 0,001 y semilla 0. El dataset fuente es RDD2022 (multinacional, seis paises, distintas condiciones de captura: smartphone, camara de salpicadero y dron), dividido en 70/15/15 y con la clase "other" eliminada para quedarse en las cuatro categorias que puntua el reto CRDDC2022. No se reportan tecnicas como RLHF o decodificacion especulativa, por no aplicar a un modelo de deteccion.

## Capacidades

- Deteccion de objetos en imagenes de carretera: localiza y clasifica cuatro clases (`longitudinal_crack`, `transverse_crack`, `alligator_crack`, `pothole`).
- Inferencia de una etapa, rapida y exportable a TensorRT (bf16/i8), ONNX y otros formatos de Ultralytics.
- Compatible con el pipeline de `ultralytics` (`YOLO(...).predict(...)`) y con `huggingface_hub` para descarga de pesos.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; permite ajustar `conf` e IoU en NMS.
- No incluye capacidades de lenguaje, tool calling, agentes ni multilingues; es un modelo puramente de vision.
- No soporta video de forma nativa mas alla de aplicar inferencia fotograma a fotograma.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar imagenes de vehiculos equipados con camara para detectar baches y grietas a escala, aprovechando la latencia de 0,79 ms por imagen que permite procesar miles de fotogramas por minuto.
- Priorizacion de mantenimiento: clasificar tramos por severidad y tipo de daño (por ejemplo, mayor proporcion de `pothole` o `alligator_crack`) para planificar reparaciones en orden de criticidad.
- Flotas de inspeccion con dron: el modelo ligero (11,2 M) cabe en hardware embebido o Jetson para detectar deterioro durante vuelos, reduciendo costes frente a inspeccion manual.
- Analisis de imagenes de salpicadero o smartphone: el dataset de entrenamiento incluye esas condiciones de captura, por lo que el modelo puede usarse con grabaciones de vehiculos en circulacion para inventariar el estado del firme.
- Integracion en pipelines de mantenimiento predictivo: como modulo de vision en un sistema que registre detecciones con geolocalizacion y las envie a un backend GIS.
- Validacion y control de calidad: como linea base en estudios de investigacion sobre deteccion de daños viarios, dado que la receta y evaluacion estan documentadas y comparables entre los modelos del zoo de DetectionBench.
- Deteccion en tiempo real en vehiculos: al ser YOLOv8s con inferencia sub-milisegundo en GPU de consumo, puede embarcarse en sistemas de aviso en cabina con hardware modesto.

## Benchmarks y rendimiento

Resultados declarados por el autor (test split, 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7).

| Metrica | Valor |
|---|---|
| mAP@50 | 61,45 % |
| mAP@50-95 | 33,53 % |
| Precision | 64,55 % |
| Recall | 57,18 % |
| Parametros | 11,2 M |
| FLOPs | 28,6 B @ 640 px |
| Latencia | 0,79 ms (1262 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del model zoo (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| **YOLOv8s** | **61,45** | **33,53** | **64,55** | **57,18** | **0,79** |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 54,95 | 29,83 |
| transverse_crack | 54,18 | 25,89 |
| alligator_crack | 62,91 | 32,82 |
| pothole | 73,77 | 45,6 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano (11,2 M parametros) cabria holgadamente en cualquier GPU de consumo; en FP32 los pesos ocupan unos 45 MB, y en bf16 unos 22 MB, mas el pico de activaciones de inferencia (depende del tamano de lote y de la resolucion).
- GPU recomendadas: la latencia reportada (0,79 ms) se midio en RTX 4070 SUPER con TensorRT bf16. Tambien es apto para A100/H100 en escenarios de alto throughput y para NVIDIA Jetson o hardware embebido por su tamano reducido.
- Cabe en GPU de consumo: si, con margen amplio (RTX 4090, RTX 4070 SUPER, RTX 3060, etc.).
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a TensorRT, ONNX y otros formatos soportados por Ultralytics. No se reportan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 0,79 ms por imagen y 1262 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS, a 640 px. La precision se midio en PyTorch y no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Parametros | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 | No disponible | No disponible |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 | No disponible | No disponible |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 | No disponible | AGPL-3.0 (Ultralytics) |
| **YOLOv8s** | **61,45** | **33,53** | **64,55** | **57,18** | **0,79** | 11,2 M | AGPL-3.0 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 | No disponible | No disponible |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 | No disponible | No disponible |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 | No disponible | No disponible |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 | No disponible | AGPL-3.0 (Ultralytics) |

La comparativa es solo entre los modelos del zoo del autor, entrenados con la misma receta y evaluados en el mismo test split; no es directamente comparable con el leaderboard oficial de CRDDC2022.

## Limitaciones y advertencias

- Sesgo de datos y de captura: las imagenes proceden de seis paises con proporciones desiguales de smartphone, camara de salpicadero y dron, por lo que el rendimiento puede variar sustancialmente segun pais y no se ha probado la generalizacion a regiones no vistas.
- Desequilibrio de clases: `longitudinal_crack` (44,0 %) es la clase mas comun, mientras `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; la precision por clase difiere notablemente (pothole 45,6 mAP@50-95 frente a transverse_crack 25,89).
- Taxonomia de cuatro clases: se elimino la clase "other" del dataset original (~6,5k cajas: grietas en bloque, reparaciones y codigos especificos de pais), por lo que esos daños no se detectan.
- Objetos finos y dispersos: alrededor de un tercio de las imagenes no contienen daños dentro de la taxonomia, con una media de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden al reescalar imagenes grandes (algunas de mas de 4000 px de ancho) a 640 px.
- Evaluacion no comparable: el `test` split es una porcion retenida del 15 % de las imagenes con etiquetas publicas, no el conjunto de prueba del reto CRDDC2022 (que no tiene etiquetas publicas). Los resultados no son comparables con el leaderboard oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o de uso en servicios en red; para uso comercial cerrado conviene revisar la implicacion o considerar la licencia comercial de Ultralytics.
- Licencia de datos CC BY-SA 4.0: los datos RDD2022 tienen atribucion y share-alike, lo que condiciona la redistribucion de datos derivados.
- Riesgo de falsos positivos/negativos: al ser un detector de una etapa con umbrales de confianza ajustables, en produccion conviene calibrar `conf` e IoU para el equilibrio precision/recall deseado.
- No apto para sustituir inspeccion estructural certificada; usar como herramienta de cribado con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8s
- Dataset RDD2022 en HF: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Citation de Ultralytics (Jocher, Chaurasia y Qiu, 2023): https://github.com/ultralytics/ultralytics
