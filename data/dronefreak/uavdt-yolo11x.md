# dronefreak/uavdt-yolo11x

## Resumen

`dronefreak/uavdt-yolo11x` es un detector de objetos YOLO11x (Ultralytics) afinado sobre el conjunto UAVDT para deteccion de vehiculos en imagenes aereas capturadas desde drones (UAV). Lo publica el usuario `dronefreak` dentro de su coleccion de modelos entrenados con la receta comun DetectionBench, que agrupa variantes de YOLO8, YOLO9, YOLO10, YOLO11, YOLO26 y RF-DETR evaluadas bajo el mismo protocolo y particiones.

El modelo aborda un problema concreto de vision por computador: la deteccion de objetos extremadamente pequenos (la caja mediana ocupa solo un 0,14 % del area de la imagen) en escenas de trafico aereo con tres clases (`car`, `truck` y `bus`). Es relevante como referencia de evaluacion reproducible mas que como detector listo para produccion, porque los propios resultados publicados muestran un rendimiento bajo en las clases minoritarias y en el conjunto de test.

El repositorio ocupa 0,4 GB, declara 56.970.745 parametros, se sirve con la libreria `ultralytics` y se distribuye en safetensors con licencia AGPL-3.0. La model card incluye un cuadro comparativo de 27 modelos sobre el mismo split de test, lo que permite situar esta variante frente a alternativas como YOLO26 o RF-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia YOLO11 (Ultralytics), red convolucional de una etapa con capa de prediccion anchor-free y asignacion de etiquetas tipo TAL |
| Parametros totales | 56.970.745 (57,0 M segun la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto); resolucion de entrada evaluada: 1024 px |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card reporta latencias medidas con motor TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de deteccion visual, sin interfaz de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors en el repositorio de Hugging Face; la model card descarga `best.pt` para uso con Ultralytics |
| Metadatos adicionales | FLOPs: 501,8 G a 1024 px; tarea: object-detection; modelo base: Ultralytics/YOLO11; split de evaluacion: test de UAVDT |
| Repositorio | Tamano 0,4 GB; creado el 18 de septiembre de 2026, actualizado el 28 de diciembre de 2026 |
| Descargas / likes | 335 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Ultralytics/YOLO11 en su variante `x`, la mas grande de la familia, y se ha afinado sobre el conjunto UAVDT con la receta de DetectionBench. La configuracion de entrenamiento documentada es: 30 epocas con parada temprana en la epoca 10, paciencia de 8, batch de 8, imagenes de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. No se especifican el numero total de tokens ni otros detalles de datos al margen del propio conjunto UAVDT, cuyas imagenes etiquetadas rondan las 40,7 k y provienen de 50 secuencias de video.

La evaluacion se ha realizado en PyTorch con el comando `val` de Ultralytics (confianza 0,001, IoU 0,7) y el split de test a 1024 px; precision y recall se reportan a la confianza de mejor F1. Las latencias publicadas se midieron sobre un motor TensorRT en bf16, batch 1, con una RTX 4070 SUPER, considerando solo la red y sin incluir NMS; los datos de precision y recall no se obtuvieron sobre ese motor bf16. La model card advierte de tres caracteristicas del conjunto que condicionan fuertemente los resultados: un desequilibrio de clases severo (`car` concentra el 94,6 % de las cajas anotadas frente a 3,1 % de `truck` y 2,3 % de `bus`), objetos muy pequenos (caja mediana del 0,14 % del area) y fotogramas altamente correlacionados derivados de video, con una densidad de instancias por imagen distinta en cada split (15,7 en entrenamiento, 28,0 en validacion y 22,7 en test).

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos en escenas de alta resolucion (entrada evaluada a 1024 px), orientada a trafico y vigilancia desde UAV.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, apta para post-procesado (NMS) en pipelines de Ultralytics.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y carga via `huggingface_hub`.
- Ejecucion acelerada con TensorRT en bf16 segun las mediciones del autor (latencia de 10,01 ms por imagen en una RTX 4070 SUPER, equivalente a 100 FPS sin NMS).
- Soporte de inferencia por lotes (batch) heredado de Ultralytics; no se documentan capacidades adicionales como segmentacion, pose, tool calling, agentes ni modo razonamiento.
- No dispone de capacidades de lenguaje, vision-lenguaje, audio ni generacion de texto: es un modelo puramente discriminatorio de deteccion.

## Casos de uso

- Monitorizacion de trafico aereo en autopistas y vias urbanas: el modelo esta afinado sobre UAVDT, un conjunto de videoclips aereos con vehiculos, por lo que puede alimentar un pipeline de conteo vehicular en secuencias de dron tras aplicar NMS y filtrado por confianza.
- Investigacion reproducible en deteccion de objetos pequenos: sirve como referencia publica con receta, split y metricas documentadas para comparar nuevas arquitecturas o tecnicas de aumento de datos frente a YOLO11x y el resto de la coleccion DetectionBench.
- Linea base para tareas de vigilancia con vehiculos en entornos rurales, donde la proporcion de coches es alta y la clase dominante `car` alcanza 72,37 de mAP@50 en el split de test.
- Evaluacion de latencia en sistemas embebidos o GPU consumer: los 10,01 ms medidos en TensorRT bf16 sobre una RTX 4070 SUPER permiten estimar el presupuesto computacional de un detector de gran tamano antes de desplegar variantes mas ligeras como YOLO11n o YOLO11s.
- Prototipado de deteccion de camiones y autobuses en imagenes aereas, con la advertencia de que las metricas de estas clases son muy bajas (9,93 y 10,84 de mAP@50) y requieren reentrenamiento con datos adicionales antes de cualquier uso real.
- Generacion de cajas como entrada para tareas posteriores: los resultados de deteccion pueden alimentar un modulo de tracking por secuencia de video para reidentificacion de vehiculos, aprovechando que los datos de origen son fotogramas de video.
- Estudio de robustez de detectores frente a desequilibrio de clases y alta correlacion temporal entre fotogramas, usando la tabla de synergy de la model card y las matrices de confusion como material didactico en cursos de vision por computador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`), sobre el split de test de UAVDT a 1024 px con `val` de Ultralytics (confianza 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 31,05 % |
| mAP@50-95 | 18,31 % |
| Precision (mejor F1) | 37,40 % |
| Recall (mejor F1) | 36,38 % |
| Parametros | 57,0 M |
| FLOPs | 501,8 G a 1024 px |
| Latencia | 10,01 ms (100 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) |

Resultados por clase en el mismo split:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 72,37 | 40,74 |
| truck | 9,93 | 6,36 |
| bus | 10,84 | 7,85 |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, mismo split de test; latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, YOLO a 1024 px y RF-DETR a 640 px, sin NMS para YOLO):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| **YOLO11x (este modelo)** | **31,05** | **18,31** | **37,40** | **36,38** | **10,01** |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | No medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | No medido |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | No medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | No medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | No medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Nota del autor: comparar precision y recall entre familias siguiendo la convencion de mejor F1 de cada framework. Un guion supone latencia no medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 57,0 M de parametros en un detector convolucional de una etapa, la huella de pesos en bf16 ronda los 114 MB, y la latencia se ha medido ejecutando el motor TensorRT en una RTX 4070 SUPER (16 GB) sin problema.
- GPU recomendadas: la unica referencia medida por el autor es una RTX 4070 SUPER con TensorRT bf16. Al tratarse de un modelo de 57 M de parametros, cabe razonablemente en GPU consumer modernas (RTX 30/40/50, GPUs de portatil con 8 GB o mas); en el sector profesional, A100, H100, L40S o L4 son sobredimensionadas para un detector de este tamano.
- Cabe en GPU consumer: si; la referencia del autor es una RTX 4070 SUPER, con latencia de 10,01 ms por imagen en TensorRT bf16, batch 1 y sin NMS.
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a TensorRT (bf16, segun la medicion del autor), y, por herencia de los formatos de exportacion de Ultralytics, es razonable esperar ONNX, OpenVINO y CoreML, aunque la model card no documenta explicitamente estas rutas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: 10,01 ms (100 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS. No se proporcionan cifras de throughput agregado ni de latencia de extremo a extremo con pre/post-procesado.

## Comparativa con modelos similares

Comparativa dentro de la coleccion UAVDT del autor (misma receta, mismo split, mismo protocolo de evaluacion):

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| YOLO11x (este) | 57,0 M | 31,05 | 18,31 | 10,01 | AGPL-3.0 |
| YOLO26m | No disponible | 33,43 | 19,56 | 4,03 | No disponible en la informacion |
| YOLO26x | No disponible | 32,65 | 19,22 | 10,00 | No disponible en la informacion |
| RF-DETR Medium | No disponible | 33,28 | 20,54 | 2,43 | No disponible en la informacion |
| RF-DETR Nano | No disponible | 32,78 | 20,31 | 2,31 | No disponible en la informacion |
| YOLOv8x | No disponible | 30,47 | 17,66 | 11,71 | No disponible en la informacion |
| YOLO11m | No disponible | 30,47 | 17,71 | 3,95 | No disponible en la informacion |
| YOLO11n | No disponible | 28,56 | 16,30 | 0,89 | No disponible en la informacion |

Observaciones derivadas de la tabla: en el zoo de este autor, YOLO11x queda por detras de YOLO26m (33,43 de mAP@50), YOLO26x (32,65) y los tres RF-DETR (entre 32,62 y 33,28), y por delante de YOLO11m (30,47) y YOLOv8x (30,47). Su latencia de 10,01 ms es comparable a la de YOLO26x (10,00 ms) y muy superior a la de RF-DETR Medium (2,43 ms, medido a 640 px en lugar de 1024 px). Las metricas de precision y recall de RF-DETR (superiores al 73 % frente al 37,40 % de YOLO11x) no son directamente comparables por la convencion de mejor F1 de cada framework, tal como advierte la model card.

## Limitaciones y advertencias

- Rendimiento bajo en clases minoritarias: `truck` (9,93 de mAP@50) y `bus` (10,84) estan muy por debajo de `car` (72,37), consecuencia del desequilibrio del dataset (94,6 % coches).
- Metricas absolutas bajas: el autor indica que los valores de mAP deben leerse como comparacion relativa entre arquitecturas y no como detector de calidad de produccion, debido al regimen de objetos muy pequenos (caja mediana del 0,14 % del area de la imagen).
- Alta correlacion de fotogramas: las ~40,7 k imagenes etiquetadas provienen de 50 secuencias de video; la diversidad efectiva es mucho menor de lo que sugiere el recuento.
- Densidad distinta por split (15,7 instancias/imagen en entrenamiento, 28,0 en validacion, 22,7 en test), por lo que las metricas de validacion no predicen directamente las de test.
- Entrenamiento de solo 30 epocas con parada temprana en la epoca 10 y batch de 8: no se reporta una busqueda de hiperparametros ni un entrenamiento largo.
- Precision y recall declarados a la confianza de mejor F1 y con `verified: false` en el model-index; no han sido verificados de forma independiente.
- Los datos UAVDT se distribuyen solo para proposito de investigacion y sin permiso de redistribucion, segun la model card; el repositorio no replica el dataset. Esto limita el uso comercial directo de los datos de entrenamiento y obliga a obtenerlos de la fuente oficial.
- Licencia AGPL-3.0 del modelo y del ecosistema Ultralytics: impone obligaciones de copyleft sobre el codigo distribuido; el uso en productos propietarios requiere revision legal del cumplimiento.
- Sesgos de dominio: el modelo esta afinado en escenas aereas de trafico con vistas de dron y tres clases concretas; su comportamiento fuera de ese dominio (camaras fijas, interiores, otras clases o resoluciones de entrenamiento distintas) no esta documentado y previsiblemente sera deficiente.
- Riesgo de falsos positivos y falsos negativos en objetos pequenos y aglomerados, dada la precision (37,40 %) y el recall (36,38 %) reportados: los umbrales de confianza y el NMS deben ajustarse con datos propios antes de cualquier despliegue.
- No se publican estimaciones de VRAM, latencias con NMS, throughput agregado ni resultados en hardware distinto de la RTX 4070 SUPER.
- Aunque el estado del repositorio muestra actualizaciones en diciembre de 2026, la model card no documenta soporte, mantenimiento ni versionado de los pesos.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11x
- Dataset UAVDT (fuente del autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench (receta de entrenamiento y evaluacion): https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado en las etiquetas del modelo: https://arxiv.org/abs/2410.17725
- Recursos multimedia del repositorio: `assets/demo_banner.mp4` y `assets/demo_banner_poster.jpg` en la ruta del modelo en Hugging Face; matriz de confusion `confusion_matrix_normalized.png` incluida en el repositorio.
