# dronefreak/uavdt-yolo11x

## Resumen

uavdt-yolo11x es un modelo de deteccion de objetos basado en YOLO11x (Ultralytics), ajustado por el usuario dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark). Resuelve la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones, un escenario caracterizado por objetos muy pequenos y alta densidad de instancias por imagen. El modelo se publica como un checkpoint `best.pt` de la libreria Ultralytics, con 56,97 millones de parametros y 501,8 GFLOPs a 1024 px.

La relevancia de esta ficha radica en que el autor publica, ademas del modelo, una comparativa sistematica de 28 detectores (familias YOLO11, YOLO26, YOLOv8, YOLOv9, YOLOv10 y RF-DETR) entrenados con la misma receta (DetectionBench) sobre UAVDT. Esto permite leer los resultados como una comparacion relativa entre arquitecturas en un regimen dificil de objetos pequenos, mas que como un detector listo para produccion. El modelo alcanza 31,05 de mAP@50 y 18,31 de mAP@50-95 en el split de test, con un rendimiento muy desequilibrado entre clases (72,37 de mAP@50 en `car` frente a 9,93 en `truck` y 10,84 en `bus`).

Se distribuye bajo licencia AGPL-3.0, con pesos en formato PyTorch (`.pt`) y metadatos safetensors en el Hub, y esta pensado para investigacion en vision por computador aplicada a vigilancia de trafico con drones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (Ultralytics), red neuronal convolucional de deteccion en una etapa |
| Parametros totales | 56.970.745 (57,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de entrenamiento y evaluacion: 1024 px) |
| Tipos de cuantizacion | No disponible (el repo solo publica `best.pt` en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`); el Hub declara tags `safetensors` y `pytorch` |
| Carga computacional | 501,8 GFLOPs a 1024 px |
| Tamano del repositorio | 0,4 GB |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de ajuste | dronefreak/UAVDT |
| Clases detectadas | car, truck, bus |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO11x, la variante mas grande de la familia YOLO11 de Ultralytics, una arquitectura de deteccion en una etapa con backbone convolucional, cuello de agregacion multi-escala y cabeza de prediccion. El checkpoint tiene 57,0 M de parametros y consume 501,8 GFLOPs por inferencia a 1024 px, lo que lo situa en el extremo alto de coste computacional dentro del zoo comparado.

El ajuste se realizo con la receta DetectionBench: 30 epocas configuradas con parada temprana en la epoca 10 (paciencia 8), batch de 8, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT contiene aproximadamente 40,7k imagenes etiquetadas procedentes de 50 secuencias de video; las 50 secuencias exclusivas de tracking se excluyeron por carecer de etiquetas de deteccion. La validacion se separo por secuencia (no por fotograma) para evitar fuga de informacion, aunque la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes por la alta correlacion entre fotogramas consecutivos. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) de tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %).
- Procesamiento de imagenes de alta resolucion (1024 px) para preservar detalle en escenas aereas densas.
- Inferencia y evaluacion mediante la API de Ultralytics (`YOLO(...).predict(...)` y `val`).
- Descarga directa desde el Hub con `huggingface_hub.hf_hub_download`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes, capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Monitorizacion de trafico con drones: el modelo detecta vehiculos en fotogramas aereos a 1024 px, adecuado para conteo aproximado de coches en autopistas o vias urbanas donde la clase dominante es `car` (94,6 % de las cajas anotadas).
- Investigacion comparativa de detectores: al compartir receta y evaluacion con otros 27 modelos del zoo UAVDT, sirve como linea base reproducible para estudiar el efecto de la arquitectura en regimen de objetos pequenos.
- Prototipado academico de vigilancia aerea: util para validar pipelines de deteccion sobre UAVDT antes de invertir en modelos mayores o en reentrenamiento con datos propios.
- Analisis de densidad vehicular en secuencias de video: aunque el modelo es de imagen unica, puede aplicarse fotograma a fotograma en clips de drone para estimar ocupacion relativa por escena.
- Generacion de pseudoetiquetas para clases mayoritarias: su buen rendimiento en `car` (mAP@50 de 72,37) permite usarlo como etiquetador preliminar de coches en imagenes aereas no anotadas.
- Evaluacion de tecnicas de aumento de datos y balanceo de clases: la fuerte brecha entre `car` y las clases minoritarias (`truck`, `bus`) lo convierte en un banco de pruebas para experimentos de reequilibrado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. Todos los valores tienen `verified: false`.

| Metrica | Valor |
|---|---:|
| mAP@50 | 31,05 |
| mAP@50-95 | 18,31 |
| Precision | 37,4 |
| Recall | 36,38 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,37 | 40,74 |
| truck | 9,93 | 6,36 |
| bus | 10,84 | 7,85 |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, split de test):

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
| YOLO11x (este modelo) | 31,05 | 18,31 | 37,4 | 36,38 |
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

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 57,0 M de parametros en FP32 ocupa aproximadamente 228 MB solo en pesos; con activaciones a 1024 px el consumo real es mayor y no se documenta.
- GPU recomendadas: no disponible. Por el coste de 501,8 GFLOPs a 1024 px, se espera que requiera GPU dedicada con al menos 8-12 GB de VRAM, pero el autor no publica mediciones.
- Cabe en GPU de consumo: no confirmado por el autor; el checkpoint es pequeno en almacenamiento (repo de 0,4 GB), pero el coste por inferencia a 1024 px es alto.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(...)`) y descarga via `huggingface_hub.hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo UAVDT (misma receta y evaluacion):

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| uavdt-yolo11x (este) | 57,0 M | 1024 px | 31,05 | 18,31 | AGPL-3.0 | Hugging Face |
| RF-DETR Medium | No disponible | 1024 px | 33,28 | 20,54 | No disponible | Zoo UAVDT del autor |
| YOLO26m | No disponible | 1024 px | 33,43 | 19,56 | No disponible | Zoo UAVDT del autor |
| YOLOv8m | No disponible | 1024 px | 31,42 | 18,8 | No disponible | Zoo UAVDT del autor |
| YOLO11m | No disponible | 1024 px | 30,47 | 17,71 | AGPL-3.0 (familia YOLO11) | Zoo UAVDT del autor |

En mAP@50, YOLO11x queda por debajo de YOLO26m, RF-DETR Medium, YOLO26s, RF-DETR Nano, YOLO26x, YOLO26l, RF-DETR Small, YOLOv9s y YOLOv8m, y por encima de YOLO11m, YOLOv8x y YOLOv10m. La familia RF-DETR destaca en precision y recall (73-74 % y 67-72 %), muy por encima del 37,4 / 36,38 de este modelo, aunque con convenciones de mejor-F1 propias de cada framework.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras. El rendimiento en clases minoritarias es muy bajo (mAP@50 de 9,93 y 10,84) y se mide sobre pocos ejemplos.
- Regimen de objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que explica los valores absolutos bajos de todos los modelos. El autor advierte que las cifras deben leerse como comparacion relativa, no como calidad de produccion.
- Datos derivados de video: las ~40,7k imagenes provienen de 50 secuencias, con fotogramas consecutivos casi duplicados. La validacion se separo por secuencia, pero la diversidad efectiva es muy inferior al recuento de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede resultar incompatible con despliegues comerciales cerrados sin analisis legal previo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser un detector, el riesgo se traduce en falsos positivos y negativos, especialmente en `truck` y `bus`.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del propio autor.
- No se documentan cuantizaciones, latencias ni requisitos de hardware, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11x
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de referencia (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Paper del dataset UAVDT (Du et al., ECCV 2018): https://arxiv.org/abs/1803.01422 (referencia bibliografica citada en la model card; enlace no incluido en la informacion proporcionada)
- Demo en video: https://huggingface.co/dronefreak/uavdt-yolo11x/resolve/main/assets/demo_banner.mp4
