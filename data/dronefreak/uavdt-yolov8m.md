# dronefreak/uavdt-yolov8m

## Resumen

`dronefreak/uavdt-yolov8m` es un detector de objetos YOLOv8m (familia Ultralytics) afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion, gestionada con el proyecto DetectionBench.

El modelo parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se reentrena durante 30 epocas (detenido en la 11 por paciencia) con imagenes a 1024 px, optimizador AdamW y learning rate 0.0005. Cuenta con 25,9 millones de parametros y un coste de 202,0 GFLOPs a 1024 px. Su relevancia radica en que ofrece una referencia reproducible y comparable frente a otras arquitecturas (YOLO9/10/11/26, RF-DETR) en un regimen de objetos muy pequenos y con fuerte desequilibrio de clases, donde los valores absolutos de mAP son bajos para todos los modelos.

La ficha se centra en deteccion de objetos en vision por computador, no en generacion de texto: no hay arquitectura de lenguaje, contexto en tokens ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (red neuronal convolucional de deteccion en una etapa, familia Ultralytics) |
| Parametros totales | 25.891.177 (25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; resolucion de entrada de entrenamiento/evaluacion: 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt` de PyTorch; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), etiqueta `safetensors` en el Hub pero el quick start descarga `best.pt` |
| Coste computacional | 202,0 GFLOPs a 1024 px |
| Tarea (pipeline) | object-detection |
| Libreria | ultralytics |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Tamano del repo | 0,2 GB |
| Clases | car, truck, bus |

## Arquitectura y entrenamiento

YOLOv8m es un detector en una etapa con backbone convolucional y cabeza de deteccion sin anclas (anchor-free), con asignacion dinamica de etiquetas y perdidas de clasificacion y regresion de caja. El modelo se afina sobre UAVDT, un benchmark de deteccion y seguimiento en video aereo con alrededor de 40,7k imagenes etiquetadas procedentes de 50 secuencias de video (las 50 secuencias solo de tracking, sin etiquetas de deteccion, quedan excluidas).

El entrenamiento se realizo con 30 epocas configuradas, detenido en la 11 por paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0.0005 y semilla 0. La particion de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos, dado que fotogramas consecutivos son casi duplicados. No se documenta uso de tecnicas como RLHF/DPO (no aplicables) ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron, con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos: el modelo esta entrenado en un regimen donde la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia por imagen mediante la API de Ultralytics (`model.predict`), con umbral de confianza configurable.
- Salida de cajas delimitadoras con clase y puntuacion, visualizable con `results[0].show()`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta coches, camiones y autobuses en fotogramas capturados desde UAV, adecuado para conteo y localizacion de vehiculos en escenas aereas con objetos pequenos.
- Analisis de imagenes de trafico urbano: integrable en pipelines de procesamiento por lotes para extraer cajas de vehiculos de secuencias de video, aprovechando la salida estandar de Ultralytics.
- Prototipado de investigacion en deteccion de objetos pequenos: sirve como linea base reproducible (receta y evaluacion compartidas con el resto del zoo) para comparar arquitecturas en el benchmark UAVDT.
- Evaluacion comparativa de detectores: al compartir receta con YOLO9/10/11/26 y RF-DETR, permite medir de forma homogenea el rendimiento relativo en un mismo split de test.
- Sistemas de monitorizacion de carreteras con camaras aereas: util para localizar vehiculos en imagenes de alta resolucion (1024 px), con la advertencia de que la precision en camiones y autobuses es baja.
- Docencia y experimentacion con Ultralytics: el quick start descarga `best.pt` y ejecuta `model.predict`, lo que facilita demostraciones de deteccion aerea sin reentrenar.
- Integracion en aplicaciones de conteo de vehiculos en tiempo casi real: el coste de 202 GFLOPs a 1024 px permite despliegue en GPU, aunque el rendimiento absoluto (mAP@50 de 31,42) limita su uso en produccion critica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px, con `val` de Ultralytics (conf 0.001, IoU 0.7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 31,42 |
| mAP@50-95 (%) | 18,80 |
| Precision (%) | 40,27 |
| Recall (%) | 37,79 |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 71,24 | 39,93 |
| truck | 7,22 | 4,88 |
| bus | 15,80 | 11,60 |

Comparativa del zoo UAVDT (misma receta y split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| **YOLOv8m** | **31,42** | **18,80** | **40,27** | **37,79** |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros en `best.pt` (repo de 0,2 GB), la huella de pesos es de decenas de MB y la inferencia a 1024 px requiere memoria adicional para activaciones.
- GPU recomendadas: no documentadas por el autor; por tamano y coste (202 GFLOPs a 1024 px) es desplegable en GPU de consumo y profesionales (por ejemplo RTX 4090, A100, H100), aunque no hay datos oficiales de latencia.
- Cabe en GPU de consumo: si, dado el tamano de 25,9 M de parametros, aunque no se proporciona lista de modelos verificados.
- Opciones de despliegue: libreria `ultralytics` (PyTorch); exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Modelos del mismo zoo UAVDT evaluados con la misma receta y split de test:

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 1024 px | 31,42 | 18,80 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 1024 px | 33,43 | 19,56 | no disponible | zoo UAVDT |
| RF-DETR Medium | no disponible | 1024 px | 33,28 | 20,54 | no disponible | zoo UAVDT |
| YOLOv9s | no disponible | 1024 px | 31,82 | 18,71 | no disponible | zoo UAVDT |
| YOLO11m | no disponible | 1024 px | 30,47 | 17,71 | no disponible | zoo UAVDT |

En mAP@50, YOLOv8m se situa por debajo de YOLO26m, RF-DETR Medium y YOLOv9s, y por encima de YOLO11m, YOLOv8x y YOLOv10m. En mAP@50-95 queda por debajo de RF-DETR Medium (20,54) y YOLO26m (19,56), y por encima de YOLOv9s (18,71). Precision y recall no son directamente comparables entre familias porque cada framework usa su propia convencion de mejor F1 (RF-DETR reporta valores mucho mas altos, 73,03/70,03).

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en las clases minoritarias es muy bajo (mAP@50 de 7,22 en truck y 15,80 en bus frente a 71,24 en car).
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil en el que todos los modelos obtienen mAP absolutos bajos; los numeros deben leerse como comparacion relativa, no como calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, porque los splits contienen secuencias diferentes; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos antes de cualquier uso mas alla de investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de uso comercial o en productos propietarios.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en camiones y autobuses.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`.
- No hay informacion sobre sesgos demograficos ni sobre rendimiento fuera del dominio UAVDT (otras altitudes, sensores o condiciones de iluminacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8m
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolov8m/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolov8m/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolov8m/blob/main/confusion_matrix_normalized.png
- Paper UAVDT (Du et al., ECCV 2018): no disponible como enlace directo en la informacion proporcionada
