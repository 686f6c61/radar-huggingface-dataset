# dronefreak/uavdt-yolov10s

## Resumen

`dronefreak/uavdt-yolov10s` es un detector de objetos YOLOv10s afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking) para detectar vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` como parte de DetectionBench, un banco de pruebas que aplica una receta de entrenamiento y evaluacion comun a distintas familias de detectores sobre el mismo dataset.

El modelo parte de los pesos Ultralytics/YOLOv10 y cuenta con 8.110.978 parametros. Se distribuye en formato PyTorch (`best.pt`) para la libreria Ultralytics, con pesos tambien en safetensors segun los metadatos del repositorio. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

Su relevancia radica en que sirve como referencia reproducible en un regimen dificil: objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) y un fuerte desequilibrio de clases (`car` representa el 94,6 % de las anotaciones). Los resultados absolutos son bajos (mAP@50 de 28,85 %), pero el autor los presenta explicitamente como una comparativa relativa entre arquitecturas y no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (familia YOLO de una etapa, Ultralytics) |
| Parametros totales | 8.110.978 (~8,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors (tag del repo) |
| Coste computacional | 64,3 GFLOPs a 1024 px |
| Tarea | Deteccion de objetos (pipeline `object-detection`) |
| Libreria | Ultralytics |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv10 |

## Arquitectura y entrenamiento

El modelo es un YOLOv10s de la familia Ultralytics, un detector de una etapa basado en una red troncal convolucional con cabeza de deteccion sin NMS (non-maximum suppression), caracteristica distintiva de YOLOv10. Con 8,1 M de parametros y 64,3 GFLOPs a 1024 px, ocupa el escalon pequeno de la familia y esta pensado para inferencia de bajo coste.

El afinado se realizo con la receta de DetectionBench: 30 epocas configuradas, detenidas en la 12 por paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT etiquetado tiene unas 40,7k imagenes derivadas de 50 secuencias de video; las 50 secuencias solo de tracking se excluyeron por no tener etiquetas de deteccion. La validacion se separo por secuencia (no por fotograma) para evitar fuga de datos, aunque la diversidad efectiva es mucho menor que el numero de imagenes sugiere porque los fotogramas consecutivos son casi duplicados.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con tres clases: `car`, `truck` y `bus`.
- Localizacion de objetos muy pequenos (caja mediana de 0,14 % del area de imagen).
- Inferencia sobre imagenes individuales y, por herencia de Ultralytics, sobre lotes y flujos de video.
- Exportacion a otros formatos de despliegue mediante la API de Ultralytics (ONNX, TensorRT, etc.), aunque no se publican artefactos preexportados.
- API Python sencilla via `ultralytics.YOLO` y descarga desde Hugging Face con `hf_hub_download`.
- No dispone de capacidades de lenguaje, razonamiento, generacion de codigo, tool calling ni agentes: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de video aereo a 1024 px y puede integrarse en un pipeline de conteo o seguimiento, aunque su precision actual exige validacion previa en el escenario concreto.
- Benchmarking y seleccion de arquitecturas: sirve como punto de comparacion reproducible dentro del zoo de DetectionBench para decidir que familia (YOLO, RF-DETR, etc.) conviene desplegar sobre UAVDT.
- Investigacion academica en deteccion de objetos pequenos: proporciona pesos afinados y una evaluacion estandarizada (conf 0,001, IoU 0,7) para reproducir experimentos.
- Prototipado rapido de sistemas de conteo de vehiculos: con la API de Ultralytics se puede cargar `best.pt` y obtener cajas en pocas lineas de codigo para pruebas de concepto.
- Base para reentrenamiento con datos propios: al ser un YOLOv10s ligero, puede servir de inicializacion para afinar sobre un dataset aereo propio con mejor balance de clases.
- Analisis de flotas en imagenes de satelite o dron de baja altitud: util como primer filtro para localizar vehiculos antes de aplicar un modelo mas costoso o un clasificador de refinamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados por un tercero.

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 28,85 |
| mAP@50-95 | 16,48 |
| Precision | 36,53 |
| Recall | 33,16 |

Resultados por clase (mAP@50 / mAP@50-95, en %):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 71,51 | 39,02 |
| truck | 4,86 | 3,16 |
| bus | 10,19 | 7,25 |

Comparativa dentro del zoo UAVDT del autor (mAP@50 / mAP@50-95, en %):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| **YOLOv10s (este modelo)** | **28,85** | **16,48** | **36,53** | **33,16** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 8,1 M de parametros (unos 32 MB en FP32), la huella de pesos es minima; el consumo dominante sera la activacion a 1024 px.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar inferencia a 1024 px; tarjetas como RTX 3060, RTX 4090, A100 o H100 son adecuadas, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna; no hay datos confirmados de latencia ni throughput.
- Opciones de despliegue: Ultralytics (PyTorch), y exportacion a ONNX o TensorRT mediante la propia libreria. No se publican artefactos GGUF, Ollama ni vLLM (no aplica a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10s (este) | 8,1 M | 28,85 | 16,48 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv10m | no disponible | 30,12 | 17,33 | AGPL-3.0 (Ultralytics) | Ultralytics / HF |
| YOLO11n | no disponible | 28,56 | 16,30 | AGPL-3.0 (Ultralytics) | Ultralytics / HF |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | no disponible | Roboflow / HF |

Dentro del mismo zoo, los RF-DETR (Nano, Small, Medium) obtienen el mejor mAP@50-95 (20,2-20,5 %) y precision/recall muy superiores (73-74 % / 67-72 %), a costa de mayor complejidad. Los YOLO26 superan a YOLOv10s en mAP@50 pero con parametros no publicados en la informacion disponible. El YOLOv10s queda en una posicion intermedia: por encima de YOLOv8n y YOLOv10n, y por debajo de YOLOv10m y YOLO11n en mAP@50.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son raras. El rendimiento en `truck` (mAP@50 de 4,86 %) y `bus` (10,19 %) es muy bajo y se mide sobre pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de imagen (media 0,26 %). El autor advierte que los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparativa relativa, no como calidad de produccion.
- Datos derivados de video: las ~40,7k imagenes provienen de 50 secuencias, con fotogramas consecutivos casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede afectar a su uso en productos propietarios; revisar antes de integrarlo en software comercial.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si hay riesgo de falsos positivos y negativos, especialmente en clases minoritarias.
- No hay resultados verificados por terceros ni mediciones de latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10s
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Paper UAVDT (ECCV 2018): https://arxiv.org/abs/1804.07437 (referencia de la cita del autor; enlace no confirmado en la informacion proporcionada)
