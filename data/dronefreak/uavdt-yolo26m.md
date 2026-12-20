# dronefreak/uavdt-yolo26m

## Resumen

`dronefreak/uavdt-yolo26m` es un detector de objetos YOLO26m afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark) por el usuario `dronefreak` mediante el framework DetectionBench. El modelo parte de los pesos preentrenados de `Ultralytics/YOLO26` y se especializa en deteccion de vehiculos (coche, camion, autobus) en imagenes aereas capturadas desde drones, un escenario caracterizado por objetos extremadamente pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen).

El modelo cuenta con 21,83 millones de parametros y se distribuye en formato `best.pt` (Ultralytics/PyTorch) y safetensors, con un tamano de repositorio de aproximadamente 0,1 GB. La evaluacion declarada sobre el split de test a 1024 px reporta un mAP@50 de 33,43 %, un mAP@50-95 de 19,56 %, una precision de 38,14 % y un recall de 39,84 %. Estas cifras lo sitúan como el mejor modelo de la familia YOLO26 en el zoo de UAVDT publicado por el autor, aunque los valores absolutos son bajos debido a la dificultad del regimen de objetos pequenos y al fuerte desequilibrio de clases.

La relevancia actual del modelo radica en su utilidad como referencia reproducible para investigacion en deteccion aerea de pequenos objetos, con un recetario de entrenamiento documentado (30 epocas planificadas, parada temprana en la 11, AdamW, lr 0,0005, 1024 px) y una comparativa amplia frente a RF-DETR, YOLOv8, YOLOv9, YOLOv10, YOLO11 y otros miembros de YOLO26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics YOLO26, red neuronal convolucional de deteccion de objetos en una etapa) |
| Parametros totales | 21.833.706 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos `best.pt` en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase son `car`, `truck`, `bus`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, Ultralytics) y safetensors |

## Arquitectura y entrenamiento

El modelo es un YOLO26m de la familia Ultralytics YOLO26, una arquitectura de deteccion en una etapa basada en convoluciones, con un coste computacional declarado de 193,0 GFLOPs a 1024 px. Se ha obtenido por ajuste fino (fine-tuning) del checkpoint preentrenado `Ultralytics/YOLO26` sobre el dataset UAVDT, empleando el framework DetectionBench del propio autor.

El recetario de entrenamiento documentado en la model card indica 30 epocas planificadas con parada temprana en la epoca 11 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion se realizo con la funcion `val` de Ultralytics a 1024 px, con confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el umbral de mejor F1. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni destilacion.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: el modelo esta entrenado sobre un regimen en el que la caja mediana ocupa el 0,14 % del area de la imagen.
- Inferencia sobre imagenes individuales y flujos de video mediante la API `predict` de Ultralytics.
- Salida estandar de deteccion: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos soportados por la libreria).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad textual; es exclusivamente un modelo de vision por computador.

## Casos de uso

- Monitorizacion de trafico aereo no tripulado: el modelo puede procesar fotogramas de video de un dron para contar y localizar vehiculos en carreteras y zonas urbanas, aprovechando su entrenamiento especifico sobre UAVDT y su capacidad para objetos pequenos.
- Vigilancia de infraestructuras viarias: integrado en un pipeline de Ultralytics, permite detectar presencia de coches, camiones y autobuses en imagenes de 1024 px para tareas de auditoria de ocupacion o deteccion de incidentes.
- Investigacion academica en deteccion aerea: sirve como linea base reproducible del zoo UAVDT de DetectionBench, con recetario y metricas publicadas, para comparar nuevas arquitecturas o estrategias de aumento de datos.
- Analisis de densidad de trafico en secuencias de video: al estar entrenado sobre fotogramas derivados de 50 secuencias de video, es adecuado para experimentos de seguimiento y conteo sobre clips aereos.
- Prototipado de sistemas de vision embarcados en drones: con 21,9 M de parametros y un repositorio de 0,1 GB, el modelo es lo bastante ligero para desplegarse en plataformas con GPU de consumo o sistemas embebidos con aceleracion.
- Generacion de etiquetas asistidas para nuevos datasets aereos: el modelo puede usarse como preetiquetador en un flujo de anotacion semiautomatica de vehiculos en imagenes de dron, revisando manualmente las detecciones de baja confianza.
- Evaluacion comparativa de familias de detectores: su inclusion en el zoo de UAVDT permite contrastar YOLO26 frente a RF-DETR, YOLOv8, YOLOv9, YOLOv10 y YOLO11 bajo un mismo recetario y split de test.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (validacion con `val` de Ultralytics, conf 0,001, IoU 0,7; precision y recall en el mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 33,43 % |
| mAP@50-95 | 19,56 % |
| Precision | 38,14 % |
| Recall | 39,84 % |
| Parametros | 21,9 M |
| FLOPs | 193,0 GFLOPs @ 1024 px |

Resultados por clase del mismo modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 73,75 % | 40,42 % |
| truck | 12,67 % | 8,12 % |
| bus | 13,88 % | 10,14 % |

Comparativa dentro del zoo UAVDT del autor (mismo recetario DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m (este modelo) | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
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

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 21,9 M de parametros y 193,0 GFLOPs por imagen a 1024 px, el modelo es ligero y cabe holgadamente en GPU de consumo; una estimacion razonable en FP32 ronda 1-2 GB incluyendo activaciones a 1024 px, aunque el autor no publica cifras medidas.
- GPU recomendadas: no especificadas por el autor. Por tamano y coste computacional, el modelo es apto para GPU de consumo (RTX 3060, RTX 4090) y para GPU de datacenter (A100, H100) en escenarios de alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, dado el reducido numero de parametros y el repositorio de 0,1 GB.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict(...)`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, etc., segun la documentacion de la libreria). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de deteccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo UAVDT (mismo recetario DetectionBench y mismo split de test). Los datos de parametros y FLOPs solo estan disponibles para el modelo principal.

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | no aplica | 33,43 | 19,56 | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolo26m`) |
| RF-DETR Medium | no disponible | no aplica | 33,28 | 20,54 | no disponible | zoo DetectionBench |
| YOLO26s | no disponible | no aplica | 32,98 | 19,61 | AGPL-3.0 (heredada de Ultralytics) | zoo DetectionBench |
| YOLO26x | no disponible | no aplica | 32,65 | 19,22 | AGPL-3.0 (heredada de Ultralytics) | zoo DetectionBench |
| YOLOv8m | no disponible | no aplica | 31,42 | 18,80 | AGPL-3.0 | zoo DetectionBench |
| YOLO11m | no disponible | no aplica | 30,47 | 17,71 | AGPL-3.0 | zoo DetectionBench |

Observaciones: YOLO26m lidera en mAP@50 dentro del zoo, pero RF-DETR Medium obtiene un mAP@50-95 ligeramente superior (20,54 frente a 19,56) y una precision y recall muy superiores (73,03 / 70,03 frente a 38,14 / 39,84), aunque el autor advierte que precision y recall siguen la convencion de mejor F1 de cada framework y no son directamente comparables entre familias.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son clases raras. El rendimiento en las clases minoritarias es muy bajo (mAP@50 de 12,67 % en `truck` y 13,88 % en `bus`) y se mide sobre muy pocos ejemplos.
- Regimen de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %), lo que produce valores absolutos de mAP bajos en todas las arquitecturas. El autor advierte explicitamente que las cifras deben leerse como comparativa relativa entre modelos, no como un detector de calidad de produccion.
- Fotogramas derivados de video y altamente correlacionados: las aproximadamente 40,7 k imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias diferentes. Las metricas de validacion no son predictoras directas de las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el repositorio y debe obtenerse de la fuente oficial comprobando sus terminos antes de cualquier uso mas alla de la investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere evaluar las implicaciones legales o contactar con el titular de los derechos.
- Riesgo de alucinacion y falsos positivos: como todo detector en un regimen de objetos pequenos y clases raras, puede producir detecciones espurias o confundir clases minoritarias; se recomienda umbral de confianza conservador y validacion en el dominio de despliegue.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`, es decir, son declarados por el autor y no han sido auditados de forma independiente.
- Sin informacion sobre cuantizacion, latencia ni requisitos de hardware medidos: cualquier despliegue en produccion debe acompanarse de una evaluacion propia de rendimiento y precision en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26m
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo referenciado en los tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Demo en video del modelo: https://huggingface.co/dronefreak/uavdt-yolo26m/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo26m/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion normalizada: https://huggingface.co/dronefreak/uavdt-yolo26m/blob/main/confusion_matrix_normalized.png
- Paper del dataset UAVDT (Du et al., ECCV 2018): https://arxiv.org/abs/1803.09096
