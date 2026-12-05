# dronefreak/bdd100k-yolo26s

## Resumen

YOLO26s finetuneado sobre BDD100K es un detector de objetos de la familia YOLO26 de Ultralytics, ajustado por el usuario dronefreak para la deteccion de escenas de conduccion autonoma. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se reentrena sobre el conjunto de datos BDD100K (Berkeley DeepDrive), que contiene imagenes de trafico urbano y autopista con anotaciones de personas, vehiculos, senales y semaforos. El resultado es un checkpoint especializado que reconoce nueve clases relevantes para percepcion vehicular.

El modelo tiene 9.993.588 parametros (aproximadamente 10,0 M) y un coste computacional de 22,8 GFLOPs a 640 px, lo que lo situa en la gama "small" de la familia YOLO con un equilibrio razonable entre precision y velocidad para despliegue en tiempo real. Se distribuye en formato safetensors y como pesos PyTorch (`best.pt`) cargables con la libreria `ultralytics`, y su licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

Su relevancia actual reside en que forma parte del marco DetectionBench, un proyecto que busca reproducir y comparar detectores modernos bajo recetas de entrenamiento y metricas de evaluacion identicas. Esto permite comparar de forma justa YOLO26s con variantes de YOLOv8, YOLOv10, YOLO11, YOLO26n/m y RF-DETR Nano sobre el mismo benchmark, algo poco habitual en la literatura de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red convolucional de deteccion en una etapa |
| Parametros totales | 9.993.588 (aprox. 10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Tarea | Deteccion de objetos (object-detection) |
| Libreria | ultralytics |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLO26 |
| FLOPs | 22,8 B a 640 px |
| Tamano del repositorio | 0,1 GB |
| Descargas | 106 |
| Fecha de creacion | 2026-09-24 |
| Ultima actualizacion | 2026-11-21 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos en una etapa basado en la arquitectura YOLO26 de Ultralytics, una red convolucional que predice cajas delimitadoras y clases directamente en una sola pasada sobre la imagen. La variante "s" (small) emplea aproximadamente 10 M de parametros y 22,8 GFLOPs a una resolucion de entrada de 640 px, lo que la situa en el rango de modelos ligeros orientados a inferencia en tiempo real. El checkpoint se obtiene por finetuning de los pesos preentrenados de Ultralytics/YOLO26 sobre el conjunto BDD100K.

El entrenamiento y la evaluacion se enmarcan en DetectionBench, un framework que aplica recetas de entrenamiento identicas y una misma pipeline de evaluacion (`detectionbench-evaluate`) a distintos detectores y datasets. No se especifica en la informacion disponible el numero de tokens (imagenes) de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. Tampoco se detalla si se empleo destilacion, decodificacion especulativa ni otras innovaciones tecnicas mas alla de las propias de YOLO26.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: personas, ciclistas, coches, camiones, autobuses, trenes, motos, bicicletas y semaforos.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia en tiempo real gracias a su bajo coste computacional (22,8 GFLOPs a 640 px).
- Integracion directa con la libreria `ultralytics` para prediccion, validacion y exportacion.
- Carga desde Hugging Face mediante `hf_hub_download` y `YOLO(weights)`.
- Capacidad de procesar imagenes y flujos de video (la model card incluye una demo con clips de test de BDD100K).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje o audio: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Percepcion en vehiculos autonomos y ADAS: el modelo detecta coches, peatones, ciclistas y semaforos en imagenes de trafico urbano, adecuado para modulos de percepcion que requieren latencia baja en tiempo real.
- Analisis de trafico urbano: procesar grabaciones de camaras de vigilancia para contar vehiculos por clase (coche, camion, autobus, moto) y estimar ocupacion de carriles.
- Sistemas de alerta de peatones y ciclistas: deteccion de clases `person`, `rider` y `bike` para emitir avisos en sistemas de asistencia a la conduccion.
- Deteccion de semaforos y senalizacion: la clase `traffic light` alcanza 71,46 de mAP@50, util para modulos de reconocimiento de estado de semaforo en intersecciones.
- Etiquetado asistido y preanotacion de datasets: usar el modelo para generar cajas candidatas sobre nuevas imagenes de conduccion y acelerar el proceso de anotacion manual.
- Prototipado rapido en investigacion: al integrarse en DetectionBench, sirve como linea base reproducible para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre BDD100K.
- Despliegue en dispositivos de borde: con 10 M de parametros y 22,8 GFLOPs, es candidato para GPUs de consumo o aceleradores embebidos en sistemas de vision a bordo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K, con la pipeline de evaluacion de DetectionBench (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 58,76 |
| mAP@50-95 | 33,86 |
| Precision | 75,49 |
| Recall | 53,07 |
| F1 Score | 62,32 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 69,2 | 36,18 |
| rider | 50,54 | 25,9 |
| car | 82,84 | 51,82 |
| truck | 67,6 | 49,95 |
| bus | 66,94 | 52,46 |
| train | 0,36 | 0,14 |
| motor | 50,44 | 26,06 |
| bike | 53,12 | 27,11 |
| traffic light | 71,46 | 28,23 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1-2 GB para el modelo en precision FP32/FP16 a 640 px, dado su tamano de 10 M de parametros y 22,8 GFLOPs.
- GPU recomendadas: cualquier GPU moderna es suficiente; para maxima velocidad, NVIDIA A100, H100, L4 o T4; para despliegue en borde, Jetson Orin o RTX 4090.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante la propia libreria; no se documentan integraciones con vLLM, llama.cpp u Ollama por tratarse de un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por su coste de 22,8 GFLOPs se espera inferencia en tiempo real en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparativa con otros detectores evaluados en el mismo benchmark BDD100K por DetectionBench:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s (este modelo) | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

En su categoria de tamano "small", YOLO26s lidera el mAP@50 (58,76) frente a YOLOv8s (57,93), YOLOv10s (57,64) y YOLO11s (57,63). RF-DETR Nano, pese a obtener menor mAP, logra mejor precision (80,68) y recall (64,78). Los modelos "medium" superan en precision global a YOLO26s a costa de mayor coste computacional.

## Limitaciones y advertencias

- La clase `train` presenta un rendimiento practicamente nulo (0,36 mAP@50), probablemente por escasez de ejemplos en el dataset; no es fiable para deteccion de trenes.
- El recall es moderado (53,07), lo que implica falsos negativos en escenas con objetos pequenos, ocluidos o en condiciones de baja iluminacion.
- El modelo esta especializado en escenas de conduccion de BDD100K; su rendimiento fuera de ese dominio (interiores, imagenes aereas, otros paises) no esta garantizado.
- Riesgo de sesgo geografico y de condiciones meteorologicas: BDD100K se recopila principalmente en entornos urbanos de Estados Unidos, por lo que puede generalizar peor en otros contextos.
- Licencia AGPL-3.0: el uso comercial en productos propietarios exige cumplir las obligaciones de copyleft o adquirir una licencia comercial de Ultralytics; conviene revisarlo antes de integrarlo en produccion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No se documentan procesos de calibracion de confianza ni umbrales recomendados por clase; el umbral de 0,25 usado en el ejemplo puede no ser optimo para todas las aplicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo (video): https://huggingface.co/dronefreak/bdd100k-yolo26s/resolve/main/assets/demo_banner.mp4
- Paper de referencia (arxiv): https://arxiv.org/abs/2606.03748
