# dronefreak/BDD100K-Berkeley-Model-Archive

## Resumen

BDD100K Berkeley Model Archive es un repositorio de preservación que contiene una copia fichero a fichero de los modelos de detección de objetos e instancias del benchmark BDD100K alojados en el servidor de la Universidad de California en Berkeley (128.32.162.150). No es un modelo entrenado por el autor del repositorio, sino un archivo de checkpoints, predicciones y puntuaciones generados por el equipo de BDD100K entre 2020 y 2021, con el objetivo de que sobrevivan a una eventual caída del servidor original, como ya ocurrió con el zoo de modelos de SysCV.

El repositorio agrupa 17 checkpoints de MMDetection 2.13 (junio de 2021) para detección de cajas (Faster R-CNN, Cascade R-CNN, RetinaNet, FCOS, Sparse R-CNN y Mask R-CNN), 14 checkpoints de Detectron2 (febrero de 2020) en variantes con recorte, junto con sus predicciones de validación en formato Scalabel, ficheros de puntuaciones y visualizaciones de segmentación semántica. El tamaño total del repo es de 18,1 GB.

Su relevancia es fundamentalmente de archivo y reproducibilidad: permite a investigadores reproducir los resultados publicados de BDD100K sin depender de un servidor HTTP sin garantías de disponibilidad. No incluye código de inferencia, entorno fijado ni verificación más allá de comprobaciones CRC de los zips.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detectores basados en CNN (Faster R-CNN, Cascade R-CNN, RetinaNet, FCOS, Sparse R-CNN, Mask R-CNN) con backbones ResNet-50/101 y ResNeXt-101-32x8d, FPN, C4, PAFPN y DCN |
| Parámetros totales | No disponible (depende del backbone: ResNet-50 ~23-44 M, ResNet-101 ~42-63 M, ResNeXt-101-32x8d ~88 M, aproximados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | No disponible (solo checkpoints PyTorch en precisión de entrenamiento) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (educational, research and not-for-profit use) |
| Formato de pesos | Checkpoints PyTorch `.pth` (pickle); predicciones en JSON Scalabel y zips de máscaras |

## Arquitectura y entrenamiento

El archivo contiene detectores de dos familias. Los checkpoints de MMDetection 2.13 (junio de 2021) cubren Faster R-CNN con backbones ResNet-50/101 y FPN, PAFPN y DCN; Cascade R-CNN; RetinaNet; FCOS con cabeza GN; Sparse R-CNN; y Mask R-CNN para segmentación de instancias. Los checkpoints de Detectron2 (febrero de 2020) son variantes con recorte de Faster R-CNN (C4 y FPN, ResNet-50/101 y ResNeXt-101-32x8d) y RetinaNet. Cada checkpoint de MMDetection incluye su configuración de entrenamiento completa en `meta["config"]` (12 o 36 épocas, esquema 1x/3x).

El entrenamiento se realizó sobre el dataset BDD100K, un conjunto de conducción autónoma con anotaciones heterogéneas de múltiples tareas (detección de cajas, segmentación de instancias, segmentación semántica, entre otras), publicado en CVPR 2020 por Yu et al. El repositorio no documenta el número exacto de tokens, composición del dataset ni si hubo ajuste fino adicional más allá de lo indicado en las configuraciones. No se trata de un modelo generativo ni de un LLM: no hay RLHF, DPO ni decodificación especulativa.

## Capacidades

- Detección de objetos en imágenes de conducción (cajas delimitadoras) con los checkpoints MMDetection y Detectron2.
- Segmentación de instancias con los checkpoints Mask R-CNN (bitmasks, `det.json` e `ins_seg.json`).
- Segmentación semántica: el repo incluye visualizaciones de los 9 modelos de segmentación semántica de 2021 (los pesos están en repos espejo aparte).
- Predicciones de validación en formato Scalabel listas para evaluar (16 JSON de detección y 3 zips de Mask R-CNN).
- Ficheros de puntuaciones de validación y test para reproducir las métricas publicadas.
- Archivos del reto MOT 2020 (CodaLab): ejemplo de envío de validación, imágenes teaser y figuras MOTA/MOTP.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un archivo de modelos de visión.

## Casos de uso

- Reproducción de resultados de BDD100K: descargar los checkpoints y las puntuaciones de validación/test para verificar los AP publicados sin depender del servidor de Berkeley.
- Baseline para investigación en detección en conducción autónoma: usar los checkpoints MMDetection 2.13 como punto de partida y comparar nuevas arquitecturas contra AP de referencia (31,1-33,8 en validación).
- Evaluación de segmentación de instancias: emplear los checkpoints Mask R-CNN y sus zips de predicciones para medir máscaras con el protocolo oficial.
- Auditoría de modelos antiguos: comparar el rendimiento de Detectron2 (2020) frente a MMDetection (2021) sobre el mismo dataset para estudiar la evolución de las arquitecturas.
- Docencia y formación: disponer de un conjunto de checkpoints con configuraciones completas en `meta["config"]` para prácticas de detección con MMDetection.
- Preservación a largo plazo: mantener una copia espejo de artefactos cuyo servidor original no ofrece garantías de disponibilidad.
- Análisis de predicciones: usar los JSON Scalabel de validación para estudiar errores por clase, tamaño de objeto o condiciones meteorológicas.

## Benchmarks y rendimiento

Resultados de detección (Box AP) de los checkpoints MMDetection 2021, según los ficheros de puntuaciones de Berkeley:

| Checkpoint | Val AP | Test AP |
|---|---:|---:|
| `faster_rcnn_r50_fpn_1x_bdd100k` | 31,1 | 29,8 |
| `faster_rcnn_r50_fpn_3x_bdd100k` | 32,4 | 31,5 |
| `faster_rcnn_r101_fpn_3x_bdd100k` | 32,6 | 31,8 |
| `faster_rcnn_r50_fpn_dconv_1x_bdd100k` | 32,1 | 30,9 |
| `faster_rcnn_r50_pafpn_1x_bdd100k` | 31,3 | 30,0 |
| `cascade_rcnn_r50_fpn_1x_bdd100k` | 32,5 | 31,2 |
| `cascade_rcnn_r50_fpn_3x_bdd100k` | 33,8 | 33,0 |
| `cascade_rcnn_r101_fpn_3x_bdd100k` | 33,7 | 33,1 |
| `retinanet_r50_fpn_1x_bdd100k` | 28,8 | 27,3 |
| `retinanet_r50_fpn_3x_bdd100k` | 30,8 | 30,1 |
| `retinanet_r101_fpn_3x_bdd100k` | 31,4 | 31,0 |
| `fcos_r50_caffe_fpn_gn-head_1x_bdd100k` | 27,5 | 25,6 |
| `fcos_trick_r50_caffe_fpn_gn-head_1x_bdd100k` | 30,5 | 28,9 |
| `sparse_rcnn_r50_fpn_1x_bdd100k` | 26,8 | 25,7 |
| `sparse_rcnn_r50_fpn_3x_bdd100k` | 31,3 | 30,8 |
| `mask_rcnn_r50_fpn_1x_bdd100k` | 16,8 | 15,0 |
| `mask_rcnn_r50_fpn_3x_bdd100k` | 20,0 | 17,3 |

Resultados de los checkpoints Detectron2 2020 (AP de la última evaluación registrada en `metrics.json`; el conjunto de evaluación no se indica en el log):

| Checkpoint | Iteraciones | AP | AP50 |
|---|---:|---:|---:|
| `faster_rcnn_r_50_c4_1x_crop` | 52.500 | 28,4 | 54,0 |
| `faster_rcnn_r_50_c4_2x_crop` | 90.000 | 29,4 | 55,3 |
| `faster_rcnn_r_50_fpn_1x_crop` | 52.500 | 31,0 | 57,6 |
| `faster_rcnn_r_50_fpn_2x_crop` | 90.000 | 31,7 | 58,7 |
| `faster_rcnn_r_101_c4_1x_crop` | 52.500 | 29,5 | 55,3 |
| `faster_rcnn_r_101_c4_2x_crop` | 90.000 | 30,4 | 56,6 |
| `faster_rcnn_r_101_fpn_1x_crop` | 52.500 | 31,6 | 58,5 |
| `faster_rcnn_r_101_fpn_2x_crop` | 90.000 | 32,1 | 59,2 |
| `faster_rcnn_x_101_32x8d_fpn_1x_crop` | 52.500 | 32,9 | 60,1 |
| `faster_rcnn_x_101_32x8d_fpn_2x_crop` | 90.000 | 33,0 | 60,2 |
| `retinanet_r_50_fpn_1x_crop` | 52.500 | 28,6 | 53,5 |
| `retinanet_r_50_fpn_2x_crop` | 90.000 | 29,6 | 55,0 |
| `retinanet_r_101_fpn_1x_crop` | 52.500 | 29,4 | 54,5 |
| `retinanet_r_101_fpn_2x_crop` | 89.980 | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint. Como referencia orientativa, un detector ResNet-50 FPN en resolución típica de BDD100K (1280×720) suele requerir entre 2 y 4 GB en FP32 por imagen en lotes pequeños.
- GPU recomendadas: no especificadas por el autor. Los checkpoints se entrenaron en entornos de investigación con GPUs de la familia NVIDIA; para inferencia cabe esperar compatibilidad con cualquier GPU CUDA.
- GPU de consumo: los checkpoints ResNet-50/101 son manejables en tarjetas de consumo modernas (RTX 3060/4060 en adelante); ResNeXt-101-32x8d requiere más memoria.
- Opciones de despliegue: MMDetection 2.13 y Detectron2 (versiones compatibles con los checkpoints); no se incluye `infer.py`, entorno fijado ni Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN R50 FPN 3x (este archivo) | No disponible | No aplica | 33,8 val / 33,0 test | bdd100k (solo investigación) | Hugging Face |
| Faster R-CNN R101 FPN 3x (este archivo) | No disponible | No aplica | 32,6 val / 31,8 test | bdd100k (solo investigación) | Hugging Face |
| Mask R-CNN R50 FPN 3x (este archivo) | No disponible | No aplica | 20,0 val / 17,3 test (instancias) | bdd100k (solo investigación) | Hugging Face |

No se dispone de información sobre modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor del repositorio: es un archivo de artefactos de terceros; no hay garantía de soporte ni mantenimiento.
- No incluye `infer.py`, entorno fijado ni verificación funcional; solo se comprobó el tamaño de los ficheros y el CRC de los zips.
- Los checkpoints son ficheros pickle: deben cargarse con `torch.load(path, map_location="cpu", weights_only=True)` para evitar ejecución de código arbitrario.
- Los pesos de `mask_rcnn_r101_fpn_3x_bdd100k` y `sparse_rcnn_r101_fpn_3x_bdd100k` se han perdido: el servidor solo conserva predicciones y puntuaciones, no checkpoints.
- El log de `retinanet_r_101_fpn_2x_crop` termina en la iteración 89.980 sin evaluación final: no hay métricas para ese checkpoint.
- Las métricas de Mask R-CNN corresponden a segmentación de instancias y no son comparables con los AP de detección de cajas del resto.
- El conjunto de evaluación de los checkpoints Detectron2 no se indica en los logs, lo que limita la comparabilidad.
- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está permitido.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; los sesgos relevantes serían los del dataset BDD100K (condiciones de captura, geografía y demografía de las imágenes).
- No hay información sobre latencia, throughput ni requisitos de hardware en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/BDD100K-Berkeley-Model-Archive
- Licencia: https://huggingface.co/dronefreak/BDD100K-Berkeley-Model-Archive/blob/main/LICENSE.txt
- Servidor original de Berkeley: http://128.32.162.150/bdd100k/
- Colección de repos espejo del autor: https://huggingface.co/dronefreak/collections
- Mask R-CNN R50 FPN 1x (repo espejo): https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x
- Mask R-CNN R50 FPN 3x (repo espejo): https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-3x
- Dataset BDD100K: https://huggingface.co/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
