# dronefreak/bdd100k-yolov10n

## Resumen

`dronefreak/bdd100k-yolov10n` es un modelo de deteccion de objetos YOLOv10n (la variante nano de la familia YOLOv10 de Ultralytics) ajustado especificamente sobre el conjunto de datos BDD100K, orientado a escenas de conduccion autonoma. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion implementada en su proyecto DetectionBench. El modelo resuelve la tarea de deteccion 2D de diez clases tipicas de trafico vial (persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico).

Con apenas 2,73 millones de parametros y 19,6 GFLOPs a 960 px, el modelo esta pensado para inferencia muy ligera en entornos con restricciones de computo (vehiculos embebidos, sistemas de vision en borde, prototipos academicos). Su relevancia radica en que ofrece una linea base reproducible y comparable frente a otras familias (YOLOv8, YOLO11, YOLO26, RF-DETR) evaluadas con la misma receta sobre el mismo split, lo que facilita decisiones tecnicas informadas.

El modelo reporta un mAP@50 de 51,95 % y un mAP@50-95 de 29,31 % sobre el split de test definido por el autor. La licencia del modelo es AGPL-3.0, pero los datos subyacentes (BDD100K) imponen restricciones adicionales de redistribucion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector single-stage, sin NMS, con emparejamiento dual) |
| Parametros totales | 2.731.068 (2,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; admite exportacion a ONNX/TensorRT via Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 (modelo); BDD100K con restricciones no comerciales |
| Formato de pesos | safetensors / PyTorch (`best.pt`) |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Entrada recomendada | 960 px |
| FLOPs | 19,6 GFLOPs @ 960 px |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

YOLOv10 es una familia de detectores single-stage propuesta en el articulo arXiv:2405.14458, que introduce dos innovaciones principales: el emparejamiento consistente dual (dual label assignment) que elimina la necesidad de supresion de no maximos (NMS) en inferencia, y un diseno de arquitectura con atencion espacial y clasificacion con doble rama que reduce la latencia. La variante `n` (nano) es la mas pequena de la familia, con 2,8 M de parametros y 19,6 GFLOPs a 960 px.

El ajuste fino se realizo sobre BDD100K usando la receta de DetectionBench: 50 epocas con paciencia de 10, batch automatico, resolucion de entrada 960 px, optimizador SGD con learning rate 0,01 y semilla fija 0. El modelo base fue `Ultralytics/YOLOv10`. La evaluacion se hizo con la utilidad `val` de Ultralytics usando confianza 0,001 e IoU 0,7, calculando precision y recall en el punto de mejor F1.

Es importante senalar que el split denominado `test` en esta evaluacion no es el test oficial del servidor de BDD100K (cuyas etiquetas no son publicas), sino el split de validacion oficial (10.000 imagenes) mas un 15 % reservado del train oficial. Esto significa que los numeros no son directamente comparables con la leaderboard oficial de BDD100K.

## Capacidades

- Deteccion de objetos 2D en escenas de conduccion: persona, rider (ciclista/motorista), coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Inferencia sin NMS gracias al diseno de YOLOv10 (emparejamiento dual).
- Deteccion a multiples resoluciones, con rendimiento optimo a 960 px.
- Exportacion a formatos de despliegue (ONNX, TensorRT, OpenVINO) mediante la libreria `ultralytics`.
- Integracion directa con el ecosistema Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente de vision por computador.
- No incluye anotaciones de lineas de carril ni areas transitables (solo deteccion 2D de objetos).

## Casos de uso

- **Percepcion en vehiculos autonomos o ADAS de bajo coste**: el modelo cabe en plataformas embebidas (Jetson Nano, Raspberry Pi con acelerador) gracias a sus 2,8 M de parametros y 19,6 GFLOPs, y detecta coches, peatones y senales a resolucion 960 px en tiempo real.
- **Prototipado academico de deteccion en escenas viales**: sirve como linea base reproducible frente a otros detectores del zoo de DetectionBench (YOLOv8, YOLO11, YOLO26, RF-DETR) con la misma receta y mismo split.
- **Analisis de trafico a partir de video de camaras fijas**: permite contar vehiculos, peatones y ciclistas en grabaciones de trafico urbano para estudios de movilidad o auditorias de seguridad vial.
- **Deteccion de senales y semaforos para sistemas de asistencia**: aunque con precision limitada por el tamano de los objetos (medianas de ~16 px para semaforos y ~21 px para senales), puede integrarse en pipelines que verifiquen el estado de semaforos o la presencia de senales en imagenes de alta resolucion.
- **Generacion de anotaciones preliminares (pre-labeling)**: el modelo puede usarse para auto-etiquetar imagenes nuevas de escenas de conduccion y acelerar el etiquetado humano en proyectos de vision.
- **Benchmarking de tecnicas de cuantizacion y despliegue**: al ser un modelo muy pequeno, es util para medir el impacto de cuantizacion (FP16, INT8) y exportacion a TensorRT/ONNX en latencia y precision.
- **Investigacion en deteccion sin NMS**: permite reproducir y comparar el comportamiento del emparejamiento dual de YOLOv10 frente a detectores clasicos con NMS en un dataset real de conduccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test descrito (BDD100K validacion oficial + 15 % del train, 960 px, Ultralytics `val` con conf 0,001 e IoU 0,7; precision y recall en mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 51,95 |
| mAP@50-95 (%) | 29,31 |
| Precision (%) | 71,58 |
| Recall (%) | 46,62 |
| Parametros | 2,8 M |
| FLOPs | 19,6 GFLOPs @ 960 px |

Comparativa dentro del zoo de DetectionBench (misma receta y mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| **YOLOv10n (este modelo)** | **51,95** | **29,31** | **71,58** | **46,62** |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,90 | 30,39 |
| rider | 42,03 | 21,44 |
| car | 79,34 | 49,14 |
| truck | 61,53 | 44,66 |
| bus | 60,44 | 46,56 |
| train | 0,00 | 0,00 |
| motor | 40,00 | 18,88 |
| bike | 43,25 | 21,60 |
| traffic light | 64,58 | 24,60 |
| traffic sign | 67,48 | 35,84 |

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 2,8 M de parametros, los pesos en FP32 ocupan aproximadamente 11 MB; en FP16, unos 5,5 MB. La VRAM real depende sobre todo de la resolucion de entrada (960 px) y del tamano de batch, pero incluso en GPU consumer cabe holgadamente con margen amplio.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar inferencia en tiempo real. Para despliegue en borde, Jetson Nano, Jetson Orin Nano, Coral o Raspberry Pi con acelerador son opciones viables.
- **Cabe en consumer GPU**: si, sin ninguna duda; tambien en hardware embebido.
- **Opciones de despliegue**: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO, TFLite y CoreML. No hay soporte nativo de vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- **Latencia y throughput**: no disponible en la informacion proporcionada. Dependera de la GPU y del backend; en GPUs consumer se espera un throughput elevado dado el reducido coste computacional (19,6 GFLOPs por imagen a 960 px).

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv10n (este modelo) | 2,8 M | 51,95 | 29,31 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8n | ~3,2 M | 51,67 | 29,09 | AGPL-3.0 | Ultralytics |
| YOLO11n | ~2,6 M | 51,63 | 29,06 | AGPL-3.0 | Ultralytics |
| YOLO26n | no disponible | 52,25 | 29,23 | no disponible | DetectionBench |
| YOLOv9t | no disponible | 52,04 | 29,46 | no disponible | DetectionBench |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | no disponible | DetectionBench |

Dentro de la categoria nano, YOLOv10n se situa en la parte media-alta del grupo, ligeramente por encima de YOLOv8n y YOLO11n en mAP@50, y por debajo de YOLO26n y YOLOv9t. RF-DETR Nano obtiene un mAP@50 y recall notablemente superiores, aunque su coste computacional y arquitectura (transformer) son distintos.

## Limitaciones y advertencias

- **Desequilibrio severo de clases**: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan el dataset, mientras que `rider` (0,4 %), `motor` (0,2 %) y `train` (~150 cajas en todo el dataset) son muy raras. La clase `train` obtiene 0,0 de mAP, y las metricas por clase en clases raras son cercanas al ruido estadistico.
- **Objetos pequenos**: la caja mediana cubre solo el 0,09 % del fotograma 1280x720, y los semaforos y senales tienen medianas de ~16 px y ~21 px a resolucion nativa. El rendimiento en estas clases depende criticamente de la resolucion de entrada.
- **Solo deteccion 2D**: no se incluyen anotaciones de lineas de carril ni areas transitables; el modelo no cubre tareas de segmentacion o prediccion de trayectorias.
- **Sin desglose por condiciones**: las imagenes abarcan distintas condiciones meteorologicas, horas del dia y escenarios, pero las metricas estan agregadas. La generalizacion fuera de escenas viales de EE. UU. (las que cubre BDD100K) no ha sido evaluada.
- **Riesgo de alucinacion / falsos positivos**: como todo detector, puede producir falsos positivos en condiciones de baja visibilidad o en clases poco representadas; el recall de 46,62 % indica que se pierden mas de la mitad de los objetos reales en el umbral de mejor F1.
- **Licencia del modelo (AGPL-3.0)**: obliga a liberar el codigo derivado bajo la misma licencia si se distribuye como servicio en red.
- **Licencia de los datos (BDD100K)**: permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro, con aviso; el uso comercial requiere permiso separado de la Oficina de Licencias Tecnologicas de UC Berkeley. No es una licencia de no redistribucion generica.
- **Antiguedad de las etiquetas**: las etiquetas de deteccion corresponden a la version original de 2018 (coherente con el ano de copyright de la licencia), no a la publicacion del articulo en 2020; provienen de un espejo de Kaggle de dos saltos.
- **No comparable con la leaderboard oficial de BDD100K**: el split de test usado es el de validacion oficial mas un 15 % del train, no el test oficial (sin etiquetas publicas).
- **Reputacion del autor**: el modelo tiene 0 likes y 119 descargas en el momento de la consulta; no cuenta con verificacion externa de los resultados declarados (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10n
- Dataset BDD100K (espejo del autor): https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo YOLOv10: https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics/YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Articulo original de BDD100K: Yu et al., 2020, IEEE/CVF CVPR (referencia en la model card)
