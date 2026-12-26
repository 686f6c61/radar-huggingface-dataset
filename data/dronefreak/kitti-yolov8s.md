# dronefreak/kitti-yolov8s

## Resumen

`dronefreak/kitti-yolov8s` es un modelo de deteccion de objetos YOLOv8s (Ultralytics) afinado sobre el conjunto de datos KITTI para escenas de conduccion urbana y autonoma. Lo publica el usuario `dronefreak` como parte de su proyecto DetectionBench, que reune una familia de detectores YOLO (v8, v9, v11 y YOLO26) entrenados con la misma receta sobre KITTI para facilitar comparativas homogeneas.

El modelo resuelve la deteccion de 8 clases relevantes para conduccion autonoma y sistemas ADAS: coche, ciclista, misc, peaton, persona sentada, tranvia, camion y furgoneta. Tiene 11,16 millones de parametros y consume 114,4 GFLOPs a 1280 px, lo que lo situa en el rango de detectores ligeros aptos para inferencia en tiempo real en GPU consumer.

Su relevancia actual radica en que ofrece una linea base reproducible (receta, splits y evaluacion documentados) para KITTI, un benchmark historico de conduccion autonoma, usando una arquitectura ampliamente soportada por el ecosistema Ultralytics. La licencia AGPL-3.0 y la naturaleza no comercial de KITTI condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional YOLOv8s (Ultralytics), detector de una etapa con cabeza anchor-free y NMS post-procesado |
| Parametros totales | 11.158.728 (11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada de entrenamiento 1280 px |
| Tipos de cuantizacion | No disponible en la model card (pesos en bf16 para el motor TensorRT evaluado; el repo pesa 0,1 GB) |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 (y KITTI CC BY-NC-SA 3.0 para los datos de entrenamiento) |
| Formato de pesos | safetensors (tag declarado), best.pt para Ultralytics, engine TensorRT bf16 en la medicion de latencia |

## Arquitectura y entrenamiento

Se trata de un YOLOv8s de Ultralytics, una CNN detector de una etapa con extraccion de caracteristicas tipo CSP y cabeza de deteccion anchor-free. El modelo fue afinado sobre el conjunto KITTI de `dronefreak`, compuesto por 3.712 imagenes de entrenamiento y 3.769 de validacion (split Chen et al. 2015 3DOP), a una resolucion de 1280 px. El entrenamiento duro 100 epocas con parada temprana en la epoca 28, paciencia 20, batch automatico, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

El modelo tiene 114,4 GFLOPs a 1280 px y emplea NMS en inferencia; la latencia declarada de 2,54 ms (394 FPS) se midio como red pura en TensorRT bf16, batch 1, sobre una RTX 4070 SUPER y sin incluir NMS. La precision numerica se midio en PyTorch, no sobre el motor bf16. El autor advierte que el entrenamiento usa un conjunto pequeno para la dificultad de la tarea y que KITTI tiene una relacion de aspecto atipica (~1242x375, ~3,3:1), por lo que el redimensionado cuadrado malgasta lienzo en relleno.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Deteccion en una sola etapa con cabeza anchor-free y NMS post-procesado.
- Inferencia en tiempo real (latencia declarada de 2,54 ms, 394 FPS, red pura en TensorRT bf16 sobre RTX 4070 SUPER).
- Integracion con la libreria Ultralytics (`YOLO(...).predict`).
- Exportacion a TensorRT bf16 documentada por el autor.
- No soporta tool calling, agentes, capacidades multilingues, thinking mode, vision multimodal ni audio; es exclusivamente un detector de imagenes.

## Casos de uso

- Sistemas ADAS embarcados: el modelo detecta coches, peatones, ciclistas y camiones en escenas de calle con latencia de red de 2,54 ms en TensorRT bf16, adecuado para pipelines de percepcion a bordo.
- Prototipado de conduccion autonoma: sirve como linea base reproducible en KITTI con receta y splits documentados para comparar variantes YOLO dentro del zoo de DetectionBench.
- Investigacion academica en deteccion de objetos para conduccion: permite reproducir resultados del zoo (YOLOv8, YOLOv9, YOLO11, YOLO26) con las mismas condiciones de evaluacion.
- Analisis de trafico urbano offline: procesar grabaciones de camaras de trafico para contar vehiculos, ciclistas y peatones; su throughput alto facilita procesar grandes volumenes.
- Benchmarking de hardware de inferencia: al estar disponible como engine TensorRT bf16 con latencia documentada en RTX 4070 SUPER, sirve para medir rendimiento de GPUs en deteccion a 1280 px.
- Docencia en vision por computador: ejemplo practico de fine-tuning de Ultralytics sobre un dataset de conduccion con metricas por clase y matriz de confusion.
- Validacion de pipelines de evaluacion: util para comprobar implementaciones de mAP@50 / mAP@50-95 contra los valores declarados por el autor (con la advertencia de que no estan verificados).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion, a 1280 px, usando `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se calculan a la confianza de mejor F1. Todos los valores estan marcados como no verificados en el model-index.

| Metrica | Valor (%) |
|---|---:|
| mAP@50 | 41,99 |
| mAP@50-95 | 25,20 |
| Precision | 49,02 |
| Recall | 43,66 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| Car | 91,12 | 67,99 |
| Pedestrian | 62,43 | 27,11 |
| Cyclist | 54,75 | 32,35 |
| Van | 42,49 | 27,18 |
| Tram | 32,10 | 19,50 |
| Truck | 28,90 | 17,69 |
| Person_sitting | 14,18 | 5,28 |
| Misc | 9,95 | 4,48 |

Comparativa dentro del zoo del autor (mismo split, misma receta, TensorRT bf16 batch 1 en RTX 4070 SUPER, red pura a 1280 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 | 2,49 |
| **YOLOv8s (este)** | **41,99** | **25,20** | **49,02** | **43,66** | **2,54** |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; con 11,2 M de parametros y repo de 0,1 GB, la huella en precisiones habituales (fp32/bf16/fp16) es reducida y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendada por el autor para las mediciones: RTX 4070 SUPER (TensorRT bf16, batch 1) con latencia de red de 2,54 ms y 394 FPS.
- Cabe en GPU consumer: si, por su tamano de 11,2 M de parametros y 114,4 GFLOPs a 1280 px es apto para GPUs de gama media y alta (RTX 4070 SUPER verificada por el autor; no se han medido otras).
- Opciones de despliegue: ecosistema Ultralytics (`YOLO` con la libreria `ultralytics`), exportacion a TensorRT bf16 documentada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 2,54 ms y 394 FPS a 1280 px, TensorRT bf16, batch 1, RTX 4070 SUPER, red pura sin NMS; precision medida en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Alternativas dentro del mismo zoo de DetectionBench sobre KITTI (mismos splits y receta):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este) | 11,2 M | 41,99 | 25,20 | 2,54 | AGPL-3.0 | Hugging Face (`dronefreak/kitti-yolov8s`) |
| YOLO11s | no disponible | 42,00 | 25,10 | 2,49 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26s | no disponible | 41,79 | 26,54 | 2,65 | no disponible en la informacion | Zoo DetectionBench |
| YOLOv9t | no disponible | 41,60 | 25,73 | 1,96 | no disponible en la informacion | Zoo DetectionBench |

Alternativas fuera del zoo (KITTI detection clasico, como Faster R-CNN, PointPillars, etc.): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 para el modelo y CC BY-NC-SA 3.0 para KITTI; el autor advierte que la restriccion no comercial y share-alike de KITTI aplica a cualquier modelo entrenado con el, no solo a las imagenes. Uso comercial restringido.
- No hay etiquetas oficiales de test de KITTI; se usa el split train (3.712) / valid (3.769) de Chen et al. 2015 (3DOP) y todas las metricas se calculan sobre valid, que tambien sirve como senal de parada temprana.
- Desequilibrio severo de clases: `Car` supone el 70,8 % de las cajas, mientras `Person_sitting` tiene solo 222 instancias (0,5 %) en 7.481 imagenes; sus metricas (14,18 mAP@50) se miden sobre muy pocos ejemplos y deben leerse con cautela. `Misc` (9,95 mAP@50) tambien es muy debil.
- Relacion de aspecto atipica de KITTI (~1242x375, ~3,3:1): el letterbox cuadrado desperdicia lienzo en relleno; la resolucion de entrada de 1280 px solo compensa parcialmente la perdida de resolucion efectiva.
- Dataset pequeno (3.712 imagenes de entrenamiento) para la dificultad de la tarea, lo que explica puntuaciones absolutas mas bajas que en otros conjuntos.
- Riesgo de falsos positivos/negativos y de generalizacion limitada a dominios distintos de KITTI (clima, sensores, geografia); no se aportan datos de robustez fuera de distribucion.
- Las metricas del model-index estan marcadas como no verificadas; la latencia es de red pura sin NMS y la precision se midio en PyTorch, no en el motor bf16.
- El video de demostracion usa secuencias de tracking de KITTI sin etiquetas; las cajas mostradas son predicciones sin verificar contra ground truth.
- No se especifican sesgos demograficos ni de escena, ni cuantizaciones soportadas, ni idiomas (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8s
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Video de demostracion: https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner.mp4
- Poster del video: https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/kitti-yolov8s/resolve/main/confusion_matrix_normalized.png
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Paper de KITTI (Geiger et al. 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Referencia del split (Chen et al. 2015, 3DOP): no disponible como enlace en la informacion proporcionada
