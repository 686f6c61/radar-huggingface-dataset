# dronefreak/rdd2022-rfdetr-nano

## Resumen

`dronefreak/rdd2022-rfdetr-nano` es un modelo de detección de objetos basado en RF-DETR Nano y ajustado por el usuario dronefreak sobre el dataset RDD2022 de daños en carreteras. Detecta cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta piel de cocodrilo y bache. El modelo tiene 30,5 millones de parámetros y trabaja a 384 píxeles de resolución de entrada, lo que le permite alcanzar 1,21 ms por imagen (828 FPS) en una RTX 4070 SUPER con TensorRT en bf16.

El ajuste se realizó con la receta de DetectionBench durante 50 épocas (detenidas en la 35), con batch 7, optimizador AdamW y tasa de aprendizaje 0,0001. Sobre el split de test propio del autor obtiene 60,85 de mAP@50 y 33,22 de mAP@50-95, con 65,49 de precisión y 54,3 de recall, resultados competitivos frente a YOLOv8s (61,45 mAP@50) y superiores a YOLOv8n (58,8 mAP@50) en la misma evaluación.

Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para inspección automatizada de infraestructura viaria, con latencia compatible con despliegue en tiempo real sobre cámaras de vehículo, dron o sistemas embebidos. El repositorio ocupa 0,2 GB y el checkpoint se distribuye en formato PyTorch (`checkpoint_best_total.pth`) dentro de un repositorio etiquetado como safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (Detection Transformer en tiempo real, base Roboflow/rf-detr-nano) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 384 px) |
| Tipos de cuantizacion | no disponible (evaluado en TensorRT bf16; el checkpoint se publica en PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | `checkpoint_best_total.pth` (PyTorch); repo etiquetado como safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-nano`, la variante más pequeña de la familia RF-DETR (Real-Time Detection Transformer), presentada en ICLR 2026. RF-DETR emplea un backbone basado en DINOv2 y un decoder de tipo DETR, lo que elimina la necesidad de NMS posterior y permite inferencia de extremo a extremo. El ajuste se realizó sobre el dataset RDD2022 con la receta de DetectionBench: 50 épocas planificadas (detenidas en la 35 por paciencia 10), batch 7, resolución 384 px, optimizador AdamW con lr 0,0001 y semilla 42.

Los datos de entrenamiento provienen de RDD2022, un dataset multinacional con imágenes capturadas mediante smartphone, cámara de salpicadero y dron en seis países. El autor descarta la quinta categoría "other" del dataset original (~6,5k cajas) para ceñirse a las cuatro clases que puntúa el reto CRDDC2022. La distribución está desbalanceada: `longitudinal_crack` representa el 44,0% de las cajas, mientras que `pothole` (18,1%) y `alligator_crack` (17,9%) son las clases más raras. El split de test es un 15% retenido de las imágenes con etiquetas públicas (reparto 70/15/15), por lo que los resultados no son comparables con el leaderboard oficial de CRDDC2022.

## Capacidades

- Detección de objetos en imágenes con cuatro clases de daño vial: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia en tiempo real a 384 px con 1,21 ms por imagen en TensorRT bf16 (828 FPS, batch 1, RTX 4070 SUPER).
- Detección de extremo a extremo sin NMS (post-procesado simplificado respecto a detectores YOLO).
- Uso mediante la librería `rfdetr` con API `predict(image, threshold=...)`.
- Evaluado con métricas estándar de detección: mAP@50, mAP@50-95, precisión y recall (mejor F1 a IoU 0,5).
- Modelo de visión sin componente de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inspección de carreteras desde vehículos: montado sobre una cámara de salpicadero o dron, el modelo procesa fotogramas a 828 FPS en una RTX 4070 SUPER, permitiendo identificar grietas y baches en tiempo real durante el recorrido.
- Mantenimiento predictivo de infraestructura: integrado en pipelines de procesamiento por lotes de ortofotos y capturas de dron para inventariar el estado del pavimento por tramos y priorizar reparaciones.
- Sistemas de conducción autónoma: la detección de baches y grietas a baja latencia (1,21 ms) permite alimentar módulos de planificación de trayectoria o alertas al conductor.
- Aplicaciones móviles de reporte ciudadano: al ser un modelo de 30,5 M de parámetros y 0,2 GB de repositorio, puede desplegarse en dispositivos de borde para que los usuarios reporten daños viales con una foto.
- Monitorización de flotas de reparto: análisis continuo de imágenes de cámaras de vehículos para generar mapas de deterioro de rutas urbanas.
- Evaluación comparativa en investigación: útil como baseline ligero frente a YOLOv8n, YOLOv8s o RF-DETR Small en estudios sobre daños viales, dado que comparte receta de evaluación con el resto del Model Zoo del autor.
- Análisis geoespacial de activos viales: combinación de las detecciones con metadatos GPS para construir capas GIS de daños por país o tipo de captura.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 (15% retenido, imágenes con etiquetas públicas, 384 px, Supervisión mAP; precisión y recall en el umbral de confianza que maximiza F1 a IoU 0,5):

| Metrica | Valor |
|---|---:|
| mAP@50 | 60,85 |
| mAP@50-95 | 33,22 |
| Precision | 65,49 |
| Recall | 54,30 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 51,24 | 26,12 |
| transverse_crack | 55,01 | 26,95 |
| alligator_crack | 64,45 | 34,20 |
| pothole | 72,71 | 45,60 |

Model Zoo del autor en la misma receta y split de test (latencia TensorRT bf16, batch 1, RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| **RF-DETR Nano (este modelo)** | **60,85** | **33,22** | **65,49** | **54,30** | **1,21** |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Latencia medida sobre el motor bf16 solo de red (sin NMS); YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La precisión declarada se midió en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- 30,5 M de parámetros en el checkpoint (`checkpoint_best_total.pth`); el tamaño del repositorio es de 0,2 GB.
- Latencia medida en red: 1,21 ms por imagen a batch 1 con TensorRT bf16 en una RTX 4070 SUPER (828 FPS), sin NMS.
- Al ser un modelo de 30,5 M y entrada de 384 px, cabe con holgura en GPU de consumo como RTX 4070 SUPER, RTX 4090 o cualquier GPU con soporte TensorRT; el autor no publica requisitos mínimos ni cifras de VRAM.
- Opciones de despliegue: librería oficial `rfdetr` en PyTorch y motor TensorRT bf16. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput declarados: 1,21 ms/imagen y 828 FPS en RTX 4070 SUPER con TensorRT bf16.

## Comparativa con modelos similares

En el mismo Model Zoo y evaluación del autor:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Medium | no disponible | 65,08 | 36,02 | 2,22 | no disponible | Model Zoo DetectionBench |
| RF-DETR Small | no disponible | 64,71 | 35,73 | 1,64 | no disponible | Model Zoo DetectionBench |
| YOLOv8s | no disponible | 61,45 | 33,53 | 0,79 | no disponible | Model Zoo DetectionBench |
| YOLOv8n | no disponible | 58,80 | 32,05 | 0,44 | no disponible | Model Zoo DetectionBench |
| RF-DETR Nano (este modelo) | 30,5 M | 60,85 | 33,22 | 1,21 | Apache 2.0 | Hugging Face |

Frente a YOLOv8n gana 2,05 puntos de mAP@50 y 1,17 de mAP@50-95, aunque es más lento (1,21 ms frente a 0,44 ms). Frente a YOLOv8s pierde 0,60 puntos de mAP@50 pero es un 35% más lento en la medición del autor. RF-DETR Small y Medium obtienen más precisión a costa de mayor latencia y mayor resolución de entrada (512 y 576 px).

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el test aquí es un 15% retenido de las imágenes con etiquetas públicas (reparto 70/15/15), fusionadas entre países; solo son comparables dentro del Model Zoo del autor.
- Taxonomía restringida a cuatro clases: se descartó la categoría "other" del dataset original (~6,5k cajas), que incluía grietas en bloque, reparaciones y códigos específicos de país, por lo que esos tipos de daño no se detectan.
- Desequilibrio de clases: `longitudinal_crack` concentra el 44,0% de las cajas, frente a `pothole` (18,1%) y `alligator_crack` (17,9%); el rendimiento por clase difiere notablemente (mAP@50 de 51,24 en grietas longitudinales frente a 72,71 en baches).
- Objetivos dispersos y finos: aproximadamente un tercio de las imágenes no contiene daños de la taxonomía (1,5 cajas por imagen de media) y las grietas son estructuras finas que se pierden al reducir fotogramas de más de 4000 píxeles a 384 px.
- Mezcla desigual de países y dispositivos de captura (smartphone, cámara de salpicadero, dron); la generalización a regiones o criterios de etiquetado no vistos no está probada.
- Datos con licencia CC BY-SA 4.0: el uso del dataset de entrenamiento exige atribución y compartición bajo la misma licencia; verificar términos completos en el dataset card.
- Licencia del modelo Apache 2.0, sin restricciones conocidas para uso comercial; el autor no declara sesgos específicos más allá del desequilibrio de datos.
- Riesgo de falsos negativos en grietas finas por la baja resolución de entrada; el recall global es del 54,3%, inferior a la precisión (65,49%).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-nano
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- DetectionBench (receta de evaluación): https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper RDD2022: https://arxiv.org/abs/2209.08538
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
