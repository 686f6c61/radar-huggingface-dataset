# dronefreak/uavdt-yolo11m

## Resumen

uavdt-yolo11m es un detector de objetos YOLO11m afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas capturadas desde drones en entornos de trafico urbano. El modelo parte de los pesos preentrenados de Ultralytics YOLO11 y se ha reentrenado especificamente para detectar vehiculos (coches, camiones, autobuses) en tomas aereas de vigilancia de trafico, una tarea con desafios propios: objetos de muy pocos pixeles, oclusiones frecuentes, cambios de escala extremos y movimiento de camara.

El trabajo se enmarca en DetectionBench, un framework del mismo autor que persigue comparar detectores modernos bajo recetas de entrenamiento y metricas de evaluacion identicas, de modo que las diferencias de rendimiento reflejen el modelo y no el pipeline. El checkpoint tiene 20.101.273 parametros (unos 20,1 M) y consume 68,5 GFLOPs a 640 px, lo que lo situa en la gama media de la familia YOLO11 y lo hace apto para inferencia en tiempo real sobre hardware modesto.

Es relevante ahora porque ofrece un punto de referencia reproducible y abierto (licencia AGPL-3.0) para deteccion de vehiculos en imagenes de dron, un nicho donde escasean los checkpoints publicos con evaluacion honesta y comparable. Sus resultados en el split de test de UAVDT (mAP@50 de 30,47 %) son moderados y deben interpretarse en el contexto del zoo de modelos del propio autor, donde varios detectores superan claramente esta cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de una etapa, familia YOLO11 (Ultralytics), cabeza de deteccion densa con asignacion dinamica de etiquetas |
| Parametros totales | 20.101.273 (20,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo Ultralytics es exportable a FP16, INT8 y TensorRT mediante las herramientas de la libreria |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repositorio; checkpoint `best.pt` (PyTorch) para uso con Ultralytics |
| Entrada | imagenes RGB, resolucion de entrenamiento/evaluacion 640 px |
| Coste computacional | 68,5 GFLOPs a 640 px |
| Tarea | object-detection (deteccion de vehiculos en imagenes aereas) |
| Dataset de evaluacion | UAVDT, split de test |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del detector YOLO11m de Ultralytics, una arquitectura CNN de una sola etapa con backbone y neck convolucionales y una cabeza de deteccion que predice cajas y clases de forma densa. YOLO11 introduce mejoras respecto a versiones anteriores en el bloque de atencion y en la eficiencia del backbone, aunque la model card no detalla la configuracion exacta de capas ni los hiperparametros empleados. El checkpoint conserva la estructura del modelo base y solo se reentrenan los pesos sobre el nuevo dominio.

El entrenamiento se realizo sobre el dataset UAVDT alojado en el Hub (dronefreak/UAVDT) y forma parte de DetectionBench, cuyo objetivo es aplicar una receta de entrenamiento y una pipeline de evaluacion comunes (`detectionbench-evaluate`) a todos los detectores comparados. La model card no especifica el numero de imagenes de entrenamiento, el numero de epocas, el esquema de augmentacion ni si se emplearon tecnicas como mosaic, mixup o copy-paste, habituales en el entrenamiento de YOLO. Tampoco se documenta el uso de destilacion ni de ajuste fino con datos adicionales. La evaluacion se declara sobre el split de test de UAVDT con la pipeline estandar del proyecto.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), orientada a vehiculos en escenas de trafico urbano.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por clase, explotables para conteo, seguimiento y analisis de flujo vehicular.
- Deteccion de objetos pequenos: el dominio UAVDT se caracteriza por vehiculos de pocos pixeles, y el modelo esta afinado especificamente para ese regimen de escala.
- Inferencia en tiempo real gracias a su tamano contenido (20,1 M de parametros, 68,5 GFLOPs a 640 px).
- Integracion nativa con la libreria Ultralytics: prediccion, validacion, exportacion y despliegue mediante una API Python sencilla.
- Exportacion a formatos de despliegue habituales (ONNX, TensorRT, OpenVINO, CoreML) a traves de las utilidades de Ultralytics, aunque la model card no lista los formatos verificados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia de trafico con drones: el modelo detecta vehiculos en tomas aereas y permite estimar densidad y ocupacion de vias; su entrenamiento especifico en UAVDT lo hace adecuado para escenas con camara en movimiento y objetos pequenos.
- Conteo y analisis de flujo vehicular: combinado con un tracker (por ejemplo, ByteTrack o BoT-SORT, ambos disponibles en Ultralytics), las detecciones por fotograma permiten calcular trayectorias y velocidades aproximadas en secuencias de video aereo.
- Monitorizacion de aparcamientos e infraestructuras: al detectar vehiculos en imagenes cenitales, puede alimentar sistemas de ocupacion en parkings o zonas de carga y descarga, con inferencia en tiempo real sobre GPU de gama media.
- Procesamiento por lotes de archivos historicos de video aereo: la API de Ultralytics permite ejecutar el modelo sobre directorios completos de imagenes o videos para extraer estadisticas agregadas de trafico.
- Prototipado e investigacion en deteccion de objetos pequenos: sirve como linea base reproducible dentro de DetectionBench para comparar nuevas tecnicas de aumento de datos o arquitecturas bajo una misma receta.
- Despliegue en el borde (edge) en estaciones terrestres o drones con GPU integrada: con 20,1 M de parametros y 68,5 GFLOPs, es viable en placas como Jetson Orin tras exportar a TensorRT o FP16, aunque la latencia concreta no se documenta.
- Sistemas de alerta temprana en carretera: la deteccion de vehiculos en imagenes de dron puede integrarse en pipelines de analisis de incidentes, siempre que se valide el rendimiento en el escenario concreto dada la precision moderada del checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 30,47 |
| mAP@50-95 | 17,71 |
| Precision | 37,70 |
| Recall | 37,01 |
| F1 | 37,35 |
| Parametros | 20,1 M |
| FLOPs | 68,5 B (a 640 px) |

Comparativa dentro del zoo UAVDT del propio autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m (este modelo) | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos a 640 px, dado el tamano del checkpoint (20,1 M de parametros, repositorio de 0,1 GB); en FP16 el consumo se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en tiempo real; para entrenamiento o fine-tuning se recomienda una RTX 3090/4090 o superior, y para lotes grandes en servidor una A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU recientes con suficiente memoria compartida.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportacion a ONNX Runtime, TensorRT, OpenVINO, CoreML y TFLite mediante `model.export()`; tambien es posible servir el modelo con TorchServe o integrarlo en pipelines propios. La model card solo documenta el uso via `ultralytics` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 68,5 GFLOPs a 640 px, en una RTX 4090 se espera un throughput del orden de centenares de imagenes por segundo, pero se trata de una estimacion no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolo11m (este modelo) | 20,1 M | 30,47 | 17,71 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11x (UAVDT, mismo autor) | no disponible en la informacion | 31,05 | 18,31 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8m (UAVDT, mismo autor) | no disponible en la informacion | 31,42 | 18,80 | AGPL-3.0 | Hugging Face (dronefreak) |
| RF-DETR Medium (UAVDT, mismo autor) | no disponible en la informacion | 33,28 | 20,54 | no disponible en la informacion | Hugging Face (dronefreak) |
| YOLO26m (UAVDT, mismo autor) | no disponible en la informacion | 33,43 | 19,56 | no disponible en la informacion | Hugging Face (dronefreak) |

Dentro de la misma familia y receta, YOLO11x y YOLOv8m superan a este checkpoint en mAP@50 con diferencias de 0,6 a 1 punto. Los detectores basados en transformer (RF-DETR) y la generacion YOLO26 lideran la tabla, con precision y recall notablemente superiores en el caso de RF-DETR.

## Limitaciones y advertencias

- Rendimiento moderado: un mAP@50 de 30,47 % y un recall de 37,01 % implican una tasa alta de falsos negativos; no es adecuado para aplicaciones criticas sin validacion adicional en el dominio objetivo.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT, con condiciones de iluminacion, altitud, camara y tipo de vehiculo especificas; el rendimiento puede degradarse en otras geografias, sensores o escenarios (nocturno, niebla, zonas rurales).
- Riesgo de alucinacion en sentido amplio: como todo detector, puede producir falsos positivos con alta confianza en texturas o patrones que se parezcan a vehiculos, especialmente en imagenes aereas con ruido.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el codigo fuente derivado bajo la misma licencia; para productos propietarios seria necesario negociar una licencia comercial con Ultralytics o sustituir el modelo.
- Ausencia de documentacion de entrenamiento: no se detallan hiperparametros, numero de epocas, composicion exacta del dataset ni esquema de augmentacion, lo que dificulta la reproducibilidad estricta.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`; no hay evaluacion independiente publicada.
- Modelo de vision sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni razonamiento; cualquier caso de uso conversacional requiere combinarlo con otro modelo.
- Fecha de creacion inusual en los metadatos (2026) y bajo numero de descargas (44) y likes (0): senales de un checkpoint poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base YOLO11 de Ultralytics: https://huggingface.co/Ultralytics/YOLO11
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper de YOLO11 / YOLOv11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Documentacion de Ultralytics: https://docs.ultralytics.com
