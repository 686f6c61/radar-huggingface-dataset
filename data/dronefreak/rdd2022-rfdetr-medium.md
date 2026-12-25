# dronefreak/rdd2022-rfdetr-medium

## Resumen

`dronefreak/rdd2022-rfdetr-medium` es un modelo de detección de objetos especializado en daños en la calzada, resultado de afinar (fine-tuning) el detector RF-DETR Medium de Roboflow sobre el conjunto de datos RDD2022, una recopilación multinacional de imágenes de carreteras con daños estructurales etiquetados. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, una iniciativa que estandariza receta de entrenamiento y evaluación para comparar familias de detectores sobre el mismo split de test.

El modelo resuelve la detección automática de cuatro tipos de daño viario: grietas longitudinales, grietas transversales, grietas tipo piel de cocodrilo (alligator) y baches. Se distribuye como un checkpoint de PyTorch en formato `.pth` (repo de 0,3 GB) para la librería `rfdetr`, con licencia Apache-2.0, 33,7 millones de parámetros y una latencia declarada de 2,22 ms por imagen (unos 450 FPS con TensorRT en bf16 sobre una RTX 4070 SUPER). Es relevante ahora porque la inspección automatizada de infraestructura viaria con visión por computador es un caso de uso creciente en administraciones públicas y empresas de mantenimiento, y este modelo ofrece métricas reproducibles y una comparativa abierta con detectores YOLO de referencia.

Al tratarse de un modelo de visión para detección de objetos, no tiene longitud de contexto, idiomas soportados ni capacidades de generación de texto; las filas correspondientes se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (Real-Time Detection Transformer), fine-tuning del modelo base `Roboflow/rf-detr-medium` |
| Parámetros totales | 33,7 M |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible de forma explícita; el autor declara despliegue con TensorRT en bf16 |
| Idiomas soportados | no disponibles (modelo de visión; las imágenes no dependen del idioma) |
| Licencia | Apache-2.0 (los datos de RDD2022 son CC BY-SA 4.0) |
| Formato de pesos | PyTorch (`.pth`, archivo `checkpoint_best_total.pth`, repo safetensors/PyTorch de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Medium, un detector transformer en tiempo real desarrollado por Roboflow y presentado en ICLR 2026 (referencia arXiv 2511.09554). RF-DETR integra un backbone de características visuales auto-supervisadas derivado de DINOv2 (arXiv 2304.07193) con un decoder transformer de detección, lo que le permite operar sin el postprocesado de NMS que requieren los detectores tipo YOLO. El modelo tiene 33,7 M de parámetros y una latencia de 2,22 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER a 576 px de resolución de entrada.

El fine-tuning se realizó con la receta de DetectionBench sobre el dataset RDD2022: 50 epochs (parada temprana en epoch 24), patience 10, batch 5, resolución 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto de datos se dividió en proporción 70/15/15 (train/validación/test) sobre las imágenes con etiquetas públicas, fusionando los seis países de origen. La taxonomía se reduce a cuatro clases, descartando la categoría "other" de la fuente (unos 6.500 boxes de reparaciones, grietas en bloque y códigos específicos de país). El autor no documenta si hubo técnicas adicionales de aumento de datos más allá de las del framework.

## Capacidades

- Detección de objetos en imágenes de carreteras: identifica cuatro clases de daño (grieta longitudinal, grieta transversal, grieta tipo piel de cocodrilo y bache).
- Inferencia en tiempo real: 2,22 ms por imagen en TensorRT bf16, equivalente a unos 450 FPS en un único dispositivo (RTX 4070 SUPER).
- Salida de detecciones con umbral configurable (`threshold=0.25` en el ejemplo de la model card) mediante la función `predict`.
- Funcionamiento end-to-end sin NMS adicional: al ser un DETR, no requiere postprocesado de supresión de no-máximos.
- Integración sencilla con Hugging Face Hub y con la librería `rfdetr` de Roboflow (instalación con `pip install rfdetr huggingface_hub`).
- Capacidades multilingües, de generación de texto, tool calling y agentes: no aplicables a un modelo de detección de objetos.

## Casos de uso

- Inspección automatizada de carreteras con vehículos equipados con cámara: el modelo puede procesar frames de vídeo a cientos de FPS en GPU consumer para catalogar daños en tiempo de conducción, alimentando una base de datos georreferenciada con el tipo y la ubicación de cada deterioro.
- Priorización de mantenimiento municipal: integrado en un pipeline que procesa lotes de imágenes capturadas por drones o dashcams, permite agrupar detecciones por clase (por ejemplo, baches, con mAP@50 de 74,68) para asignar presupuesto de reparación según severidad.
- Análisis post-evento de firmes: tras episodios de lluvia intensa o heladas, se pueden procesar rápidamente capturas de tramos críticos para detectar aparición de nuevas grietas o baches y comparar con imágenes de referencia.
- Plataformas de monitorización de flotas y aseguradoras: el modelo sirve como componente de visión en sistemas que analizan el estado de las vías a partir de la cámara de salpicadero de vehículos comerciales, reduciendo el coste de inspecciones manuales.
- Integración en sistemas de conducción autónoma o ADAS como módulo de comprensión del entorno: un modelo con detección a 450 FPS y sin NMS encaja en la cadena de percepción para detectar baches y advertir al sistema de suspensión o al conductor.
- Investigación en visión por computador: los resultados documentados en la model card y el código de DetectionBench permiten reproducir experimentos y comparar arquitecturas sobre el mismo split de RDD2022, útil para artículos y tesis en mantenimiento de infraestructuras.
- Monitorización de parques logísticos, puertos o recintos industriales: se puede reentrenar o reutilizar la detección de grietas de asfalto en superficies pavimentadas de instalaciones privadas, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de RDD2022, a 576 px, medidos en PyTorch con el paquete Supervision:

| Métrica | Valor |
|---|---|
| mAP@50 | 65,08 % |
| mAP@50-95 | 36,02 % |
| Precision (a confianza que maximiza F1, IoU 0,5) | 71,18 % |
| Recall (a confianza que maximiza F1, IoU 0,5) | 55,98 % |
| Latencia | 2,22 ms (450 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 59,57 | 31,99 |
| transverse_crack | 59,86 | 30,22 |
| alligator_crack | 66,22 | 35,37 |
| pothole | 74,68 | 46,48 |

Comparativa declarada en la model card con otros modelos del mismo zoo (evaluados con la misma receta de DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium (este) | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Nota del autor: las latencias se midieron con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px, y en el caso de YOLOv8 no se incluye el coste de NMS.

## Requisitos de hardware

- El modelo tiene 33,7 M de parámetros y un repo de 0,3 GB; el peso en memoria es reducido y cabe holgadamente en GPUs consumer.
- El autor reporta latencia de 2,22 ms por imagen usando TensorRT en bf16 sobre RTX 4070 SUPER a 576 px, lo que confirma que el modelo cabe en GPUs consumer de gama media-alta.
- VRAM estimada: no disponible de forma explícita en la información proporcionada; por el tamaño de parámetros (33,7 M) y la resolución de entrada (576 px), es esperable que opere en menos de 4-6 GB, pero el dato no está publicado.
- GPUs recomendadas: RTX 4070 SUPER para el rendimiento declarado (450 FPS); cualquier GPU NVIDIA con soporte TensorRT (RTX 30/40/50, A100, H100, L4, entre otras) puede ejecutarlo. No se aportan cifras para otras GPU.
- Opciones de despliegue: PyTorch mediante la librería `rfdetr` de Roboflow; volcado a TensorRT en bf16 según la medición publicada. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de detección).
- No se informa de VRAM mínima ni de throughput en otras configuraciones (batch superior a 1, fp16, ONNX, CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@50 RDD2022 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Medium (este) | 33,7 M | 65,08 | 2,22 | Apache-2.0 | Hugging Face, librería `rfdetr` |
| RF-DETR Small | no disponible | 64,71 | 1,64 | Apache-2.0 | Zoo del proyecto DetectionBench |
| YOLOv8m | no disponible | 62,03 | 1,93 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLOv8s | no disponible | 61,45 | 0,79 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLOv8n | no disponible | 58,8 | 0,44 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO26s | no disponible | 61,27 | 0,85 | no disponible en la información | Zoo del proyecto DetectionBench |

La tabla anterior reproduce los datos declarados por el autor en la model card. No se aportan cifras de parámetros para los modelos YOLO en la información disponible.

## Limitaciones y advertencias

- Los resultados no son comparables con la tabla oficial del reto CRDDC2022: el test set público no tiene etiquetas, por lo que el `test` aquí es un 15 % reservado del conjunto etiquetado (split 70/15/15) mezclando países; los números solo son comparables entre los modelos del zoo de la model card.
- Desequilibrio de clases: `longitudinal_crack` supone el 44,0 % de los boxes y `pothole` (18,1 %) o `alligator_crack` (17,9 %) son las clases raras, con diferencias apreciables de precisión entre clases (el recall global es de 55,98 %).
- Taxonomía de cuatro clases: la categoría "other" de la fuente (grietas en bloque, reparaciones y códigos por país, unos 6.500 boxes) se descartó, por lo que el modelo no detecta esos daños.
- Objetivos finos y dispersos: aproximadamente un tercio de las imágenes no contienen daño en la taxonomía (fotogramas de carretera limpia), con 1,5 boxes por imagen de media; las grietas son estructuras delgadas que se pierden fácilmente al reescalar imágenes de más de 4.000 px a la resolución de entrada del modelo.
- Mezcla desigual de países y configuraciones de captura: los datos provienen de seis países y varios setups (smartphone, cámara de salpicadero, dron) en proporciones muy diferentes; el rendimiento puede variar sustancialmente por país y no se ha probado la generalización a regiones o convenciones de daño no vistas.
- Riesgo de alucinación: como cualquier detector, puede producir falsos positivos en texturas de asfalto o sombras; se recomienda calibrar el umbral de confianza para cada despliegue.
- Licencia del modelo Apache-2.0 permite uso comercial; sin embargo, los datos de entrenamiento RDD2022 son CC BY-SA 4.0 con obligaciones de atribución y share-alike si se redistribuyen los datos, lo que conviene revisar antes de reentrenamientos o productos derivados.
- No se documenta el comportamiento del modelo en condiciones de baja iluminación, lluvia o imágenes nocturnas; el autor indica explícitamente que la generalización a regiones o convenciones no vistas no está probada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-medium
- Dataset RDD2022 usado para el fine-tuning: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RDD2022 (arXiv 2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
