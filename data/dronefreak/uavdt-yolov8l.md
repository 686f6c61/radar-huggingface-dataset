# dronefreak/uavdt-yolov8l

## Resumen

`dronefreak/uavdt-yolov8l` es un ajuste fino (fine-tuning) del detector de objetos Ultralytics YOLOv8l sobre el conjunto de datos UAVDT, un corpus de imágenes aéreas capturadas desde drones para la detección de vehículos (coche, camión y autobús). Lo publica el usuario de Hugging Face dronefreak dentro del proyecto DetectionBench, una receta común de entrenamiento y evaluación que aplica a toda una familia de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) para compararlos en igualdad de condiciones.

El modelo resuelve un problema concreto: detección de objetos en escenarios de teledetección aérea con objetos muy pequeños y fuerte desequilibrio de clases. Los resultados son modestos en términos absolutos (mAP@50 de 28,86 % en el split de test), pero el propio autor advierte que deben leerse como una comparación relativa entre arquitecturas más que como un detector listo para producción.

Es relevante para desarrolladores e investigadores por tres motivos: se distribuye como un archivo `best.pt` compatible con la librería `ultralytics` (carga inmediata vía `hf_hub_download`), ofrece métricas de latencia en TensorRT bf16 sobre una GPU de consumo (RTX 4070 SUPER, 7,47 ms por imagen a 1024 px), y su licencia AGPL-3.0 tiene implicaciones directas para integraciones comerciales. Tiene 43,68 M de parámetros en pesos y el repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (detector de objetos CNN de una sola etapa; no MoE) |
| Parametros totales | 43.678.617 (43,68 M; el autor cita 46,5 M en la tabla de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; se evalúa a 1024 px de entrada) |
| Tipos de cuantizacion | No disponible en la información proporcionada (la latencia se midió con TensorRT bf16) |
| Idiomas soportados | No disponible (modelo de detección de objetos, sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch, librería `ultralytics`); el repositorio usa safetensors como formato de almacenamiento del Hub |

Datos adicionales: pipeline `object-detection`, librería `ultralytics`, modelo base `Ultralytics/YOLOv8`, dataset `dronefreak/UAVDT`, 322 descargas, 0 likes, creado el 2026-10-03 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

YOLOv8l es un detector de una sola etapa con backbone y neck de tipo CNN (inspirado en variantes previas de la familia YOLO) y cabeza de detección con asignación de etiquetas sin NMS previa en el proceso de entrenamiento. La evaluación publicada se hizo con el comando `val` de Ultralytics a 1024 px, confianza 0,001 e IoU 0,7; la precisión y la sensibilidad (recall) se reportan en el umbral de mejor F1.

El ajuste fino se entrenó con la receta de DetectionBench: 30 épocas (detención temprana en la época 10), paciencia 8, tamaño de lote 16, resolución 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT contiene unas 40,7 k imágenes etiquetadas derivadas de 50 secuencias de vídeo, con tres clases: `car` (94,6 % de las cajas), `truck` (3,1 %) y `bus` (2,3 %). La validación se separó por secuencia, no por fotograma, para evitar fuga de datos, pero la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes porque los fotogramas consecutivos son casi duplicados. La densidad de instancias por imagen varía entre splits: 15,7 en entrenamiento, 28,0 en validación y 22,7 en test. Las 50 secuencias de UAVDT solo para seguimiento (sin etiquetas de detección) quedan excluidas. No se documenta ningún uso de RLHF ni de DPO, lo cual es esperable en un detector de visión.

## Capacidades

- Detección de objetos en imágenes aéreas tomadas desde drones (UAV), con las clases `car`, `truck` y `bus`.
- Detección de objetos pequeños: el modelo está expuesto a un régimen exigente en el que la caja mediana ocupa solo el 0,14 % del área de la imagen (media del 0,26 %).
- Inferencia sobre imágenes de alta resolución (1024 px) con latencia baja en GPU de consumo.
- Integración directa con la API de `ultralytics` (`YOLO(...).predict(...)`) para procesamiento por lotes y vídeo.
- Exportación y despliegue con TensorRT bf16 (el autor midió 7,47 ms por imagen, 134 FPS, sin incluir NMS).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, texto ni audio: es exclusivamente un modelo de visión para detección.
- Capacidades multilingües: no aplica.

## Casos de uso

- **Vigilancia de tráfico aéreo con drones:** procesamiento de fotogramas de vídeo aéreo para contar y localizar vehículos en tiempo casi real. La latencia medida (7,47 ms por imagen a 1024 px en TensorRT bf16 sobre una RTX 4070 SUPER) permite flujos de análisis con margen amplio antes de añadir el coste de NMS y postprocesado.
- **Investigación comparativa de detectores:** el modelo existe dentro de un zoo (YOLOv8/v9/v10/v11/v26 y RF-DETR) evaluado con la misma receta y el mismo split de test. Sirve como línea base reproducible para estudiar el impacto de la arquitectura o del ajuste fino en detección aérea.
- **Prototipado académico de detección de objetos pequeños:** escenarios de teledetección con objetos que ocupan menos del 0,5 % de la imagen, donde este modelo ofrece una referencia cuantitativa (mAP@50 28,86 %) frente a la que medir mejoras de resolución, aumento de datos o reequilibrado de clases.
- **Análisis de congestión y ocupación de vías:** aunque solo la clase `car` alcanza métricas razonables (mAP@50 68,82 %), el modelo puede usarse para estimar densidad de vehículos ligeros en escenas aéreas, complementando con umbrales de confianza conservadores.
- **Pipeline de etiquetado asistido (pre-anotación):** generación automática de cajas candidatas sobre nuevo material aéreo para acelerar el etiquetado manual; el operador revisa y corrige, y la detección automática reduce el esfuerzo de anotación.
- **Evaluación de sensibilidad de hiperparámetros y splits:** con la receta y las métricas por clase documentadas, el modelo se presta a experimentos controlados sobre umbrales de confianza, IoU y tamaño de entrada, midiendo el compromiso entre precisión y recuerdo.
- **Integración en sistemas de monitorización de flotas o logística:** detección de vehículos en aparcamientos o patios vistos desde dron, siempre que la precisión por clase sea aceptable para la aplicación y se cumplan las condiciones de la licencia AGPL-3.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (no verificados por terceros; `conf` 0,001, IoU 0,7, 1024 px):

| Metrica | Valor |
|---|---|
| mAP@50 | 28,86 % |
| mAP@50-95 | 17,27 % |
| Precision (mejor F1) | 38,33 % |
| Recall (mejor F1) | 32,86 % |
| Parametros | 46,5 M (según la model card) |
| FLOPs | 397,1 B a 1024 px |
| Latencia | 7,47 ms (134 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Resultados por clase en test:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 68,82 | 39,48 |
| truck | 11,53 | 7,50 |
| bus | 6,23 | 4,83 |

Comparativa dentro del zoo de DetectionBench (mismas condiciones de evaluación; latencia en TensorRT bf16 sobre RTX 4070 SUPER, YOLO a 1024 px y RF-DETR a 640 px; NMS no incluido en YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| **YOLOv8l (este modelo)** | **28,86** | **17,27** | **38,33** | **32,86** | **7,47** |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- **VRAM estimada:** no disponible como cifra oficial. Con 43,68 M de parámetros y pesos en bf16 (unos 87 MB), más el coste de activaciones a 1024 px, el modelo entra holgadamente en cualquier GPU de consumo moderna, pero las cifras exactas no se documentan en la información proporcionada.
- **GPU recomendadas:** el autor midió latencia sobre una RTX 4070 SUPER con TensorRT bf16. Por tamaño, el modelo es apto para GPUs de gama media y alta (RTX 30/40, A10, L4, A100, H100); no hay pruebas publicadas sobre otras.
- **Cabe en GPU de consumo:** sí, dado el tamaño de 0,2 GB del repositorio y los 43,68 M de parámetros. La RTX 4070 SUPER es la única GPU con mediciones disponibles.
- **Opciones de despliegue:** `ultralytics` en PyTorch (carga directa del `best.pt`), exportación a TensorRT (bf16, con la que se midió la latencia). No se documenta soporte en la información proporcionada para llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- **Latencia y throughput:** 7,47 ms por imagen y 134 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red neuronal y sin incluir NMS. La precisión se midió en PyTorch y no sobre el motor bf16, por lo que las cifras de latencia y precisión no corresponden exactamente a la misma configuración.

## Comparativa con modelos similares

Todos los modelos de la tabla siguiente pertenecen al zoo de DetectionBench y se evaluaron con la misma receta y el mismo split de test de UAVDT (datos del autor). Se comparan tres alternativas de la misma categoría y tamaño similar o superior:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---:|---|---|
| YOLOv8l (este modelo) | 43,68 M (46,5 M según author) | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 | AGPL-3.0 | Hugging Face, `ultralytics` |
| YOLOv8x | no disponible en la información | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 | no disponible | zoo DetectionBench |
| YOLOv8m | no disponible en la información | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 | no disponible | zoo DetectionBench |
| YOLO11l | no disponible en la información | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 | no disponible | zoo DetectionBench |
| YOLO26m | no disponible en la información | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 | no disponible | zoo DetectionBench |
| RF-DETR Medium | no disponible en la información | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 | no disponible | zoo DetectionBench |

Lectura de la comparativa: dentro del zoo, YOLOv8l queda por debajo en mAP@50 de YOLOv8m (31,42 %) y YOLOv8x (30,47 %) a pesar de su mayor tamaño que YOLOv8m; las variantes YOLO26 y RF-DETR superan claramente al modelo en ambos umbrales de mAP. Sin embargo, el autor es explícito en que las cifras absolutas son bajas en todos los casos por el régimen de objetos muy pequeños y el desequilibrio de clases, y que las diferencias deben interpretarse como comparación relativa, no como garantía de calidad en producción.

## Limitaciones y advertencias

- **Desequilibrio de clases severo:** `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. Las métricas por clase son claramente bajas en las clases minoritarias (mAP@50 de 11,53 % y 6,23 %), medidas sobre relativamente pocos ejemplos.
- **Objetos muy pequeños:** la caja mediana cubre solo el 0,14 % del área de la imagen (media del 0,26 %). Todos los modelos del zoo tienen mAP bajo en este régimen; las cifras se deben leer como comparación relativa y no como un detector de calidad de producción.
- **Datos derivados de vídeo y altamente correlacionados:** las ~40,7 k imágenes etiquetadas provienen de 50 secuencias de vídeo, por lo que los fotogramas consecutivos son casi duplicados. La validación se separó por secuencia (no por fotograma), pero la diversidad efectiva es mucho menor que el recuento de imágenes sugiere. Las 50 secuencias de UAVDT solo para seguimiento quedan excluidas.
- **Densidad desigual entre splits:** 15,7 instancias por imagen en entrenamiento, 28,0 en validación y 22,7 en test, lo que hace que las métricas de validación no predigan directamente las de test.
- **Licencia AGPL-3.0:** impone obligaciones de copyleft sobre la obra derivada, lo que puede afectar a integraciones comerciales cerradas. Conviene revisar el cumplimiento antes de desplegar en producción.
- **Restricciones del dataset:** UAVDT se distribuye "solo para propósitos de investigación", sin permiso de redistribución; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial.
- **Riesgo de alucinación y falsos positivos:** como cualquier detector de objetos, puede generar falsos positivos en escenas aéreas ambiguas; no hay estudio publicado de sesgos ni de robustez a condiciones adversas (lluvia, niebla, oclusión).
- **Ausencia de idiomas:** el modelo no procesa texto; no debe usarse fuera de la tarea de detección de objetos.
- **Precisión del benchmark:** las métricas provienen del split de test declarado por el autor y no están verificadas por terceros (`verified: false` en el model-index). La latencia se midió en TensorRT bf16 pero la precisión en PyTorch, por lo que ambas cifras no corresponden a la misma configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8l
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Proyecto DetectionBench: https://github.com/dronefreak/DetectionBench
- Vídeo de demo y póster: https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner.mp4 y https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusión: https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/confusion_matrix_normalized.png
- Modelo base: Ultralytics YOLOv8
- Librería: https://github.com/ultralytics/ultralytics
