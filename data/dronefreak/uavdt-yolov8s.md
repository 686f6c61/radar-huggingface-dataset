# dronefreak/uavdt-yolov8s

## Resumen

`dronefreak/uavdt-yolov8s` es un detector de objetos YOLOv8s (variante small de Ultralytics) ajustado mediante fine-tuning sobre el dataset UAVDT, un benchmark de deteccion de vehiculos en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una receta comun del proyecto DetectionBench, con evaluacion homogenea en el split de test a 1024 px.

El modelo resuelve la deteccion de vehiculos (car, truck, bus) en regimen de objetos muy pequenos vistos desde perspectiva aerea, un escenario dificil donde la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen. Con 11,2 M de parametros y 73,2 GFLOPs a 1024 px, es un detector ligero pensado para inferencia rapida en hardware modesto o embarcado.

Su relevancia es fundamentalmente comparativa y de investigacion: sirve como linea base reproducible dentro del zoo UAVDT de DetectionBench y como ejemplo de fine-tuning de YOLOv8 sobre datos aereos. Los resultados absolutos son bajos (mAP@50 de 27,12 %) y el autor advierte explicitamente de que no deben interpretarse como un detector de calidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics, detector single-stage tipo CNN con cabeza anchor-free) |
| Parametros totales | 11.156.793 (~11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); libreria `ultralytics` |
| Resolucion de entrenamiento/evaluacion | 1024 px |
| FLOPs | 73,2 GFLOPs a 1024 px |
| Dataset de entrenamiento | UAVDT (`dronefreak/UAVDT`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un YOLOv8s estandar de Ultralytics, una red convolucional de deteccion en una sola etapa con backbone CSP, cuello PAN-FPN y cabeza de prediccion desacoplada anchor-free. El modelo parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se ajusta sobre UAVDT con la receta de DetectionBench.

El entrenamiento se realizo durante 30 epocas configuradas, con parada temprana en la epoca 13 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluacion se hace con `val` de Ultralytics a confianza 0,001 e IoU 0,7, con precision y recall medidos en el punto de mejor F1. No se documentan innovaciones tecnicas adicionales sobre la arquitectura base.

## Capacidades

- Deteccion de objetos en imagenes aereas con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (mediana de caja del 0,14 % del area de la imagen).
- Inferencia en una sola pasada sobre imagenes de hasta 1024 px, con API de Ultralytics (`model.predict`).
- Soporte de integracion con el ecosistema Ultralytics: entrenamiento, validacion, exportacion y visualizacion de resultados.
- Capacidad de servir como linea base comparable dentro del zoo UAVDT de DetectionBench.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Investigacion comparativa en deteccion aerea: usar el modelo como referencia reproducible frente a YOLO26, RF-DETR, YOLOv9, YOLOv10 y YOLO11 bajo la misma receta de DetectionBench, ya que todos comparten split y protocolo de evaluacion.
- Analisis de trafico desde dron en entornos controlados: procesar fotogramas de video aereo para localizar vehiculos y estudiar densidad y flujo, teniendo en cuenta que solo la clase `car` alcanza un rendimiento utilizable (mAP@50 de 69,0).
- Prototipado de sistemas de vigilancia de bajo coste: al ser un modelo de 11,2 M de parametros y 73,2 GFLOPs a 1024 px, puede ejecutarse en GPUs de consumo o en plataformas embarcadas para pruebas de concepto.
- Generacion de pseudoetiquetas para preentrenamiento: usar las detecciones de `car` sobre nuevos vuelos para sembrar un conjunto de datos mayor antes de un reentrenamiento supervisado.
- Benchmarking de pipelines de deteccion de objetos pequenos: servir como caso de prueba para medir el impacto de tecnicas de slicing, tiling o aumento de resolucion sobre un detector ligero.
- Educacion y reproduccion de experimentos: el codigo de entrenamiento y evaluacion esta publicado en DetectionBench, lo que permite reproducir el fine-tuning y analizar la matriz de confusion y los resultados por clase.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en el mejor F1). No estan verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 27,12 % |
| mAP@50-95 | 15,33 % |
| Precision | 34,65 % |
| Recall | 31,87 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,0 | 37,15 |
| truck | 3,87 | 2,5 |
| bus | 8,48 | 6,33 |

Comparativa dentro del zoo UAVDT del autor (misma receta y split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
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
| **YOLOv8s (este modelo)** | **27,12** | **15,33** | **34,65** | **31,87** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion. Con 11,2 M de parametros (unos 45 MB en FP32) y 73,2 GFLOPs a 1024 px, el consumo es bajo y cabe con holgura en cualquier GPU con 4-8 GB de VRAM.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien es viable en GPUs de datacenter (A100, H100) aunque sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, con amplio margen; el cuello de botella sera la resolucion de entrada (1024 px) mas que los parametros.
- Opciones de despliegue: Ultralytics (`YOLO(...)` con `best.pt`), exportacion a ONNX, TensorRT o formatos soportados por Ultralytics; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Modelos del mismo zoo UAVDT evaluados con la misma receta y split de test:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLOv8s (este) | 11,2 M | 27,12 | 15,33 | 34,65 | 31,87 | AGPL-3.0 |
| YOLOv8n | no disponible | 27,8 | 15,34 | 35,42 | 33,61 | AGPL-3.0 |
| YOLOv8m | no disponible | 31,42 | 18,8 | 40,27 | 37,79 | AGPL-3.0 |
| YOLO11s | no disponible | 29,1 | 17,16 | 34,32 | 37,31 | AGPL-3.0 |
| YOLOv9s | no disponible | 31,82 | 18,71 | 39,83 | 38,12 | AGPL-3.0 |
| RF-DETR Small | no disponible | 32,62 | 20,21 | 73,83 | 71,63 | no disponible |

En este zoo, YOLOv8s queda en la parte baja de la tabla: por debajo de YOLOv8n en mAP@50 y muy por debajo de variantes mas grandes (YOLOv8m, YOLOv9s, YOLO11s) y de los RF-DETR, que ademas presentan precision y recall mucho mas altos. La licencia de los modelos base de Ultralytics es AGPL-3.0, mientras que la de RF-DETR no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, frente a `truck` (3,1 %) y `bus` (2,3 %). El rendimiento en las clases minoritarias es muy bajo (mAP@50 de 3,87 y 8,48) y se mide sobre muy pocos ejemplos.
- Objetos muy pequenos: la mediana de caja cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que situa el problema en un regimen dificil y explica los valores absolutos bajos de todos los modelos.
- Datos derivados de video: las ~40,7 k imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Licencia AGPL-3.0: impone obligaciones copyleft en caso de distribucion o uso en red del modelo o de obras derivadas; revisar compatibilidad antes de cualquier uso comercial.
- El propio autor advierte de que los numeros deben leerse como comparacion relativa entre modelos y no como un detector de calidad de produccion.
- Riesgo de falsos positivos y negativos en escenas con objetos pequenos y clases poco representadas; no hay datos publicados sobre calibracion de confianza.
- No se documentan sesgos geograficos o de condiciones de iluminacion mas alla de los propios del dataset UAVDT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8s
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Poster de demo: https://huggingface.co/dronefreak/uavdt-yolov8s/resolve/main/assets/demo_banner_poster.jpg
- Video de demo: https://huggingface.co/dronefreak/uavdt-yolov8s/resolve/main/assets/demo_banner.mp4
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Paper del dataset (UAVDT, ECCV 2018): Du, D. et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking" (referencia bibliografica incluida en la model card; no se proporciona URL directa).
