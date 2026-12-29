# dronefreak/rdd2022-yolov8n

## Resumen
rdd2022-yolov8n es un detector de objetos YOLOv8 nano afinado para detectar daños en la calzada (grietas longitudinales, grietas transversales, grietas de piel de cocodrilo y baches) sobre el conjunto de datos RDD2022. Lo publica el autor dronefreak bajo la librería Ultralytics, partiendo de los pesos Ultralytics/YOLOv8, y está pensado para inspección de infraestructura, mantenimiento vial y conducción autónoma.

El modelo resuelve la detección automática de cuatro clases de patología del pavimento con un coste computacional mínimo: 3,02 millones de parámetros y 8,7 GFLOPs a 640 px. Se entrenó con la receta reproducible de DetectionBench (50 épocas, batch 32, Adam, lr 0,001) sobre una partición 70/15/15 de las imágenes etiquetadas de RDD2022, obteniendo 58,8 de mAP@50 y 32,05 de mAP@50-95 en el split de test.

Es relevante ahora porque el ecosistema open source de detección de daños viales carece de referencias pequeñas, reproducibles y evaluadas con una misma receta; este modelo ofrece además una tabla comparativa con variantes YOLOv8, YOLO26 y RF-DETR y una latencia de 0,44 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo hace apto para inferencia en tiempo real en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos de una etapa, framework Ultralytics) |
| Parametros totales | 3.022.028 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la model card; exportación a TensorRT bf16 mencionada en la medición de latencia |
| Idiomas soportados | no disponibles (modelo de visión sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento
Se trata de un fine-tuning del modelo Ultralytics/YOLOv8 en su variante nano (n), un detector de una sola etapa con backbone, neck de tipo panel de agregación y cabeza de detección anclada libre, con predicción de cajas y clase en una sola pasada. Según los metadatos, el modelo tiene 3.022.028 parámetros y 8,7 GFLOPs a 640 px.

El entrenamiento se hizo con la receta de DetectionBench: 50 épocas, paciencia de 10, batch 32, imágenes a 640 px, optimizador Adam con lr 0,001 y semilla 0. El dataset es RDD2022 en su versión de dronefreak (partición 70/15/15 de las imágenes etiquetadas públicamente, agregando varios países) con cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole. Se descartó la quinta categoría «other» del dataset original (~6,5k cajas) para alinear la taxonomía con la puntuación del reto CRDDC2022. No se indica uso de RLHF, DPO ni otras técnicas de ajuste posteriores, al tratarse de un modelo de visión.

## Capacidades
- Detección de objetos de cuatro clases de daños viales: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.
- Salida de cajas delimitadoras con puntuación de confianza y clase, estándar en Ultralytics.
- Inferencia sobre imágenes de carretera fijas o flujo de vídeo (paquete ultralytics).
- Exportación a TensorRT bf16 e integración con el pipeline de entrenamiento/validación de Ultralytics.
- No dispone de generación de texto, razonamiento, tool calling, agentes, capacidades multilingües ni modalidades de audio.
- No incluye modo de razonamiento ni visión generativa; es exclusivamente un detector visual.

## Casos de uso
- Inspección de carreteras con vehículo instrumentado: ejecutar el modelo sobre fotogramas de cámara de salpicadero o dron para localizar y clasificar daños en tiempo real; la latencia de 0,44 ms en TensorRT bf16 permite procesar vídeo a alta frecuencia en una GPU de consumo.
- Mantenimiento vial municipal: analizar lotes de imágenes georreferenciadas para generar inventarios de baches y grietas y priorizar reparaciones según densidad por tramo.
- Monitorización de autopistas con drones: aplicar el detector a ortomosaicos o fotogramas de dron para señalar grietas de piel de cocodrilo y baches donde el coste de inspección manual es alto.
- Control de calidad de obras de asfaltado: comparar detecciones antes y después de una reparación para verificar la ausencia de grietas residuales en la superficie tratada.
- Sistemas de alerta para conducción autónoma/ADAS: usar las detecciones de baches como señal de baja latencia (0,44 ms de red, sin NMS) para módulos de planificación de trayectoria o suspensión activa.
- Etiquetado asistido y data mining: pre-anotar grandes lotes de imágenes de RDD2022 o campañas propias con un modelo de 3,2 M de parámetros para acelerar la revisión manual antes de reentrenar con modelos mayores como YOLOv8m o RF-DETR Medium.
- Análisis aérea de vías rurales con hardware limitado: el tamaño de 3,2 M de parámetros permite desplegarlo en Jetson o GPU modestas para clasificar y localizar daños en rutas sin cobertura de inspección frecuente.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test (640 px, validación de Ultralytics con conf 0,001 e IoU 0,7; precisión y recall al mejor F1; precisión medida en PyTorch y latencia en TensorRT bf16):

| Metrica | Valor |
|---|---|
| mAP@50 | 58,8 |
| mAP@50-95 | 32,05 |
| Precision | 62,03 |
| Recall | 56,08 |
| Parametros | 3,2 M |
| FLOPs | 8,7 G a 640 px |
| Latencia | 0,44 ms (2271 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS) |

Resultados por clase (mismo split):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 52,74 | 28,56 |
| transverse_crack | 50,57 | 24,24 |
| alligator_crack | 61,13 | 31,92 |
| pothole | 70,76 | 43,48 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 3,2 M de parámetros y 8,7 GFLOPs a 640 px cabe holgadamente en GPU de consumo, incluso en lotes altos.
- GPU recomendadas: RTX 4070 SUPER (medición del autor), y en general cualquier GPU NVIDIA consumer reciente; también viable en Jetson o T4 para despliegue en borde.
- Cabe en GPU de consumo: sí; por el tamaño del modelo y el bf16 en TensorRT es esperable en tarjetas de gama media y baja.
- Opciones de despliegue: paquete ultralytics (PyTorch), exportación a TensorRT bf16; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: 0,44 ms por imagen (red, sin NMS) con TensorRT bf16, batch 1, en RTX 4070 SUPER, aproximadamente 2271 FPS de red.

## Comparativa con modelos similares
El autor publica en la misma model card un zoo de modelos afinados con la misma receta y evaluación:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n (este modelo) | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Notas de la comparativa: la latencia es con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); YOLOv8 y YOLO26 se evaluaron a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La licencia y demás datos de las alternativas no están detallados en la información disponible.

## Limitaciones y advertencias
- No es comparable con el leaderboard oficial del reto CRDDC2022: el split de test aquí es una porción reservada del 15 % de las imágenes con etiquetas públicas, agregada entre países, y las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Desequilibrio de clases: longitudinal_crack (44,0 %) es la clase más frecuente; pothole (18,1 %) y alligator_crack (17,9 %) son las más raras, lo que provoca diferencias notables de exactitud por clase.
- Taxonomía de solo cuatro clases: se descartó el cajón «other» del dataset original (grietas en bloque, reparaciones, códigos por país, ~6,5k cajas), por lo que esos daños no se detectan.
- Objetos finos y dispersos: cerca de un tercio de las imágenes no contiene daños de la taxonomía, con 1,5 cajas por imagen de media; las grietas son estructuras delgadas que se pierden al reescalar fotogramas de más de 4000 px a la entrada del modelo.
- Mezcla desigual de países y captura: las imágenes proceden de seis países y varios sistemas de captura (móvil, cámara de salpicadero y dron) en proporciones muy distintas; la generalización a regiones o convenciones de daño no vistas no está probada.
- Riesgo de falsos positivos y negativos ligado a la precisión y recall moderados (62,03 % y 56,08 % en test); conviene recalibrar el umbral de confianza por escenario.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de disponibilidad del código fuente en uso en red, lo que puede condicionar integraciones propietarias.
- Datos compartidos bajo CC BY-SA 4.0 (imágenes de RDD2022): revisar los términos del dataset y la atribución antes de redistribuir imágenes o derivados.
- El modelo se entrenó solo para visión de daños viales: no tiene capacidades de lenguaje, agentes ni tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8n
- Dataset: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Artículo RDD2022 (arXiv): https://arxiv.org/abs/2209.08538
