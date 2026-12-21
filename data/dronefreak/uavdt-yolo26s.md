# dronefreak/uavdt-yolo26s

## Resumen
`dronefreak/uavdt-yolo26s` es un detector de objetos YOLO26s afinado por el usuario dronefreak sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. El modelo parte del checkpoint base Ultralytics/YOLO26 y se entrena con el framework DetectionBench, unificando receta y evaluacion con el resto del zoo de modelos publicado por el autor.

Con 9.988.170 parametros (10,0 M) y 58,4 GFLOPs a 1024 px, es un detector de escala pequena pensado para inferencia rapida en entornos con recursos limitados. Su relevancia radica en que aborda un regimen dificil de deteccion de objetos pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) y publica una comparativa homogenea frente a YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR bajo la misma receta.

En el split de test de UAVDT a 1024 px obtiene 32,98 % de mAP@50, 19,61 % de mAP@50-95, 43,86 % de precision y 40,38 % de recall, lo que lo situa en la parte alta del zoo en mAP@50, aunque los valores absolutos son bajos y deben interpretarse como comparativa relativa y no como calidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 9.988.170 (10,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `best.pt` de Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors, PyTorch (`best.pt`) |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, derivado por ajuste fino del modelo base `Ultralytics/YOLO26`. El modelo tiene 10,0 M de parametros y un coste computacional de 58,4 GFLOPs a una resolucion de entrada de 1024 px. No se detalla en la informacion disponible la composicion interna de la red (bloques, cabezas de deteccion o mecanismos de asignacion de etiquetas).

El entrenamiento se realizo con DetectionBench sobre UAVDT: 30 epocas configuradas, detenidas en la epoca 13 con paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion se hizo con `val` de Ultralytics a 1024 px, con confianza 0,001 e IoU 0,7; precision y recall se reportan en la confianza de mejor F1. El conjunto contiene unas 40,7 k imagenes etiquetadas procedentes de 50 secuencias de video, con un fuerte desbalance de clases (coche 94,6 %, camion 3,1 %, autobus 2,3 %) y objetos muy pequenos (caja mediana del 0,14 % del area de imagen).

## Capacidades
- Deteccion de objetos en imagenes aereas de dron (UAV), con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos en escenas de alta resolucion (entrenado y evaluado a 1024 px).
- Inferencia de una etapa con la libreria Ultralytics (`YOLO(...).predict(...)`), incluyendo umbral de confianza configurable.
- Salida de cajas delimitadoras con clases y puntuaciones; visualizacion integrada (`results[0].show()`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No se documentan modos especiales (thinking, vision-language, audio) ni tareas de segmentacion o tracking.

## Casos de uso
- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de video aereo a 1024 px, adecuado para conteo y localizacion de coches en escenas de carretera captadas desde UAV.
- Analisis de imagenes de vigilancia urbana: integrado en un pipeline que procesa fotogramas de camaras o drones y filtra detecciones de `car` con umbral de confianza, aprovechando su bajo coste (10 M de parametros) para ejecucion en tiempo casi real.
- Prototipado de investigacion en deteccion de objetos pequenos: sirve como linea base reproducible bajo la receta DetectionBench para comparar arquitecturas (YOLO26, YOLOv8/9/10/11, RF-DETR) en el mismo split.
- Monitorizacion de flotas y aparcamientos en imagen aerea: deteccion de coches y autobuses en imagenes de dron para estimar ocupacion, con la advertencia de que las clases minoritarias tienen rendimiento bajo.
- Sistemas embebidos o de borde con GPU modesta: al ser un modelo de 10 M de parametros y 58,4 GFLOPs a 1024 px, es viable en GPUs de consumo para inferencia por lotes de imagenes aereas.
- Generacion de etiquetas preliminares (pre-anotacion) en nuevos conjuntos aereos: el modelo puede proponer cajas para revision humana, especialmente para la clase `car`, que concentra el mejor rendimiento (mAP@50 de 70,62 %).
- Evaluacion comparativa de detectores en benchmarks aereos: util para investigadores que necesiten una referencia YOLO26s afinada en UAVDT con metricas publicadas y receta documentada.

## Benchmarks y rendimiento
Resultados declarados por el autor en el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en la confianza de mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 32,98 |
| mAP@50-95 (%) | 19,61 |
| Precision (%) | 43,86 |
| Recall (%) | 40,38 |
| Parametros | 10,0 M |
| FLOPs | 58,4 B @ 1024 px |

Resultados por clase (test):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 70,62 | 39,21 |
| truck | 9,52 | 6,47 |
| bus | 18,78 | 13,16 |

Comparativa del zoo UAVDT del autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| **YOLO26s** | **32,98** | **19,61** | **43,86** | **40,38** |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 10,0 M de parametros y 58,4 GFLOPs a 1024 px, el peso en precision completa es de decenas de MB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se indican en la informacion disponible. Por tamano, es viable en GPUs de consumo (por ejemplo, gama RTX) y en aceleradores de borde; el coste computacional a 1024 px (58,4 GFLOPs) es el factor dominante frente al numero de parametros.
- Cabe en GPU de consumo: si, dado el tamano del modelo (repo de 0,1 GB y 10 M de parametros); no se detallan modelos concretos de GPU.
- Opciones de despliegue: libreria Ultralytics (PyTorch) mediante `YOLO(...).predict(...)`; el autor no documenta exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) ni servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
Comparativa con alternativas del mismo zoo UAVDT (misma receta y evaluacion):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLO26s (este modelo) | 10,0 M | 32,98 | 19,61 | 43,86 | 40,38 | agpl-3.0 |
| YOLO26m | no disponible | 33,43 | 19,56 | 38,14 | 39,84 | no disponible |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 73,03 | 70,03 | no disponible |
| YOLOv9s | no disponible | 31,82 | 18,71 | 39,83 | 38,12 | no disponible |
| YOLOv8m | no disponible | 31,42 | 18,8 | 40,27 | 37,79 | no disponible |

YOLO26s queda por detras de YOLO26m y RF-DETR Medium en mAP@50, pero por delante de YOLOv9s y YOLOv8m, con una precision y recall superiores a YOLO26m en este split. Los modelos RF-DETR reportan precision y recall mucho mas altos (73-74 % y 67-72 %) con mAP@50-95 ligeramente superior, si bien el autor advierte que precision y recall siguen la convencion de mejor F1 de cada framework y no son directamente comparables entre familias.

## Limitaciones y advertencias
- Desbalance severo de clases: `car` supone el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en clases minoritarias es muy bajo (mAP@50 de 9,52 % en `truck` y 18,78 % en `bus`).
- Objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil en el que los valores absolutos de mAP son bajos para todas las arquitecturas; el autor recomienda leer los numeros como comparativa relativa y no como detector de calidad de produccion.
- Frames altamente correlacionados: las ~40,7 k imagenes etiquetadas provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. Las 50 secuencias solo de tracking de UAVDT no tienen etiquetas de deteccion y quedan excluidas.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial comprobando sus terminos antes de cualquier uso mas alla de investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y el servicio en red; conviene revisar implicaciones antes de uso comercial en produccion.
- Riesgo de alucinacion y sesgos: no aplica el concepto de alucinacion textual, pero si existe riesgo de falsos positivos y de baja deteccion en clases minoritarias y objetos pequenos; no se documentan analisis de sesgo adicionales.
- Contexto e idioma: no aplica (modelo de vision sin entrada textual); no se documenta soporte multilingue ni metadatos de idioma.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26s
- Dataset UAVDT (referenciado): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo arXiv referenciado en tags: https://arxiv.org/abs/2606.03748
- Demo (video en el repositorio del modelo): https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/assets/demo_banner.mp4
- Cita del dataset UAVDT (ECCV 2018): Du, Dawei et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking"
