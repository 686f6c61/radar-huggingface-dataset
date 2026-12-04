# iaac-maai/day4-example-ppe-detector

## Resumen

El modelo `iaac-maai/day4-example-ppe-detector` es un detector de objetos basado en Ultralytics YOLO26s, afinado para la detección de equipos de protección individual (EPI) y objetos relacionados en obras de construcción: cascos, chalecos de alta visibilidad, mascarillas, personas, conos de seguridad, maquinaria y vehículos, incluyendo además las clases negativas de personas sin casco, sin chaleco y sin mascarilla. Lo desarrolla el equipo del curso AI Methods I del IAAC (Institute for Advanced Architecture of Catalonia) como ejemplo práctico para la sesión 4 del programa MaAI 2026/27.

Se trata de un modelo de visión por computador de 9,5 millones de parámetros y 20,8 GFLOPs, construido sobre `yolo26s.pt` preentrenado en COCO y afinado durante 40 épocas sobre aproximadamente 2.600 imágenes etiquetadas del dataset público Construction Site Safety de Roboflow. Su relevancia es fundamentalmente docente: permite a estudiantes sin GPU propia experimentar con detección de objetos en el dominio de la construcción sin necesidad de entrenar desde cero.

El modelo se distribuye bajo licencia AGPL-3.0, en formato PyTorch (`model.pt`, 20 MB), y está pensado para análisis agregados y aproximados de imágenes de obra, no para decisiones individuales ni para uso crítico de seguridad sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26s (detector de objetos de una etapa) |
| Parametros totales | 9,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada redimensionada a 640 × 640 px) |
| Tipos de cuantizacion | no disponible (solo se publican pesos PyTorch en `model.pt`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`model.pt`) para la librería Ultralytics |

## Arquitectura y entrenamiento

YOLO26s es un detector de objetos de una etapa de la familia YOLO de Ultralytics, con 9,5 millones de parámetros y 20,8 GFLOPs por inferencia a 640 × 640 píxeles. El modelo parte de los pesos `yolo26s.pt` preentrenados en COCO (80 clases cotidianas) y se afina sobre el dataset Construction Site Safety, que contiene 2.605 imágenes de entrenamiento, 114 de validación y 82 de test, todas a 640 × 640 píxeles y bajo licencia CC BY 4.0. La salida son cajas delimitadoras (x1, y1, x2, y2 en píxeles), una de las 10 clases y una confianza entre 0 y 1.

El afinado se realizó durante 40 épocas con tamaño de imagen 640, batch 16, optimizador y esquema de learning rate por defecto de Ultralytics, precisión mixta y `seed=42`. Se aplicaron aumentos de datos estándar (mosaic desactivado en las últimas 10 épocas, escalado aleatorio, traslación, volteo horizontal y cambios de color). El entrenamiento completo llevó 33 minutos en una única GPU NVIDIA RTX 4050 Laptop de 6 GB. Se seleccionaron los pesos de la época con mejor puntuación de validación (`best.pt`) y el conjunto de test se usó una sola vez al final. El conjunto de entrenamiento contiene copias aumentadas generadas por el autor del dataset, por lo que el número de fotografías distintas es menor que el de ficheros, y las clases están desbalanceadas (9.532 cajas de `Person` frente a unas 1.550–1.650 de `vehicle` y `Mask`).

## Capacidades

- Detección de objetos con cajas delimitadoras, clase y confianza sobre imágenes de obra.
- Diez clases: `Hardhat`, `Mask`, `NO-Hardhat`, `NO-Mask`, `NO-Safety Vest`, `Person`, `Safety Cone`, `Safety Vest`, `machinery` y `vehicle`.
- Detección de clases negativas (personas sin casco, sin mascarilla o sin chaleco), útil para análisis agregados de cumplimiento.
- Procesamiento de imágenes de tamaño arbitrario, redimensionadas internamente a 640 × 640.
- Inferencia rápida: unos 0,1 s por imagen en CPU de portátil (Intel i7-12700H) y unos 35 ms en GPU de portátil (RTX 4050).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un modelo de visión.

## Casos de uso

- Docencia y aprendizaje de detección de objetos: el modelo sirve como ejemplo funcional en el notebook del curso para que estudiantes sin GPU puedan ejecutar inferencia y analizar resultados sin entrenar.
- Análisis agregado de cumplimiento de EPI en fotografías de obra: contar la proporción de personas con y sin casco o chaleco en un lote de imágenes para obtener estadísticas aproximadas de la obra.
- Auditoría visual de documentación fotográfica: procesar archivos de imágenes de inspección para etiquetar automáticamente presencia de cascos, chalecos y conos, facilitando la revisión posterior por parte de un técnico.
- Prototipado de pipelines de visión para el entorno construido: usar el modelo como bloque base en un flujo que combine detección con segmentación (por ejemplo, SAM, según el notebook del curso) para experimentar con arquitecturas completas.
- Investigación académica sobre detección en dominios específicos: comparar el rendimiento de YOLO26s frente a otras variantes sobre el dataset Construction Site Safety como referencia reproducible.
- Monitorización no crítica de maquinaria y vehículos en imágenes de obra: identificar excavadoras, camiones y vehículos en fotografías para inventarios aproximados o análisis de ocupación del espacio.
- Generación de datasets etiquetados de forma asistida: usar las detecciones como preetiquetado para revisión y corrección manual en la construcción de nuevos conjuntos de datos.

## Benchmarks y rendimiento

Resultados globales publicados en la model card:

| Split | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---|---|---|
| Validación (114 imágenes) | 0,844 | 0,550 | 0,913 | 0,759 |
| Test (82 imágenes, usado una vez) | 0,780 | 0,500 | 0,877 | 0,732 |

Resultados por clase en el conjunto de test (de más débil a más fuerte, según los datos disponibles):

| Clase | Cajas en test | Precision | Recall | AP50 | AP50-95 |
|---|---|---|---|---|---|
| Safety Cone | 92 | 0,77 | 0,48 | 0,52 | 0,24 |
| NO-Hardhat | 41 | 0,79 | 0,59 | 0,56 | 0,34 |
| Mask | 28 | 0,95 | 0,75 | 0,75 | 0,55 |
| vehicle | 41 | 0,82 | 0,68 | 0,76 | 0,48 |
| NO-Mask | 79 | 0,88 | 0,70 | 0,80 | 0,35 |
| NO-Safety Vest | 90 | no disponible | no disponible | no disponible | no disponible |

El autor del dataset reporta, como referencia, un mAP50 de validación de 0,81 (mAP50-95 de 0,51) para un YOLOv8n entrenado durante 100 épocas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 20 MB en PyTorch y cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: funciona en RTX 4050 Laptop (6 GB) a unos 35 ms por imagen; GPUs superiores (RTX 4090, A100, H100) reducirán la latencia, aunque el cuello de botella no es la memoria.
- Cabe en cualquier GPU consumer moderna e incluso en CPU: unos 0,1 s por imagen en un Intel i7-12700H.
- Opciones de despliegue: librería Ultralytics (Python), exportación a formatos compatibles con Ultralytics (ONNX, TensorRT, etc., no documentada en la model card), y ejecución en CPU o GPU.
- Latencia y throughput: aproximadamente 35 ms/imagen en RTX 4050 Laptop y 100 ms/imagen en CPU i7-12700H; el throughput agregado no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP50 (test o val.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iaac-maai/day4-example-ppe-detector (YOLO26s) | 9,5 M | 640 × 640 px | 0,780 (test) / 0,844 (val.) | AGPL-3.0 | Hugging Face |
| YOLOv8n (referencia del autor del dataset) | no disponible | 640 × 640 px | 0,81 (val.) | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLO26s base (COCO) | 9,5 M | 640 × 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

La comparación directa con YOLOv8n no es estrictamente equivalente: el YOLOv8n de referencia se entrenó 100 épocas frente a las 40 de este modelo, y las métricas corresponden a validación en un caso y a test en el otro. No se dispone de datos de otros detectores de EPI comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo docente: no debe usarse para decisiones sobre trabajadores individuales (disciplina, pago, acceso a la obra).
- No apto para uso crítico de seguridad sin verificación humana: el modelo pierde aproximadamente un tercio de las personas sin casco (recall de 0,59 en `NO-Hardhat` en test).
- Rendimiento débil en clases minoritarias: `Safety Cone` obtiene AP50 de 0,52 y AP50-95 de 0,24; `NO-Safety Vest` no tiene métricas completas publicadas.
- Conjuntos de validación y test muy pequeños (114 y 82 imágenes), por lo que las métricas tienen una incertidumbre de varios puntos porcentuales.
- Dominio limitado: no funciona bien con imágenes muy distintas al entrenamiento (drones, vistas cenitales, noche, térmicas, personas muy lejanas).
- El conjunto de entrenamiento contiene copias aumentadas, lo que reduce la diversidad real de las imágenes.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; revisar compatibilidad antes de uso comercial.
- Requiere informar a los trabajadores monitorizados; no debe usarse para vigilancia no consentida.
- Riesgo de falsos positivos y negativos en condiciones de iluminación adversas o oclusiones, no cuantificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day4-example-ppe-detector
- Repositorio del curso (notebook `Day_4/docs/03_object_detection_yolo_sam.ipynb`): https://github.com/iaac-maai/2627-t1-aim1-course
- Dataset en Roboflow Universe: https://universe.roboflow.com/roboflow-universe-projects/construction-site-safety
- Dataset en Kaggle: https://www.kaggle.com/datasets/snehilsanyal/construction-site-safety-image-dataset-roboflow
- Curvas de entrenamiento: https://huggingface.co/iaac-maai/2627-t1-aim1-example-ppe-detector/resolve/main/training_curves.png
