# dronefreak/uavdt-yolov9t

## Resumen

UAVDT-YOLOv9t es un detector de objetos YOLOv9t afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas capturadas con drones en escenarios de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un framework que busca reproducir de forma homogénea el entrenamiento y la evaluación de detectores modernos sobre múltiples conjuntos de datos reales, con recetas idénticas y métricas comparables.

El modelo resuelve la detección de vehículos (coches, camiones, autobuses) en imágenes aéreas de baja altitud, donde los objetos son pequeños, aparecen muy densos y presentan oclusiones frecuentes. Se trata de un fine-tuning de la variante tiny de YOLOv9 (Ultralytics), con solo 2,02 millones de parámetros y 8,5 GFLOPs a 640 px, lo que lo convierte en un candidato para inferencia en tiempo real sobre hardware modesto, incluidos dispositivos embarcados en el propio dron.

Su relevancia es doble: por un lado, ofrece un punto de referencia reproducible dentro del zoo de modelos de UAVDT publicado por DetectionBench; por otro, demuestra que variantes ultraligeras de YOLO pueden entrenarse y evaluarse con la misma disciplina que modelos mucho mayores, algo útil para investigaciones de detección de objetos pequeños en imágenes aéreas. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny), CNN de detección de una etapa |
| Parametros totales | 2.021.769 (2,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; admite exportación a ONNX/TensorRT vía Ultralytics) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, best.pt (PyTorch) |
| Framework | Ultralytics YOLO |
| Entrada | imágenes RGB, resolución de entrenamiento 640 px |
| FLOPs | 8,5 GFLOPs a 640 px |
| Tarea | object-detection (detección de vehículos en imágenes aéreas) |

## Arquitectura y entrenamiento

El modelo parte de YOLOv9t, la variante más pequeña de la familia YOLOv9, una arquitectura CNN de detección de una sola etapa con cuello PAN y cabezas de predicción ancladas. YOLOv9 introduce el concepto de Programmable Gradient Information (PGI) y la arquitectura GELAN, orientadas a mitigar la pérdida de información en las capas profundas y a mejorar la eficiencia del entrenamiento. La variante tiny reduce drásticamente el número de canales y bloques, quedando en 2,1 M de parámetros y 8,5 GFLOPs por imagen a 640 px.

El fine-tuning se realizó sobre el conjunto UAVDT, que contiene secuencias de vídeo aéreas de tráfico urbano con anotaciones de vehículos. La model card no detalla el número de épocas, el tamaño del conjunto de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento específicas para objetos pequeños, por lo que esos datos deben considerarse no disponibles. La evaluación se llevó a cabo con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test, lo que garantiza comparabilidad con el resto de modelos del zoo. No se menciona el uso de RLHF ni de técnicas de alineación, algo esperable en un detector.

## Capacidades

- Detección de objetos en imágenes aéreas: identifica vehículos (coches, camiones, autobuses) en escenas de tráfico capturadas con dron.
- Detección de objetos pequeños: diseñado y evaluado específicamente sobre UAVDT, un benchmark con objetos de pocos píxeles y alta densidad.
- Inferencia en tiempo real: con 2,1 M de parámetros y 8,5 GFLOPs, es adecuado para vídeo a alta velocidad de fotogramas en hardware limitado.
- Integración con el ecosistema Ultralytics: carga mediante `YOLO()`, predicción con `model.predict()`, exportación a ONNX, TensorRT y otros formatos.
- Procesamiento por lotes y sobre vídeo: la API de Ultralytics permite pasar imágenes, directorios, streams y fuentes de vídeo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Vigilancia de tráfico aéreo: procesar secuencias de vídeo de drones sobre carreteras para contar vehículos y estimar densidad de tráfico; el modelo está entrenado exactamente sobre ese dominio (UAVDT) y su bajo coste computacional permite analizar streams en tiempo real.
- Monitorización de aparcamientos: detectar vehículos en imágenes cenitales de parkings para calcular ocupación; la resolución de 640 px y el reducido número de parámetros permiten desplegarlo en un Jetson Nano o Raspberry Pi con acelerador.
- Análisis de congestión urbana: integrar las detecciones en un pipeline de seguimiento (por ejemplo, ByteTrack) para estimar flujos y velocidades de vehículos a partir de las cajas delimitadoras.
- Investigación en detección de objetos pequeños: servir como baseline reproducible dentro de DetectionBench para comparar recetas de aumento de datos, resoluciones de entrada o arquitecturas sobre UAVDT.
- Inspección de infraestructuras viarias: sobrevolar autopistas o intersecciones para detectar vehículos parados, accidentes o acumulaciones anómalas, con inferencia a bordo del dron.
- Prototipado rápido en visión por computador: al ser un checkpoint ultraligero con API Ultralytics, es útil para validar pipelines de detección antes de escalar a modelos mayores como YOLOv9e o RF-DETR.
- Docencia y experimentación: su tamaño mínimo permite entrenar y evaluar variantes en una sola GPU de consumo, facilitando prácticas sobre fine-tuning de detectores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT con el pipeline de DetectionBench (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 29,42 |
| mAP@50-95 | 17,03 |
| Precision | 35,75 |
| Recall | 36,47 |
| F1 | 36,1 |

Comparativa dentro del zoo de UAVDT de DetectionBench (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| **YOLOv9t (este modelo)** | **29,42** | **17,03** | **35,75** | **36,47** |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |

El modelo se sitúa en la zona media-baja del zoo en mAP@50, aunque con solo 2,1 M de parámetros, muy por debajo de las variantes m, l y x. Destaca el salto de precisión de los modelos RF-DETR del zoo, que superan el 70 % frente al 35,75 % de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el modelo (2,1 M de parámetros, unos 8 MB de pesos); el consumo real lo domina el tamaño del lote y la resolución de entrada, típicamente 1-2 GB en FP16 a 640 px.
- GPU recomendadas: cualquier GPU moderna sirve; para máxima velocidad, A100, H100, L4 o RTX 4090. Para despliegue embarcado, Jetson Orin Nano, Jetson Nano o Raspberry Pi 5 con acelerador Coral o Hailo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para imágenes sueltas.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), exportación a ONNX Runtime, TensorRT, OpenVINO, TFLite y CoreML. No hay soporte nativo documentado para vLLM, llama.cpp ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; con 8,5 GFLOPs a 640 px se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9t (este modelo) | 2,1 M | 29,42 | 17,03 | AGPL-3.0 | Hugging Face |
| YOLOv9s | no disponible | 31,82 | 18,71 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO11n | no disponible | 28,56 | 16,30 | AGPL-3.0 (Ultralytics) | Ultralytics |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | no disponible | DetectionBench / Roboflow |

Frente a YOLOv9s, este modelo pierde unos 2,4 puntos de mAP@50 pero reduce parámetros y cómputo, lo que lo hace preferible cuando el presupuesto energético o de latencia es crítico. Frente a YOLO11n, gana ligeramente en mAP@50 y recall. Los RF-DETR del mismo zoo logran mejor mAP y precisión muy superior, a costa de un coste computacional mayor y una licencia distinta.

## Limitaciones y advertencias

- Rendimiento modesto: un mAP@50 de 29,42 % y un mAP@50-95 de 17,03 % son bajos en términos absolutos; el modelo falla con frecuencia en objetos muy pequeños, ocluidos o con movimiento rápido.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT (tráfico urbano aéreo), por lo que su generalización a otras altitudes, sensores, condiciones meteorológicas o tipos de objeto no está garantizada.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la AGPL, lo que puede obligar a liberar el código del servicio que lo integre; conviene revisarlo con asesoría legal antes de producción.
- Sin verificación independiente: las métricas las declara el autor y no han sido validadas por terceros.
- Sin información sobre datos de entrenamiento: no se detallan épocas, aumentos de datos ni composición exacta del split, lo que dificulta reproducir el resultado.
- Riesgo de falsos positivos y negativos en escenas densas: la precisión y el recall rondan el 36 %, de modo que en aplicaciones críticas se recomienda combinar con seguimiento temporal y umbrales de confianza ajustados.
- Sin soporte multilingüe, de texto ni de agentes: no es adecuado para tareas de lenguaje.
- Documentación escasa: la model card no incluye instrucciones de entrenamiento ni curvas de aprendizaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9t
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo banner del modelo: https://huggingface.co/dronefreak/uavdt-yolov9t/resolve/main/assets/demo_banner.mp4
