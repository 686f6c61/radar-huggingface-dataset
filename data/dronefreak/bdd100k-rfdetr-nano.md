# dronefreak/bdd100k-rfdetr-nano

## Resumen

RF-DETR Nano Finetuned on BDD100K es un modelo de deteccion de objetos 2D para escenas de conduccion, publicado por el usuario dronefreak en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base Roboflow/rf-detr-nano sobre el conjunto de datos BDD100K, un benchmark de conduccion autonoma con imagenes de carretera de 1280x720 píxeles anotadas con diez clases de trafico.

El modelo resuelve el problema de deteccion de peatones, ciclistas, vehiculos, semaforos y senales de trafico en condiciones reales de conduccion, incluyendo variabilidad de clima, hora del dia y escenas. Es relevante porque ofrece una alternativa ligera (30,5 M de parametros, 2,10 ms de latencia en TensorRT bf16 sobre una RTX 4070 SUPER) con precision y recall competitivos frente a la familia YOLO en el mismo tamano, y porque todo el proceso de entrenamiento y evaluacion esta reproducido en el proyecto DetectionBench del autor.

El modelo pertenece a la familia RF-DETR (Real-time Detection Transformer), un detector basado en transformer con arquitectura DETR, entrenado a resolucion 576 px. El repo ocupa 0,3 GB y el unico artefacto de pesos es un checkpoint en PyTorch (`checkpoint_best_total.pth`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector basado en transformer, familia DETR) |
| Parametros totales | 30,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 576 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); el repo declara tambien la tag `safetensors` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Roboflow/rf-detr-nano, un detector de la familia RF-DETR que emplea una arquitectura de transformer (DETR) para deteccion de objetos en tiempo real. A diferencia de los detectores YOLO clasicos, no requiere NMS (supresion de no maximos) en la fase de inferencia, segun indica el autor. El modelo base tiene 30,5 M de parametros y se entrena a una resolucion de 576 px.

El ajuste fino se realizo con el receta de DetectionBench sobre BDD100K: 30 epocas, paciencia de early stopping de 8, batch de 16, resolucion 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto de datos usa el split oficial de validacion de BDD100K (10.000 imagenes) como conjunto de test, y una porcion del 15% del split oficial de entrenamiento, seleccionada con semilla, como validacion. Las etiquetas corresponden a la version de anotaciones de 2018 de BDD100K. No se informa de uso de RLHF/DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion con diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Deteccion en tiempo real: 2,10 ms por imagen (476 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red (sin NMS).
- Funciona a resolucion 576 px, con precision variable segun la resolucion de entrada para objetos pequenos.
- Salida de detecciones con umbral de confianza configurable (`model.predict("image.jpg", threshold=0.25)`).
- Integracion directa con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- Capacidades multilingues: no disponible (modelo de vision sin componente de lenguaje).
- Tool calling, agentes, razonamiento multi-paso: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Deteccion de vehiculos en sistemas ADAS embarcados: con 30,5 M de parametros y 2,10 ms de latencia en TensorRT bf16, el modelo cabe en placas embarcadas con GPU moderada y permite procesar flujo de video a mas de 400 FPS, adecuado para alertas de colision o control de crucero adaptativo.
- Analisis de trafico urbano a partir de grabaciones: el modelo detecta coches, camiones, autobuses y motos en imagenes de 1280x720, lo que permite contar flujos vehiculares y estimar densidad de trafico en estudios de movilidad.
- Deteccion de peatones y ciclistas para sistemas de vision de vehiculos: las clases person, rider y bike permiten construir alertas de proximidad en entornos urbanos, con la salvedad de la precision en objetos pequenos segun resolucion.
- Monitorizacion de senales y semaforos: las clases traffic light y traffic sign permiten inventariar senalizacion en mapas digitales o detectar semaforos en sistemas de asistencia a la conduccion, aunque con precision limitada por el tamano de los objetos (medianas de 16 px y 21 px a resolucion nativa).
- Benchmark y comparacion de detectores: el modelo sirve como referencia reproducible (receta DetectionBench, semilla 42) para comparar familias YOLO y RF-DETR sobre BDD100K en tareas de investigacion.
- Prototipado rapido de pipelines de deteccion en Python: la API `rfdetr.RFDETRNano(pretrain_weights=...)` y el umbral de confianza configurable facilitan integrar el modelo en notebooks y scripts de validacion con muy poco codigo.
- Extraccion de caracteristicas para analitica de escenas de conduccion: las detecciones por clase y sus cajas permiten alimentar sistemas de conteo, clasificacion de escenas o generacion de datasets sinteticos etiquetados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, split test):

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 56,9 |
| mAP@50-95 (test split) | 31,58 |
| Precision (test split) | 80,68 |
| Recall (test split) | 64,78 |

Comparativa del zoo BDD100K de DetectionBench (todos los modelos con la misma receta, split test, 576 px para RF-DETR y 960 px para YOLO; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| **RF-DETR Nano** | **56,90** | **31,58** | **80,68** | **64,78** | **2,10** |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase de RF-DETR Nano:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,50 | 29,93 |
| rider | 49,23 | 25,13 |
| car | 78,84 | 46,87 |
| truck | 66,70 | 47,33 |
| bus | 67,21 | 50,21 |
| train | 5,43 | 3,79 |
| motor | 52,81 | 26,78 |
| bike | 52,34 | 25,74 |
| traffic light | 64,87 | 23,88 |
| traffic sign | 70,08 | 36,18 |

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica la VRAM; con 30,5 M de parametros en bf16 el checkpoint ronda decenas de MB, y el repo completo ocupa 0,3 GB, pero no se confirma la VRAM de inferencia.
- GPU recomendadas: el autor mide latencia sobre una RTX 4070 SUPER (TensorRT bf16, batch 1); no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun la medicion de 2,10 ms en RTX 4070 SUPER (476 FPS) con TensorRT bf16; no hay datos para GPUs de menor gama.
- Opciones de despliegue: la libreria `rfdetr` en PyTorch (usada en el quick start) y TensorRT bf16 (usada para la medicion de latencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: 2,10 ms por imagen en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; el propio autor indica que la precision se midio en PyTorch, no en el motor bf16.
- Nota: la comparativa de latencias del zoo usa resolucion 960 px para YOLO y 576 px para RF-DETR, y no incluye NMS en los YOLO, por lo que la comparativa de latencia no es simetrica.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| RF-DETR Nano | 30,5 M | 576 px | 56,90 | 31,58 | 2,10 | apache-2.0 | Hugging Face (dronefreak/bdd100k-rfdetr-nano) |
| YOLO26s | no disponible | 960 px | 58,76 | 33,86 | 1,73 | no disponible | no disponible |
| YOLO11s | no disponible | 960 px | 57,63 | 33,10 | 1,61 | no disponible | no disponible |
| YOLOv8n | no disponible | 960 px | 51,67 | 29,09 | 0,77 | no disponible | no disponible |

Nota: los parametros y licencias de los modelos YOLO de la comparativa no estan disponibles en la informacion proporcionada. La comparativa procede del zoo del autor (misma receta DetectionBench, split test) y no equilibra resolucion ni NMS.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de BDD100K: el autor indica que el split `test` aqui es en realidad la validacion oficial (10.000 imagenes), con un 15% del entrenamiento oficial reservado para validacion.
- Desequilibrio severo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y especialmente `train` (unos 150 cajas en todo el dataset) son raros. El rendimiento en `train` (mAP@50 de 5,43) es practicamente ruido.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma 1280x720; semaforos y senales son las clases mas dificiles (medianas de aproximadamente 16 px y 21 px a resolucion nativa), por lo que la puntuacion depende fuertemente de la resolucion de entrada.
- Solo etiquetas de deteccion: las anotaciones de marcas viales y areas conducibles de BDD100K se descartan; el modelo cubre unicamente deteccion de objetos 2D.
- Condiciones no desglosadas: las imagenes abarcan clima, hora del dia y escenas variadas, pero las metricas agregadas no se desglosan, y la generalizacion fuera de escenas estadounidenses (las que cubre BDD100K) no esta probada.
- Licencia del dataset: el modelo declara apache-2.0, pero BDD100K tiene su propia licencia que solo permite redistribucion con fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado del Office of Technology Licensing de UC Berkeley. Precaución en produccion comercial.
- Version de etiquetas de 2018: las anotaciones espejadas corresponden a la version original de 2018 de BDD100K (coincidente con el ano de copyright de la licencia), obtenidas a traves de un espejo de Kaggle de dos saltos.
- Precision medida en PyTorch, no en el motor TensorRT bf16 usado para medir la latencia.
- No se ha medido NMS en los YOLO de la comparativa ni se equipara la resolucion (576 px frente a 960 px), lo que sesga la comparacion de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano
- Dataset BDD100K (dronefreak): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Articulo arXiv 2511.09554 (referencia de la model card): https://arxiv.org/abs/2511.09554
- Articulo arXiv 2304.07193 (referencia de la model card): https://arxiv.org/abs/2304.07193
- Poster de demo: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano/resolve/main/assets/demo_banner_poster.jpg
- Video de demo: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano/resolve/main/assets/demo_banner.mp4
