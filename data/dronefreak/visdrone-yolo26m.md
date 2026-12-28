# dronefreak/visdrone-yolo26m

## Resumen

El modelo `dronefreak/visdrone-yolo26m` es un detector de objetos de la familia YOLO26 (variante mediana, "m") afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET) específicamente para detección aérea de objetos pequeños en imágenes y vídeos capturados desde drones. Se trata de un modelo de visión por computador con 21,85 millones de parámetros y una ventana de inferencia de 1280 píxeles, pensado para escenarios de evaluación aérea con alta densidad de objetos.

Su relevancia actual radica en que proporciona una receta replicable y reproducible (entrenada con el framework DetectionBench) sobre una arquitectura reciente, YOLO26, que la model card describe como "modelos de visión unificados y en tiempo real de extremo a extremo". El modelo reporta 49,11 % de mAP@50 y 29,24 % de mAP@50-95 en el split de test, y lo compara sistemáticamente con variantes de YOLO8/9/10/11 y con la familia RF-DETR bajo condiciones equivalentes.

Cuenta con 879 descargas en el Hub, 4 likes, y un tamaño de repositorio de 0,2 GB. Su licencia es AGPL-3.0, pero entrenar sobre VisDrone añade una restricción adicional de uso no comercial derivada de la licencia CC BY-NC-SA 3.0 del propio conjunto de datos, según advierte el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante mediana, familia de detección unificada y en tiempo real de Ultralytics) |
| Parametros totales | 21.846.042 (21,9 M) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo de detección por imagen; entrada a 1280 px) |
| Tipos de cuantizacion | no disponible en la información proporcionada; la model card cita medición con TensorRT bf16 |
| Idiomas soportados | no disponibles (tarea de visión por computador, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0, con restricción adicional de uso no comercial derivada de CC BY-NC-SA 3.0 del dataset VisDrone |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Se trata de un modelo de detección de objetos de la familia YOLO26 de Ultralytics, delivered como checkpoint `best.pt` y consumible a través de la librería `ultralytics`. La model card cita el paper de YOLO26 (arXiv 2606.03748) titulado "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models". El modelo parte del checkpoint base `Ultralytics/YOLO26` y se afina sobre VisDrone2019-DET empleando el framework DetectionBench del propio autor.

El entrenamiento se realizó durante 100 épocas (con parada temprana en la época 75, paciencia 25), con batch 4, resolución de entrada 1280 px, optimizador SGD con lr 0.01 y semilla 0. La model card no detalla el número total de tokens o muestras vistas ni menciona fases de RLHF o DPO (no aplican a un detector). Tampoco se detalla si hubo aumento de datos o técnicas específicas como decodificación especulativa o atención lineal. La arquitectura YOLO26, según la comparativa proporcionada, mantiene la estructura de detección en una sola etapa típica de esta familia, con coste de 301,6 GFLOPs a 1280 px por inferencia.

## Capacidades

- Detección de objetos en imágenes aéreas con alta densidad de instancias (media de ~53 cajas anotadas por imagen, con ~69 % de cajas que ocupan menos de 0,1 % del área de la imagen).
- Clasificación en las categorías de VisDrone-DET: `pedestrian`, `people`, `bicycle`, `car`, `van`, `truck`, `tricycle`, `awning-tricycle`, `bus`, `motor` y `others`.
- Inferencia rápida en GPU (165 FPS reportados con TensorRT bf16 y batch 1 en RTX 4070 SUPER, sin NMS).
- Integración con el ecosistema Ultralytics (`model.predict`, validación con `val`, exportación a TensorRT y otros formatos compatibles con la librería).
- Soporte de pipeline `object-detection` en Hugging Face Hub.
- Sin capacidades de generación de texto, tool calling, agentes, visión general fuera de la detección ni procesamiento multilingüe.

## Casos de uso

- Monitorización de tráfico aéreo en zonas urbanas: el modelo detecta vehículos (`car`, `bus`, `truck`, `van`, `motor`, `tricycle`) y peatones desde tomas cenitales con 1280 px de entrada, adecuado para análisis de congestión o aforo en vías.
- Búsqueda y rescate con drones: la clase `people` y `pedestrian` permiten localizar personas en entornos abiertos; conviene combinar con la baja resolución de los objetos objetivo y con umbrales de confianza ajustados.
- Vigilancia perimetral de infraestructuras críticas: integrable en pipelines de análisis de vídeo para señalar intrusiones o presencia de vehículos en recintos exteriores.
- Inspección de cultivos o gestión agrícola aérea: detección de vehículos y maquinaria entre parcelas o vías de servicio agrícolas.
- Conteo y seguimiento de peatones en eventos multitudinarios: el modelo detecta gran número de instancias pequeñas por fotograma y puede encadenarse con trackers externos gracias a los 165 FPS reportados.
- Investigación en detección de objetos pequeños: la receta DetectionBench y los resultados por clase facilitan reproducir comparativas frente a YOLO8/9/10/11 o RF-DETR.
- Validación rápida en entornos de desarrollo: distribución como `best.pt` cargable con `ultralytics` y `huggingface_hub`, útil para prototipos de investigación o experiments en GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (todos marcados `verified: false` en el model-index):

| Metrica | Valor |
|---|---:|
| mAP@50 (test split) | 49,11 |
| mAP@50-95 (test split) | 29,24 |
| Precision (test split) | 60,21 |
| Recall (test split) | 49,76 |

Condiciones indicadas por el autor: split de test a 1280 px, validación con `ultralytics val` (conf 0.001, IoU 0.7), precisión y recall en el mejor F1. La latencia es de 6,31 ms (159-165 FPS según la sección) con TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS. La precisión se midió en PyTorch, no en el motor bf16.

Comparativa del propio autor frente a otros modelos en VisDrone-DET (mAP@50 / mAP@50-95 / latencia ms):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m (este modelo) | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | - |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |

(RF-DETR se evaluó a 640 px; YOLO a 1280 px. NMS no incluido para la familia YOLO.)

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 51,54 | 22,38 |
| people | 33,37 | 12,80 |
| bicycle | 26,07 | 12,27 |
| car | 84,49 | 55,50 |
| van | 52,11 | 36,40 |
| truck | 59,70 | 40,56 |
| tricycle | 33,98 | 19,88 |
| awning-tricycle | 27,82 | 18,02 |
| bus | 69,55 | 51,08 |
| motor | 52,44 | 23,56 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada: no indicada explícitamente en la información proporcionada. Para un modelo de 21,9 M de parámetros en bf16 y 1280 px de entrada es habitual mantenerse por debajo de 4-6 GB de VRAM en inferencia, aunque el dato exacto no está publicado.
- GPU de referencia: el autor midió la latencia en una RTX 4070 SUPER (TensorRT bf16, batch 1, sin NMS): 6,31 ms por inferencia, 159-165 FPS.
- Cabida en GPU de consumo: la RTX 4070 SUPER está dentro de la gama de consumo y el autor reporta las métricas usándola, lo que confirma viabilidad en consumer GPU.
- Opciones de despliegue: la librería `ultralytics` (carga `best.pt`), exportación a TensorRT (la medición de latencia se hizo con TensorRT bf16 y el motor no incluye NMS), y el resto de backends compatibles con Ultralytics (ONNX, OpenVINO y demás formatos soportados por la herramienta no detallados aquí).
- Throughput y latencia: 6,31 ms por inferencia batch 1 sin NMS en RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | mAP@50 (VisDrone) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolo26m (este) | 21,9 M | 1280 px | 49,11 | AGPL-3.0 + CC BY-NC-SA 3.0 del dataset | Hugging Face Hub (879 descargas) |
| YOLO11m (VisDrone-DET) | no disponible | 1280 px | 48,03 | AGPL-3.0 (Ultralytics) | Ecosistema Ultralytics + zoo DetectionBench |
| YOLOv9m (VisDrone-DET) | no disponible | 1280 px | 47,62 | GPL-3.0 (según repo) | Zoo DetectionBench |
| YOLOv8m (VisDrone-DET) | no disponible | 1280 px | 45,47 | AGPL-3.0 (Ultralytics) | Ecosistema Ultralytics + zoo DetectionBench |
| RF-DETR Medium | no disponible | 640 px | 39,62 | no disponible | Zoo DetectionBench |

La familia YOLO26 (m, s, n) se sitúa por delante de las variantes equivalentes de YOLO11, YOLOv9 y YOLOv10 en mAP, con latencia competitiva. RF-DETR obtiene mayor precisión (70,62 % en Medium) pero menor mAP global y evaluación a 640 px, no directamente comparable.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas anotadas del conjunto de entrenamiento; `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras.
- La clase `others` no tiene instancias anotadas en el conjunto de entrenamiento y el modelo nunca la detecta (AP = 0); inutilizable en producción.
- La licencia AGPL-3.0 obliga a publicar el código derivado si se ofrece como servicio; adicionalmente, el uso de VisDrone-DET bajo CC BY-NC-SA 3.0 restringe el uso comercial del modelo entrenado, según advierte el autor.
- Evaluación con `verified: false` en el model-index: los resultados son declarados por el autor y no están verificados por un tercero.
- Precisión medida en PyTorch, no en el motor TensorRT bf16 con el que se midió la latencia; la latencia excluye NMS.
- No se proporcionan datos de sesgo demográfico ni de robustez frente a cambios de iluminación, clima u hora del día.
- El rendimiento en objetos muy pequeños (69 % de cajas < 0,1 % del área) puede degradarse frente a la media agregada; las métricas por clase (`people`, `bicycle`, `awning-tricycle`) reflejan esta dificultad.
- No hay información sobre cuantizaciones soportadas más allá de la inferencia bf16 reportada en TensorRT; no se debe asumir precisión bf16 = precisión PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo26m
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (arXiv 1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLO26 (arXiv 2606.03748): https://arxiv.org/abs/2606.03748
- Página del dataset VisDrone (referida en la model card, sin URL explícita): no disponible como enlace directo
- Repositorio base de Ultralytics: no referenciado con URL explícita en la información proporcionada
