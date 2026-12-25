# dronefreak/rdd2022-yolo26m

## Resumen

`dronefreak/rdd2022-yolo26m` es un detector de objetos YOLO26m (Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos RDD2022 de daños en carreteras, con el marco de evaluación DetectionBench. El modelo localiza y clasifica cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache. Se distribuye en Hugging Face con 21,8 millones de parámetros y un tamaño de repositorio de 0,1 GB.

El problema que resuelve es la inspección automatizada de infraestructura viaria: sustituir o asistir la revisión manual de firmes mediante detección en tiempo real. Su relevancia práctica radica en la latencia declarada de 1,73 ms por imagen (578 FPS con TensorRT bf16 a 640 px en una RTX 4070 SUPER) y en un mAP@50 de 61,24 en el split de test, competitivo frente a alternativas de la misma categoría como YOLOv8m o la familia RF-DETR.

La ficha se basa en los metadatos del Hub, la model card y los resultados declarados por el autor. No se dispone de información sobre idiomas soportados ni de documentación adicional sobre el proceso de entrenamiento más allá de la indicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos en una etapa |
| Parametros totales | 21.835.248 (21,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | No disponible de forma explícita; se menciona TensorRT bf16 para la medición de latencia |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch, librería ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 de escala media (21,9 M de parámetros, 75,4 GFLOPs a 640 px) afinado sobre el modelo base `Ultralytics/YOLO26`. La model card indica que la inferencia mide "network only (no NMS needed)", lo que apunta a un diseño end-to-end sin supresión de no máximos en la etapa de inferencia, coherente con la evolución descrita en la familia YOLO26. No se detalla en la información disponible la composición interna de la red, más allá de los datos de FLOPs y parámetros.

El entrenamiento se realizó con el marco DetectionBench sobre el conjunto `dronefreak/RDD2022`: 50 épocas, paciencia de 10, lote de 16, resolución de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. No se mencionan técnicas de RLHF, DPO, aumento de datos ni una descripción detallada de la partición del dataset; la model card indica una división 70/15/15 de las imágenes con etiquetas públicas. Se descartó el quinto contenedor ("other") del conjunto original (~6,5k cajas) para ajustarse a la taxonomía de cuatro clases evaluada en CRDDC2022.

## Capacidades

- Detección de objetos en imágenes de carretera en tiempo real en cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia end-to-end sin NMS en la medición de latencia declarada.
- Soporte de la librería `ultralytics`, con carga directa desde Hugging Face mediante `hf_hub_download` y el método `model.predict`.
- Salida con cajas, clases y puntuaciones; se muestra una matriz de confusión normalizada en la model card.
- No dispone de soporte de tool calling, agentes, capacidades multilingües, audio ni "thinking mode": es un modelo puramente de visión.
- No se mencionan capacidades de segmentación, pose ni clasificación de imagen; el pipeline es `object-detection`.

## Casos de uso

- Inspección automática de firmes con vehículos equipados con cámara: el modelo detecta grietas y baches a 578 FPS declarados, lo que permite procesar vídeo a bordo sin cuello de botella en tiempo real.
- Mantenimiento municipal y priorización de reparaciones: ejecutar el detector sobre imágenes georreferenciadas para generar un inventario de daños y ordenar las intervenciones por densidad y gravedad.
- Monitorización con drones: gracias a la latencia baja y al tamaño reducido (0,1 GB), el modelo puede desplegarse en plataformas embarcadas para cubrir tramos extensos de carretera.
- Análisis de datos de flotas de vehículos de reparto o transporte: procesar cámaras de salpicadero para construir series temporales del estado del pavimento.
- Integración en pipelines de visión por computador existentes: al cargarse con `ultralytics`, encaja en flujos PyTorch ya montados y en el ecosistema de exportación a TensorRT/ONNX.
- Evaluación comparativa de modelos de detección de daños: el repositorio DetectionBench ofrece una receta común que permite reproducir y comparar el modelo frente a otros de la misma zoo (YOLOv8, RF-DETR).
- Investigación sobre daño estructural viario: el modelo sirve como punto de partida para reentrenamiento o ajuste sobre datasets propios, con pesos ya inicializados en la taxonomía de RDD2022.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros) en el split de test de `dronefreak/RDD2022` a 640 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 61,24 |
| mAP@50-95 (%) | 33,38 |
| Precision (%) | 63,7 |
| Recall (%) | 57,27 |
| Parametros | 21,9 M |
| FLOPs | 75,4 B @ 640 px |
| Latencia | 1,73 ms (578 FPS) |

Comparativa declarada en la model card (misma receta y test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| **YOLO26m** | **61,24** | **33,38** | **63,70** | **57,27** | **1,73** |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Resultados por clase declarados por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 56,38 | 30,43 |
| transverse_crack | 53,10 | 25,71 |
| alligator_crack | 61,55 | 32,20 |
| pothole | 73,94 | 45,18 |

Nota de la model card: la latencia se midió con TensorRT bf16, lote 1, en RTX 4070 SUPER, red solamente y sin NMS; la precisión se midió en PyTorch, no sobre el motor bf16. Las latencias de YOLO son a 640 px y las de RF-DETR Nano/Small/Medium a 384/512/576 px, y no incluyen NMS en el caso de YOLOv8.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un dato explícito. Con 21,9 M de parámetros en fp32 el peso ocupa aproximadamente 0,09 GB, por lo que cabe holgadamente en GPU de 4 GB o incluso en placas de gama baja; en bf16 el requisito de pesos baja a unos 0,04 GB más activaciones y memoria intermedia.
- GPU recomendadas: la model card reporta latencias en RTX 4070 SUPER; por el tamaño del modelo, es desplegable en cualquier GPU NVIDIA moderna (RTX 30/40, A100, H100) sin necesidad de memoria de gama alta.
- Cabe en GPU de consumo: sí, ampliamente; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: Ultralytics (`YOLO`), descarga con `huggingface_hub` (`hf_hub_download`), exportación a TensorRT bf16 (medida en la model card). No se confirman en la información disponible despliegues con vLLM, llama.cpp ni Ollama (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: 1,73 ms por imagen y 578 FPS con TensorRT bf16, lote 1, a 640 px sobre RTX 4070 SUPER, red sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| YOLO26m (este modelo) | 21,9 M | 640 px | 61,24 | 33,38 | 1,73 | AGPL-3.0 | Hugging Face (dronefreak/rdd2022-yolo26m) |
| YOLOv8m | No disponible | 640 px | 62,03 | 34,08 | 1,93 | No disponible en la información | Zoológico de DetectionBench |
| YOLO26s | No disponible | 640 px | 61,27 | 33,30 | 0,85 | No disponible en la información | Zoológico de DetectionBench |
| RF-DETR Medium | No disponible | 576 px | 65,08 | 36,02 | 2,22 | No disponible en la información | Zoológico de DetectionBench |

La comparativa procede de la model card del propio autor; los demás modelos se evalúan con la misma receta y split, y no se aportan sus paramétricas ni licencias en la información disponible. La latencia de YOLOv8 no incluye NMS, según la nota de la model card.

## Limitaciones y advertencias

- No comparable con el leaderboard oficial de CRDDC2022: el test split es una partición retenida del 15 % (división 70/15/15) de las imágenes con etiquetas públicas, por lo que las puntuaciones solo son comparables entre los modelos del zoológico de la model card.
- Desequilibrio de clases: `longitudinal_crack` supone el 44,0 % de las cajas, frente a `pothole` (18,1 %) y `alligator_crack` (17,9 %), lo que implica diferencias notables de precisión por clase; `transverse_crack` obtiene el mAP@50-95 más bajo (25,71).
- Taxonomía limitada a cuatro clases: se descartó la quinta categoría "other" del dataset original (~6,5k cajas, que incluye grietas en bloque, reparaciones y códigos específicos de país), de modo que estos daños no se detectan.
- Objetivos escasos y finos: alrededor de un tercio de las imágenes no contienen daño dentro de la taxonomía (fotogramas de carretera limpia) y hay 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden al reescalar fotogramas grandes (algunos de más de 4000 px de ancho) al tamaño de entrada del modelo.
- Mezcla desigual de países y dispositivos de captura: imágenes de seis países y varios montajes (smartphone, cámara de salpicadero, dron) en proporciones muy distintas, por lo que el rendimiento puede variar sustancialmente por país y no se ha probado la generalización a regiones o convenciones de daño no vistas.
- Los datos RDD2022 tienen licencia CC BY-SA 4.0 (share-alike), con requisitos de atribución y condiciones completas en la página del dataset.
- Licencia del modelo: AGPL-3.0, que impone obligaciones de código abierto (share-alike) sobre productos derivados que se distribuyan o se ofrezcan como servicio; hay que revisarla antes de un uso comercial.
- Riesgo de alucinación / falsos positivos: al ser un detector, los errores se manifiestan como detecciones espurias o cajas mal ajustadas, especialmente en grietas finas; sin verificación en el split de test no se puede asumir la robustez reportada.
- Los resultados de benchmarks son declarados por el autor (campo `verified: false`) y la precisión se midió en PyTorch mientras que la latencia se midió en TensorRT bf16, lo que introduce una posible inconsistencia entre rondas.
- No se ha publicado información sobre idiomas, ni sobre un procedimiento de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26m
- Dataset RDD2022 (dronefreak): https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de RDD2022: https://arxiv.org/abs/2209.08538
- Paper de Ultralytics YOLO26: https://arxiv.org/abs/2606.03748
