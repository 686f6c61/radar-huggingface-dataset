# dronefreak/bdd100k-semseg-deeplabv3plus-resnet18

## Resumen
El modelo `dronefreak/bdd100k-semseg-deeplabv3plus-resnet18` es una red de segmentación semántica basada en DeepLabV3+ con encoder ResNet-18 y decoder ASPP con características de bajo nivel, desarrollada por el usuario dronefreak. Parte de pesos preentrenados en Cityscapes (obra de zh320) y se afina sobre las 19 clases de BDD100K para segmentar escenas de conducción. Resuelve la necesidad de un modelo compacto y de bajo coste para percepción vial en un único forward pass, con 12,3 millones de parámetros.

Su relevancia actual radica en que ofrece un equilibrio específico para despliegue en tiempo real o hardware modesto: entrada de 1824 x 1024, 12,3 M de parámetros y un mIoU de 61,13 en validación frente al 45,25 de los pesos de partida, superando además a DeepLabV3 ResNet-18 (62,05) solo por un margen reducido, y a DeepLabV3+ ResNet-50 (59,99) con menos de la mitad de parámetros.

El modelo está publicada bajo licencia Apache-2.0, acompaña su model card con un kit de entrenamiento (`BDD100K-Toolkit`), un desglose por clase y una tabla comparativa ("Model Zoo") con alternativas como SegFormer B2/B3, DeepLabV3 ResNet-18 o FPN ResNet-18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con encoder ResNet-18 y decoder ASPP con características de bajo nivel |
| Parametros totales | 12.347.715 (12,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1824 x 1024 RGB) |
| Tipos de cuantizacion | no disponible (no se indican cuantizaciones publicadas; pesos en safetensors para segmentación-models-pytorch) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (el dataset BDD100K restringe su uso a fines educativos, de investigación y sin ánimo de lucro) |
| Formato de pesos | `model.safetensors` + `config.json`; carga vía `smp.from_pretrained` |

## Arquitectura y entrenamiento
La arquitectura es DeepLabV3+ (paper arXiv:1802.02611) con un encoder ResNet-18 y un decoder ASPP que fusiona características de bajo nivel. Los pesos de partida son los modelos de Cityscapes publicados por zh320 (`zh320/realtime-semantic-segmentation-pytorch`), y el modelo se reentrena sobre las 19 clases de BDD100K Semantic Segmentation, manteniendo la resolución de entrada de 1824 x 1024 RGB con normalización ImageNet (media y desviación desglosadas).

El entrenamiento se realizó con 6.996 imágenes, 50 épocas (la mejor fue la 20ª), batch de 8, optimizador Adam con learning rate fijo de 1e-4, función de pérdida de entropía cruzada y sin aumentación de datos. Las métricas se calculan en la partición de validación de 998 imágenes (1.000 imágenes oficiales, excluidas dos (`80a9e37d-e4548ac1`, `9342e334-33d167eb`) cuyas máscaras no coinciden con el tamaño de la imagen), a escala única y sin *flip* horizontal.

## Capacidades
- Segmentación semántica densa en 19 clases de escenas de conducción (road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle, bicycle).
- Inferencia con una única pasada posicional y salida de mapa de etiquetas con argmax por píxel, adecuada para pipelines de percepción de conducción autónoma.
- Modelo puramente convolucional de visión: no soporta generación de texto, tool calling ni razonamiento multi-paso.
- No se declara soporte multilingüe ni capacidades multimodales distintas de procesamiento de imágenes RGB.
- Integración directa con `segmentation_models_pytorch` mediante `smp.from_pretrained`, incluido el redimensionamiento bilineal de salidas a la resolución original.
- Capacidad destacada: ruido de entrenamiento controlado (sin aumentación) y pesos entrenados con kit reproducible (`BDD100K-Toolkit`) para facilitar la reentrenabilidad.

## Casos de uso
- Percepción vial en conducción autónoma o asistida: el modelo produce máscaras densas de 19 clases (carretera, acera, peatón, coche, señal, vegetación) adecuadas para módulos de planificación local; su salida mIoU de 61,13 sobre 998 imágenes de validación permite compararlo con alternativas como SegFormer B2 (66,25).
- Sistemas de alertas y monitorización en dashcam con hardware embebido: al tratar 12,3 M de parámetros con ResNet-18, es un candidato para inferencia en GPU de gama media o dispositivos Jetson.
- Procesamiento por lotes de videos de carretera para análisis de infraestructura (conteo de carriles, área de acera, presencia de señalización) aprovechando la entrada de 1824 x 1024.
- Investigación en segmentación semántica de escenas de conducción: su comparativa ("Model Zoo") con DeepLabV3 ResNet-18, DeepLabV3+ ResNet-50, FPN ResNet-18 y SegFormer B2/B3 sirve como referencia reproducible para comparar encoders.
- Prototipos de mantenimiento y clasificación de percepción urbana: la máscara por clase (21 de 19 posibles) permite aislar regiones como `road` (IoU 95,00) o `sky` (95,26) para extracción de datos.
- Base para reentrenamiento en dominios cercanos: la carga vía `smp.from_pretrained` con safetensors y el kit de entrenamiento permiten continuar el entrenamiento sobre datasets propios (por ejemplo, con imágenes de otro país o cond idle rain/night) con muy bajo coste de cómputo.
- Módulos de *offline labeling* de datasets: generar etiquetas pseudo-semántica inicial sobre videos de conducción antes de una revisión humana.

## Benchmarks y rendimiento
Resultados publicados en la model card (sobre 998 imágenes de validación BDD100K, altura de entrada 1024, escala única, sin flip):

| | mIoU | Category mIoU | fIoU | Pixel accuracy |
| --- | ---: | ---: | ---: | ---: |
| Antes (pesos Cityscapes) | 45,25 | 73,96 | 79,24 | 87,33 |
| **DeepLabV3+ ResNet-18** | **61,13** | **83,91** | **87,76** | **93,14** |

Desglose por clase (IoU / Precisión / Recall):

| ID | Clase | IoU | Precisión | Recall |
| ---: | --- | ---: | ---: | ---: |
| 0 | road | 95,00 | 97,14 | 97,74 |
| 1 | sidewalk | 63,99 | 76,64 | 79,50 |
| 2 | building | 84,94 | 89,88 | 93,92 |
| 3 | wall | 30,49 | 52,93 | 41,84 |
| 4 | fence | 47,57 | 73,73 | 57,27 |
| 5 | pole | 54,75 | 74,66 | 67,24 |
| 6 | traffic light | 58,42 | 80,48 | 68,07 |
| 7 | traffic sign | 56,15 | 78,94 | 66,05 |
| 8 | vegetation | 86,09 | 93,45 | 91,62 |
| 9 | terrain | 47,74 | 63,14 | 66,18 |
| 10 | sky | 95,26 | 97,65 | 97,50 |
| 11 | person | 72,06 | 85,07 | 82,49 |
| 12 | rider | 46,90 | 76,64 | 54,73 |
| 13 | car | 89,52 | 93,50 | 95,46 |
| 14 | truck | 46,89 | 76,31 | 54,88 |
| 15 | bus | 72,99 | 89,21 | 80,05 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 52,69 | 78,00 | 61,89 |
| 18 | bicycle | 59,93 | 71,06 | 79,28 |

Nota: `train` es muy rara (aparece en 7 de las imágenes). La mejor epoch se seleccionó sobre las mismas imágenes de validación, por lo que los valores pueden ser ligeramente optimistas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: alrededor de 1-2 GB en el encoder ResNet-18 con 12,3 M de parámetros; en fp16 bajaría aproximadamente a 0,6-1 GB para los pesos, más memoria de intermediarios para 1824 x 1024 (seguro sobrado en 4-8 GB).
- GPUs recomendadas: cualquier GPU NVIDIA con ≥4 GB de VRAM, por ejemplo RTX 3050/4060/4090, A10, L4, A100; también viable en Jetson Orin/Nano por su arquitectura CNN.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB y similares, siempre que la memoria soporte los feature maps a 1824 x 1024.
- Opciones de despliegue: inferencia con PyTorch y `segmentation-models-pytorch`, exportación a ONNX/TensorRT para producción, o reentrenamiento con el kit `bdd100k-toolkit`. No se documenta despliegue en llama.cpp, vLLM ni TGI (no aplica a un CNN).
- Llevado a 1024 de altura; latencia y throughput no disponibles en la información proporcionada. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | mIoU | Antes | Category mIoU | Pixel acc. | Parámetros | Altura entrada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SegFormer B3 | 66,95 | 54,59 | 86,59 | 94,47 | 47,2 M | 736 |
| SegFormer B2 | 66,25 | 50,97 | 85,98 | 94,32 | 27,4 M | 736 |
| DeepLabV3 ResNet-18 | 62,05 | 43,41 | 84,19 | 93,49 | 15,9 M | 1024 |
| **DeepLabV3+ ResNet-18** | **61,13** | **45,25** | **83,91** | **93,14** | **12,3 M** | **1024** |
| DeepLabV3+ ResNet-50 | 59,99 | none | 83,73 | 93,53 | 26,7 M | 1024 |
| FPN ResNet-18 | 58,53 | 41,85 | 82,23 | 92,67 | 13,0 M | 1024 |

Todos los modelos comparados fueron afinados con `BDD100K-Toolkit` y evaluados en las mismas imágenes. DeepLabV3+ ResNet-18 es el más pequeño de la familia y supera a DeepLabV3+ ResNet-50 y a FPN ResNet-18, mientras que SegFormer B2/B3 (Transformer) quedan por encima en mIoU (66,25 y 66,95) pero con más parámetros (27,4 M y 47,2 M) y entrada a 736 de altura. DeepLabV3 ResNet-18 logra un mIoU ligeramente superior (62,05) con 15,9 M.

## Limitaciones y advertencias
- Alucinación en sentido literal: no aplica a un modelo de segmentación, pero los errores se manifiestan como falsas etiquetas píxel a píxel; la clase `train` tiene IoU 0,00 y `wall` 30,49, y las clases minoritarias (rider, truck, motorcycle, terrain) rondan el 46-52 de IoU.
- El mejor checkpoint se eligió sobre la misma validación, lo que puede sesgar al alza las métricas declaradas.
- Sesgos conocidos: los datos de BDD100K representan escenas de conducción (EE.UU., condiciones variadas) y el modelo puede degradarse en dominios no representados (otros países, señalización distinta, condiciones meteorológicas extremas) al no haberse usado aumentación.
- Restricciones de licencia: los pesos son Apache-2.0, pero el dataset BDD100K es solo para uso educativo, de investigación y sin ánimo de lucro; un uso comercial puede requerir una licencia adicional de BDD100K.
- No se declara ninguna medición de latencia ni de throughput; hay que medirla en el entorno de destino antes de comprometerla en producción.
- El pipeline está restringido a `image-segmentation` en PyTorch; no es un modelo generativo, no soporta idioma ni contexto textual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3plus-resnet18
- Dataset utilizado: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Kit de entrenamiento: https://github.com/dronefreak/bdd100k-toolkit
- Pesos de partida (Cityscapes): https://github.com/zh320/realtime-semantic-segmentation-pytorch
- Paper DeepLabV3+: https://arxiv.org/abs/1802.02611
- Demo (video en la model card): https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3plus-resnet18/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3plus-resnet18/resolve/main/assets/demo_banner_poster.jpg
