# dronefreak/bdd100k-rfdetr-nano

## Resumen

RF-DETR Nano finetuneado sobre BDD100K es un detector de objetos de la familia RF-DETR (Real-Time DETR), desarrollado por el usuario dronefreak como parte del proyecto DetectionBench, un marco para evaluar de forma reproducible detectores modernos con recetas de entrenamiento y metricas identicas sobre distintos datasets del mundo real. El modelo parte del checkpoint base Roboflow/rf-detr-nano y se ha ajustado sobre el benchmark de conduccion autonoma BDD100K, cubriendo clases como coche, camion, autobus, persona, motorista, bicicleta, semaforo y senal de trafico.

Se trata de un detector transformer de tipo DETR con solo 30,5 millones de parametros, lo que lo situa en el segmento nano de la deteccion en tiempo real. Su relevancia actual radica en que ofrece un punto de comparacion justo frente a la familia YOLO (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26) bajo una misma tuberia de evaluacion, con licencia Apache 2.0 y pesos en formato safetensors y checkpoint PyTorch (.pth). Esta pensado para tareas de percepcion en escenas de conduccion: deteccion de vehiculos, peatones y elementos de infraestructura vial.

El modelo declara un mAP@50 de 56,9 y un mAP@50-95 de 31,58 en el split de test de BDD100K, con una precision del 80,68 y un recall del 64,78. Estos valores lo situan por debajo de los YOLO de tamano medio en mAP, pero con una precision notablemente superior, lo que sugiere un comportamiento conservador en las detecciones (menos falsos positivos a costa de menor cobertura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time DETR), transformer detector de objetos |
| Parametros totales | 30.455.938 (30,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pth) |
| Tamano del repositorio | 0,3 GB |
| Framework | rfdetr (Python) |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Roboflow/rf-detr-nano |
| FLOPs | no publicado en la informacion disponible |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer con arquitectura DETR, que sustituye los mecanismos tradicionales de anclas y NMS por un enfoque de prediccion de conjuntos (set prediction) con matching bipartito entre predicciones y objetos reales. La variante Nano es la mas pequena de la familia, con 30,5 millones de parametros, disenada para inferencia en tiempo real. El modelo se ha inicializado desde el checkpoint Roboflow/rf-detr-nano y se ha ajustado (finetune) sobre el dataset BDD100K, un benchmark de escenas de conduccion autonoma con anotaciones de objetos viales.

El entrenamiento se ha realizado dentro del marco DetectionBench, cuyo objetivo es aplicar recetas de entrenamiento y pipelines de evaluacion identicos a todos los detectores comparados, de modo que las diferencias de rendimiento reflejen el modelo y no la configuracion experimental. La model card no detalla el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos especificas o ajuste fino con RLHF/DPO (no aplicable en deteccion). Tampoco se especifican innovaciones adicionales como decodificacion especulativa, ya que no es un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: coche, camion, autobus, tren, persona, motorista, bicicleta y elementos de infraestructura vial.
- Localizacion con cajas delimitadoras y etiquetas de clase en una sola pasada (set prediction).
- Prediccion sin NMS (non-maximum suppression) gracias al matching bipartito inherente a DETR.
- Inferencia en tiempo real por su tamano reducido (30,5 M de parametros).
- API de inferencia sencilla mediante `model.predict("image.jpg", threshold=0.25)`.
- Integracion con la libreria rfdetr y huggingface_hub.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de vehiculos en tiempo real para sistemas ADAS: el modelo puede procesar fotogramas de camara y localizar coches, camiones y autobuses con un umbral de confianza configurable, gracias a sus 30,5 M de parametros que permiten inferencia de baja latencia en GPU de gama media.
- Monitorizacion de trafico urbano: desplegado sobre secuencias de video de camaras de vigilancia, permite contar y clasificar vehiculos y peatones en escenas viales, aprovechando su alta precision (80,68) para reducir falsos positivos en el conteo.
- Deteccion de peatones y ciclistas para seguridad vial: el modelo identifica personas, motoristas y bicicletas en imagenes de calle, util para sistemas de alerta en vehiculos o infraestructura inteligente.
- Analisis de infraestructura vial: deteccion de semaforos y senales de trafico en imagenes de conduccion, aplicable a inventariado automatizado de senalizacion o mantenimiento predictivo.
- Preprocesamiento para pipelines de conduccion autonoma: el detector puede actuar como etapa de percepcion que alimenta modulos de planificacion o seguimiento, con cajas y clases que sirven de entrada a trackers.
- Benchmarking y comparacion de detectores: al formar parte de DetectionBench, el checkpoint sirve como referencia reproducible para evaluar nuevos detectores bajo la misma receta y metricas sobre BDD100K.
- Prototipado rapido en investigacion: su licencia Apache 2.0 y su integracion con la libreria rfdetr permiten experimentar con ajuste fino sobre datasets propios de escenas de conduccion sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de BDD100K (no verificados):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 56,9 |
| mAP@50-95 | 31,58 |
| Precision | 80,68 |
| Recall | 64,78 |
| F1 | 71,86 |

Comparativa del model zoo de DetectionBench sobre BDD100K (mAP@50 / mAP@50-95 / Precision / Recall):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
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
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 61,50 | 29,93 |
| rider | 49,23 | 25,13 |
| car | 78,84 | 46,87 |
| truck | 66,70 | 47,33 |
| bus | 67,21 | 50,21 |
| train | 5,43 | 3,79 |
| motor | 52,81 | 26,78 |
| bike | 52,34 | 25,74 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 30,5 M de parametros (aproximadamente 122 MB en FP32), la inferencia requiere menos de 1 GB de VRAM, aunque el consumo real depende del tamano de imagen de entrada y del batch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, asi como A100 o H100 para despliegues de alto throughput.
- Cabe holgadamente en GPU consumer, incluidas GPUs de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: la libreria oficial rfdetr es la via principal; tambien es posible exportar a otros runtimes segun el soporte de la libreria (no se detalla en la informacion disponible si hay soporte para TensorRT, ONNX o llama.cpp, que no aplica a vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no publica FLOPs ni mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | imagen (resolucion no especificada) | 56,90 | Apache 2.0 | Hugging Face, libreria rfdetr |
| YOLO11n | no disponible | imagen | 51,63 | AGPL-3.0 (Ultralytics) | repo Ultralytics |
| YOLOv8n | no disponible | imagen | 51,67 | AGPL-3.0 (Ultralytics) | repo Ultralytics |
| YOLO26n | no disponible | imagen | 52,25 | AGPL-3.0 (Ultralytics) | repo Ultralytics |

Frente a los YOLO de la misma categoria (nano), RF-DETR Nano obtiene un mAP@50 superior (56,9 frente a 51-52) y una precision y recall notablemente mas altos, con la ventaja adicional de una licencia Apache 2.0 permisiva frente a la AGPL de Ultralytics. Frente a los YOLO de tamano medio (m), estos ultimos superan al RF-DETR Nano en mAP (60-61 frente a 56,9) a costa de mayor tamano y, en el caso de Ultralytics, licencia AGPL.

## Limitaciones y advertencias

- El rendimiento en la clase "train" es muy bajo (mAP@50 de 5,43), lo que indica que el modelo practicamente no detecta trenes; no es fiable para esa clase.
- El recall (64,78) es inferior a la precision (80,68), lo que sugiere que el modelo tiende a omitir objetos reales; en aplicaciones de seguridad vial esto puede ser critico.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por un tercero independiente.
- El modelo esta entrenado exclusivamente sobre BDD100K; su generalizacion a otras condiciones de iluminacion, climas o paises no esta documentada y puede degradarse.
- No se dispone de informacion sobre sesgos del dataset ni sobre el equilibrio de clases mas alla de las metricas por clase publicadas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan requisitos de preprocesado (normalizacion, resolucion de entrada) mas alla del uso de la libreria rfdetr.
- La model card no detalla el numero de imagenes de entrenamiento ni la particion exacta del dataset utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper referenciado (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper referenciado (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
- Demo banner (video): https://huggingface.co/dronefreak/bdd100k-rfdetr-nano/resolve/main/assets/demo_banner.mp4
- Poster del demo: https://huggingface.co/dronefreak/bdd100k-rfdetr-nano/resolve/main/assets/demo_banner_poster.jpg
