# dronefreak/uavdt-yolov8l

## Resumen

uavdt-yolov8l es un detector de objetos YOLOv8 Large ajustado (fine-tuned) sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking) por el usuario dronefreak. El modelo parte de los pesos preentrenados de Ultralytics/YOLOv8 y se entrena mediante el pipeline DetectionBench, orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones.

La relevancia de este modelo radica en que aborda un regimen particularmente dificil: objetos muy pequenos (la caja mediana cubre solo el 0,14 % del area de la imagen), fuerte desequilibrio de clases (el coche representa el 94,6 % de las anotaciones) y fotogramas derivados de video con alta correlacion entre imagenes consecutivas. El modelo se publica como referencia comparativa dentro de un zoo de detectores (YOLO, RF-DETR, YOLOv9, YOLOv10, YOLO11, YOLO26) evaluados con la misma receta, lo que permite leer sus metricas como una comparacion relativa entre arquitecturas mas que como un detector listo para produccion.

Con 43,7 millones de parametros y un peso de repositorio de 0,2 GB, es un modelo de tamano medio-grande dentro de la familia YOLOv8, distribuido en formato PyTorch (`best.pt`) y con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 Large (detector de objetos de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 43.678.617 (metadatos del Hub); 46,5 M segun la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repositorio incluye tambien safetensors segun los tags del Hub |
| Entrada | imagenes (evaluado a 1024 px) |
| Tarea | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de ajuste | dronefreak/UAVDT |
| Coste computacional | 397,1 GFLOPs a 1024 px |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8 Large de Ultralytics: un detector de objetos de una etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion desacoplada (anchor-free), que predice simultaneamente cajas y clases en una sola pasada. Se parte de los pesos preentrenados de Ultralytics/YOLOv8 y se ajusta sobre el conjunto UAVDT, un benchmark de deteccion y seguimiento en video aereo con tres clases: coche, camion y autobus.

El entrenamiento se realizo con el pipeline DetectionBench: 30 epocas configuradas con parada temprana en la epoca 10 (paciencia 8), tamano de lote 16, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion se hizo con la utilidad `val` de Ultralytics sobre el split de test a 1024 px, con umbral de confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el punto de mejor F1.

Cabe destacar que el dataset presenta limitaciones estructurales importantes: las aproximadamente 40.700 imagenes etiquetadas provienen de 50 secuencias de video, por lo que los fotogramas consecutivos son casi duplicados; el split de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos, pero la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes. Ademas, la densidad de instancias por imagen varia entre splits (15,7 en entrenamiento, 28,0 en validacion y 22,7 en test), de modo que las metricas de validacion no predicen directamente las de test.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), con tres clases: coche, camion y autobus.
- Deteccion de objetos muy pequenos: el modelo esta ajustado para un regimen donde la caja mediana ocupa solo el 0,14 % del area de la imagen.
- Inferencia sobre imagenes individuales y fotogramas de video mediante la API de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza, con umbral de confianza configurable.
- Integracion directa con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos compatibles con la libreria).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de vision multimodal ni de generacion de texto: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede detectar vehiculos en fotogramas capturados por UAV en tiempo real, aprovechando su resolucion de entrada de 1024 px para localizar objetos pequenos en escenas amplias.
- Analisis de afluencia en carreteras y aparcamientos: aplicable al conteo de coches, camiones y autobuses en imagenes aereas, aunque la precision en las clases minoritarias (camion y autobus) es baja y requeriria validacion adicional.
- Investigacion comparativa de detectores: al formar parte de un zoo evaluado con la misma receta (DetectionBench), sirve como linea base reproducible para comparar arquitecturas YOLO y RF-DETR en el regimen de objetos pequenos.
- Prototipado de sistemas de seguimiento multi-objeto: sus detecciones por fotograma pueden alimentar un tracker externo (por ejemplo, ByteTrack o SORT) en pipelines de seguimiento de vehiculos desde dron.
- Monitorizacion de infraestructuras viarias: deteccion de congestion o presencia de vehiculos en imagenes aereas periodicas como apoyo a tareas de planificacion, siempre con revision humana.
- Docencia y formacion en vision por computador: el modelo y su receta de entrenamiento documentada (epocas, hiperparametros, evaluacion) sirven como ejemplo practico de ajuste fino de YOLOv8 sobre un dataset aereo con desequilibrio de clases.
- Generacion de anotaciones asistida: uso de las detecciones como propuesta inicial para etiquetado semi-automatico de nuevos fotogramas aereos, con posterior correccion manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test de UAVDT, 1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 28,86 |
| mAP@50-95 (%) | 17,27 |
| Precision (%) | 38,33 |
| Recall (%) | 32,86 |
| Parametros | 46,5 M |
| FLOPs | 397,1 GFLOPs a 1024 px |

Resultados por clase del mismo modelo:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 68,82 | 39,48 |
| truck | 11,53 | 7,50 |
| bus | 6,23 | 4,83 |

Comparacion dentro del zoo UAVDT del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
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
| YOLOv8l (este modelo) | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 46,5 M de parametros en precision FP32 los pesos ocupan aproximadamente 186 MB, y en FP16 unos 93 MB, a lo que hay que sumar las activaciones a 1024 px (397,1 GFLOPs por imagen).
- GPU recomendadas: no se especifican en la model card. Por tamano y coste computacional, el modelo es compatible con GPU de consumo modernas (por ejemplo, RTX 3060, RTX 4070 o RTX 4090) y con GPU de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: si, dado el reducido tamano de pesos; el factor limitante es la resolucion de entrada de 1024 px y el throughput deseado.
- Opciones de despliegue: la model card documenta el uso con la libreria Ultralytics (`YOLO(hf_hub_download(...))` y `model.predict`). No se documentan en la informacion disponible opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos; si se menciona la exportacion a formatos compatibles con Ultralytics como capacidad general de la libreria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo UAVDT del autor, evaluadas con la misma receta DetectionBench sobre el split de test:

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLOv8l (este modelo) | 46,5 M | 28,86 | 17,27 | 38,33 | 32,86 | AGPL-3.0 |
| YOLOv8m | no disponible | 31,42 | 18,80 | 40,27 | 37,79 | AGPL-3.0 |
| YOLOv8x | no disponible | 30,47 | 17,66 | 39,61 | 36,16 | AGPL-3.0 |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 73,03 | 70,03 | no disponible |
| YOLO26m | no disponible | 33,43 | 19,56 | 38,14 | 39,84 | no disponible |

Observaciones: en este regimen de objetos pequenos, YOLOv8l queda por debajo de YOLOv8m y YOLOv8x en mAP@50, y muy por debajo de los modelos RF-DETR en precision y recall (los RF-DETR rondan el 73 % de precision y el 70 % de recall, frente al 38,33 % y 32,86 % de este modelo). Las licencias de los modelos comparados no estan disponibles en la informacion proporcionada salvo la del modelo base YOLOv8 (AGPL-3.0).

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. El rendimiento en camion (mAP@50 de 11,53 %) y autobus (6,23 %) es muy bajo y se mide sobre pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que produce valores absolutos de mAP bajos en todas las arquitecturas. El autor advierte que las cifras deben leerse como comparacion relativa entre modelos, no como un detector de calidad de produccion.
- Datos derivados de video con alta correlacion: las aproximadamente 40.700 imagenes etiquetadas provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes. Las 50 secuencias solo de seguimiento de UAVDT no tienen etiquetas de deteccion y quedan excluidas.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial comprobando sus terminos antes de cualquier uso mas alla de la investigacion.
- Restricciones de licencia: el modelo se publica bajo AGPL-3.0, lo que impone obligaciones de copyleft en caso de uso comercial o distribucion de software derivado.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`, es decir, son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente en las clases minoritarias y en escenas con objetos muy pequenos.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de vision especializado en imagenes aereas de trafico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8l
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper de UAVDT (Du et al., ECCV 2018): "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking" (referencia bibliografica incluida en la model card; sin URL en la informacion proporcionada)
- Recursos multimedia de la model card: https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner.mp4 y https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner_poster.jpg
