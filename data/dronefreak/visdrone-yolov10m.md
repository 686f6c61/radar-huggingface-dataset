# dronefreak/visdrone-yolov10m

## Resumen

visdrone-yolov10m es un detector de objetos YOLOv10m afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET, un benchmark de imágenes aéreas capturadas con drones. El modelo parte de los pesos oficiales de Ultralytics YOLOv10 y se ha entrenado y evaluado dentro del marco DetectionBench, un proyecto que busca reproducir con recetas idénticas la comparación entre detectores modernos sobre varios conjuntos de datos reales. Con 16,56 millones de parámetros y 64,5 GFLOPs a 640 píxeles, es un modelo de tamaño medio orientado a detección en tiempo real.

La relevancia de esta ficha radica en que ofrece un punto de referencia reproducible para detección en imágenes aéreas, un dominio donde los detectores genéricos rinden peor por la escala reducida de los objetos, la densidad de instancias y las condiciones de captura variables. El autor publica métricas sobre el split de test de VisDrone-DET junto con una tabla comparativa de más de una decena de detectores (YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR), lo que permite situar el modelo en su contexto real.

Se distribuye bajo licencia AGPL-3.0, con pesos en formato PyTorch (best.pt) y compatible con la librería ultralytics. El repositorio ocupa 0,1 GB y el modelo acumula 120 descargas en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector CNN de una etapa, sin NMS en inferencia) |
| Parametros totales | 16.564.354 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; cuantización posible vía exportación a ONNX/TensorRT, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt); safetensors en el repo; exportable a otros formatos vía Ultralytics |

## Arquitectura y entrenamiento

El modelo es un YOLOv10m, la variante media de la familia YOLOv10 presentada en el paper arXiv:2405.14458. YOLOv10 introduce un diseño de extremo a extremo sin supresión de no máximos (NMS), mediante entrenamiento consistente dual y un diseño de cabecera sin NMS, lo que reduce la latencia de inferencia frente a generaciones anteriores. La red es un detector de una etapa con backbone convolucional y cuello de agregación de características multi-escala; procesa imágenes a 640 píxeles y consume 64,5 GFLOPs por imagen.

El entrenamiento parte de los pesos preentrenados de Ultralytics YOLOv10 y se afina sobre VisDrone-DET (dataset Voxel51/VisDrone2019-DET), un conjunto de imágenes aéreas de drones con anotaciones de peatones, personas, vehículos y otras clases. La receta de entrenamiento y evaluación sigue el pipeline estándar de DetectionBench, que aplica configuraciones idénticas a todos los modelos comparados para garantizar reproducibilidad. No se detalla en la información disponible el número de épocas, la composición exacta del dataset ni si se emplearon técnicas de aumento de datos específicas más allá de las estándar de Ultralytics.

## Capacidades

- Detección de objetos en imágenes aéreas de drones: peatones, personas, vehículos y clases propias de VisDrone-DET.
- Inferencia en tiempo real: 64,5 GFLOPs a 640 píxeles, adecuado para vídeo y despliegue en edge.
- Detección de extremo a extremo sin NMS, lo que simplifica el postprocesado y reduce latencia.
- Soporte de predicción sobre imágenes individuales, lotes, vídeo y streams mediante la API de Ultralytics (`model.predict`).
- Exportación a formatos de despliegue (ONNX, TensorRT, OpenVINO) a través de Ultralytics, aunque no documentada explícitamente por el autor.
- Capacidades multilingües: no aplica (modelo puramente visual).
- Tool calling / function calling: no aplica.
- Modo thinking: no aplica.

## Casos de uso

- Vigilancia con drones: el modelo detecta peatones y vehículos en imágenes aéreas de 640 píxeles, adecuado para monitorización de tráfico y aglomeraciones desde plataformas aéreas.
- Análisis de tráfico urbano: permite contar y localizar vehículos y personas en secuencias de vídeo capturadas por drones, con la ventaja de la inferencia sin NMS para mantener latencia baja.
- Seguridad y emergencias: detección de personas en operaciones de búsqueda y rescate o evaluación de multitudes en eventos, aprovechando el ajuste específico sobre VisDrone.
- Agricultura y inspección de infraestructuras: adaptación a tareas de conteo y localización de objetos en vuelos de dron, aunque requeriría reentrenamiento para clases no presentes en VisDrone.
- Investigación en visión por computador: punto de referencia reproducible dentro de DetectionBench para comparar detectores sobre imágenes aéreas con recetas idénticas.
- Prototipado rápido en edge: con 16,6 M de parámetros, puede ejecutarse en GPUs de consumo y dispositivos embebidos para pruebas de concepto de detección aérea.
- Pipeline de anotación asistida: uso del detector para preanotar imágenes de dron y acelerar el etiquetado de nuevos datasets del mismo dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET, evaluados con el pipeline de DetectionBench. No verificados de forma independiente.

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 46,73 |
| mAP@50-95 | 27,72 |
| Precision | 59,23 |
| Recall | 47,35 |
| F1 | 52,63 |
| Parámetros | 16,6 M |
| FLOPs (640 px) | 64,5 B |

Comparativa del model zoo de VisDrone-DET publicado por el autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 |
| **YOLOv10m (este modelo)** | **46,73** | **27,72** | **59,23** | **47,35** |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 |

El autor también publica rendimiento por clase; la información disponible solo incluye parcialmente las filas de peatón (48,38 / 20,91) y personas (30,18 / 11,48), por lo que no se reproduce la tabla completa.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 16,6 M de parámetros ocupan aproximadamente 66 MB de pesos; con activaciones y buffers de inferencia a 640 píxeles, el consumo típico se sitúa en torno a 1-2 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4060 Ti o superiores para máximo throughput; también funciona en GPUs de gama media y en dispositivos edge (Jetson) tras exportación.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM; incluso en CPU es viable para inferencia por lotes pequeños.
- Opciones de despliegue: Ultralytics (nativo), exportación a ONNX, TensorRT, OpenVINO; no se documenta soporte nativo de vLLM, llama.cpp ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; los 64,5 GFLOPs a 640 px sitúan el modelo en el rango de tiempo real en GPUs modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mAP@50 (VisDrone) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolov10m | 16,6 M | 640 px | 46,73 | AGPL-3.0 | Hugging Face |
| YOLO11m (VisDrone) | no disponible | 640 px | 48,03 | AGPL-3.0 | Ultralytics / DetectionBench |
| YOLOv9m (VisDrone) | no disponible | 640 px | 47,62 | GPL-3.0 | DetectionBench |
| YOLOv8m (VisDrone) | no disponible | 640 px | 45,47 | AGPL-3.0 | Ultralytics / DetectionBench |
| RF-DETR Medium | no disponible | variable | 39,62 | no disponible | Roboflow |

En la comparativa del propio autor, YOLOv10m queda por debajo de YOLO26m, YOLO11m y YOLOv9m en mAP@50 y mAP@50-95, pero por encima de YOLOv8m y de toda la gama small/nano, así como de los RF-DETR en precisión global (aunque RF-DETR muestra precisiones por detección más altas con recalls similares).

## Limitaciones y advertencias

- Dominio restringido: entrenado específicamente sobre VisDrone-DET (imágenes aéreas de dron); el rendimiento en imágenes terrestres o de otras cámaras puede degradarse notablemente.
- Sesgos del dataset: VisDrone está capturado en entornos urbanos y periurbanos concretos; la distribución de clases y condiciones de iluminación condiciona las predicciones.
- Riesgo de falsos negativos en objetos pequeños: la clase "people" obtiene mAP@50-95 de solo 11,48, lo que indica dificultad con instancias de escala reducida.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`; no hay validación independiente publicada.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el código fuente derivado; es una restricción relevante para productos propietarios.
- Sin información sobre cuantización ni exportación documentada por el autor: el despliegue en edge requeriría trabajo adicional de conversión.
- Sin datos de idioma ni texto: no es un modelo de lenguaje, por lo que no debe evaluarse con métricas de NLP.
- Fecha de creación en el repositorio (2026-10-03) posterior a la de esta ficha: conviene verificar la vigencia de los pesos y de la model card antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10: https://arxiv.org/abs/2405.14458
- Paper VisDrone: https://arxiv.org/abs/1804.07437
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Ultralytics YOLO (modelo base): https://github.com/ultralytics/ultralytics
