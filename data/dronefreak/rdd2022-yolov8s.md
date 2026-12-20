# dronefreak/rdd2022-yolov8s

## Resumen

`dronefreak/rdd2022-yolov8s` es un detector de objetos YOLOv8s (variante small de Ultralytics) afinado para la deteccion de danos en la carretera sobre el conjunto de datos RDD2022. Lo publica el usuario `dronefreak` como parte de un zoo de modelos gestionado con su propio framework, DetectionBench, que aplica una receta de entrenamiento y evaluacion comun a todas las variantes.

El modelo resuelve un problema de vision por computador muy concreto: localizar y clasificar cuatro tipos de deterioro del pavimento (grieta longitudinal, grieta transversal, grieta de cocodrilo y bache) en imagenes capturadas con smartphone, camara de salpicadero o dron. Con 11,16 millones de parametros y un coste de 28,6 GFLOPs a 640 px, es lo bastante ligero para ejecutarse en GPU de consumo y en dispositivos de borde, lo que resulta relevante para inspeccion de infraestructuras a gran escala y para sistemas de conduccion autonoma o mantenimiento predictivo de carreteras.

La ficha tecnica se completa con resultados declarados por el autor en el split de test (mAP@50 de 61,45 %), una comparativa interna con otros modelos del mismo zoo (RF-DETR, YOLOv8m, YOLO26) y advertencias sobre la taxonomia de cuatro clases y la licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics, red convolucional de deteccion en una etapa con cabeza anchor-free) |
| Parametros totales | 11.157.180 (11,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 640 px en el entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` (PyTorch) segun el ejemplo de uso de la model card |
| Coste computacional | 28,6 GFLOPs a 640 px |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Dataset de entrenamiento | dronefreak/RDD2022 (imagenes CC BY-SA 4.0) |
| Modelo base | Ultralytics/YOLOv8 |
| Descargas / likes | 585 / 2 |

## Arquitectura y entrenamiento

El modelo es un YOLOv8s estandar de Ultralytics afinado sobre RDD2022. YOLOv8 es una familia de detectores en una etapa, totalmente convolucional, con cabeza de deteccion anchor-free y asignacion de etiquetas dinamica; la variante `s` (small) escala el backbone y el cuello para situarse en torno a 11 M de parametros. No hay componente transformer ni modulo de atencion lineal: es una CNN clasica de deteccion.

El afinado se realizo con la receta de DetectionBench: 50 epocas, paciencia de 10, batch de 16, resolucion de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. La evaluacion se hace con `val` de Ultralytics a 640 px, con confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el umbral de mejor F1. El split de test es un 15 % reservado del conjunto publicamente etiquetado (reparto 70/15/15) fusionado entre paises, no el test oficial de CRDDC2022.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por deteccion, apta para post-procesado (conteo, areas, trazado de mapas de dano).
- Inferencia sobre imagenes de distintos dispositivos de captura (smartphone, camara de salpicadero, dron), aunque con rendimiento desigual segun el pais y la configuracion.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`), lo que facilita el uso en pipelines de Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo de razonamiento (`thinking mode`), vision multimodal ni audio.

## Casos de uso

- Inspeccion automatizada de carreteras: pasar imagenes de camaras de salpicadero o drones por el modelo para generar inventarios de baches y grietas por tramo, con las cajas y clases devueltas por `predict`.
- Mantenimiento predictivo de infraestructuras: procesar lotes de imagenes historicas y comparar la evolucion de detecciones por zona para priorizar reparaciones.
- Sistemas de alerta en vehiculos: integrar el detector en un pipeline de conduccion asistida para avisar de baches o grietas relevantes, aprovechando que 28,6 GFLOPs a 640 px cabe en GPU de consumo.
- Procesamiento en borde con drones: desplegar el modelo en el propio dron o en un nodo cercano para inspeccion de pavimento sin subir todas las imagenes a la nube.
- Anotacion asistida: usar las detecciones como pre-etiquetado para acelerar la creacion de nuevos conjuntos de datos de dano vial, revisando manualmente las cajas propuestas.
- Analisis de calidad de firmes en estudios de investigacion: comparar resultados por pais o tipo de captura usando la misma receta de evaluacion del zoo de DetectionBench.
- Monitorizacion de flotas: procesar imagenes enviadas por conductores o sensores para detectar dano recurrente en rutas concretas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de RDD2022 (640 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall en el mejor F1). No estan verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 61,45 % |
| mAP@50-95 | 33,53 % |
| Precision | 64,55 % |
| Recall | 57,18 % |
| Parametros | 11,2 M |
| FLOPs | 28,6 GFLOPs @ 640 px |

Resultados por clase (mismo split):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 54,95 | 29,83 |
| transverse_crack | 54,18 | 25,89 |
| alligator_crack | 62,91 | 32,82 |
| pothole | 73,77 | 45,60 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra en la informacion disponible. Con 11,2 M de parametros y 28,6 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo actual; una estimacion razonable en FP32 ronda 1-2 GB incluyendo buffers de activacion, pero no es un dato publicado por el autor.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion. Por tamano, funciona en RTX 3060/4060/4090, A100, H100 y tambien en GPUs integradas o CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, por su tamano (11,2 M de parametros) es adecuado para GPUs de gama media y baja.
- Opciones de despliegue: Ultralytics (formato `best.pt`), exportacion a ONNX, TensorRT, OpenVINO o TFLite segun la documentacion de Ultralytics (no se detalla en la model card que formatos exportados se han probado para este checkpoint concreto).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con otros modelos del mismo zoo de DetectionBench sobre el mismo split de test (datos declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| **YOLOv8s (este modelo)** | **61,45** | **33,53** | **64,55** | **57,18** |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |

En terminos de rendimiento, los RF-DETR Small y Medium superan a este YOLOv8s en mAP, mientras que YOLOv8s queda por delante de YOLO26s, YOLO26m, RF-DETR Nano y YOLOv8n. La licencia de este modelo es AGPL-3.0; las condiciones de los modelos comparados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de CRDDC2022: el test oficial no tiene etiquetas publicas, y el split de test usado aqui es un 15 % reservado del conjunto publicamente etiquetado, fusionado entre paises. Las cifras solo son comparables entre los modelos del zoo de esta model card.
- Desbalance de clases: `longitudinal_crack` es la clase mas frecuente (44,0 %), mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; el rendimiento por clase difiere notablemente.
- Taxonomia de solo cuatro clases: se descarto la quinta categoria "other" del conjunto original (grietas de bloque, reparaciones y codigos especificos de pais, unos 6,5k cajas), por lo que esos tipos de dano no se detectan.
- Objetivos finos y dispersos: alrededor de un tercio de las imagenes no contienen dano dentro de la taxonomia (imagenes de carretera limpia), con 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden facilmente al reducir imagenes de mas de 4000 px a la entrada del modelo.
- Mezcla desigual de paises y dispositivos de captura: imagenes de seis paises y varios dispositivos (smartphone, camara de salpicadero, dron) en proporciones muy distintas, por lo que el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de dano no vistas no esta probada.
- Licencia AGPL-3.0: impone obligaciones de compartir codigo fuente en determinados escenarios de uso en red; conviene revisar el cumplimiento antes de un uso comercial.
- Los datos de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y share-alike.
- No se han publicado datos de VRAM, latencia ni throughput especificos para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8s
- Dataset RDD2022 (dronefreak): https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
