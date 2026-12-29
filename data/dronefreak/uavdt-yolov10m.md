# dronefreak/uavdt-yolov10m

## Resumen
YOLOv10m finetuneado sobre el conjunto de datos UAVDT para deteccion de objetos en imagenes aereas captadas desde drones. Lo desarrolla el usuario dronefreak y se apoya en la arquitectura Ultralytics YOLOv10 (modelo base Ultralytics/YOLOv10), con 16,55 millones de parametros y un coste computacional de 165,1 GFLOPs a 1024 px. Se usa a traves de la libreria `ultralytics` con pesos PyTorch en safetensors/PT y el repositorio ocupa aproximadamente 0,1 GB.

El modelo resuelve la deteccion de vehiculos (car, truck, bus) en imagenes aereas de vigilancia de trafico con objetos muy pequenos: la caja mediana cubre apenas el 0,14 % del area de la imagen. Es relevante hoy porque ofrece una receta reproducible dentro del ecosistema DetectionBench que permite comparar familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) sobre un mismo split de UAVDT, con resultados publicados de forma honesta, incluida la advertencia de que los valores absolutos no son aptos para produccion.

El punto de partida debe ser la advertencia del autor: el conjunto tiene un desequilibrio severo de clases (car 94,6 %, truck 3,1 %, bus 2,3 %) y frames de video altamente correlacionados, de modo que las metricas sirven como comparacion relativa entre modelos, no como garantia de calidad en despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una sola etapa, Ultralytics/YOLOv10), tarea object-detection |
| Parametros totales | 16.555.090 (16,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen evaluada a 1024 px) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos `best.pt` en PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; clases anotadas: car, truck, bus) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors / PyTorch (`best.pt`), libreria `ultralytics` |
| Entrada de imagen en evaluacion | 1024 px |
| FLOPs | 165,1 B a 1024 px |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes (Hub) | 420 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo parte de la familia YOLOv10 de Ultralytics, un detector denso de una sola etapa (con la cabeza consistente y libre de NMS que caracteriza a esta version de la familia). El finetuning se realizo con la receta de DetectionBench sobre el dataset UAVDT para deteccion de vehiculos en imagenes aereas; el autor documenta 30 epocas con parada temprana en la epoca 13, paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con lr 0,0005 y semilla 0. No se reportan datos de preentrenamiento, composicion del dataset mas alla del propio UAVDT, ni fases de RLHF/DPO (no procede en un detector).

La evaluacion se hizo con `val` de Ultralytics en el split de test a 1024 px, con `conf` 0,001 e IoU 0,7, y precision/recall tomadas en el mejor F1. El conjunto anotado tiene unas 40,7k imagenes provenientes de 50 secuencias de video; el split de validacion se separo por secuencia (no por frame) para evitar fugas, pero la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. La densidad de instancias por imagen difiere entre particiones (15,7 en train, 28,0 en valid y 22,7 en test), por lo que las metricas de validacion no predicen directamente las de test.

## Capacidades
- Deteccion de objetos en imagenes aereas tomadas desde UAV/dron, con las clases car, truck y bus.
- Deteccion de objetos muy pequenos (mediana de caja del 0,14 % del area de imagen), con los limites propios de ese regimen.
- Inferencia por lotes y prediccion individual mediante la API `YOLO.predict` de Ultralytics, con control de umbral `conf`.
- Integracion directa con `huggingface_hub` para descargar `best.pt` y cargarlo en Ultralytics.
- Exportacion estandar de Ultralytics a otros formatos de despliegue (la model card no reporta metricas de dichas exportaciones; no disponible).
- No soporta texto, vision general, tool calling, agentes ni razonamiento multi-paso (no procede en un detector).

## Casos de uso
- Monitorizacion de trafico aereo con drones: el modelo puede procesar fotogramas de video aereo a 1024 px para contar vehiculos por fotograma; es adecuado como linea base de investigacion por su coste bajo (16,6 M de parametros) y su latencia en GPU de consumo, pero debe validarse en el escenario concreto antes de usarse.
- Investigacion comparativa de detectores: sirve como punto de referencia de la familia YOLOv10 en la tabla pública de DetectionBench frente a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR con el mismo split y protocolo.
- Prototipado de vigilancia de carreteras: para pruebas de concepto en las que se quiera medir mAP sobre UAVDT y decidir arquitectura final; su integracion en Ultralytics simplifica el pipeline.
- Seguimiento de objetos en video aereo: los fotogramas de UAVDT derivan de 50 secuencias, por lo que el modelo encaja en pipelines de tracking que necesiten un detector por fotograma.
- Estimacion de ocupacion en escenas urbanas a gran escala: aplicable a imagenes aereas con muchos vehiculos pequenos (hasta 22,7 instancias por imagen en test), siempre que se acepte la precision limitada.
- Despliegue en hardware de borde con GPU de consumo: al ser un detector de 16,6 M de parametros, es viable en tarjetas tipo RTX 4070 SUPER (el autor reporta latencias de modelos comparables en 0,83-23,43 ms, aunque no mide el suyo), y en Jetson o equivalentes tras exportacion a TensorRT.
- Generacion de etiquetas preliminares para nuevos conjuntos aereos: puede usarse como preetiquetador en un bucle de anotacion, dado su bajo coste y su comportamiento razonable en la clase dominante (car, mAP@50 de 71,18).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en el split de test de UAVDT a 1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7:

| Metrica | Valor declarado |
|---|---|
| mAP@50 (test) | 30,12 % |
| mAP@50-95 (test) | 17,33 % |
| Precision (test, mejor F1) | 40,13 % |
| Recall (test, mejor F1) | 35,68 % |
| Parametros | 16,6 M |
| FLOPs | 165,1 B a 1024 px |

Por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 71,18 | 38,45 |
| truck | 6,82 | 4,33 |
| bus | 12,37 | 9,21 |

Comparativa de la misma receta (tabla publicada por el autor; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px; en YOLOv8/v9/v11/v26 no se incluye NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| **YOLOv10m** | **30,12** | **17,33** | **40,13** | **35,68** | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | no medido |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLOv11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |

Los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparacion relativa, no como detectores listos para produccion.

## Requisitos de hardware
- VRAM estimada: no publicada por el autor. Con 16,6 M de parametros y entrada de 1024 px, el cuello de botella en inferencia es la activacion en resolucion alta, no el peso; no se dispone de medicion concreta.
- GPU recomendadas: el autor reporta latencias de modelos comparables en una RTX 4070 SUPER con TensorRT bf16; esa tarjeta sirve de referencia. Para latencia mas baja y despliegue server, GPU de centro de datos (A100/H100) no estan medidas en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 4070 SUPER segun la metodologia del autor (aunque la latencia de este modelo concreto figura como no medida).
- Opciones de despliegue: Ultralytics (`YOLO.predict`), exportacion a ONNX/TensorRT/OpenVINO usando las utilidades de Ultralytics (no se reportan metricas de dichas exportaciones). vLLM, llama.cpp, Ollama y TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles para este modelo; la tabla del zoo muestra latencias de 0,83 ms (YOLOv8n) a 23,43 ms (YOLOv9e) en RTX 4070 SUPER, con YOLOv8m en 4,16 ms y YOLOv11m en 3,95 ms como referencias de tamano similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT test) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| YOLOv10m (este) | 16,6 M | 1024 px | 30,12 | 17,33 | AGPL-3.0 | Hugging Face (420 descargas) |
| YOLOv8m | no disponible en la ficha | 1024 px | 31,42 | 18,8 | AGPL-3.0 (heredada de Ultralytics) | zoo de DetectionBench |
| YOLO11m | no disponible en la ficha | 1024 px | 30,47 | 17,71 | AGPL-3.0 | zoo de DetectionBench |
| YOLO26m | no disponible en la ficha | 1024 px | 33,43 | 19,56 | no disponible | zoo de DetectionBench |
| RF-DETR Medium | no disponible en la ficha | 640 px | 33,28 | 20,54 | no disponible | zoo de DetectionBench |

En mAP@50 y mAP@50-95 sobre UAVDT, YOLOv10m queda por debajo de YOLOv8m, YOLO11m, YOLO26m y RF-DETR Medium; su precision (40,13 %) supera a la de YOLOv8m (40,27 % no, es ligeramente inferior) y es muy inferior a la de la familia RF-DETR (73 % en Medium), que tambien reporta recall mucho mas alto (70,03 %). En terminos de deteccion de la clase dominante, YOLOv10m logra mAP@50 de 71,18 en car, comparable al orden de magnitud del resto del zoo.

## Limitaciones y advertencias
- Desequilibrio severo de clases: car concentra el 94,6 % de las cajas anotadas, truck el 3,1 % y bus el 2,3 %. El rendimiento en truck (mAP@50 6,82 %) y bus (12,37 %) es muy bajo y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %). Los valores absolutos de mAP son bajos por diseno y no deben tomarse como calidad de produccion.
- Frames altamente correlacionados: las ~40,7k imagenes etiquetadas proceden de 50 secuencias de video, con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el recuento de imagenes. Las 50 secuencias de solo tracking de UAVDT no tienen etiquetas de deteccion y quedan fuera.
- Densidad distinta por split: 15,7 (train), 28,0 (valid) y 22,7 (test) instancias por imagen; las metricas de validacion no predicen directamente las de test.
- Licencia del dataset: UAVDT se distribuye «for research purpose only» sin permiso de redistribucion; no esta replicado en el Hub. Hay que obtenerlo de la fuente oficial y revisar sus terminos antes de cualquier uso mas alla de investigacion.
- Licencia del modelo: AGPL-3.0, con obligaciones de copyleft si se integra en productos o servicios en red; revisar compatibilidad con el uso comercial previsto.
- Datos de benchmark no verificados: los resultados del model-index figuran con `verified: false` y provienen del propio autor.
- Precision y recall se reportan en el mejor F1 con conf 0,001, una configuracion muy permisiva que infla el recall en detrimento de la precision.
- No hay datos de cuantizacion, exportacion a TensorRT/ONNX ni latencias medidas para este modelo concreto.
- Riesgo de falsos positivos en escenas aereas fuera de la distribucion de UAVDT (otras altitudes, resoluciones, sensores o dominios geograficos) no evaluado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10m
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo banner (mp4): https://huggingface.co/dronefreak/uavdt-yolov10m/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolov10m/blob/main/confusion_matrix_normalized.png
