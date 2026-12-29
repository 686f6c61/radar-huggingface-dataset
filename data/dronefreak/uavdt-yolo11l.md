# dronefreak/uavdt-yolo11l

## Resumen
`dronefreak/uavdt-yolo11l` es un modelo de deteccion de objetos YOLO11l (variante grande de Ultralytics) afinado sobre el conjunto de datos UAVDT, orientado a imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una infraestructura que aplica una receta de entrenamiento y evaluacion homogenea a un zoo de detectores sobre el mismo split de test, lo que permite comparar arquitecturas en condiciones equivalentes.

El modelo resuelve la deteccion de vehiculos (coche, camion y autobus) en fotogramas de video aereo con objetos muy pequenos: la caja mediana ocupa solo el 0,14% del area de la imagen. Cuenta con unos 25,4 millones de parametros (25.375.129 segun los metadatos del Hub), 224,3 GFLOPs a 1024 px y una latencia declarada de 5,11 ms (196 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia practica es doble: por un lado ofrece una linea base reproducible para deteccion aerea de vehiculos; por otro, sirve como punto de comparacion frente a RF-DETR y otras variantes de YOLO en el mismo entorno experimental. Los resultados absolutos son bajos (mAP@50 de 28,64%) por la dificultad extrema del conjunto, por lo que debe interpretarse como referencia comparativa y no como detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11l (detector de una etapa tipo CNN, Ultralytics) |
| Parametros totales | 25.375.129 (25,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | no disponible de forma explicita; se reporta latencia con motor TensorRT bf16 y pesos PyTorch (best.pt) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub), checkpoint PyTorch (.pt) para Ultralytics |
| Tarea | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de afinado | dronefreak/UAVDT |
| Carga computacional | 224,3 GFLOPs a 1024 px |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 375 / 0 |

## Arquitectura y entrenamiento
El modelo parte de YOLO11l de Ultralytics, un detector de una sola etapa con backbone y cuello convolucionales y cabeza de prediccion densa, evaluado a una resolucion de 1024 px. El afinado se realizo sobre UAVDT, un conjunto de video aereo con 40,7k imagenes etiquetadas procedentes de 50 secuencias de video; las otras 50 secuencias de UAVDT, solo de seguimiento, no tienen etiquetas de deteccion y quedaron excluidas. La validacion se separa por secuencia (no por fotograma) para evitar fuga entre splits, aunque la diversidad efectiva es mucho menor que el numero de imagenes por la alta correlacion entre fotogramas consecutivos.

La receta declarada es de 30 epocas con parada temprana en la epoca 10 (patience 8), batch 16, resolucion 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluacion usa el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall se reportan en el punto de mejor F1. No se menciona RLHF, DPO ni tecnicas de aprendizaje por refuerzo, al tratarse de un modelo discriminativo de vision.

## Capacidades
- Deteccion de objetos en imagenes aereas con tres clases: `car`, `truck` y `bus`.
- Localizacion de objetos muy pequenos (cajas de ~0,14% del area de imagen en mediana).
- Inferencia sobre fotogramas individuales de video aereo y sobre lotes de imagenes.
- Integracion nativa con el ecosistema Ultralytics: `predict`, `val`, exportacion a TensorRT, ONNX y otros formatos.
- Exportacion a motor TensorRT en bf16 con latencia de 5,11 ms por imagen (sin NMS) a 1024 px.
- No dispone de generacion de texto, razonamiento simbolico, soporte de tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni capacidades de vision-lenguaje; es exclusivamente un detector.

## Casos de uso
- Deteccion de trafico en video aereo de vigilancia: el modelo procesa fotogramas a 1024 px y localiza vehiculos en escenas de dron; su coste de ~5 ms por imagen en TensorRT permite encadenarlo a un pipeline de conteo de vehiculos.
- Conteo y seguimiento de vehiculos en autopistas: combinado con un tracker (por ejemplo ByteTrack) sobre las detecciones del modelo, sirve para estimar flujos de trafico a partir de grabaciones de dron.
- Linea base experimental para investigacion en deteccion aerea: el modelo actua como referencia reproducible en DetectionBench frente a RF-DETR, YOLOv8, YOLOv9, YOLOv10 y YOLO26 en el mismo split.
- Analisis de escenas con objetos pequenos: útil en estudios academicos sobre deteccion de baja escala donde se necesita un detector de un solo estadio que quepa en GPU de consumo.
- Prototipado en sistemas embebidos aereos: al tener 25,4 M de parametros y exportable a TensorRT u ONNX, se puede desplegar en equipos con GPU de gama media para validacion en vuelo.
- Investigacion sobre desequilibrio de clases: el modelo y su zoo asociado permiten estudiar el efecto del sesgo hacia `car` (94,6% de las cajas etiquetadas) frente a `truck` (3,1%) y `bus` (2,3%).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en el punto de mejor F1; latencia TensorRT bf16 batch 1 en RTX 4070 SUPER, sin NMS):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 28,64 |
| mAP@50-95 (%) | 17,16 |
| Precision (%) | 34,75 |
| Recall (%) | 34,02 |
| Parametros | 25,4 M |
| FLOPs | 224,3 G @ 1024 px |
| Latencia | 5,11 ms (196 FPS) |

Resultados por clase declarados por el autor:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 69,98 | 40,06 |
| truck | 8,86 | 6,16 |
| bus | 7,08 | 5,28 |

Comparativa del zoo declarada por el autor (mismos datos de evaluacion):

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
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| **YOLO11l (este modelo)** | **28,64** | **17,16** | **34,75** | **34,02** | **5,11** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Notas del autor sobre la medicion: la latencia se mide sobre motor TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); YOLO a 1024 px y RF-DETR a 640 px; la precision se midio en PyTorch, no en el motor bf16.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 25,4 M de parametros en FP32 los pesos ocupan en torno a 100 MB; el consumo real durante inferencia a 1024 px depende del framework y del lote, por lo que se recomienda partir de ~2 GB para el modelo y activaciones en GPUs consumer, sin cifra oficial.
- GPU recomendadas: el autor reporta 5,11 ms por imagen en una RTX 4070 SUPER con TensorRT bf16 (sin NMS). En GPUs de centro de datos (A100, H100) no hay datos publicados, pero al ser un modelo de 25 M de parametros cabe sobradamente y su cuello de botella sera la tasa de computo, no la memoria.
- Cabe en GPU consumer: si. Por el tamano de pesos (0,1 GB de repositorio) cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) y en modelos de portatil con memoria compartida, aunque para alcanzar la latencia declarada conviene usar TensorRT.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT, ONNX y formatos soportados por Ultralytics (OpenVINO, CoreML, NCNN, TFLite segun herramientas). No hay soporte documentado de llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput declarados: 5,11 ms por imagen, 196 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS. No hay mediciones oficiales de throughput con lotes mayores ni en otras GPUs.

## Comparativa con modelos similares

Comparativa sobre el mismo split de UAVDT (datos declarados por el autor):

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolo11l (este modelo) | 25,4 M | 28,64 | 17,16 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolo11l) |
| uavdt-yolo11m | no disponible | 30,47 | 17,71 | segun repo DetectionBench | Zoo DetectionBench |
| uavdt-yolo11x | no disponible | 31,05 | 18,31 | segun repo DetectionBench | Zoo DetectionBench |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | Zoo DetectionBench |
| YOLO26m | no disponible | 33,43 | 19,56 | no disponible | Zoo DetectionBench |

Observaciones: el modelo queda por debajo de YOLO11m, YOLO11x, YOLO26m y RF-DETR Medium en el mismo entorno, mientras que RF-DETR presenta precision y recall muy superiores (73% y 70% frente a 34,75% y 34,02% de este modelo), lo que sugiere convenciones de medicion y calibracion de umbral distintas entre familias. Los parametros de los modelos de comparacion no se publican en la informacion disponible; YOLO11m y YOLO11x se han anotado como referencias del mismo zoo sin cifra de parametros confirmada.

## Limitaciones y advertencias
- Sesgo de clase severo: `car` concentra el 94,6% de las cajas etiquetadas, frente al 3,1% de `truck` y el 2,3% de `bus`; los resultados por clase (mAP@50 de 69,98% para coche frente a 8,86% y 7,08% para camion y autobus) muestran un rendimiento muy bajo en las clases minoritarias.
- Regimen de objetos muy pequenos: la caja mediana ocupa solo el 0,14% del area de imagen (media 0,26%), lo que explica los valores bajos de mAP para todas las arquitecturas; los numeros deben leerse como comparativa relativa y no como calidad de produccion.
- Datos altamente correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video con fotogramas casi duplicados, de modo que la diversidad efectiva es mucho menor de lo que sugiere el recuento; el split de validacion se separa por secuencia, pero las metricas de validacion no predicen directamente las de test.
- Densidad desigual por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no son directamente extrapolables.
- Riesgo de falsos positivos y negativos alto: precision y recall de ~34% indican que en un entorno de produccion se requeririan umbrales y postprocesado cuidadosos, o bien un detector de gama superior.
- Licencia AGPL-3.0: impone obligaciones fuertes de copyleft sobre el codigo y los derivados; para uso comercial en producto cerrado conviene revisar las implicaciones con asesoramiento legal o considerar una licencia comercial de Ultralytics.
- El dataset UAVDT se distribuye solo para investigacion, sin permiso de redistribucion; el autor no replica los datos y remite a la fuente oficial, por lo que reproducir el afinado exige solicitar el dataset original.
- Dependencia de Ultralytics: las condiciones de uso de la libreria (incluida la licencia de Ultralytics) se anaden a las del modelo.
- No se han publicado verificaciones independientes de las metricas (`verified: false` en el model-index): todos los numeros proceden del autor.
- Sin capacidad de lenguaje: no debe emplearse como asistente conversacional ni como modelo multimodal texto-imagen; su unica salida son cajas con clase y confianza.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11l
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de referencia (arxiv:2410.17725): https://arxiv.org/abs/2410.17725
- Fuente oficial del dataset UAVDT: no disponible en la informacion proporcionada (citada por el autor sin URL explicita)
- Demo (poster y video): https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/assets/demo_banner.mp4
