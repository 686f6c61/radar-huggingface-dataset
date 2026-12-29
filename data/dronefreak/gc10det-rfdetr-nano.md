# dronefreak/gc10det-rfdetr-nano

## Resumen
gc10det-rfdetr-nano es un detector de objetos de un solo dominio visual, y cuyas métricas provisionales se obtienen mediante un ajuste (finetune) de RF-DETR Nano sobre el conjunto de datos GC10-DET. GC10-DET contiene imágenes de líneas de producción industrial de acero laminado con 10 tipos de defectos superficiales, como inclusiones, fisuras, puntos de agua o líneas de soldadura. El modelo lo publica el autor independiente dronefreak como punto de referencia para tareas de detección de defectos superficiales, dentro de una colección denominada DetectionBench.

La base arquitectónica es RF-DETR, un detection transformer en tiempo real presentado por Roboflow en ICLR 2026 (como se cita en la ficha) con un tronco DINOv2, con 30,5 millones de parámetros en su variante nano. Se entrenó a 384 píxeles con 180 épocas como máximo. Con resolución de entrada limitada, permite inferencia en tiempo real incluso en GPUs de consumo. El modelo es relevante ahora porque propone una receta reproducible y una evaluación abierta, aunque el propio autor advierte de que la comparabilidad e incluso la estratificación del conjunto presentan límites.

A diferencia de los modelos de lenguaje, no maneja texto, ni agentes, ni llamadas a herramientas: es un modelo exclusivamente de visión por computador. La métrica principal, mAP@50, alcanza el 70,17 % en la partición de prueba.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (detection transformer, tronco DINOv2, según la cita incluida) |
| Parámetros totales | 30,5 M |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo vision); entrada a 384 px |
| Tipos de cuantización | no disponible; la ficha indica TensorRT bf16 para la medición de latencia |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (checkpoint_best_total.pth); archivos safetensors listados en las etiquetas del repositorio |
| Librería | rfdetr |
| Tarea | object-detection |
| Conjunto de datos | dronefreak/GC10-DET |
| Tamaño de repositorio | 0,2 GB |

## Arquitectura y entrenamiento
El modelo hereda de Roboflow/rf-detr-nano y es una variante nano de la familia RF-DETR, un transformer de detección de objetos en tiempo real que la documentación de la ficha asocia a conferencia ICLR 2026 y a un tronco preentrenado DINOv2 (paper de 2023). Solo se conocen 30,5 M de parámetros; ni el número de FLOPs ni el detalle de las capas internas están disponibles.

El ajuste se hizo con la receta DetectionBench: 180 épocas (detenido en la 76) con paciencia 25, tamaño de lote 7, imágenes de 384 píxeles, optimizador AdamW con tasa de aprendizaje 1e-4 y semilla 42. El conjunto de datos tiene 2.300 imágenes divididas en 80/10/10 tras ordenar y mezclar la lista de imágenes con semilla fija (el trabajo original de GC10-DET no define partición train/valid/test). El conjunto tiene 10 clases y un promedio de 1,55 defectos por imagen. No se detalla si hubo aumento de datos, regularización adicional o postprocesado de las cajas.

La detección no requiere supresión de no máximos (NMS): la ficha indica "network only (no NMS needed)" para la medición de latencia con un motor TensorRT en bf16. La precisión y el recall se calculan usando la confianza que maximiza F1 en IoU 0,5, es decir, con umbrales por modelo, no con un umbral global idéntico.

## Capacidades
- Detección de objetos en imágenes de superficies metálicas industriales: devuelve cajas y clases entre las 10 etiquetas de GC10-DET.
- Clases soportadas: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line.
- Razonamiento espacial muy limitado: no es generativo, no admite instrucciones de texto ni salida de lenguajes naturales.
- No hay soporte de tool calling, function calling, agentes ni razonamiento en múltiples pasos.
- No hay capacidades multilingües ni procesamiento de texto, audio o vídeo (salvo la extracción cuadro a cuadro por parte del usuario).
- Inferencia rápida: 1,20 ms por imagen con TensorRT bf16, lote 1 en RTX 4070 SUPER sin incluir NMS (porque no lo necesita).
- Compatible con la librería oficial `rfdetr` para cargar el checkpoint y ejecutar `.predict()`.

## Casos de uso
- Inspección en línea de bobinas de acero: el modelo procesa fotogramas de cámaras industriales a 384 px y emite cajas de defectos en milisegundos, por lo que encaja en una cinta transportadora con más de 500 FPS de capacidad teórica.
- Etiquetado asistido de nuevos lotes: se usa como preanotador para AL / nueva calibración y luego se revisa manualmente, acelerando la curación de nuevos defectos.
- Control de calidad en borde (edge): el peso de 30,5 M lo hace viable en GPUs de consumo o incluso en sistemas embebidos con TensorRT, permitiendo la detección local sin subir la imagen completa a la nube.
- Detección de líneas de soldadura en procesos de fabricación: la clase welding_line obtiene 99,31 mAP@50, lo que la hace apta para alertas primarias en la línea soldada.
- Detección de puntos de óxido o de agua (water_spot, oil_spot): aprovecha los buenos resultados de water_spot (86,60 mAP@50) para priorizar revisiones de superficies.
- Agrupación y análisis de defectos recurrentes: recolecta cajas y clases por lote para alimentar paneles de causa raíz, siempre acompañado de validación humana.
- Filtro de imágenes en la tubería de recogida: descarta o prioriza imágenes a nivel de una sola clase para enviar solo imágenes con hallazgo a revisión.

## Benchmarks y rendimiento
Los resultados declarados por el autor (sin verificar) en la partición de prueba de GC10-DET (384 px, mAP según la herramienta Supervision):

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 70,17 |
| mAP@50-95 (%) | 38,06 |
| Precisión (%) | 77,08 |
| Recall (%) | 71,04 |
| Parámetros | 30,5 M |
| Latencia TensorRT bf16 | 1,20 ms (≈830 FPS) |

Comparación con los otros modelos del zoo GC10-DET de la misma colección (también en la partición de prueba; las latencias incluyen el cálculo en RTX 4070 SUPER, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| **RF-DETR Nano (este)** | **70,17** | **38,06** | **77,08** | **71,04** | **1,20** |

Detalle por clase de este checkpoint (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 17,32 | 10,9 |
| crescent_gap | 92,39 | 61,81 |
| inclusion | 50,13 | 11,4 |
| oil_spot | 55,59 | 22,62 |
| punching_hole | 90,98 | 47,98 |
| rolled_pit | 50,0 | 30,0 |
| silk_spot | 66,84 | 31,89 |
| waist_folding | 92,57 | 62,19 |
| water_spot | 86,6 | 54,29 |
| welding_line | 99,31 | 47,52 |

## Requisitos de hardware
- Inferencia en GPU: el autor mide 1,20 ms por imagen con TensorRT en bf16, lote 1, RTX 4070 SUPER. Los pesos ocupan alrededor de 0,2 GB en disco; la ficha del modelo no proporciona el tamaño en VRAM, pero es del orden de cientos de MB en bf16.
- GPUs recomendadas: RTX 4070 SUPER (dato medido). Para mayor rendimiento, A100/H100 o cualquier GPU tensor con TensorRT; también cabe en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPUs de consumo, dado el tamaño de 30,5 M de parámetros y la resolución de 384 px.
- Opciones de despliegue: librería `rfdetr` (checkpoint `checkpoint_best_total.pth`), TensorRT (fue la ruta usada para medir la latencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI para un modelo vision de este tipo.
- Latencia y throughput: 1,20 ms y ≈830 FPS en RTX 4070 SUPER, batch 1, sin NMS. En la ficha no se mide con otro lote ni otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@50 (GC10-DET) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Nano (este) | 30,5 M | 70,17 | 1,20 | Apache 2.0 | Hugging Face + librería rfdetr |
| RF-DETR Small | no disponible | 76,07 | 1,64 | Apache 2.0 (RF-DETR) | mismo zoo DetectionBench |
| RF-DETR Medium | no disponible | 75,93 | 2,22 | Apache 2.0 (RF-DETR) | mismo zoo DetectionBench |
| YOLO26n | no disponible | 74,25 | 0,53 | no disponible en la ficha | mismo zoo DetectionBench |
| YOLOv8n | no disponible | 73,25 | 0,44 | no disponible en la ficha | mismo zoo DetectionBench |

Nota: las latencias de YOLO son a 640 px y las de RF-DETR Nano a 384 px; en el zoo de la ficha no se indica si las latencias de los YOLO incluyen el NMS (dice que no). La comparativa no es equivalente en resolución.

## Limitaciones y advertencias
- Partición no oficial: GC10-DET no define división train/valid/test; el autor genera una partición 80/10/10 con semilla y advertencia sobre comparabilidad con otros trabajos.
- Conjunto pequeño: solo 1.840 imágenes de entrenamiento (2.300 en total) y 10 clases; las métricas oscilan significativamente con la partición.
- Desequilibrio severo de clases: silk_spot representa el 24,8 % de todas las cajas, mientras que crease tiene solo 74 instancias (2,12 % del conjunto). La métrica de crease (17,32 mAP@50) se mide sobre muy pocos ejemplos y debe leerse con cautela.
- Imágenes esparcidas y pocas instancias por imagen: 1,55 objetos por imagen de media (mediana 1, máximo 11) y cajas relativamente grandes (mediana del 3,48 % del área), por lo que no es un modelo orientado a detección de objetos pequeños o escenas densas.
- Dominio visual muy específico: imágenes de líneas industriales de acero en escala de grises; no se debe inferir su comportamiento en escenas naturales o a la inversa.
- Métricas no verificadas por el autor del benchmark (verified: false). La precisión y el recall usan umbrales que maximizan F1, y no un umbral común; comparaciones de precisión/recall entre familias deben hacerse con cautela.
- La latencia reportada corresponde a un motor TensorRT bf16, pero la precisión se midió en PyTorch, no en el motor bf16; de aquí una ligera diferencia entre las dos medidas.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los términos de uso del base model Roboflow/rf-detr-nano y del conjunto GC10-DET con sus propias condiciones.
- Riesgo de falsos positivos y de sesgo por lotes de producción: el modelo no ha sido evaluado en producción; recomendable un umbral de confianza configurable y revisión humana.
- No hay idiomas ni texto que reportar; no es un modelo valorativo de LLM.
- No se ha validado en otros datasets industriales ni con otro tipo de metal, ni con diferentes condiciones de iluminación de cámara.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-nano
- Conjunto de datos GC10-DET (Hugging Face): https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench (autor): https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Base model RF-DETR Nano (Roboflow): https://huggingface.co/Roboflow/rf-detr-nano
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper original GC10-DET: https://doi.org/10.3390/s20061562
