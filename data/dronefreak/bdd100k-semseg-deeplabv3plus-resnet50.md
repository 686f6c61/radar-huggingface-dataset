# dronefreak/bdd100k-semseg-deeplabv3plus-resnet50

## Resumen

El modelo `dronefreak/bdd100k-semseg-deeplabv3plus-resnet50` es una red de segmentación semántica basada en DeepLabV3+ con encoder ResNet-50 y decoder ASPP con características de bajo nivel, afinada sobre las 19 clases de BDD100K Semantic Segmentation. Lo desarrolla el usuario de Hugging Face dronefreak y se publica bajo licencia Apache-2.0 con pesos en formato safetensors compatibles con la librería `segmentation-models-pytorch`.

El problema que resuelve es la segmentación semántica densa de escenas de conducción (carretera, acera, vehículos, peatones, señalización, cielo, vegetación, etc.) en imágenes de dashcam de resolución 16:9. Es relevante porque ofrece un punto de partida ligero (26,7 millones de parámetros, repositorio de 0,1 GB) para pipelines de percepción en conducción autónoma y vehículos inteligentes, con métricas publicadas y un toolkit asociado (`bdd100k-toolkit`) que permite reproducir el entrenamiento y la evaluación.

El modelo alcanza un mIoU de 59,99 y una precisión de píxel de 93,53 sobre 998 imágenes de validación de BDD100K a altura de entrada 1024, sin flip ni multiescala. Pertenece a un zoo de modelos comparados por el propio autor (SegFormer B2/B3, DeepLabV3 ResNet-18, FPN ResNet-18) en el que ocupa una posición intermedia en precisión pero con una ventaja de inicialización: parte de pesos ImageNet, no de Cityscapes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con encoder ResNet-50 y decoder ASPP con características de bajo nivel |
| Parámetros totales | 26.739.523 (26,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1824 x 1024 RGB) |
| Tipos de cuantización | no disponible (el autor no publica versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

La arquitectura es DeepLabV3+, descrita en el paper arXiv:1802.02611 de Chen et al., con un encoder ResNet-50 preentrenado en ImageNet y un decoder ASPP que combina características de alto nivel con características de bajo nivel del encoder. El modelo tiene 26,7 millones de parámetros y acepta entradas de 1824 x 1024 píxeles RGB normalizadas con la media y desviación estándar de ImageNet.

El entrenamiento se realizó con `bdd100k-toolkit` sobre 6.996 imágenes de entrenamiento, durante 50 épocas (la mejor fue la 40), con tamaño de lote 4, optimizador Adam, tasa de aprendizaje 1e-4 con decaimiento lineal hasta 0, función de pérdida de entropía cruzada y sin aumentación de datos. El decoder se inicializó desde cero y el encoder desde pesos ImageNet. No se menciona uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de segmentación.

## Capacidades

- Segmentación semántica densa de escenas de conducción en 19 clases: road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle y bicycle.
- Predicción por píxel con mapa de identificadores de clase de 0 a 18.
- Procesamiento de imágenes RGB de resolución 16:9 (entrada de referencia 1824 x 1024) con redimensionado bilineal y normalización ImageNet.
- Inferencia en PyTorch mediante `segmentation-models-pytorch` (`smp.from_pretrained`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión por computador.
- No se documentan modos especiales como thinking, visión multimodal adicional o audio.

## Casos de uso

- Segmentación de escenas para percepción en conducción autónoma: el modelo genera mapas por píxel de carretera, vehículos, peatones y señalización, adecuados como módulo de percepción de bajo coste en prototipos con 26,7 M de parámetros.
- Análisis offline de vídeos de dashcam: aplicando el modelo fotograma a fotograma sobre clips de 16:9 se obtienen máscaras de clases que permiten medir ocupación de vía, presencia de peatones o densidad de tráfico.
- Etiquetado asistido y preanotación de datasets: las máscaras del modelo sirven como inicialización para revisión humana en proyectos de anotación semántica, reduciendo el coste de etiquetado manual.
- Detección de elementos de infraestructura viaria: las clases traffic light, traffic sign y pole permiten extraer inventarios automáticos de señalización en recorridos urbanos.
- Monitorización de entorno para ADAS: integrado en un pipeline de vídeo, el modelo puede alimentar alertas de proximidad de peatones o vehículos en función del área segmentada por clase.
- Investigación comparativa en segmentación de conducción: el zoo publicado por el autor (SegFormer B2/B3, DeepLabV3 ResNet-18, FPN ResNet-18) permite usar este modelo como referencia reproducible con el mismo protocolo de evaluación y el mismo toolkit.
- Docencia y prototipado en visión por computador: el modelo se carga con `smp.from_pretrained` en pocas líneas y cabe en un repositorio de 0,1 GB, lo que facilita demostraciones y prácticas de segmentación semántica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, sobre 998 imágenes de validación de BDD100K Semantic Segmentation, altura de entrada 1024, escala única y sin flip. Las métricas están marcadas como no verificadas (`verified: false`) en el model-index.

| Modelo | mIoU | mIoU por categoría | fIoU | Precisión de píxel | Parámetros | Altura de entrada |
|---|---:|---:|---:|---:|---:|---:|
| SegFormer B3 | 66,95 | 86,59 | no disponible | 94,47 | 47,2 M | 736 |
| SegFormer B2 | 66,25 | 85,98 | no disponible | 94,32 | 27,4 M | 736 |
| DeepLabV3 ResNet-18 | 62,05 | 84,19 | no disponible | 93,49 | 15,9 M | 1024 |
| DeepLabV3+ ResNet-18 | 61,13 | 83,91 | no disponible | 93,14 | 12,3 M | 1024 |
| DeepLabV3+ ResNet-50 (este modelo) | 59,99 | 83,73 | 88,35 | 93,53 | 26,7 M | 1024 |
| FPN ResNet-18 | 58,53 | 82,23 | no disponible | 92,67 | 13,0 M | 1024 |

Desglose por clase del modelo (IoU / precisión / recall, en %):

| ID | Clase | IoU | Precisión | Recall |
|---:|---|---:|---:|---:|
| 0 | road | 94,96 | 96,76 | 98,09 |
| 1 | sidewalk | 65,22 | 85,11 | 73,62 |
| 2 | building | 85,84 | 91,56 | 93,22 |
| 3 | wall | 29,47 | 48,82 | 42,64 |
| 4 | fence | 49,57 | 75,62 | 58,99 |
| 5 | pole | 53,14 | 77,48 | 62,85 |
| 6 | traffic light | 58,22 | 77,75 | 69,86 |
| 7 | traffic sign | 56,61 | 78,35 | 67,11 |
| 8 | vegetation | 86,89 | 92,43 | 93,55 |
| 9 | terrain | 49,16 | 65,34 | 66,50 |
| 10 | sky | 95,65 | 97,53 | 98,02 |
| 11 | person | 68,09 | 82,13 | 79,93 |
| 12 | rider | 22,99 | 43,13 | 32,98 |
| 13 | car | 90,51 | 94,25 | 95,80 |
| 14 | truck | 53,18 | 77,92 | 62,61 |
| 15 | bus | 76,28 | 90,67 | 82,78 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 49,39 | 77,46 | 57,67 |
| 18 | bicycle | 54,71 | 67,89 | 73,81 |

Notas del autor: dos imágenes de validación quedaron fuera porque sus máscaras no encajaban con las imágenes (`80a9e37d-e4548ac1`, `9342e334-33d167eb`); la clase `train` solo aparece en 7 de las imágenes evaluadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 26,7 M de parámetros en precisión de 32 bits, los pesos ocupan aproximadamente 107 MB; la memoria total depende de las activaciones a 1824 x 1024, que son el factor dominante y no se han publicado mediciones.
- GPU recomendadas: no disponible. El autor no publica referencias de GPU (A100, H100, RTX 4090 u otras).
- Encaje en GPU de consumo: no confirmado por el autor; el tamaño de pesos (unos 107 MB en 32 bits) es compatible con GPUs de consumo, pero la resolución de entrada 1824 x 1024 condiciona el uso de memoria.
- Opciones de despliegue: carga mediante `segmentation-models-pytorch` con `smp.from_pretrained`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | mIoU (BDD100K val) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| SegFormer B3 | 47,2 M | 66,95 | no disponible en la información | Zoo del mismo autor con BDD100K-Toolkit |
| SegFormer B2 | 27,4 M | 66,25 | no disponible en la información | Zoo del mismo autor con BDD100K-Toolkit |
| DeepLabV3 ResNet-18 | 15,9 M | 62,05 | no disponible en la información | Zoo del mismo autor con BDD100K-Toolkit |
| DeepLabV3+ ResNet-18 | 12,3 M | 61,13 | no disponible en la información | Zoo del mismo autor con BDD100K-Toolkit |
| DeepLabV3+ ResNet-50 (este modelo) | 26,7 M | 59,99 | Apache-2.0 | Hugging Face, repositorio de 0,1 GB |
| FPN ResNet-18 | 13,0 M | 58,53 | no disponible en la información | Zoo del mismo autor con BDD100K-Toolkit |

Con los mismos datos de evaluación, SegFormer B2 y B3 superan a este modelo en mIoU (66,25 y 66,95 frente a 59,99) con un coste de parámetros comparable o mayor. DeepLabV3+ ResNet-18 logra 61,13 mIoU con 12,3 M de parámetros, menos de la mitad que este modelo. La diferencia de este DeepLabV3+ ResNet-50 es que parte de pesos ImageNet y no de Cityscapes, lo que el autor señala explícitamente en su zoo.

## Limitaciones y advertencias

- Las métricas son declaradas por el autor y no están verificadas en el model-index; además, la mejor época se seleccionó sobre las mismas imágenes de validación, por lo que los resultados pueden ser ligeramente optimistas según el propio autor.
- Rendimiento muy bajo en clases poco frecuentes: `train` obtiene 0,00 de IoU (solo aparece en 7 imágenes), `rider` 22,99 y `wall` 29,47.
- Los pesos se publican bajo Apache-2.0, pero el dataset BDD100K está restringido a uso educativo, de investigación y sin ánimo de lucro; el uso comercial del modelo requiere revisar las condiciones del dataset subyacente y del toolkit.
- El modelo se entrenó sin aumentación de datos y durante 50 épocas con lote 4, lo que limita su robustez frente a variaciones de iluminación, climatología o dominio no representadas en el conjunto de entrenamiento.
- Es un modelo exclusivamente de segmentación semántica: no realiza detección de instancias, profundidad, estimación de flujo ni razonamiento sobre la escena.
- No se han publicado versiones cuantizadas, exportaciones a formatos de inferencia optimizada ni mediciones de latencia, lo que dificulta estimar su coste en producción.
- La resolución de entrada de referencia (1824 x 1024) es elevada para inferencia en tiempo real en GPUs de consumo; no hay datos publicados de throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 28 de diciembre de 2026, por lo que carece de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3plus-resnet50
- Dataset BDD100K Semantic Segmentation: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Toolkit de entrenamiento y evaluación: https://github.com/dronefreak/bdd100k-toolkit
- Paper DeepLabV3+ (arXiv:1802.02611): https://arxiv.org/abs/1802.02611
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Demo de vídeo del modelo: https://huggingface.co/dronefreak/bdd100k-semseg-deeplabv3plus-resnet50/resolve/main/assets/demo_banner.mp4
