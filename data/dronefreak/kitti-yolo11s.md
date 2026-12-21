# dronefreak/kitti-yolo11s

## Resumen

`dronefreak/kitti-yolo11s` es un modelo de deteccion de objetos derivado de YOLO11s (Ultralytics) y ajustado sobre el conjunto de datos KITTI para deteccion en escenas de calle orientada a conduccion autonoma y sistemas ADAS. Lo publica el usuario `dronefreak` como parte de un zoo de modelos KITTI entrenados y evaluados con una receta comun (DetectionBench), lo que permite comparar familias YOLO bajo las mismas condiciones.

El modelo tiene 9,46 millones de parametros y consume 86,8 GFLOPs a 1280 px de resolucion de entrada. Se distribuye en formato PyTorch (`best.pt`) con pesos en safetensors, y se usa mediante la libreria `ultralytics`. Detecta 8 clases de KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.

Su relevancia practica radica en que ofrece una linea base ligera y reproducible para deteccion en escenas viales reales, con resultados declarados sobre el split de validacion de KITTI (mAP@50 de 42,0 % y mAP@50-95 de 25,1 %). La licencia AGPL-3.0 del codigo de Ultralytics y la licencia CC BY-NC-SA 3.0 de KITTI condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, familia YOLO de Ultralytics) |
| Parametros totales | 9.460.872 (9,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador); resolucion de entrada de entrenamiento/evaluacion: 1280 px |
| Tipos de cuantizacion | no disponible (pesos publicados en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (codigo y pesos); el dataset KITTI es CC BY-NC-SA 3.0 |
| Formato de pesos | PyTorch (`best.pt`), con metadatos safetensors en el Hub |
| Coste computacional | 86,8 GFLOPs a 1280 px |
| Clases detectadas | 8: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una etapa basado en una red troncal y cuello de tipo CNN con modulos de atencion y agregacion multi-escala, que produce predicciones de cajas y clases en una sola pasada. El modelo parte de los pesos preentrenados de `Ultralytics/YOLO11` y se ajusta mediante fine-tuning sobre el dataset `dronefreak/KITTI`.

El entrenamiento se realizo durante 100 epocas con parada temprana en la epoca 39 (paciencia 20), batch automatico, resolucion de 1280 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. La evaluacion se hace con la funcion `val` de Ultralytics (confianza 0,001, IoU 0,7) sobre el split de validacion de KITTI (3.769 imagenes), siguiendo el split estandar de la literatura (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion. No se usa el conjunto de test oficial porque KITTI no publica etiquetas de ground truth para el.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle (8 clases de KITTI).
- Localizacion con cajas delimitadoras y clasificacion por clase.
- Inferencia sobre imagenes individuales y secuencias de video (el banner de demostracion usa secuencias de tracking de KITTI).
- Integracion directa con la API de `ultralytics` (`model.predict`) y con `huggingface_hub` para descarga de pesos.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.
- No se documentan modos especiales (thinking, vision-lenguaje, audio).

## Casos de uso

- Deteccion de vehiculos en imagenes de trafico: el modelo localiza coches, furgonetas y camiones en escenas viales; su clase Car alcanza 91,53 % de mAP@50, lo que lo hace adecuado para conteo y seguimiento de trafico en camaras fijas.
- Asistencia a la conduccion (ADAS) en prototipos: deteccion de peatones y ciclistas con mAP@50 de 62,53 % y 56,87 % respectivamente, util para sistemas de aviso de colision en entornos de investigacion.
- Analisis de secuencias de video vial: al ser un detector ligero (9,5 M de parametros), puede ejecutarse por fotograma en pipelines de video para extraer trayectorias de objetos en escenas de calle.
- Linea base reproducible para investigacion: el zoo de DetectionBench permite comparar YOLO11s con YOLOv8, YOLOv9 y YOLO26 bajo la misma receta y split, sirviendo como referencia en experimentos de deteccion.
- Educacion y prototipado con Ultralytics: la API de una linea (`YOLO(...).predict(...)`) facilita demos y pruebas de concepto en cursos y talleres de vision por computador.
- Evaluacion de tecnicas de aumento de resolucion: dado el aspect ratio inusual de KITTI (~1242x375), el modelo sirve para estudiar el efecto de resoluciones de entrada (1280 px) en deteccion de objetos pequenos.
- Deteccion de clases minoritarias en estudios de desequilibrio: permite analizar el rendimiento en clases con pocas instancias (Person_sitting, Tram) y disenar estrategias de reequilibrado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI a 1280 px (Ultralytics `val`, confianza 0,001, IoU 0,7; precision y recall al mejor F1). No verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 42,0 % |
| mAP@50-95 | 25,1 % |
| Precision | 47,27 % |
| Recall | 43,71 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 91,53 | 68,26 |
| Cyclist | 56,87 | 31,82 |
| Misc | 6,56 | 2,94 |
| Pedestrian | 62,53 | 28,78 |
| Person_sitting | 17,85 | 6,69 |
| Tram | 33,88 | 18,22 |
| Truck | 28,75 | 18,63 |
| Van | 38,02 | 25,51 |

Comparativa dentro del zoo KITTI de DetectionBench (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| **YOLO11s** | **42,0** | **25,1** | **47,27** | **43,71** |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 9,5 M de parametros y 86,8 GFLOPs a 1280 px, la huella de memoria es reducida y cabe en GPUs de consumo, aunque no se documentan cifras concretas.
- GPU recomendadas: no se especifican; por tamano, es apto para GPUs de consumo tipo RTX 3060/4070/4090 y para GPUs de datacenter (A100, H100) en despliegues por lotes.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (9,5 M); no se dan modelos concretos verificados.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) con `model.predict`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo KITTI (misma receta y split de validacion):

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11s (este) | 9,5 M | 1280 px | 42,0 | 25,1 | AGPL-3.0 + KITTI CC BY-NC-SA | Hub (dronefreak) |
| YOLOv8s | no disponible | 1280 px | 41,99 | 25,2 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26n | no disponible | 1280 px | 42,54 | 25,43 | no disponible | Zoo DetectionBench |
| YOLOv9t | no disponible | 1280 px | 41,6 | 25,73 | no disponible | Zoo DetectionBench |

YOLO11s se situa en la zona media-alta del zoo en mAP@50, con un equilibrio entre precision (47,27 %) y recall (43,71 %); YOLO26n obtiene mayor mAP@50 con un modelo nominalmente mas pequeno, y YOLOv8s es practicamente equivalente en mAP.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: Car representa el 70,8 % de todas las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes; su mAP@50 de 17,85 % se mide sobre muy pocos ejemplos y debe interpretarse con cautela. Misc obtiene 6,56 %.
- Riesgo de falsos positivos y negativos: precision y recall rondan el 44-47 %, con mAP@50-95 de 25,1 %, lo que indica localizacion imprecisa y margen amplio de mejora.
- Aspect ratio inusual de KITTI (~1242x375, ~3,3:1): el relleno cuadrado desperdicia lienzo y reduce la resolucion efectiva; se compensa parcialmente con 1280 px de entrada.
- Dataset pequeno para la dificultad de la tarea: solo 3.712 imagenes de entrenamiento, por lo que las puntuaciones absolutas son inferiores a las de datasets mayores o tareas mas faciles.
- Sin test oficial: KITTI no publica etiquetas de ground truth para su test; todas las metricas son sobre el split de validacion, que tambien se usa para parada temprana, con posible optimismo en la estimacion.
- Restricciones de licencia: el codigo y pesos de Ultralytics estan bajo AGPL-3.0, y KITTI bajo CC BY-NC-SA 3.0 (no comercial, share-alike), lo que afecta a cualquier modelo entrenado con el dataset, no solo a las imagenes.
- El video de demostracion usa secuencias de tracking sin etiquetas y las cajas mostradas son predicciones sin verificar contra ground truth.
- No se documentan cuantizaciones ni exportaciones a formatos de despliegue alternativos, lo que limita opciones de optimizacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11s
- Dataset KITTI (dronefreak): https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Analisis arquitectonico de YOLOv11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
