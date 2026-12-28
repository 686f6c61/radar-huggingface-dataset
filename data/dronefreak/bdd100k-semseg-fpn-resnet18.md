# dronefreak/bdd100k-semseg-fpn-resnet18

## Resumen

`dronefreak/bdd100k-semseg-fpn-resnet18` es un modelo de segmentación semántica de imágenes desarrollado por el usuario de Hugging Face dronefreak, basado en la arquitectura Feature Pyramid Network (FPN) con un encoder ResNet-18 y un decoder de pirámide de características. Está ajustado sobre las 19 clases del conjunto de datos BDD100K Semantic Segmentation, orientado a escenas de conducción.

El modelo parte de pesos preentrenados en Cityscapes (del repositorio de zh320) y se ha fine-tuneado con la herramienta BDD100K-Toolkit. Con 13,0 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto pensado para inferencia en entornos con recursos limitados.

Su relevancia radica en que mejora sustancialmente el punto de partida: pasa de 41,85 mIoU con los pesos de Cityscapes a 58,53 mIoU tras el ajuste en BDD100K, con una precisión de píxel del 92,67 %. Se distribuye con licencia Apache-2.0 y en formato safetensors, cargable directamente con `segmentation_models_pytorch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FPN (Feature Pyramid Network) con encoder ResNet-18 y decoder de pirámide de características |
| Parametros totales | 13.059.155 (~13,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 1824 x 1024 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `config.json`) |

## Arquitectura y entrenamiento

El modelo emplea una FPN (Feature Pyramid Networks for Object Detection, Lin et al., 2017) con un encoder ResNet-18 y un decoder de pirámide de características que combina mapas de múltiples escalas. Cuenta con 13,0 millones de parámetros y procesa entradas RGB de 1824 x 1024 píxeles normalizadas con la media y desviación estándar de ImageNet ([0.485, 0.456, 0.406] / [0.229, 0.224, 0.225]).

El entrenamiento se realizó sobre 6.996 imágenes de BDD100K durante 50 épocas (mejor época: 27), con batch size de 8, optimizador Adam, tasa de aprendizaje fija de 1e-4 y función de pérdida de entropía cruzada, sin aumentación de datos. Los pesos iniciales provienen de un modelo preentrenado en Cityscapes (repositorio `realtime-semantic-segmentation-pytorch` de zh320). El ajuste se llevó a cabo con BDD100K-Toolkit y se evalúa sobre 998 imágenes de validación (se excluyen dos imágenes de las 1.000 oficiales porque sus máscaras no encajan con las imágenes).

## Capacidades

- Segmentación semántica de imágenes en 19 clases de escenas de conducción: road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle y bicycle.
- Clasificación por píxel con salida de logits por clase (ids 0 a 18) redimensionables a la resolución original.
- Procesamiento de imágenes de dashcam en formato 16:9, con ejemplos de día y noche en los assets del repositorio.
- Inferencia en PyTorch mediante `segmentation_models_pytorch` y `torchvision`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Segmentación de escenas de conducción en investigación: el modelo identifica las 19 clases de BDD100K en imágenes de dashcam, adecuado para estudios de percepción vial y comparativas con otros modelos del mismo dataset.
- Prototipado de sistemas de asistencia a la conducción: con 13,0 M de parámetros y 0,1 GB de repositorio, permite iterar rápidamente en pipelines de percepción sin requerir GPU de gran capacidad.
- Análisis de imágenes diurnas y nocturnas: los assets del modelo incluyen ejemplos de día y noche, útil para evaluar robustez en condiciones de iluminación variada.
- Generación de máscaras para etiquetado semiautomático: la precisión de píxel del 92,67 % permite preanotar conjuntos de datos propios como paso previo a revisión humana.
- Detección de elementos viales específicos: clases como traffic light (IoU 56,27), traffic sign (54,05), person (67,17) y car (88,61) permiten extraer regiones de interés en flujos de vídeo.
- Despliegue en entornos con recursos limitados: al ser un modelo compacto cargable con `smp.from_pretrained`, puede integrarse en servicios de inferencia en CPU o GPU de consumo para tareas de segmentación a 1824 x 1024.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 998 imágenes de validación de BDD100K, a altura de entrada 1024, escala única y sin flip:

| Modelo | mIoU | Category mIoU | fIoU | Pixel accuracy |
|---|---:|---:|---:|---:|
| Antes (pesos de Cityscapes) | 41,85 | 68,24 | 72,42 | 82,48 |
| **FPN ResNet-18** | **58,53** | **82,23** | **86,88** | **92,67** |

Rendimiento por clase del FPN ResNet-18:

| ID | Clase | IoU | Precision | Recall |
|---:|---|---:|---:|---:|
| 0 | road | 94,00 | 95,94 | 97,90 |
| 1 | sidewalk | 62,73 | 82,69 | 72,22 |
| 2 | building | 84,46 | 90,89 | 92,27 |
| 3 | wall | 26,82 | 50,59 | 36,34 |
| 4 | fence | 44,25 | 71,93 | 53,48 |
| 5 | pole | 51,08 | 72,29 | 63,52 |
| 6 | traffic light | 56,27 | 77,17 | 67,50 |
| 7 | traffic sign | 54,05 | 76,59 | 64,74 |
| 8 | vegetation | 85,46 | 91,26 | 93,07 |
| 9 | terrain | 45,83 | 67,96 | 58,47 |
| 10 | sky | 94,60 | 96,95 | 97,51 |
| 11 | person | 67,17 | 83,92 | 77,09 |
| 12 | rider | 35,81 | 60,18 | 46,93 |
| 13 | car | 88,61 | 93,57 | 94,36 |
| 14 | truck | 45,22 | 70,72 | 55,64 |
| 15 | bus | 70,43 | 84,64 | 80,75 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 49,92 | 80,28 | 56,90 |
| 18 | bicycle | 55,36 | 70,66 | 71,88 |

El autor señala que la clase `train` es muy rara (aparece en solo 7 de estas imágenes) y que la mejor época se eligió sobre las mismas imágenes de validación, por lo que las métricas pueden ser ligeramente optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,0 M de parámetros y entradas de 1824 x 1024 RGB, el modelo es lo suficientemente compacto para ejecutarse en GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; el tamaño del modelo permite su uso en GPU consumer.
- Cabe en GPU consumer: sí, por el tamaño reducido del modelo (0,1 GB de repositorio).
- Opciones de despliegue: PyTorch con `segmentation_models_pytorch` y `torchvision` (ejemplo de inferencia incluido en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, por tratarse de un modelo de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Modelos del Model Zoo del propio autor, fine-tuneados con BDD100K-Toolkit y evaluados sobre las mismas imágenes:

| Modelo | mIoU | Antes | Category mIoU | Pixel accuracy | Params | Input height |
|---|---:|---:|---:|---:|---:|---:|
| SegFormer B3 | 66,95 | 54,59 | 86,59 | 94,47 | 47,2 M | 736 |
| SegFormer B2 | 66,25 | 50,97 | 85,98 | 94,32 | 27,4 M | 736 |
| DeepLabV3 ResNet-18 | 62,05 | 43,41 | 84,19 | 93,49 | 15,9 M | 1024 |
| DeepLabV3+ ResNet-18 | 61,13 | 45,25 | 83,91 | 93,14 | 12,3 M | 1024 |
| DeepLabV3+ ResNet-50 | 59,99 | none | 83,73 | 93,53 | 26,7 M | 1024 |
| **FPN ResNet-18** | **58,53** | **41,85** | **82,23** | **92,67** | **13,0 M** | **1024** |

El FPN ResNet-18 es el modelo con menor mIoU del Model Zoo, pero también uno de los más pequeños (13,0 M frente a los 27,4–47,2 M de los SegFormer o los 26,7 M del DeepLabV3+ ResNet-50). Los SegFormer B2 y B3 obtienen las mejores métricas a costa de mayor tamaño y menor altura de entrada (736 frente a 1024). La licencia de todos los modelos comparados no se detalla en la información disponible.

## Limitaciones y advertencias

- La mejor época se seleccionó sobre las mismas imágenes de validación, por lo que los resultados (58,53 mIoU) pueden estar ligeramente inflados.
- El conjunto de evaluación excluye dos imágenes de las 1.000 oficiales porque sus máscaras no encajan con las imágenes.
- La clase `train` tiene un IoU de 0,00 al aparecer en solo 7 imágenes; no es fiable para detectar trenes.
- Clases con rendimiento bajo: wall (26,82), rider (35,81), fence (44,25), truck (45,22), terrain (45,83) y motorcycle (49,92).
- Entrenado sin aumentación de datos y con tasa de aprendizaje fija, lo que puede limitar la generalización a dominios distintos de BDD100K.
- Los datos de BDD100K tienen restricciones de uso: el propio autor indica que BDD100K es gratuito para uso educativo, de investigación y sin ánimo de lucro, mientras que los pesos se distribuyen con Apache-2.0. Es necesario revisar las condiciones de BDD100K antes de un uso comercial.
- No se especifican sesgos, rendimiento fuera de condiciones de dashcam diurna/nocturna ni generalización a otros dominios.
- No hay datos sobre cuantización ni despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-semseg-fpn-resnet18
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Toolkit de entrenamiento: https://github.com/dronefreak/bdd100k-toolkit
- Pesos de partida (Cityscapes, zh320): https://github.com/zh320/realtime-semantic-segmentation-pytorch
- Paper de FPN: https://arxiv.org/abs/1612.03144
- Paper de BDD100K (CVPR 2020): Yu, Fisher et al., "BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning"
