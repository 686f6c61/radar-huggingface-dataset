# dronefreak/visdrone-rfdetr-small

## Resumen

`dronefreak/visdrone-rfdetr-small` es un modelo de deteccion de objetos en imagenes aereas obtenido al hacer fine-tuning de `Roboflow/rf-detr-small` (RF-DETR, Real-Time Detection Transformer) sobre el conjunto de datos VisDrone-DET. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa una familia de detectores entrenados con la misma receta y evaluados con el mismo protocolo. El modelo resuelve la deteccion de objetos pequenos y densos capturados desde dron: peatones, vehiculos, bicicletas, motos y triciclos en escenas urbanas vistas desde gran altitud.

La arquitectura es un transformer de deteccion end-to-end basado en DETR, con 32,1 millones de parametros y entrenamiento a 640 px de resolucion. Frente a los detectores YOLO de la misma comparativa, RF-DETR Small obtiene un mAP@50 de 39,13 % con solo 2,36 ms de latencia en TensorRT bf16 sobre una RTX 4070 SUPER (423 FPS), sin necesidad de NMS posterior. Su interes practico radica en combinar una precision competitiva con la simplicidad de un pipeline sin post-procesado no maximo.

El modelo se distribuye bajo licencia Apache 2.0, pero el conjunto de datos VisDrone original se publica bajo CC BY-NC-SA 3.0, una restriccion de uso no comercial que se traslada a cualquier modelo entrenado sobre el. Es un detalle critico antes de plantear un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (DETR) en tiempo real, segun la familia RF-DETR |
| Parametros totales | 32,1 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | TensorRT bf16 (evaluado por el autor); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 (con la salvedad de la licencia CC BY-NC-SA 3.0 del dataset VisDrone) |
| Formato de pesos | Safetensors y checkpoint PyTorch (`.pth`) |
| Libreria | rfdetr |
| Pipeline | object-detection |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Roboflow/rf-detr-small |
| FLOPs | No disponible |
| Latencia (medida por el autor) | 2,36 ms / 423 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `Roboflow/rf-detr-small`, un detector de la familia RF-DETR presentada en el articulo "RF-DETR: Real-Time Detection Transformer" (ICLR 2026, arXiv:2511.09554). RF-DETR sigue el paradigma DETR (DEtection TRansformer, arXiv:1804.07437): un backbone visual extrae caracteristicas, un decoder transformer predice conjuntos de cajas y clases de forma end-to-end, y la asignacion bipartita elimina la necesidad de NMS. La etapa de preentrenamiento del backbone original referencia DINOv2 (arXiv:2304.07193).

El fine-tuning se realizo sobre `Voxel51/VisDrone2019-DET` con la receta de DetectionBench: 100 epocas con parada temprana en la epoca 55, paciencia de 20, batch de 12, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. El conjunto de entrenamiento presenta un fuerte desequilibrio de clases: `car` (42,21 % de las cajas anotadas) y `pedestrian` (23,12 %) concentran dos tercios de las anotaciones, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras, y `others` no tiene ninguna instancia anotada en entrenamiento. Ademas, la densidad media es de aproximadamente 53 cajas por imagen, con un 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen, lo que refleja el reto caracteristico de VisDrone: objetos muy pequenos capturados desde gran altitud.

No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de ajuste por preferencias, ni innovaciones tecnicas adicionales al margen de las propias de la arquitectura RF-DETR.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde dron, con 10 clases anotadas de VisDrone: `pedestrian`, `people`, `bicycle`, `car`, `van`, `truck`, `tricycle`, `awning-tricycle`, `bus` y `motor` (mas la clase `others`, sin instancias en entrenamiento).
- Deteccion end-to-end sin NMS, lo que simplifica el pipeline de inferencia y reduce la latencia.
- Deteccion de objetos muy pequenos y de alta densidad (media de ~53 cajas por imagen en el conjunto de VisDrone).
- Inferencia en tiempo real: 423 FPS a batch 1 en TensorRT bf16 sobre una RTX 4070 SUPER.
- Salida de cajas delimitadoras con clase y puntuacion de confianza, con umbral configurable (`threshold` en la API de `predict`).
- No incluye capacidades de generacion de texto, razonamiento linguistico, tool calling, agentes, vision-lenguaje, audio ni multilingue: es un modelo puramente de vision para deteccion.
- No dispone de modo de razonamiento ni etiquetas especiales de pensamiento.

## Casos de uso

- Monitorizacion de trafico urbano desde dron: el modelo detecta vehiculos, peatones y ciclistas en imagenes de gran altitud con 640 px de resolucion; su mAP@50 de 75,39 % en `car` y 63,38 % en `bus` lo hace util para conteo y clasificacion de trafico aereo.
- Vigilancia de zonas urbanas y control de aglomeraciones: la capacidad de detectar peatones (`pedestrian`, mAP@50 30,6 %) y grupos de personas (`people`, 24,43 %) permite estimar densidad de personas en eventos, plazas o vias publicas desde una plataforma aerea.
- Inspeccion de infraestructura con vehiculos y maquinaria: la deteccion de `truck` (50,76 %), `van` (42,47 %) y `motor` (37,26 %) permite inventariar flota y vehículos en aparcamientos o zonas de obra desde imagen aerea.
- Gestion de flotas y logistica en recintos industriales: el modelo se integra en pipelines de analisis de imagenes de dron para inventariar vehiculos y remolques; su inferencia de 2,36 ms por imagen permite procesar video en tiempo real.
- Investigacion academica en deteccion de objetos pequenos: el modelo y la receta de DetectionBench sirven como linea base reproducible para comparar arquitecturas DETR frente a YOLO en VisDrone-DET, con evaluacion estandarizada.
- Prototipado rapido de aplicaciones de rescate o seguridad: la carga via `rfdetr.RFDETRSmall` y `hf_hub_download` permite desplegar un detector aereo en pocas lineas de codigo para validar ideas antes de entrenar un modelo propio.
- Analisis de imagenes de satelite o dron de baja altitud: el pipeline sin NMS y la ligereza del modelo (32,1 M de parametros) facilitan su ejecucion en GPUs de consumo o en dispositivos embarcados con TensorRT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (test split de VisDrone-DET, 640 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 en IoU 0,5; latencia en TensorRT bf16 sobre RTX 4070 SUPER). Ninguno de estos valores aparece marcado como verificado (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 39,13 % |
| mAP@50-95 (test split) | 21,68 % |
| Precision (test split) | 64,38 % |
| Recall (test split) | 49,47 % |
| Parametros | 32,1 M |
| FLOPs | No disponible |
| Latencia | 2,36 ms (423 FPS) |

Resultados por clase declarados por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 30,6 | 12,26 |
| people | 24,43 | 8,76 |
| bicycle | 18,09 | 7,29 |
| car | 75,39 | 46,12 |
| van | 42,47 | 26,51 |
| truck | 50,76 | 32,62 |
| tricycle | 26,06 | 12,98 |
| awning-tricycle | 22,85 | 12,62 |
| bus | 63,38 | 43,41 |
| motor | 37,26 | 14,25 |
| others | 0,0 | 0,0 |

Comparativa del zoo VisDrone-DET de DetectionBench declarada por el autor (misma receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1280 px y RF-DETR a 640 px; NMS no incluido para YOLOv8, YOLOv9, YOLO11 y YOLO26):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | – |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | – |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,3 |
| **RF-DETR Small** | **39,13** | **21,68** | **64,38** | **49,47** | **2,36** |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

## Requisitos de hardware

- No se ha publicado una estimacion de VRAM en la informacion disponible. Con 32,1 M de parametros y pesos en el repositorio (0,4 GB en total), el modelo es ligero para inferencia, pero no se ofrece una cifra de VRAM concreta.
- GPU de referencia del autor: RTX 4070 SUPER, con latencia de 2,36 ms por imagen en TensorRT bf16 a batch 1 (423 FPS) y solo red, sin NMS.
- Al ser un modelo de 32,1 M de parametros, es razonable esperar que quepa en GPUs de consumo, pero la informacion disponible no detalla pruebas en otras tarjetas (A100, H100, RTX 4090, etc.). No se inventan cifras.
- Opciones de despliegue documentadas: libreria `rfdetr` en Python (`rfdetr.RFDETRSmall(pretrain_weights=weights, resolution=640)`) y TensorRT bf16 para la inferencia de baja latencia. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Throughput estimado: 423 FPS a batch 1 segun la medicion del autor en TensorRT bf16 sobre RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia |
|---|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 39,13 | 21,68 | 2,36 | 32,1 M | Apache 2.0 (con caveat de dataset) |
| RF-DETR Medium | 39,62 | 21,99 | 2,42 | No disponible | No disponible |
| RF-DETR Nano | 37,92 | 20,88 | 2,31 | No disponible | No disponible |
| YOLO11s | 43,64 | 25,88 | 2,49 | No disponible | No disponible |
| YOLOv8s | 43,47 | 25,77 | 2,53 | No disponible | No disponible |
| YOLO26n | 39,9 | 22,95 | 1,32 | No disponible | No disponible |

Observaciones a partir de la tabla del autor: RF-DETR Small supera en precision a todos los YOLO listados (64,38 % frente a 50–60 %), aunque queda por debajo en mAP@50 y mAP@50-95 frente a YOLO11s y YOLOv8s. La latencia de RF-DETR Small (2,36 ms) es similar a la de YOLO11s (2,49 ms) y YOLOv8s (2,53 ms), y su ventaja operativa es evitar NMS. Frente a RF-DETR Medium y Nano, el Small queda ligeramente por debajo de Medium en mAP@50 (39,13 frente a 39,62) y por encima de Nano (37,92).

## Limitaciones y advertencias

- Sesgo de clase grave: `car` (42,21 %) y `pedestrian` (23,12 %) dominan el entrenamiento, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras. Las clases minoritarias tienen rendimiento bajo (mAP@50 de 18,09 % en `bicycle`, 22,85 % en `awning-tricycle`, 26,06 % en `tricycle`).
- La clase `others` no tiene instancias anotadas en el conjunto de entrenamiento y su mAP es siempre 0,0; es efectivamente inutilizable.
- Riesgo de falsos negativos y alucinaciones de deteccion en objetos muy pequenos: el 69 % de las cajas anotadas cubre menos del 0,1 % del area de la imagen, y el recall global es del 49,47 %.
- Limitacion de licencia para uso comercial: aunque el repositorio del modelo declara Apache 2.0, los autores originales de VisDrone licencian el conjunto de datos bajo CC BY-NC-SA 3.0 (solo investigacion no comercial). Segun el propio autor, esta restriccion se traslada a cualquier modelo entrenado sobre el. Verificar antes de cualquier despliegue comercial.
- La evaluacion proviene de una unica receta y un unico protocolo (DetectionBench, test split de VisDrone-DET) y los valores declarados no estan verificados (`verified: false`); no hay resultados publicados en otros conjuntos de imagenes aereas.
- La latencia medida corresponde a TensorRT bf16 en una RTX 4070 SUPER a batch 1, solo red; no incluye preprocesado ni postprocesado y puede variar en otros entornos.
- No se han publicado datos sobre sesgos geograficos o demograficos del modelo fuera de la composicion del dataset VisDrone; el uso fuera de escenas aereas urbanas de dron no esta validado.
- No es un modelo de lenguaje: no soporta instrucciones en texto, tool calling, sistemas agenticos ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-small
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Articulo RF-DETR: https://arxiv.org/abs/2511.09554
- Articulo DETR: https://arxiv.org/abs/1804.07437
- Articulo DINOv2: https://arxiv.org/abs/2304.07193
- Articulo VisDrone (Vision meets drones): https://arxiv.org/abs/1804.07437
