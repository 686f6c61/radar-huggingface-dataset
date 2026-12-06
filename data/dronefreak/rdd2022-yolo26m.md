# dronefreak/rdd2022-yolo26m

## Resumen

YOLO26m finetuneado sobre RDD2022 es un detector de objetos de la familia YOLO26 de Ultralytics, especializado en la detección de daños en la calzada (grietas longitudinales, grietas transversales, grietas de cocodrilo y baches). Lo publica el usuario dronefreak como parte de DetectionBench, un marco de trabajo para comparar detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas sobre distintos conjuntos de datos del mundo real.

El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ajusta sobre el conjunto de datos RDD2022 (Road Damage Dataset 2022), con 21,8 millones de parámetros y 75,4 GFLOPs a 640 px. Es, por tanto, un detector de una sola etapa, denso y en tiempo real, orientado a la inspección de infraestructuras y a la conducción autónoma, no un modelo generativo.

Su relevancia actual es doble: por un lado, ofrece un punto de referencia reproducible para la detección de daños en carretera con métricas declaradas (mAP@50 de 61,24 % y mAP@50-95 de 33,38 % en el split de test); por otro, su licencia AGPL-3.0 y su reducido tamaño lo hacen fácil de desplegar en entornos de borde, aunque con implicaciones legales importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 21.835.248 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, librería ultralytics) |
| FLOPs | 75,4 B a 640 px |
| Tarea | object-detection (4 clases) |
| Dataset de entrenamiento | dronefreak/RDD2022 |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en su variante "m" (medium), una arquitectura de una sola etapa con backbone convolucional y cabeza de detección densa, entrenada con la librería Ultralytics. El ajuste fino se realizó con el toolkit DetectionBench, que impone una receta común de entrenamiento (50 épocas configuradas y efectivamente ejecutadas, paciencia de early stopping de 10, batch de 16, imagen de 640 px, optimizador Adam con tasa de aprendizaje inicial de 0,001 y semilla 0). No se documentan en la información disponible detalles sobre la composición exacta del dataset, aumentos de datos, ni fases de RLHF/DPO (no aplicables a un detector).

La innovación principal no está en la arquitectura, sino en la metodología: DetectionBench entrena y evalúa todos los modelos con recetas y métricas idénticas, lo que permite comparaciones justas entre familias (YOLOv8, YOLO26, RF-DETR) sobre el mismo conjunto de datos. El modelo detecta cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole.

## Capacidades

- Detección de objetos en imágenes: localiza y clasifica cuatro tipos de daño en la calzada (grietas longitudinales, transversales, de cocodrilo y baches).
- Inferencia en tiempo real: 75,4 GFLOPs a 640 px y 21,9 M de parámetros, adecuado para vídeo o flujos de inspección de alto volumen.
- Salida con cajas delimitadoras y puntuaciones de confianza, integrable en pipelines de visión por computador.
- Umbral de confianza configurable en la predicción (por ejemplo, conf=0.25 en el ejemplo de la model card).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo puramente visual).
- Capacidades especiales: no se documentan modos thinking, visión multimodal ni audio.

## Casos de uso

- Inspección de carreteras con vehículos equipados con cámara: el modelo detecta grietas y baches en imágenes a 640 px, lo que permite generar inventarios de daños a partir de grabaciones de dashcam o drones sin intervención manual.
- Mantenimiento predictivo de infraestructuras: integrado en un pipeline que procesa imágenes periódicas de la misma vía, permite priorizar reparaciones según la evolución de las grietas y los baches detectados.
- Conducción autónoma y asistencia al conductor: la detección de baches y grietas de cocodrilo puede alimentar sistemas de alerta o de ajuste de suspensión, gracias a su bajo coste computacional (75,4 GFLOPs) apto para hardware embebido.
- Auditoría de calidad de obra: comparar la salida del modelo sobre imágenes de recepción de firmes permite detectar defectos tempranos y documentar el estado antes de la entrega.
- Procesamiento a gran escala de imágenes satelitales o de dron: el reducido tamaño del modelo (21,9 M de parámetros) permite desplegarlo en lotes sobre GPU de gama media para analizar miles de imágenes por hora.
- Benchmarking interno de detectores: al formar parte de DetectionBench, sirve como referencia reproducible para comparar nuevos modelos o recetas de entrenamiento sobre RDD2022 con métricas idénticas.
- Aplicaciones móviles de reporte ciudadano: un usuario fotografía un bache y el modelo, ejecutado en el dispositivo o en un servidor ligero, clasifica y localiza el daño para enviarlo a la autoridad competente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 61,24 |
| mAP@50-95 | 33,38 |
| Precision | 63,7 |
| Recall | 57,27 |
| F1 | 60,32 |

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 56,38 | 30,43 |
| transverse_crack | 53,10 | 25,71 |
| alligator_crack | 61,55 | 32,20 |
| pothole | 73,94 | 45,18 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,9 M de parámetros y 75,4 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en GPU de consumo (estimación orientativa inferior a 1 GB en FP32 para los pesos, sin contar activaciones).
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput se recomiendan A100, H100, L4 o RTX 4090; para despliegue en borde, Jetson Orin o RTX de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos pocos GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: librería Ultralytics (PyTorch), exportación a ONNX/TensorRT/OpenVINO mediante las utilidades de Ultralytics (no documentada explícitamente en la model card), y descarga vía huggingface_hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa sobre RDD2022 según la model card del autor (métricas declaradas, no verificadas):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Parametros | Licencia |
|---|---|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | no disponible | no disponible |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | no disponible | no disponible |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | no disponible | AGPL-3.0 (Ultralytics) |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | no disponible | AGPL-3.0 (Ultralytics) |
| **YOLO26m (este modelo)** | **61,24** | **33,38** | **63,70** | **57,27** | **21,9 M** | **AGPL-3.0** |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | no disponible | AGPL-3.0 (Ultralytics) |
| YOLO11x | 51,05 | 26,54 | 56,64 | 49,54 | no disponible | AGPL-3.0 (Ultralytics) |

Los modelos RF-DETR superan a este YOLO26m en mAP@50 y mAP@50-95, mientras que YOLOv8m queda ligeramente por encima en mAP@50 pero por debajo en mAP@50-95. YOLO26m se sitúa en la zona media de la tabla, con un rendimiento muy próximo a YOLO26s y YOLOv8s.

## Limitaciones y advertencias

- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; proceden del propio autor y no han sido replicados de forma independiente.
- Sesgos del dataset: RDD2022 está compuesto por imágenes de carreteras de varios países; el rendimiento puede degradarse en condiciones de iluminación, clima o tipos de firme no representados en el conjunto de entrenamiento.
- Riesgo de falsos positivos y negativos: con una precisión del 63,7 % y un recall del 57,27 %, el modelo deja sin detectar una proporción significativa de daños reales y genera falsas alarmas; no es adecuado como único criterio para decisiones críticas de seguridad.
- Clases limitadas: solo detecta cuatro tipos de daño; no cubre otras patologías del firme (baches profundos, desprendimientos, marcas viales, etc.).
- Sin capacidades de lenguaje ni multilingües: no es un modelo conversacional; cualquier uso en asistentes requiere un sistema adicional.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el código fuente del sistema que integre el modelo; conviene revisar las implicaciones legales antes de desplegarlo en producción. Ultralytics ofrece licencias comerciales alternativas para sus modelos.
- Sin datos de cuantización ni de exportación documentados: la model card solo menciona safetensors y best.pt, por lo que el despliegue en formatos optimizados requiere trabajo adicional.
- Contexto de imagen fijo a 640 px en el entrenamiento: resoluciones muy distintas pueden afectar a la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26m
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper referenciado en los tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
