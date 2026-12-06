# Kuantum-ai1/Falcon1-2.6M-Image

## Resumen

Falcon1-2.6M-Image es un detector de objetos ligero de 2,6 millones de parámetros desarrollado por Kuantum-ai1, derivado de YOLO11n mediante fine-tuning sobre el dataset Pascal VOC. El modelo parte de los pesos de YOLO11n preentrenados en COCO, congela el backbone y entrena únicamente el neck y la cabeza durante 30 épocas, lo que le permite adaptarse a las 20 clases de VOC sin perder las representaciones genéricas aprendidas en COCO. El resultado es un detector que alcanza un 85,4 % de mAP50 en la validación de VOC 2007, por encima del YOLO11n entrenado de forma completa sobre el mismo conjunto.

La relevancia de este modelo radica en su relación entre precisión y coste computacional: con solo 6,5 GFLOPs y un peso de 5,5 MB en formato PyTorch, logra 2,3 ms de inferencia por imagen a 640 px en una GPU T4 (1,1 ms a 320 px). Está pensado para despliegue en dispositivos edge y CPU, con exportación a ONNX disponible para entornos sin PyTorch. La licencia Apache 2.0, con concesión explícita de patentes, facilita su uso comercial.

Se trata de un modelo de visión por computador especializado exclusivamente en detección de objetos, no de un modelo de lenguaje: no genera texto ni razona, sino que localiza y clasifica instancias dentro de las 20 categorías de Pascal VOC. Su utilidad está acotada a ese vocabulario visual concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN de detección de objetos en una etapa, backbone congelado, neck y cabeza entrenados) |
| Parámetros totales | 2,6 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 640 px, hasta 300 detecciones por imagen) |
| Tipos de cuantización | No disponible (el autor solo menciona exportación ONNX en FP32, ~10 MB) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, 5,5 MB) y ONNX (FP32, ~10 MB) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11n, una red neuronal convolucional de detección en una sola etapa. La innovación principal del fine-tuning es la estrategia de congelación: el backbone, preentrenado en COCO, se mantiene fijo (freeze=10), mientras que solo el neck y la cabeza se adaptan a las 20 clases de Pascal VOC. Según el autor, esto reduce el sobreajuste sobre el pequeño dataset de VOC y conserva las características genéricas de COCO, lo que explica que supere al YOLO11n entrenado de forma completa.

El entrenamiento se realizó sobre Pascal VOC 2007 + 2012 (trainval) durante 30 épocas, con batch de 32, tamaño de imagen 640, learning rate 0,01, AMP activado y una única GPU T4, con un tiempo total de 2,05 horas. Las aumentaciones incluyen mosaic, mixup (desactivado en las últimas 10 épocas) y randaugment. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de visión. No se especifica el número exacto de tokens ni la composición detallada del dataset más allá de las particiones trainval de VOC.

## Capacidades

- Detección de objetos en imagen estática con 20 clases de Pascal VOC: aeroplane, bicycle, bird, boat, bottle, bus, car, cat, chair, cow, diningtable, dog, horse, motorbike, person, pottedplant, sheep, sofa, train y tvmonitor.
- Detección multiobjeto con hasta 300 detecciones por imagen.
- Inferencia sobre vídeo fotograma a fotograma (detección por frame, sin tracking).
- Exportación a ONNX para ejecución en CPU y dispositivos edge con onnxruntime u opencv.dnn.
- Ejecución en tiempo real: 2,3 ms por imagen a 640 px en T4; 1,1 ms a 320 px.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Vigilancia y conteo de personas en espacios públicos: el modelo detecta la clase person con un 91,4 % de mAP50 y permite procesar vídeo en tiempo real a 2,3 ms por frame en T4, adecuado para cámaras IP con análisis en el borde.
- Monitorización de tráfico: las clases car (93,6 % mAP50), bus (90,9 %) y motorbike (90,2 %) permiten contar y clasificar vehículos en carreteras o accesos, con inferencia a 1,1 ms a 320 px para despliegues de bajo consumo.
- Control de aforo en comercios: detección de personas por frame con un modelo de 5,5 MB que cabe en dispositivos edge y CPU, sin necesidad de GPU dedicada.
- Inventario y logística en almacenes: detección de objetos como bottle, chair o diningtable en imágenes de estanterías, aunque con menor precisión en objetos pequeños y amontonados (pottedplant 62,9 %, chair 68,8 %).
- Análisis de imágenes aéreas o de drones: la clase aeroplane alcanza el 94,0 % de mAP50, útil para detección de aeronaves en pistas o imágenes aéreas con objetos de tamaño medio.
- Prototipado rápido y educación: al ser un modelo de 5,5 MB con licencia Apache 2.0 y API de Ultralytics, sirve para demostraciones de detección en notebooks o entornos con recursos limitados.
- Aplicaciones de seguridad en el hogar: detección de mascotas (cat 90,8 %, dog 89,5 %) y personas para sistemas de alerta domésticos en CPU.

## Benchmarks y rendimiento

Resultados en el conjunto de validación de Pascal VOC 2007 (4952 imágenes, 12 032 instancias, 20 clases, imagen a 640 px), según el autor:

| Métrica | Valor |
|---|---|
| mAP50 | 85,4 % |
| mAP50-95 | 65,4 % |
| mAP75 | 68,9 % |
| Precision | 83,1 % |
| Recall | 77,4 % |
| F1 | 80,1 % |
| Fitness (0,1·mAP50 + 0,9·mAP50-95) | 67,4 % |
| GFLOPs | 6,5 |
| Inferencia T4 a 640 px | 2,3 ms |
| Inferencia T4 a 320 px | 1,1 ms |
| Tamaño del modelo | 5,5 MB |

Resultados por clase (mAP50 / mAP50-95): aeroplane 94,0 / 71,2; bicycle 88,5 / 66,4; bird 84,1 / 58,9; boat 78,2 / 50,1; bottle 74,9 / 53,9; bus 90,9 / 74,5; car 93,6 / 72,8; cat 90,8 / 70,2; chair 68,8 / 48,1; cow 86,4 / 64,3; diningtable 76,5 / 57,8; dog 89,5 / 67,6; horse 93,5 / 71,9; motorbike 90,2 / 66,7; person 91,4 / 66,1; pottedplant 62,9 / 36,8; sheep 85,7 / 62,4; sofa 80,3 / 60,9; train 91,8 / 68,4; tvmonitor 84,6 / 61,5.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 5,5 MB en FP32 y 6,5 GFLOPs por imagen a 640 px, por lo que cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM.
- GPU recomendadas: T4 (medida por el autor: 2,3 ms a 640 px), así como A100, H100, RTX 4090 o RTX 3060 para mayor throughput; el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU mediante ONNX.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, OpenCV DNN; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de visión.
- Latencia y throughput estimados: 2,3 ms por imagen a 640 px y 1,1 ms a 320 px en T4; el throughput exacto en otras GPU no está disponible.

## Comparativa con modelos similares

Comparativa publicada por el autor sobre la validación de Pascal VOC, imagen a 640 px:

| Modelo | Parámetros | mAP50 | mAP50-95 | Tamaño | Velocidad (T4) |
|---|---|---|---|---|---|
| Falcon1-2.6M (este modelo) | 2,6 M | 85,4 % | 65,4 % | 5,5 MB | 2,3 ms |
| YOLO11n (entrenamiento completo) | 2,6 M | 83,5 % | 62,5 % | 5,5 MB | 2,3 ms |
| YOLOv10n | 2,3 M | 81,8 % | 60,5 % | 5,8 MB | 2,1 ms |
| YOLOv8n | 3,2 M | 82,1 % | 61,2 % | 6,5 MB | 2,8 ms |
| YOLOv5n | 2,5 M | 79,2 % | 58,5 % | 5,3 MB | 2,5 ms |
| MobileNet + SSD | 6,8 M | 73,8 % | 49,2 % | 27 MB | 4,5 ms |
| YOLO11n (COCO, sin fine-tuning en VOC) | 2,6 M | 35,0 % | 22,0 % | 5,5 MB | 2,3 ms |

Todos los modelos comparados emplean licencias permisivas habituales (Apache 2.0 o similar) y están disponibles públicamente en sus respectivos repositorios; el autor no detalla las licencias individuales de cada alternativa.

## Limitaciones y advertencias

- Peor precisión en objetos pequeños y amontonados: pottedplant (62,9 % mAP50), chair (68,8 %) y bottle (74,9 %) son las clases más débiles, típico de detectores ligeros.
- Confusión en condiciones de poca luz o posturas inusuales: el autor cita el ejemplo de un gato negro tumbado de lado con poca luz confundido con un perro.
- Vocabulario cerrado: solo conoce las 20 clases de Pascal VOC; no detecta clases de COCO fuera de ese conjunto.
- Sin tracking: realiza detección por fotograma, no seguimiento de objetos entre frames.
- Riesgo de falsos positivos y negativos inherente a la detección en una etapa; el recall del 77,4 % implica que aproximadamente una de cada cuatro instancias no se detecta.
- Licencia Apache 2.0: permite uso comercial y personal, con concesión explícita de patentes; no se identifican restricciones adicionales en la información disponible.
- El modelo es de visión: no debe evaluarse con métricas de lenguaje ni usarse para tareas de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Kuantum-ai1/Falcon1-2.6M-Image
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Dataset Pascal VOC: http://host.robots.ox.ac.uk/pascal/VOC/
- No se han encontrado en la información proporcionada papers, blogs ni demos adicionales del autor.
