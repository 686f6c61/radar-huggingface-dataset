# dronefreak/visdrone-yolov8x

## Resumen

visdrone-yolov8x es un modelo de detección de objetos entrenado por el usuario dronefreak mediante ajuste fino de Ultralytics YOLOv8x sobre el conjunto de datos VisDrone2019-DET, orientado a imagen aérea capturada desde dron. El modelo resuelve la tarea de detectar peatones, vehículos y otros objetos en escenas aéreas densas, un dominio con objetos muy pequenos, oclusiones frecuentes y escalas variables. Se publica como checkpoint de Ultralytics en formato PyTorch (best.pt) y safetensors, con 68,2 millones de parametros y un coste computacional de 257,8 GFLOPs.

Su relevancia actual reside en que ofrece un punto de partida especializado para pipelines de vision aerea: el autor reporta mAP@50 de 36,81 y mAP@50-95 de 21,52 en el split de test de VisDrone, con precision 51,91 y recall 39,78. Conviene senalar que estos resultados se obtuvieron con el VisDrone Dataset Python Toolkit y no con la receta DetectionBench que el propio autor usa para comparar la zoo de modelos, por lo que no son directamente comparables con las cifras de la tabla comparativa del autor. El entrenamiento fue de 300 epocas y la licencia declarada es AGPL-3.0, sujeta ademas a la restriccion no comercial del dataset VisDrone (CC BY-NC-SA 3.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa basado en YOLOv8x (backbone y cabeza de Ultralytics YOLOv8) |
| Parametros totales | 68.221.281 (68,2 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision, no acepta texto) |
| Tipos de cuantizacion | no disponible en la model card; admite la cuantizacion y exportacion de Ultralytics (a verificar por el usuario) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | AGPL-3.0 (con restriccion no comercial derivada del dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | PyTorch (best.pt) y safetensors; repositorio de 0,3 GB |
| Coste computacional | 257,8 GFLOPs |
| Clases detectadas | 10 clases VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Se trata de un YOLOv8x, el modelo mas grande de la familia YOLOv8 de Ultralytics, especializado en deteccion de objetos de una sola pasada. La red emplea un backbone convolucional de tipo CSP, una cabeza de deteccion ancorless con asignacion dinamica de etiquetas y, en la configuracion estandar de YOLOv8, predicciones con eliminacion de no-maximos (NMS) en la fase de posprocesado. El checkpoint se publica con 68,2 millones de parametros y 257,8 GFLOPs.

El entrenamiento consistio en un ajuste fino del modelo base Ultralytics/YOLOv8 sobre el conjunto VisDrone2019-DET durante 300 epocas. No se detallan en la informacion disponible el numero de tokens o imagenes efectivas, la composicion exacta del dataset, el esquema de aumento de datos ni el uso de tecnicas como RLHF o DPO, que no aplican a un modelo de vision. El autor indica que el entrenamiento se realizo con su VisDrone Dataset Python Toolkit, y advierte expresamente que estos resultados no deben compararse directamente con los de la zoo de modelos del README, que emplea una receta distinta (DetectionBench).

## Capacidades

- Deteccion de objetos en imagenes aereas: 10 clases VisDrone (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor).
- Inferencia de un escaneo con la API de Ultralytics (`YOLO(...).predict(...)`) y visualizacion de resultados.
- Salida de cajas delimitadoras con etiquetas de clase y puntuaciones de confianza, ajustable mediante el umbral `conf`.
- Funcionamiento sobre imagenes de dron a resoluciones variables; en la comparativa del autor se usa a 1280 px.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades linguisticas: es exclusivamente un modelo de vision.
- No dispone de tool calling, function calling ni modos de agentes.
- Capacidades multilingues: no aplica (sin entrada de texto).
- Capacidad especial: detector de una etapa con cuantizacion no verificada en la model card; se recomienda validar el export a TensorRT/ONNX antes de produccion.

## Casos de uso

- Deteccion de trafico en imagenes de dron: el modelo identifica coches, furgonetas, camiones, autobuses y motos en escenas aereas, adecuado para conteo vehicular y analisis de congestion en estudios de movilidad.
- Monitorizacion de aglomeraciones peatonales: detecta las clases pedestrian y people, util para estimar densidad de personas en eventos o zonas urbanas a partir de fotogrametria aerea.
- Inspeccion de infraestructura urbana: al detectar vehiculos y personas en imagenes de dron, puede apoyar la localizacion de incidentes o incidencias en carreteras y aparcamientos.
- Pipelines de vigilancia y patrullaje aereo: la inferencia con Ultralytics es sencilla y se integra en scripts de vision por computador; el umbral de confianza permite ajustar sensibilidad y falsos positivos.
- Prototipado de investigacion en deteccion aerea: el checkpoint sirve como punto de partida para reentrenamiento o comparacion con otros detectores sobre VisDrone, con la precaucion de la diferente receta de evaluacion.
- Analisis de imagenes de trafico no urbano: la deteccion de triciclos, ciclos y motos puede resultar util en contextos de movilidad en paises con ese tipo de vehiculos, aunque el rendimiento en esas clases es inferior al de coches.
- Evaluacion y benchmarking interno: al publicar una model-index con mAP, precision y recall, permite fijar una linea base reproducible para experimentos propios, siempre que se use el mismo toolkit declarado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de VisDrone-DET, evaluados con el VisDrone Dataset Python Toolkit:

| Metrica | Valor |
|---|---|
| mAP@50 | 36,81 |
| mAP@50-95 | 21,52 |
| Precision | 51,91 |
| Recall | 39,78 |
| Parametros | 68,2 M |
| FLOPs | 257,8 B |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 33,59 | 13,73 |
| people | 18,61 | 6,32 |
| bicycle | 14,33 | 6,08 |
| car | 75,99 | 48,84 |
| van | 40,19 | 27,18 |
| truck | 45,46 | 30,58 |
| tricycle | 24,47 | 13,30 |
| awning-tricycle | 20,92 | 12,54 |
| bus | 57,92 | 41,54 |
| motor | 36,66 | 15,11 |

Zoo comparativa del autor (receta DetectionBench, split de test; no directamente comparable con este checkpoint):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Notas del autor: latencias medidas con TensorRT bf16, batch 1, GPU RTX 4070 SUPER, solo red (YOLO a 1280 px y RF-DETR a 640 px); el NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26 no esta incluido en la medicion.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 68,2 M de parametros y 257,8 GFLOPs, el checkpoint en precision completa ocupa aproximadamente 0,3 GB en disco; en FP32 los pesos rondan 0,27 GB y en FP16/bf16 unos 0,14 GB, a lo que hay que sumar el coste de activaciones y buffers de inferencia.
- GPU recomendadas: no especificadas por el autor. La unica referencia empirica medida usa una RTX 4070 SUPER con TensorRT bf16, batch 1, a 1280 px.
- Cabe en GPU de consumo: es probable que si, dado su tamano y los 0,3 GB del repositorio, pero no hay pruebas de latencia publicadas para tarjetas concretas como RTX 4090, RTX 3060, A100 o H100.
- Despliegue: mediante la libreria Ultralytics (`YOLO(hf_hub_download(...))`) con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que corresponden a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; los numeros de la zoo comparativa corresponden a otros modelos y recetas, no a este checkpoint.

## Comparativa con modelos similares

La tabla comparativa directa de este checkpoint con los modelos de la zoo del autor no es valida, porque el checkpoint usa el toolkit propio y la zoo emplea DetectionBench. A efectos orientativos, se recogen los detectores de tamano y dominio equivalentes de la zoo, todos con receta DetectionBench y evaluacion en test:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| visdrone-yolov8x (este modelo) | 68,2 M | 36,81 | 21,52 | no disponible | AGPL-3.0 (+ no comercial por VisDrone) |
| YOLOv8m | no disponible | 45,47 | 26,94 | 6,49 | AGPL-3.0 (Ultralytics) |
| YOLO11m | no disponible | 48,03 | 28,56 | 6,14 | AGPL-3.0 (Ultralytics) |
| RF-DETR Medium | no disponible | 39,62 | 21,99 | 2,42 | no disponible en la informacion |

Observacion tecnica: pese a essere la variante extra-large de YOLOv8, sus metricas declaradas (36,81 mAP@50) son inferiores a las de variantes mas pequenas de la zoo (por ejemplo, YOLOv8m con 45,47), lo que confirma la advertencia del autor sobre la distinta receta de evaluacion y sugiere que las cifras no son comparables entre si. La latencia de RF-DETR Medium se midio a 640 px, por lo que tampoco es equiparable con las de los YOLO a 1280 px.

## Limitaciones y advertencias

- Licencia AGPL-3.0 copyleft: sujeta obligaciones de distribucion del codigo fuente; conviene revisar el uso en productos propietarios y cerrar el uso comercial si aplica.
- Restriccion no comercial del dataset: el autor de VisDrone licencia los datos bajo CC BY-NC-SA 3.0 y la model card advierte que esta restriccion aplica a cualquier modelo entrenado sobre ellos, no solo a las imagenes. El uso comercial del checkpoint requeriria autorizacion o un dataset alternativo.
- Metricas no verificadas: los resultados de la model-index tienen `verified: false` y no han sido contrastados de forma independiente.
- Degradacion del rendimiento reportada por el autor en: multitudes extremadamente densas, oclusiones fuertes, desenfoque de movimiento severo, objetos muy pequenos (de pocos pixeles) e imagenes aereas nocturnas o con baja luz.
- Rendimiento bajo en varias clases: people (18,61 mAP@50), bicycle (14,33) y awning-tricycle (20,92) muy por debajo de car (75,99); el uso en estas categorias debe validarse con datos propios.
- Riesgo de falsos positivos y falsos negativos: el recall declarado (39,78) y la precision (51,91) en test indican margen amplio de mejora; en produccion habra que calibrar el umbral de confianza.
- Contexto y idioma: no aplica a un detector de vision; no acepta texto ni da respuestas conversacionales.
- Caveat de produccion: la medicion de latencia de la zoo excluye NMS para las familias YOLO, por lo que los tiempos reales de un pipeline de deteccion seran mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov8x
- VisDrone Dataset Python Toolkit: https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET (Voxel51): https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Paper VisDrone (Zhu et al., 2021): https://arxiv.org/abs/1804.07437
