# keio-csg/BasketLiDAR

## Resumen

BasketLiDAR es un conjunto de pesos preentrenados para deteccion de jugadores de baloncesto profesional, desarrollado por el grupo Keio-CSG de la Universidad de Keio. Acompana al dataset homonimo BasketLiDAR, presentado como el primer dataset multimodal LiDAR-camara para seguimiento multiobjeto (MOT) en baloncesto profesional, publicado en el workshop ACM MMSports '25. No se trata de un modelo de lenguaje, sino de un conjunto de detectores de objetos basados en la familia Ultralytics YOLO (YOLOv8m y YOLO11m) especializados en detectar jugadores sobre vistas BEV (bird's-eye view) generadas a partir de nubes de puntos LiDAR y sobre imagenes RGB de camaras de 4K.

El repositorio incluye cinco checkpoints: dos detectores sobre BEV LiDAR (uno entrenado sobre el split near-end, que es el recomendado por defecto, y otro sobre el split completo) y tres detectores sobre las tres camaras RGB del pabellon. Los pesos se distribuyen en formato `.pt` nativo de Ultralytics, con tamanos de 39-50 MB por checkpoint, y se cargan directamente con la libreria `ultralytics`. El objetivo del proyecto es facilitar la investigacion en analitica deportiva, en concreto en el seguimiento de jugadores en escenarios con oclusiones severas, donde la fusion LiDAR-camara supera a los pipelines puramente RGB.

La relevancia actual del proyecto radica en que demuestra que la deteccion sobre BEV LiDAR, y especialmente la fusion LiDAR+RGB, mejora de forma sustancial las metricas de tracking (IDF1 de 94,0 frente a 70,6 del pipeline RGB-only) en un entorno deportivo real y denso. Los pesos se publican bajo licencia AGPL-3.0, coherente con los pesos originales de Ultralytics de los que derivan, y estan pensados para uso no comercial de investigacion y educacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores YOLOv8m (BEV LiDAR) y YOLO11m (camaras RGB), familia Ultralytics |
| Parametros totales | No disponible (no se especifica el conteo de parametros en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos `.pt` sin cuantizar) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); codigo MIT; dataset solo para investigacion no comercial |
| Formato de pesos | `.pt` (PyTorch nativo de Ultralytics) |
| Modalidades de entrada | BEV LiDAR (imagenes generadas) y RGB (camaras 4K) |
| Resolucion de entrenamiento | 640 px (`imgsz=640`) |
| Numero de checkpoints | 5 (2 BEV LiDAR + 3 camaras RGB) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El proyecto no entrena una arquitectura nueva, sino que hace fine-tuning de detectores de la familia Ultralytics: YOLOv8m para las vistas BEV generadas a partir de LiDAR y YOLO11m para las tres camaras RGB de 4K. Los detectores BEV se entrenaron durante 50 epocas en el caso near-end y 75 epocas en el split completo, mientras que los detectores de camara se entrenaron durante 100 epocas, todos a 640 px de resolucion. Las nubes de puntos LiDAR se proyectan a una representacion BEV en forma de imagen, lo que permite reutilizar directamente la pila de deteccion de YOLO sin modificar el backbone.

El pipeline completo de seguimiento combina deteccion por modalidad con un paso de fusion posterior (CamFusion) que emplea, ademas de los pesos aqui publicados, un checkpoint de re-identificacion estandar de terceros (`market_bot_R50-ibn.pth`, ResNet-50-IBN preentrenado en Market-1501) procedente de fast-reid, que no se rehostea en este repositorio. El tracking se apoya en ByteTrack en el pipeline RGB y en deteccion+tracking sobre BEV en el pipeline LiDAR. No se documentan en la model card detalles sobre composicion exacta del dataset de entrenamiento, numero de imagenes ni tecnicas de aumento de datos.

## Capacidades

- Deteccion de jugadores de baloncesto sobre imagenes BEV derivadas de nubes de puntos LiDAR.
- Deteccion de jugadores sobre imagenes RGB de camaras de 4K (tres puntos de vista distintos del pabellon).
- Seguimiento multiobjeto (MOT) cuando se combina con ByteTrack u otros trackers.
- Fusion multimodal LiDAR+RGB mediante el notebook CamFusion para mejorar la consistencia de identidades.
- Re-identificacion de jugadores apoyada en un modelo externo de fast-reid (no incluido en el repo).
- Inferencia directa con la libreria `ultralytics` mediante `YOLO(weights_path).predict(...)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision para deteccion de objetos.

## Casos de uso

- Analitica deportiva en directo: los detectores BEV LiDAR permiten seguir a los jugadores con IDF1 de 90,9 en secuencias de 172 fotogramas con 10 jugadores activos, lo que resulta adecuado para generar estadisticas de posicionamiento en tiempo real en pabellones con iluminacion variable u oclusiones.
- Seguimiento con oclusiones severas: al operar sobre BEV LiDAR, el detector near-end alcanza un mAP@50-95 de 72,0, lo que lo hace idoneo para escenarios donde las camaras RGB pierden jugadores detras de otros.
- Fusion multimodal para identidad estable: combinando LiDAR+RGB con CamFusion se reduce el numero de cambios de identidad (IDSW) a 15 y se obtienen 12 track IDs frente a los 10 reales, lo que sirve para construir sistemas de re-identificacion de jugadores a lo largo de un partido.
- Investigacion en MOT multimodal: los cinco checkpoints y el codigo de baselines permiten reproducir y comparar pipelines RGB-only, LiDAR-only y fusion, util para publicaciones academicas en vision por computador deportiva.
- Etiquetado asistido de datos: los detectores de camara con mAP@50-95 de hasta 86,7 (camara 2) pueden emplearse para preanotar fotogramas de nuevos partidos y acelerar la creacion de datasets.
- Prototipos de arbitraje o analisis tactico: la deteccion sobre BEV facilita el calculo de posiciones y trayectorias en coordenadas de cancha, util para herramientas de analisis tactico o de apoyo arbitral en entornos de investigacion.
- Educacion y docencia: al ser pesos pequenos (39-50 MB) y cargarse con `ultralytics`, son adecuados para practicas de deteccion y tracking en cursos de vision por computador.

## Benchmarks y rendimiento

Metricas de validacion de los checkpoints publicados en la model card:

| Checkpoint | Modalidad | Backbone | Epocas | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---:|---:|---:|---:|---:|
| `lidar_bev/yolov8m_lidar_bev_near.pt` | LiDAR BEV near-end | YOLOv8m | 50 | 95,9% | 98,2% | 98,9% | 72,0% |
| `lidar_bev/yolov8m_lidar_bev_all.pt` | LiDAR BEV split completo | YOLOv8m | 75 | 89,4% | 89,4% | 89,6% | 29,9% |
| `camera/yolo11m_camera1.pt` | RGB camara 1 | YOLO11m | 100 | 98,8% | 87,8% | 95,8% | 73,8% |
| `camera/yolo11m_camera2.pt` | RGB camara 2 | YOLO11m | 100 | 99,5% | 98,9% | 99,5% | 86,7% |
| `camera/yolo11m_camera3.pt` | RGB camara 3 | YOLO11m | 100 | 99,2% | 89,9% | 95,6% | 72,4% |

Benchmark de tracking sobre `day1_measurement3_scene_camera_frame_00754-01276` (172 fotogramas, 10 jugadores activos, solo inferencia, sin ground truth, reproducible con `baselines/eval_rgb_vs_lidar.py`):

| Pipeline | Recall | Precision | MOTA | IDF1 | IDSW | Track IDs (GT=10) |
|---|---:|---:|---:|---:|---:|---:|
| RGB-only (YOLO11 + ByteTrack + homografia 4 puntos) | 88,8% | 87,4% | 74,1% | 70,6% | 33 | 22 |
| LiDAR-only (deteccion BEV + tracking) | 96,5% | 95,3% | 90,8% | 90,9% | 16 | 14 |
| LiDAR + RGB fusion (CamFusion) | 96,5% | 95,3% | 90,9% | 94,0% | 15 | 12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; por el tamano de los pesos (39-50 MB) y la resolucion de 640 px, la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM para inferencia a 640 px; para entrenamiento o fine-tuning se recomienda una RTX 3090/4090 o superior.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), exportacion a ONNX/TensorRT/OpenVINO mediante las utilidades de Ultralytics, y descarga de pesos con `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo completo ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BasketLiDAR (este) | Deteccion YOLOv8m/YOLO11m especializada en baloncesto | No disponible | No aplica | mAP@50-95 hasta 86,7 (camara 2); IDF1 94,0 en fusion | AGPL-3.0 (pesos), MIT (codigo) | Hugging Face |
| YOLO11m generico (Ultralytics) | Deteccion de objetos COCO | No disponible en la informacion | No aplica | No comparable directamente (clases COCO) | AGPL-3.0 | Ultralytics |
| YOLOv8m generico (Ultralytics) | Deteccion de objetos COCO | No disponible en la informacion | No aplica | No comparable directamente (clases COCO) | AGPL-3.0 | Ultralytics |
| Detectores deportivos RGB-only de la literatura | Deteccion de jugadores | No disponible | No aplica | IDF1 70,6 en el benchmark del paper | Variable | No disponible |

La comparativa con detectores genericos no es directa porque BasketLiDAR esta especializado en una unica clase (jugador) y en dominios concretos (BEV LiDAR y camaras de un pabellon especifico); los modelos genericos de Ultralytics se entrenan sobre COCO con 80 clases.

## Limitaciones y advertencias

- Modelo de vision especializado: no es un modelo de lenguaje y no ofrece generacion de texto, razonamiento, codigo ni capacidades multilingues.
- Dominio muy restringido: entrenado sobre un unico pabellon, un conjunto limitado de camaras y una unica clase (jugador); la generalizacion a otros recintos, camaras o deportes no esta garantizada.
- El checkpoint BEV sobre el split completo muestra un mAP@50-95 de solo 29,9%, muy inferior al near-end (72,0%), lo que indica una degradacion importante fuera del split recomendado.
- Riesgo de falsos positivos y cambios de identidad: incluso el mejor pipeline de fusion mantiene 12 track IDs frente a los 10 reales y 15 IDSW.
- El benchmark de tracking se realizo sin ground truth, por lo que las metricas son de inferencia y no de evaluacion supervisada completa.
- Requiere un checkpoint externo de re-identificacion (`market_bot_R50-ibn.pth` de fast-reid) para el pipeline CamFusion, que no se incluye en el repositorio.
- Licencia AGPL-3.0 en los pesos: restringe el uso comercial y obliga a compartir el codigo derivado bajo la misma licencia; el dataset solo se ofrece para investigacion no comercial bajo solicitud.
- El codigo se publica bajo MIT, pero los pesos derivan de Ultralytics y heredan sus terminos.
- No se documentan sesgos demograficos ni evaluaciones de equidad; al ser un detector de personas, podria presentar sesgos segun complexion, indumentaria o iluminacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keio-csg/BasketLiDAR
- Dataset en Hugging Face: https://huggingface.co/datasets/keio-csg/BasketLiDAR
- Pagina del proyecto: https://keio-csg.github.io/BasketLiDAR/
- Paper (DOI): https://doi.org/10.1145/3728423.3759401
- Paper (arXiv): https://arxiv.org/abs/2508.15299
- Codigo y baselines (GitHub): https://github.com/Keio-CSG/BasketLiDAR
- Checkpoint de re-identificacion externo (fast-reid): https://github.com/JDAI-CV/fast-reid
