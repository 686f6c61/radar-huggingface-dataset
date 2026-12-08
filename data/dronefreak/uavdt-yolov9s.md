# dronefreak/uavdt-yolov9s

## Resumen

uavdt-yolov9s es un detector de objetos YOLOv9s afinado por el autor dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de imágenes aéreas capturadas desde drones para detección de vehículos y tráfico. El modelo parte de los pesos preentrenados de Ultralytics/YOLOv9 y se entrena y evalúa dentro de DetectionBench, un marco que busca reproducir recetas de entrenamiento idénticas y métricas homogéneas para comparar detectores modernos sobre múltiples conjuntos de datos reales.

Se trata de un modelo de visión por computador puramente convolucional, con 7.319.353 parámetros y 27.6 GFLOPs a 640 píxeles, orientado a la detección de objetos pequeños en escenas aéreas. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto, y su salida son cajas delimitadoras con clases sobre imágenes.

Su relevancia radica en la transparencia de la evaluación: el autor publica una tabla comparativa (model zoo) donde el mismo conjunto UAVDT se evalúa con más de veinte variantes de YOLO y RF-DETR bajo la misma receta, lo que permite situar el rendimiento de cada arquitectura sin sesgos de configuración. Con 49 descargas y sin likes, es un checkpoint de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9s (detector convolucional de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 7.319.353 (7.3M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un modelo Ultralytics es compatible con exportación a FP16/INT8 vía el framework, pero no se documenta en la model card |
| Idiomas soportados | no disponibles (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, cargable con Ultralytics) |
| Carga computacional | 27.6 GFLOPs a 640 px |
| Modelo base | Ultralytics/YOLOv9 |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Framework | ultralytics (PyTorch) |

## Arquitectura y entrenamiento

YOLOv9s es un detector de objetos de una etapa perteneciente a la familia YOLOv9, que introduce técnicas como Programmable Gradient Information (PGI) y Generalized Efficient Layer Aggregation Network (GELAN) para mitigar la pérdida de información en redes profundas y mejorar la eficiencia de parámetros. La variante "s" (small) es la segunda más pequeña de la familia, con 7.3M de parámetros y 27.6 GFLOPs a resolución de 640 píxeles, lo que la sitúa en el rango de modelos ligeros aptos para inferencia en tiempo real.

El entrenamiento se realizó mediante fine-tuning sobre el conjunto UAVDT, un benchmark de imágenes aéreas de drones con anotaciones de vehículos en escenarios de tráfico urbano y carretera. La model card no detalla el número de épocas, la composición exacta del dataset, el tamaño de las imágenes ni si se aplicaron técnicas de aumento de datos específicas; únicamente indica que la receta y la evaluación siguen el pipeline estándar de DetectionBench (`detectionbench-evaluate`). No se menciona RLHF, DPO ni ningún proceso de alineación, algo esperable en un detector visual. Tampoco se documentan innovaciones adicionales más allá de las propias de la arquitectura YOLOv9.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas desde drones (UAV), con foco en vehículos y escenas de tráfico.
- Detección de objetos pequeños, una de las dificultades principales de las imágenes aéreas, gracias a la resolución de entrada de 640 px y a la arquitectura YOLOv9.
- Salida estándar de detección: cajas delimitadoras, clases y puntuaciones de confianza, consumible mediante la API de Ultralytics (`model.predict`).
- Inferencia sobre imágenes individuales y, por extensión del framework, sobre vídeo y streams, aunque la model card solo demuestra imagen y clips de vídeo de ejemplo.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo detecta vehículos en imágenes de drones, adecuado para monitorización de flujo y ocupación en carreteras y entornos urbanos donde no hay cámaras fijas.
- Análisis de imágenes de UAV en investigación: sirve como baseline reproducible para comparar nuevas arquitecturas de detección sobre UAVDT, ya que el autor publica la receta y las métricas en DetectionBench.
- Seguimiento de vehículos en vídeo: combinado con un tracker del ecosistema Ultralytics, permite seguir vehículos entre fotogramas en clips aéreos, útil para estimación de trayectorias.
- Monitorización de aparcamientos o infraestructuras: con 7.3M de parámetros y 27.6 GFLOPs, puede ejecutarse en hardware modesto embarcado en el propio dron o en una estación en tierra.
- Detección en tiempo casi real en edge: su tamaño reducido permite desplegarlo en GPUs de consumo o aceleradores embebidos para procesar fotogramas a bordo.
- Generación de datasets anotados: usar el modelo como preetiquetador para acelerar la anotación de nuevas imágenes aéreas, revisando después las detecciones de baja confianza.
- Docencia y prototipado: ejemplo práctico de fine-tuning de YOLOv9 con Ultralytics y evaluación con un pipeline estandarizado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 31.82 |
| mAP@50-95 | 18.71 |
| Precision | 39.83 |
| Recall | 38.12 |
| F1 Score | 38.96 |

Comparativa dentro del model zoo de UAVDT publicado por el autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33.43 | 19.56 | 38.14 | 39.84 |
| RF-DETR Medium | 33.28 | 20.54 | 73.03 | 70.03 |
| YOLO26s | 32.98 | 19.61 | 43.86 | 40.38 |
| RF-DETR Nano | 32.78 | 20.31 | 73.6 | 66.98 |
| RF-DETR Small | 32.62 | 20.21 | 73.83 | 71.63 |
| YOLOv9s (este modelo) | 31.82 | 18.71 | 39.83 | 38.12 |
| YOLOv8m | 31.42 | 18.8 | 40.27 | 37.79 |
| YOLO11m | 30.47 | 17.71 | 37.7 | 37.01 |
| YOLOv10m | 30.12 | 17.33 | 40.13 | 35.68 |
| YOLOv9m | 29.43 | 16.97 | 35.92 | 35.7 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia por lotes pequeños, dado el tamaño de 7.3M de parámetros; en la práctica, el consumo depende más del tamaño de imagen y del lote que del propio modelo.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento o lotes grandes se recomiendan A100, H100 o RTX 4090; para inferencia en producción, T4, L4, RTX 3060 o superiores.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y modelos integrados con soporte CUDA; también puede ejecutarse en CPU para pruebas.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO y TFLite mediante el propio framework; también es posible servir el modelo con TorchServe o FastAPI.
- Latencia y throughput: no disponibles en la información proporcionada; los 27.6 GFLOPs a 640 px sitúan al modelo en el rango de tiempo real en GPUs modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolov9s | 7.3M | no aplica | 31.82 | AGPL-3.0 | Hugging Face |
| RF-DETR Small | no disponible | no aplica | 32.62 | no disponible en la informacion | Hugging Face / repo del autor |
| YOLO26s | no disponible | no aplica | 32.98 | no disponible en la informacion | Hugging Face / repo del autor |
| YOLOv8m | no disponible | no aplica | 31.42 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

Los tres comparadores superan ligeramente a uavdt-yolov9s en mAP@50 sobre UAVDT, aunque las diferencias son de 0.8 a 1.6 puntos. Destaca el caso de RF-DETR Small, con una precisión y un recall muy superiores (73.83 y 71.63 frente a 39.83 y 38.12), lo que sugiere un comportamiento de detección bastante distinto. No se dispone de datos de parámetros ni de licencia de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El mAP@50-95 de 18.71 es bajo en términos absolutos; el modelo no es adecuado para aplicaciones que exijan alta precisión de localización.
- La precisión y el recall rondan el 38-40 %, lo que implica un número elevado de falsos positivos y falsos negativos en escenarios reales.
- Entrenado específicamente sobre UAVDT; probablemente generaliza mal a otras cámaras, altitudes, condiciones meteorológicas o clases de objetos distintas.
- No se documentan sesgos del dataset ni la composición demográfica o geográfica de UAVDT en la model card.
- Riesgo de alucinación en el sentido de detecciones espurias: cajas con confianza media sobre regiones sin objeto, especialmente en texturas complejas.
- La licencia AGPL-3.0 impone obligaciones copyleft para uso en red; conviene revisar su compatibilidad antes de integrarlo en productos comerciales cerrados.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje, pero tampoco se documentan limitaciones de resolución, iluminación o clima.
- El repo tiene 0.0 GB declarados y 49 descargas, lo que sugiere un proyecto de investigación con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLOv9: https://github.com/ultralytics/ultralytics
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper de YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
