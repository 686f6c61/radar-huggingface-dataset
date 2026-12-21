# dronefreak/kitti-yolov9s

## Resumen

`dronefreak/kitti-yolov9s` es un modelo de detección de objetos derivado de Ultralytics YOLOv9s y ajustado (fine-tuning) sobre el dataset KITTI para detección en escenas de calle orientada a conducción autónoma y sistemas ADAS. Lo publica el usuario `dronefreak` como parte de un zoo de modelos KITTI entrenados con una receta común denominada DetectionBench, lo que permite comparar familias YOLO (v8, v9, v11, v26) bajo las mismas condiciones de evaluación.

El modelo tiene 7,3 millones de parámetros y consume 110,4 GFLOPs a una resolución de entrada de 1280 píxeles. Detecta ocho clases del benchmark KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) y reporta 40,84 % de mAP@50 y 25,92 % de mAP@50-95 sobre el split de validación. Su relevancia radica en que ofrece una línea base reproducible y ligera para detección en escenas viales, con pesos en formato PyTorch/safetensors consumibles directamente desde la librería `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (familia YOLOv9, red convolucional de detección en una etapa) |
| Parametros totales | 7.321.288 (7,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; resolución de entrada 1280 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en precisión nativa de PyTorch; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | agpl-3.0 (con la restricción adicional de que KITTI es CC BY-NC-SA 3.0, no comercial) |
| Formato de pesos | safetensors / PyTorch (`best.pt`), librería `ultralytics` |
| Modelo base | Ultralytics/YOLOv9 |
| Dataset de entrenamiento | dronefreak/KITTI (KITTI) |
| Pipeline | object-detection |
| Cómputo por imagen | 110,4 GFLOPs a 1280 px |

## Arquitectura y entrenamiento

YOLOv9s es un detector de objetos de una etapa basado en redes convolucionales, presentado en el artículo *YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information* (Wang, Yeh y Liao, arXiv:2402.13616). La innovación principal de la familia YOLOv9 es el mecanismo PGI (Programmable Gradient Information) y el bloque GELAN, orientados a mitigar la pérdida de información durante la propagación de gradientes en redes profundas. Este modelo concreto es el ajuste de la variante "small" (s) sobre KITTI.

El entrenamiento se realizó con la receta DetectionBench: 100 épocas (detención temprana en la época 80), paciencia 20, batch de 4, resolución de 1280 píxeles, optimizador AdamW con learning rate 0,001 y semilla 0. El split utilizado es el estándar de la literatura KITTI (Chen et al. 2015, 3DOP): 3.712 imágenes de entrenamiento y 3.769 de validación, ya que el conjunto de test oficial de KITTI no tiene etiquetas públicas. La evaluación se hizo con `val` de Ultralytics a confianza 0,001 e IoU 0,7, y precisión/recall se reportan en la confianza de mejor F1. No se documenta el uso de RLHF/DPO (no aplica a un detector) ni detalles sobre aumentos de datos o composición exacta del dataset más allá de las 8 clases de KITTI.

## Capacidades

- Detección de objetos en imágenes de escenas de calle en 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en una sola etapa con la API de Ultralytics (`YOLO(...).predict(...)`), incluyendo visualización de resultados.
- Entrada de imagen de alta resolución (1280 px en entrenamiento y evaluación), adecuada para objetos pequeños en escenas viales.
- Compatible con el ecosistema Ultralytics: exportación a otros formatos (ONNX, TensorRT, etc.) no documentada en la model card pero soportada por la librería.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso, visión multimodal, audio ni modo "thinking".
- Capacidad multilingüe no aplicable (modelo puramente visual).

## Casos de uso

- Detección de vehículos y peatones en sistemas ADAS embarcados: con 7,3 M de parámetros y 110,4 GFLOPs a 1280 px, el modelo es lo bastante ligero para ejecutarse en plataformas con GPU moderada o aceleradores de borde, detectando coches, camiones, furgonetas y ciclistas en tiempo real.
- Análisis de vídeo de tráfico urbano: puede procesar secuencias de cámaras de calle para contar y clasificar usuarios de la vía (Car, Cyclist, Pedestrian) en estudios de movilidad o auditorías de seguridad vial.
- Prototipado de percepción para conducción autónoma: sirve como línea base reproducible (receta DetectionBench) para comparar arquitecturas YOLO antes de invertir en modelos mayores o datasets propios.
- Etiquetado asistido (pre-anotación): generar bounding boxes preliminares sobre imágenes de calle para acelerar la anotación manual en pipelines de datos propios.
- Investigación en detección con clases desbalanceadas: el modelo y su desglose por clase (Car 90,05 % mAP@50 frente a Person_sitting 13,42 %) permiten estudiar el efecto del desbalanceo en KITTI.
- Monitorización de infraestructura de transporte: detección de tranvías (Tram) y vehículos pesados en cámaras fijas para análisis de ocupación o planificación de transporte público.
- Validación de pipelines de visión en robótica o drones: al ser un modelo pequeño y bien documentado, es útil como referencia en pruebas de integración de detección en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de validación de KITTI a 1280 px, evaluación `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 40,84 % |
| mAP@50-95 | 25,92 % |
| Precision | 54,27 % |
| Recall | 41,51 % |

Desglose por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 90,05 | 69,57 |
| Pedestrian | 63,84 | 31,10 |
| Cyclist | 51,82 | 31,47 |
| Van | 38,22 | 25,86 |
| Truck | 30,30 | 20,64 |
| Tram | 26,29 | 16,81 |
| Person_sitting | 13,42 | 4,08 |
| Misc | 12,76 | 7,79 |

Comparativa dentro del zoo KITTI del mismo autor (misma receta DetectionBench, split de validación):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| **YOLOv9s (este modelo)** | **40,84** | **25,92** | **54,27** | **41,51** |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; con 7,3 M de parámetros y 110,4 GFLOPs a 1280 px, el modelo es muy ligero y debería caber en GPUs consumer de gama media con amplio margen, aunque no se publican cifras exactas.
- GPU recomendadas: no especificadas por el autor; por tamaño, es apto para GPUs consumer (gama RTX) y para aceleradores de borde, además de A100/H100 si se busca throughput alto en lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se documenta el mínimo exacto.
- Opciones de despliegue: librería `ultralytics` (PyTorch) como vía oficial documentada; exportación a ONNX, TensorRT u otros formatos no está documentada en la model card, aunque la librería Ultralytics suele soportarla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | mAP@50 (KITTI val) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv9s (este modelo) | 7,3 M | 40,84 | 25,92 | AGPL-3.0 + KITTI CC BY-NC-SA 3.0 | Hugging Face (`dronefreak/kitti-yolov9s`) |
| YOLOv9t | no disponible | 41,60 | 25,73 | AGPL-3.0 | Zoo KITTI del mismo autor |
| YOLOv8s | no disponible | 41,99 | 25,20 | AGPL-3.0 | Zoo KITTI del mismo autor |
| YOLO11s | no disponible | 42,00 | 25,10 | AGPL-3.0 | Zoo KITTI del mismo autor |
| YOLO26s | no disponible | 41,79 | 26,54 | AGPL-3.0 | Zoo KITTI del mismo autor |

En el zoo, YOLOv9s queda en la zona media-baja en mAP@50 pero mantiene un mAP@50-95 competitivo (25,92), superior al de YOLOv8s, YOLO11s y YOLOv9t. La precisión (54,27 %) es de las más altas del grupo, a costa de un recall algo menor (41,51 %).

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de uso en red o distribución; además, el dataset KITTI es CC BY-NC-SA 3.0 (no comercial, share-alike), restricción que se hereda a cualquier modelo entrenado sobre él. No es apto para uso comercial sin revisión legal.
- Desbalanceo severo de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imágenes; sus métricas por clase (13,42 % mAP@50) deben interpretarse con cautela.
- Dataset pequeño para la dificultad de la tarea: solo 3.712 imágenes de entrenamiento, lo que explica puntuaciones absolutas moderadas.
- Relación de aspecto inusual de KITTI (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia resolución en relleno; se compensa parcialmente con la entrada a 1280 px.
- Sin conjunto de test oficial etiquetado: todas las métricas provienen del split de validación, que también se usa como señal de early stopping; no hay evaluación independiente en test.
- Riesgo de alucinación/falsos positivos: como cualquier detector, puede producir detecciones espurias, especialmente en clases poco representadas (Misc, Person_sitting) y con umbrales de confianza bajos.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`.
- El vídeo de demostración usa secuencias de tracking no etiquetadas de KITTI; las cajas mostradas son predicciones sin comprobar contra ground truth.
- Sin información sobre sesgos geográficos o de condiciones de iluminación/meteorología más allá de las características de KITTI (escenas diurnas en Alemania).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9s
- Dataset KITTI usado: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Artículo YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Benchmark KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
