# dronefreak/kitti-yolov8n

## Resumen

kitti-yolov8n es un modelo de deteccion de objetos basado en YOLOv8n (Ultralytics) y ajustado por el usuario dronefreak sobre el dataset KITTI de escenas de trafico. Resuelve la tarea de deteccion de objetos en imagenes de conduccion autonoma y sistemas de asistencia al conductor (ADAS), con 8 clases propias de KITTI: coche, ciclista, peatón, persona sentada, tranvia, camion, furgoneta y miscelaneo.

El modelo cuenta con 3,02 millones de parametros (3,2 M segun la model card) y un coste computacional de 34,8 GFLOPs a 1280 px. Se distribuye en formato PyTorch (.pt) y safetensors, con licencia AGPL-3.0, y esta integrado en la libreria ultralytics, lo que permite cargarlo directamente con `YOLO(...)`.

Su relevancia practica radica en que forma parte de un zoo comparativo de modelos YOLO (YOLOv8, YOLOv9, YOLO11, YOLO26) entrenados con la misma receta (DetectionBench) y evaluados bajo el mismo protocolo, lo que permite comparar familias de detectores sobre KITTI con criterios homogeneos. Su punto fuerte es la latencia: 1,18 ms (849 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, a cambio de una precision moderada (mAP@50 de 40,11 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de una etapa, CNN, familia Ultralytics YOLOv8) |
| Parametros totales | 3.022.808 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, evaluado a 1280 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch (.pt, archivo best.pt) y safetensors segun metadatos del Hub |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos de una etapa de la familia YOLOv8 de Ultralytics, con backbone CNN y cabeza de deteccion sin anchors. El modelo parte de los pesos preentrenados Ultralytics/YOLOv8 y se ajusta sobre el dataset KITTI (dronefreak/KITTI) mediante la receta DetectionBench.

El entrenamiento se realizo durante 100 epocas (detenido en la 64), con paciencia de 20, batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0. El split utilizado es el estandar de la literatura de deteccion en KITTI (Chen et al. 2015, 3DOP): 3.712 imagenes de entrenamiento y 3.769 de validacion, sin conjunto de test etiquetado publicamente. No se documenta el uso de tecnicas de alineamiento como RLHF/DPO, que no aplican a un detector de vision.

Una particularidad del dataset es la relacion de aspecto nativa de los fotogramas (~1242x375, ~3,3:1), muy alejada del 4:3 o 16:9 habitual; el reescalado cuadrado introduce relleno vertical y reduce la resolucion efectiva, lo que la resolucion de 1280 px compensa parcialmente.

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico en 8 clases KITTI: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia de alta velocidad: 1,18 ms (849 FPS) por imagen a 1280 px en TensorRT bf16, batch 1, sobre RTX 4070 SUPER (solo red, sin NMS).
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`), incluyendo umbrales de confianza e IoU configurables.
- Exportacion a formatos de despliegue de Ultralytics (TensorRT, ONNX, entre otros) segun la documentacion de la libreria; el autor reporta latencia con TensorRT bf16.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje, audio ni multilingues: es un modelo puramente de vision por computador para deteccion.
- No soporta modo de razonamiento ni etiquetas think.

## Casos de uso

- Sistemas ADAS embebidos en vehiculo: el modelo detecta coches, peatones, ciclistas y camiones en fotogramas de camara frontal con un coste de 34,8 GFLOPs a 1280 px, adecuado para plataformas con presupuesto computacional limitado gracias a sus 3,2 M de parametros y 849 FPS en GPU de gama media-alta.
- Prototipado rapido de pipelines de percepcion en conduccion autonoma: al integrarse en Ultralytics con una linea de codigo y ofrecer metricas comparables en el zoo KITTI del autor, sirve para establecer una linea base antes de probar detectores mayores (YOLOv8s, YOLO11s, YOLO26n).
- Analisis de video de trafico en servidores: su latencia de 1,18 ms red (sin NMS) permite procesar secuencias de camaras de trafico en tiempo real en una unica GPU, con margen para ejecutar NMS y postprocesado.
- Investigacion comparativa de detectores sobre KITTI: al compartir receta (DetectionBench) y protocolo de evaluacion (conf 0,001, IoU 0,7, 1280 px) con el resto del zoo, es apropiado para estudios que comparan familias YOLO en igualdad de condiciones.
- Deteccion de vehiculos clase Car en escenas de calle: con mAP@50 de 89,95 % y mAP@50-95 de 67,33 % en la clase Car, es util para aplicaciones de conteo o monitorizacion de trafico centradas en coches.
- Prototipos academicos y docentes de vision por computador: la combinacion de modelo pequeno, dependencias minimas (ultralytics, huggingface_hub) y demostracion en video lo hace apropiado para practicas de deteccion de objetos en escenas reales, siempre respetando las restricciones de licencia no comercial de KITTI.
- Base para fine-tuning posterior en dominios de trafico especificos: al ser un adaptador pequeno sobre YOLOv8n preentrenado, puede reajustarse en datasets propios con coste de entrenamiento reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados; split de validacion KITTI a 1280 px, Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 40,11 % |
| mAP@50-95 | 24,75 % |
| Precision | 46,05 % |
| Recall | 41,85 % |
| Parametros | 3,2 M |
| FLOPs | 34,8 GFLOPs a 1280 px |
| Latencia | 1,18 ms (849 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

Comparativa dentro del zoo KITTI del mismo autor (misma receta DetectionBench, mismo split de validacion):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n (este modelo) | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Resultados por clase del modelo (mAP@50 / mAP@50-95, %):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89,95 | 67,33 |
| Cyclist | 44,36 | 26,29 |
| Misc | 15,51 | 9,32 |
| Pedestrian | 59,14 | 28,22 |
| Person_sitting | 19,23 | 6,59 |
| Tram | 20,14 | 11,25 |
| Truck | 37,68 | 25,19 |
| Van | 34,89 | 23,79 |

Nota del autor: la precision se midio en PyTorch, no sobre el motor bf16 que se uso para la latencia. Los datos del model-index figuran con `verified: false`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 3,02 M de parametros, los pesos en fp32 ocupan aproximadamente 12 MB y en bf16 unos 6 MB; el consumo real dominado por las activaciones a 1280 px sera mayor, pero no se documenta una cifra medida.
- GPU de referencia del autor: RTX 4070 SUPER, con TensorRT bf16, batch 1, 1280 px, para la latencia de 1,18 ms (849 FPS) sin NMS.
- Cabe en GPU consumer: si, por su reducido tamano (3,2 M de parametros y 34,8 GFLOPs), es apto para cualquier GPU consumer moderna; no se aportan mediciones en modelos concretos distintos de la RTX 4070 SUPER.
- Opciones de despliegue: libreria ultralytics (PyTorch), exportacion a TensorRT reportada por el autor; el resto de backends de Ultralytics (ONNX, etc.) no se documentan en la informacion disponible.
- Latencia y throughput: 1,18 ms por imagen y 849 FPS en la configuracion citada; el autor advierte que NMS no esta incluido en la medicion y que la precision se evaluo en PyTorch frente a una latencia medida en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| kitti-yolov8n (este) | 3,2 M | 40,11 | 24,75 | 1,18 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8s KITTI (zoo) | no disponible | 41,99 | 25,2 | 2,54 | no disponible (zoo del mismo autor) | no disponible |
| YOLO11s KITTI (zoo) | no disponible | 42,0 | 25,1 | 2,49 | no disponible | no disponible |
| YOLO26n KITTI (zoo) | no disponible | 42,54 | 25,43 | 1,35 | no disponible | no disponible |
| YOLOv9t KITTI (zoo) | no disponible | 41,6 | 25,73 | 1,96 | no disponible | no disponible |

Leido de la tabla comparativa del autor: kitti-yolov8n es el modelo de menor latencia del zoo (1,18 ms), pero obtiene el mAP@50 mas bajo (40,11 %), por debajo de alternativas como YOLO26n (42,54 % con 1,35 ms), YOLOv8s (41,99 % con 2,54 ms) o YOLO11s (42,0 % con 2,49 ms).

## Limitaciones y advertencias

- Licencia del dataset: KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike) y el autor advierte que esta restriccion se aplica a cualquier modelo entrenado con el, no solo a las imagenes; esto afecta directamente al uso comercial del modelo, ademas de la licencia AGPL-3.0 del propio modelo.
- Rendimiento global moderado: mAP@50 de 40,11 % y mAP@50-95 de 24,75 % en validacion; el autor atribuye los valores absolutos al reducido tamano del conjunto de entrenamiento (3.712 imagenes) y a la dificultad real de la tarea, no propensa a memorizacion.
- Desequilibrio severo de clases: Car representa el 70,8 % de las cajas, mientras Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes; las metricas por clase con pocas instancias (Person_sitting 19,23 % mAP@50, Tram 20,14 %, Misc 15,51 %) deben interpretarse con cautela.
- Relacion de aspecto nativa inusual (~1242x375, ~3,3:1): el reescalado cuadrado desperdicia lienzo en relleno vertical y reduce la resolucion efectiva; el entrenamiento a 1280 px solo compensa parcialmente esa perdida.
- Sin conjunto de test etiquetado publico: el autor sigue el convenio Chen et al. 2015 (split 3DOP) con train (3.712) y valid (3.769); la validacion es a la vez senal de early stopping y split de evaluacion, sin test independiente.
- Evaluacion no verificada: las metricas del model-index figuran con `verified: false` y la precision se midio en PyTorch, no en el motor TensorRT bf16 usado para medir latencia; la latencia excluye NMS.
- Video de demostracion ilustrativo: el banner usa secuencias de tracking no etiquetadas de KITTI (0000-0028.mp4) procesadas en inferencia; las cajas mostradas son predicciones sin contraste con ground truth.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero persisten falsos positivos y negativos inherentes al detector, especialmente en clases minoritarias.
- Idiomas: no aplica (modelo de vision sin capacidades linguisticas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8n
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Base model Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
