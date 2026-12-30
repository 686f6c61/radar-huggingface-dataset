# dronefreak/uavdt-yolov10s

## Resumen

uavdt-yolov10s es un detector de objetos YOLOv10s afinado por dronefreak sobre el conjunto de datos UAVDT (vehiculos en imagenes aereas captadas por drones) mediante la receta de evaluacion DetectionBench. Parte de los pesos Ultralytics/YOLOv10 y resuelve la deteccion de vehiculos (coche, camion y autobus) en escenas aereas con objetos muy pequenos, un regimen especialmente dificil para los detectores genericos.

El modelo tiene 8.110.978 parametros y 64,3 GFLOPs a 1024 px, y se distribuye en formato safetensors/PyTorch compatible con la libreria Ultralytics. Es relevante porque forma parte de un zoo comparativo homogeneo (YOLOv8/v9/v10/v11, YOLO26 y RF-DETR) evaluado con el mismo protocolo sobre UAVDT, lo que permite leer sus cifras como una comparacion relativa fiable entre arquitecturas en deteccion aerea de objetos pequenos, mas que como un detector listo para produccion.

Su rendimiento en el split de test es modesto: mAP@50 de 28,85%, mAP@50-95 de 16,48%, precision de 36,53% y recall de 33,16%. La licencia es AGPL-3.0 y los datos de UAVDT son de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (familia YOLO, deteccion de objetos en una etapa, sin NMS) |
| Parametros totales | 8.110.978 (8,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje); resolucion de entrenamiento y evaluacion de 1024 px |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el zoo cita TensorRT bf16 para medir latencias) |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors / PyTorch (`best.pt`, libreria Ultralytics) |

## Arquitectura y entrenamiento

Arquitectura YOLOv10s de Ultralytics, un detector en una etapa con prediccion dual (dual-label assignment) que elimina la necesidad de supresion de no maximos (NMS) en posprocesado. El modelo base es Ultralytics/YOLOv10 y se ha afinado sobre UAVDT, un conjunto de imagenes aereas de trafico con tres clases: `car`, `truck` y `bus`.

El entrenamiento uso 30 epocas con parada temprana en la epoca 12, paciencia 8, auto batch, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto etiquetado contiene aproximadamente 40,7k imagenes derivadas de 50 secuencias de video; el split de validacion se separo por secuencia (no por fotograma) para evitar fuga de informacion. No se menciona uso de RLHF/DPO ni tecnicas de refuerzo, por tratarse de una tarea de vision.

La innovacion practica del proyecto no esta en la arquitectura sino en el protocolo: todos los modelos del zoo (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) comparten receta de entrenamiento y evaluacion, con `val` de Ultralytics a conf 0,001 e IoU 0,7. Las latencias del zoo se midieron en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red y sin NMS para YOLOv8/v9/v11/YOLO26 (RF-DETR a 640 px, YOLO a 1024 px).

## Capacidades

- Deteccion de objetos en imagenes, en una etapa, con 3 clases: coche, camion y autobus.
- Orientado a imagen aerea de dron con objetos muy pequenos (la caja mediana ocupa solo el 0,14% del area de imagen; la media, el 0,26%).
- Inferencia sin NMS por diseno de YOLOv10, lo que simplifica el posprocesado.
- Integracion directa con Ultralytics (`YOLO(...).predict(...)`) y `huggingface_hub` para descarga de pesos.
- Entrada de imagen de alta resolucion (1024 px) para preservar objetos pequenos.
- Salida con cajas, etiquetas de clase y confianzas, con umbral de confianza configurable (ejemplo de la model card: conf 0,25).
- Soporte de exportacion a TensorRT bf16 segun el protocolo de medicion del zoo (aunque la model card no detalla otras exportaciones).
- No dispone de capacidades de texto, lenguaje, tool calling, agentes, audio ni vision-lenguaje.

## Casos de uso

- Vigilancia de trafico con drones: el modelo detecta coches, camiones y autobuses en fotogramas aereos a 1024 px; su ventana de objetos pequenos y la ausencia de NMS lo hacen adecuado para pipelines de streaming por fotograma, aunque con rendimiento bajo para produccion y validacion en campana propia.
- Investigacion comparativa de detectores: al formar parte del zoo UAVDT con protocolo comun, sirve como linea base YOLOv10s frente a YOLOv8s, YOLO11s, RF-DETR y YOLO26n/s bajo la misma receta y resolucion.
- Monitorizacion de flotas o aparcamientos en exteriores: deteccion de densidad de vehiculos (`car` domina con 71,51 mAP@50) en imagenes cenitales; el modelo es util para conteo aproximado de coches, con cautela en camiones y autobuses.
- Analisis de congestión y flujo en autopistas: combinando detecciones por fotograma en imagenes aereas, se puede estimar ocupacion relativa; la granularidad de camion y autobus es limitada (4,86 y 10,19 mAP@50).
- Prototipado de sistemas de vision embebidos en drones: con 8,1 M de parametros y 64,3 GFLOPs a 1024 px, es un candidato de bajo coste computacional para pruebas en hardware limitado; la licencia AGPL-3.0 obliga a revisar implicaciones de distribucion.
- Generacion de anotaciones previas para reetiquetado en nuevos dominios aereos: usar las detecciones como propuestas iniciales en pipelines de active learning, aprovechando el umbral de confianza ajustable, con revision humana obligatoria por la baja precision y el recall.
- Estudio de robustez en regimen de objetos pequenos: sirve como modelo de referencia para medir el impacto de la baja relacion area-caja (0,14% mediana) en la deteccion de vehiculos frente a otros detectores del zoo.
- Evaluacion de sesgos de clase en datasets aereos: la fuerte desproporcion (94,6% `car`, 3,1% `truck`, 2,3% `bus`) permite analizar como afecta la distribucion al rendimiento por clase y comparar arquitecturas.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test a 1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en la confianza de mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 28,85% |
| mAP@50-95 | 16,48% |
| Precision | 36,53% |
| Recall | 33,16% |
| Parametros | 8,1 M |
| FLOPs | 64,3 B @ 1024 px |

Resultados por clase (mismo split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 71,51% | 39,02% |
| truck | 4,86% | 3,16% |
| bus | 10,19% | 7,25% |

Comparativa del zoo UAVDT (mismos datos del autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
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
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| **YOLOv10s** | **28,85** | **16,48** | **36,53** | **33,16** | **–** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Notas de medicion del autor: latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px; sin NMS para YOLOv8/v9/v11/YOLO26; el guion indica no medido. El modelo declarado suma Precision (36,53) y Recall (33,16) del model-index; la columna de mAP@50-95 del zoo coincide con esos valores.

## Requisitos de hardware

- Inferencia: el modelo tiene 8,1 M de parametros y 64,3 GFLOPs a 1024 px; la VRAM necesaria no esta publicada y depende de la resolucion y del tamaño de lote, pero por escala es un modelo muy ligero, apto para GPU de consumo.
- GPUs recomendadas: no especificadas para inferencia; las latencias del zoo se midieron en una RTX 4070 SUPER con TensorRT bf16, por lo que esa GPU es una referencia valida de despliegue rapido. Para servidores, no hay datos publicados sobre A100/H100.
- GPU de consumo: si, por tamaño de parametros cabe en RTX 4070 SUPER y en GPUs de gama media similares; no hay mediciones en RTX 4090 ni en tarjetas integradas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 segun el protocolo del zoo; para CUDA y despliegues alternativos no hay datos publicados (no se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput: no publicados para YOLOv10s (guion en el zoo). Como referencia del mismo zoologico, YOLO26n con un regimen de 1024 px mide 0,98 ms y YOLO26m 4,03 ms, siempre en RTX 4070 SUPER y solo red.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| **YOLOv10s (UAVDT)** | **28,85** | **16,48** | **36,53** | **33,16** | – | AGPL-3.0 | Hugging Face `dronefreak/uavdt-yolov10s` |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 | no disponible en la informacion | Zoo DetectionBench |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 | no disponible en la informacion | Zoo DetectionBench |

En esta comparativa, YOLOv10s supera a YOLOv8s en mAP, precision y recall, queda ligeramente por debajo de YOLO11s y YOLO26n en mAP y claramente por debajo de los modelos RF-DETR, que muestran precision y recall mucho mayores y latencias medidas. Los datos de latencia de YOLOv10s en el zoo no se midieron, por lo que no se puede comparar su velocidad directamente.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6% de las cajas anotadas, `truck` el 3,1% y `bus` el 2,3%; el rendimiento en clases minoritarias es muy bajo (4,86 y 10,19 mAP@50) y se mide sobre pocos ejemplos.
- Regimen de objetos muy pequenos: la caja mediana ocupa solo el 0,14% del area (media 0,26%), por lo que los valores absolutos de mAP son bajos en todas las arquitecturas; el autor recomienda leer las cifras como comparacion relativa, no como calidad de produccion.
- Sesgo por frames correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes sugiere. Las 50 secuencias de solo seguimiento sin etiquetas de deteccion quedan excluidas.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft al distribuir el modelo o software derivado; revisar antes de uso comercial o integracion en productos cerrados.
- Los datos UAVDT se distribuyen solo para investigacion, sin permiso de redistribucion; el dataset no se replica en Hugging Face, debe obtenerse de la fuente oficial y comprobar sus condiciones antes de cualquier uso fuera de investigacion.
- Precision y recall bajos en el test (36,53% y 33,16%), lo que implica falsos positivos y falsos negativos frecuentes; en un pipeline real se requiere validacion en el dominio propio y revision humana.
- Sesgos conocidos (por escenario, iluminacion, tipo de dron o geografia) no estan documentados en la informacion disponible.
- Al ser un modelo de deteccion, no dispone de capacidades de lenguaje ni de generacion de texto; cualquier uso multimodal o textual requeriria un componente adicional.
- Las cifras de benchmarks son declaradas por el autor y marcadas como no verificadas (`verified: false`); no hay evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10s
- Dataset UAVDT (autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia de YOLOv10: https://arxiv.org/abs/2405.14458
- Video de demostracion: https://huggingface.co/dronefreak/uavdt-yolov10s/resolve/main/assets/demo_banner.mp4
- Poster de demostracion: https://huggingface.co/dronefreak/uavdt-yolov10s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion (archivo del repo): confusion_matrix_normalized.png
- Modelo base: Ultralytics/YOLOv10 (Hugging Face / repositorio Ultralytics)
