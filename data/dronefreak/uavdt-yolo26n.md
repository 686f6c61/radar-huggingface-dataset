# dronefreak/uavdt-yolo26n

## Resumen

uavdt-yolo26n es un detector de objetos YOLO26n afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas capturadas desde drones en escenarios de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas, de modo que las cifras sean reproducibles y comparables entre arquitecturas. El checkpoint parte del modelo base Ultralytics/YOLO26 en su variante nano.

El modelo resuelve la detección de objetos pequeños (vehículos, principalmente) en vídeo aéreo, un caso especialmente difícil por la escala reducida de los objetivos, el movimiento de cámara y las variaciones de altitud. Con 2.523.962 parámetros y 6,1 GFLOPs a 640 píxeles, está pensado para inferencia en tiempo real en hardware modesto, incluidos dispositivos embebidos a bordo de un dron.

Su relevancia es doble: por un lado, ofrece un punto de referencia público y reproducible para detección aérea; por otro, forma parte de un zoo de modelos (YOLO26, YOLO11, YOLOv10, YOLOv9, YOLOv8, RF-DETR) evaluados sobre el mismo dataset, lo que permite decisiones de selección basadas en datos homogéneos y no en cifras de model cards dispares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante nano; detector denso de una etapa |
| Parametros totales | 2.523.962 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); el repo también incluye safetensors |
| FLOPs | 6,1 GFLOPs a 640 px |
| Tarea | object-detection |
| Framework | Ultralytics (PyTorch) |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

Se trata de un detector de una etapa de la familia YOLO, en concreto la generación YOLO26 de Ultralytics en tamaño nano. La arquitectura sigue el esquema habitual de la familia: backbone convolucional para extracción de características multiescala, cuello de agregación de rasgos y cabeza de predicción densa que regresa cajas y clases directamente, sin etapa de propuestas. La variante nano prioriza el coste computacional (6,1 GFLOPs a 640 px) frente a la precisión, lo que la sitúa en el extremo de menor capacidad de la familia.

El ajuste fino se realizó sobre UAVDT, un conjunto de secuencias aéreas de tráfico con anotaciones de vehículos, y se evaluó con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test. La model card no detalla el número de tokens de imagen, la composición exacta del dataset, la resolución de entrenamiento ni si se aplicaron técnicas de aumento específicas para objetos pequeños. Tampoco se documentan fases de alineación tipo RLHF/DPO, algo que no aplica a un detector. La innovación metodológica relevante no está en el modelo en sí, sino en el marco de evaluación homogénea que permite compararlo con otras arquitecturas bajo condiciones controladas.

## Capacidades

- Detección de objetos en imágenes aéreas, orientada a vehículos y objetivos de pequeña escala.
- Salida estándar de detección: cajas delimitadoras, clases y puntuaciones de confianza.
- Inferencia sobre imágenes sueltas y sobre flujos de vídeo mediante la API de Ultralytics.
- Integración directa con el ecosistema Ultralytics (entrenamiento, validación, exportación, tracking).
- Procesamiento por lotes y ejecución en GPU o CPU.
- Exportación a formatos de despliegue habituales de Ultralytics (ONNX, TensorRT, OpenVINO, entre otros), aunque no se documenta en el repo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Vigilancia de tráfico desde dron: el modelo detecta vehículos en secuencias aéreas y puede alimentar un contador de flujo viario; su bajo coste (6,1 GFLOPs) permite procesar vídeo en tiempo real a bordo.
- Monitorización de aparcamiento en exteriores: con imágenes cenitales de UAV, se localizan vehículos estacionados y se estima ocupación por zonas; la ventana de detección pequeña encaja con la escala típica de un vehículo visto desde 50-100 m de altitud.
- Análisis de congestión urbana: combinado con un tracker (por ejemplo, el módulo de tracking de Ultralytics), permite estimar velocidades y trayectorias a partir de las detecciones frame a frame.
- Búsqueda y rescate asistida: detección de vehículos o unidades en terreno abierto desde UAV en misiones de localización, donde el modelo actúa como primer filtro de candidatos para revisión humana.
- Inspección de infraestructuras lineales: detección de vehículos y elementos en carreteras, vías o recintos industriales grabados desde dron, con despliegue en hardware embebido por su reducido tamaño.
- Generación de datasets y preetiquetado: el checkpoint sirve como anotador automático para curar nuevos datos aéreos, reduciendo el coste de etiquetado manual antes de un reentrenamiento específico.
- Benchmarking interno de detectores: al formar parte del zoo de DetectionBench, se usa como referencia de línea base nano para comparar futuras arquitecturas sobre UAVDT con métricas idénticas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, sin verificación independiente (`verified: false`):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 28,88 |
| mAP@50-95 | 16,79 |
| Precision | 33,14 |
| Recall | 35,66 |
| F1 | 34,36 |

Comparativa dentro del zoo de UAVDT publicado por el autor (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| **YOLO26n (este modelo)** | **28,88** | **16,79** | **33,14** | **35,66** |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |

El patrón es claro: las variantes nano y pequeñas rinden por debajo de las medianas y grandes en mAP, pero con un coste computacional muy inferior. Destaca que los modelos RF-DETR logran precisiones muy superiores (por encima del 70 %) con mAP@50 comparable, lo que sugiere un comportamiento de calibración de confianza distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 para un modelo de 2,6 M de parámetros; en la práctica, el cuello de botella es la resolución de entrada y el tamaño de lote, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también tarjetas de datacenter (A100, H100) si se procesan muchos flujos en paralelo.
- Cabe holgadamente en GPU consumer e incluso en dispositivos embebidos tipo Jetson Orin Nano o Raspberry Pi con acelerador, dado su reducido número de parámetros y FLOPs.
- Opciones de despliegue: Ultralytics (PyTorch) de forma nativa; exportación a ONNX, TensorRT, OpenVINO u otros formatos compatibles con Ultralytics para producción.
- Latencia y throughput: no se han publicado mediciones en la información disponible. Con 6,1 GFLOPs a 640 px, se espera inferencia en tiempo real en GPU consumer, pero no hay cifras oficiales que confirmar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolo26n | 2,6 M | no aplica | 28,88 | AGPL-3.0 | Hugging Face |
| YOLO26s | no disponible | no aplica | 32,98 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO11n | no disponible | no aplica | 28,56 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| RF-DETR Nano | no disponible | no aplica | 32,78 | no disponible | Hugging Face / Roboflow |

Frente a YOLO26s, este checkpoint pierde unos 4,1 puntos de mAP@50 a cambio de un coste computacional menor, lo que lo hace preferible solo cuando el presupuesto de cómputo es el factor limitante. Frente a YOLO11n, la mejora es marginal (0,32 puntos), aunque la comparación no es del todo justa porque YOLO11n tiene otra receta y otro backbone. RF-DETR Nano obtiene mejor mAP@50 y mucha mejor precisión, pero su licencia y requisitos de despliegue no están documentados en la información disponible.

## Limitaciones y advertencias

- Métricas modestas en términos absolutos: un mAP@50 de 28,88 % y un recall de 35,66 % implican que se pierden aproximadamente dos tercios de los objetos anotados en el test de UAVDT; no es adecuado para aplicaciones críticas sin un paso de verificación humana.
- Riesgo elevado de falsos negativos en objetos muy pequeños o parcialmente ocluidos, típico de la detección aérea y agravado por la variante nano.
- Desbalance entre precisión y recall: la precisión (33,14 %) es baja, por lo que habrá falsos positivos frecuentes si se baja el umbral de confianza.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT (tráfico urbano desde dron); el rendimiento fuera de ese dominio (otra altitud, otra cámara, otras clases) no está garantizado ni documentado.
- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el código fuente derivado; para uso comercial cerrado conviene revisar la licencia de Ultralytics y valorar una licencia comercial.
- Resultados no verificados de forma independiente (`verified: false`); las cifras proceden del propio autor.
- No se documentan cuantizaciones ni exportaciones listas para producción; hay que generarlas.
- No se especifican clases del dataset, resolución de entrenamiento ni composición del split, lo que dificulta reproducir el ajuste fino.
- No aplica a tareas de texto, razonamiento o agentes; es exclusivamente un detector visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Referencia arXiv:2606.03748 (citada en los tags del modelo): https://arxiv.org/abs/2606.03748
- Documentación de Ultralytics: https://docs.ultralytics.com
