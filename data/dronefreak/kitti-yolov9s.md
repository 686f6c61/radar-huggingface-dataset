# dronefreak/kitti-yolov9s

## Resumen

kitti-yolov9s es un detector de objetos YOLOv9s afinado sobre el conjunto de datos KITTI, desarrollado por el usuario dronefreak en el marco del proyecto DetectionBench, un framework para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas. El modelo parte de los pesos Ultralytics/YOLOv9 y se especializa en escenas de calle y conduccion autonoma, cubriendo clases como coche, ciclista, peaton, camion, furgoneta, tranvia y persona sentada.

Se trata de un modelo de vision por computador de tipo CNN (familia YOLO), no de un modelo de lenguaje: no procesa texto ni mantiene conversaciones. Su relevancia radica en que forma parte de un zoo de modelos evaluados de forma homogenea sobre KITTI, lo que permite comparaciones justas entre arquitecturas (YOLOv8, YOLOv9, YOLO11, YOLO26) sin las variaciones habituales de receta de entrenamiento.

Con 7.321.288 parametros y 27,6 GFLOPs a 640 px, es un modelo compacto orientado a inferencia en tiempo real en sistemas de asistencia a la conduccion (ADAS). La licencia AGPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (CNN, familia YOLO, Ultralytics) |
| Parametros totales | 7.321.288 (7,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, libreria ultralytics) |
| Entrada | imagenes (resolucion de evaluacion 640 px) |
| FLOPs | 27,6 B a 640 px |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/KITTI |
| Modelo base | Ultralytics/YOLOv9 |

## Arquitectura y entrenamiento

El modelo es un YOLOv9s, variante pequena de la familia YOLOv9, implementada en la libreria Ultralytics. Se trata de una red neuronal convolucional de deteccion en una sola etapa, con backbone y cabeza de deteccion orientados a un equilibrio entre precision y coste computacional (7,3 M de parametros, 27,6 GFLOPs a 640 px). No emplea mecanismos de atencion de tipo transformer ni arquitecturas hibridas.

El entrenamiento consiste en un afinado (fine-tuning) de los pesos preentrenados de Ultralytics/YOLOv9 sobre el conjunto KITTI, un benchmark clasico de conduccion autonoma con escenas de calle anotadas. La model card no detalla el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o ajuste de hiperparametros especificas. La evaluacion se realizo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`) sobre el split de validacion de KITTI. El autor declara las metricas en el model-index como no verificadas (`verified: false`).

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle: coches, ciclistas, peatones, camiones, furgonetas, tranvias, personas sentadas y clase misc.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en tiempo real gracias a su tamano reducido (7,3 M de parametros).
- Integracion directa con la API de Ultralytics (`YOLO(weights).predict(...)`).
- Carga de pesos desde Hugging Face mediante `hf_hub_download`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo thinking.
- No se documentan capacidades de segmentacion, pose ni clasificacion; la tarea declarada es unicamente deteccion.

## Casos de uso

- Asistencia a la conduccion (ADAS): deteccion en tiempo real de vehiculos, peatones y ciclistas en el flujo de camara frontal para generar avisos de colision o frenada de emergencia; el bajo coste computacional permite ejecucion embebida.
- Analisis de trafico urbano: procesamiento por lotes de grabaciones de camaras de calle para contar y clasificar vehiculos y peatones, aprovechando las clases especificas de KITTI (car, van, truck, tram, cyclist, pedestrian).
- Vehiculos autonomos de investigacion: modulo de percepcion base en prototipos academicos sobre KITTI, util como punto de partida y como referencia comparativa dentro de DetectionBench.
- Monitorizacion de aparcamiento: deteccion de vehiculos en imagenes de camaras fijas para estimar ocupacion de plazas.
- Seguridad en entornos industriales o logisticos: deteccion de personas y vehiculos en imagenes de camaras para alertas de proximidad, siempre que la licencia lo permita.
- Benchmarking reproducible: uso del checkpoint como linea base en experimentos que comparen detectores bajo la misma receta de entrenamiento y evaluacion de DetectionBench.
- Analisis forense o de accidentes: extraccion de objetos presentes en fotogramas de video de escenas de trafico para revision posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI (no verificados):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 40,84 |
| mAP@50-95 | 25,92 |
| Precision | 54,27 |
| Recall | 41,51 |
| F1 | 47,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 90,05 | 69,57 |
| Pedestrian | 63,84 | 31,10 |
| Cyclist | 51,82 | 31,47 |
| Van | 38,22 | 25,86 |
| Truck | 30,30 | 20,64 |
| Tram | 26,29 | 16,81 |
| Person_sitting | 13,42 | 4,08 |
| Misc | 12,76 | 7,79 |

Comparativa dentro del zoo de KITTI de DetectionBench (mAP@50 / mAP@50-95 / Precision / Recall):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s (este modelo) | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en el orden de cientos de MB a 1 GB para lotes pequenos a 640 px, dado el tamano de 7,3 M de parametros; no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput, A100, H100, L40S o RTX 4090; para tiempo real en el borde, Jetson Orin, Jetson Nano o GPU integradas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; tambien es posible servir con TorchServe o Triton, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; los 27,6 GFLOPs a 640 px sugieren decenas a cientos de FPS en GPU modernas, pero no hay mediciones oficiales.
- Almacenamiento: el repositorio ocupa 0,0 GB segun Hugging Face, lo que confirma un peso muy reducido del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (KITTI) | mAP@50-95 (KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitti-yolov9s | 7,3 M | 40,84 | 25,92 | AGPL-3.0 | Hugging Face |
| YOLOv9t (KITTI) | no disponible | 41,60 | 25,73 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8s (KITTI) | no disponible | 41,99 | 25,20 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO11s (KITTI) | no disponible | 42,00 | 25,10 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO26s (KITTI) | no disponible | 41,79 | 26,54 | no disponible | Hugging Face |

En mAP@50, este checkpoint queda por debajo de las variantes YOLOv9t, YOLOv8s, YOLO11s y YOLO26s del mismo zoo; en cambio, su precision (54,27) es superior a la de YOLOv9t, YOLOv8s y YOLO11s, lo que indica un sesgo hacia detecciones mas conservadoras a costa de recall (41,51 frente a 43,71 de YOLO11s).

## Limitaciones y advertencias

- Licencia AGPL-3.0: su uso en servicios en red puede obligar a liberar el codigo fuente derivado; es incompatible con muchos entornos comerciales cerrados. Revisar con asesoria legal antes de produccion.
- Metricas no verificadas: el autor las declara como `verified: false`; conviene reproducirlas con el pipeline de DetectionBench antes de tomar decisiones.
- Rendimiento muy desigual por clase: excelente en coches (90,05 mAP@50) pero bajo en persona sentada (13,42), misc (12,76) y tranvia (26,29); no es fiable para esas categorias.
- Riesgo de falsos negativos: recall del 41,51 %, lo que implica que se escapan mas de la mitad de los objetos reales en el conjunto de validacion; inadecuado para seguridad critica sin umbrales y redundancia adicionales.
- Dominio limitado: entrenado sobre KITTI (escenas de calle de dia, condiciones relativamente controladas); el rendimiento puede degradarse en condiciones nocturnas, lluvia, camaras aereas u otros dominios.
- Sin informacion sobre cuantizacion ni sobre sesgos demograficos o geograficos del dataset; KITTI tiene sesgos conocidos de localizacion (Alemania) y de composicion de escenas.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento; cualquier descripcion textual de detecciones debe generarse con un componente externo.
- El repositorio figura con 0,0 GB y solo 44 descargas, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Paper de YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Demo (video): https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolov9s/resolve/main/confusion_matrix_normalized.png
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
