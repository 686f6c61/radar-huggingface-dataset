# dronefreak/bdd100k-semseg-segformer-b2

## Resumen

SegFormer B2 es un modelo de segmentacion semantica de imagenes basado en la arquitectura SegFormer, que combina un encoder transformer jerarquico (MiT-B2) con un decoder MLP ligero. En concreto, esta variante ha sido ajustada (fine-tuning) por el usuario `dronefreak` sobre las 19 clases del dataset BDD100K Semantic Segmentation, partiendo de los pesos preentrenados en Cityscapes del repositorio `smp-hub/segformer-b2-1024x1024-city-160k`.

El modelo resuelve la tarea de segmentacion semantica pixel a pixel en escenas de conduccion, asignando a cada pixel una de las 19 categorias de BDD100K (carretera, acera, edificio, muro, valla, poste, semaforo, senal, vegetacion, terreno, cielo, persona, ciclista, coche, camion, autobus, tren, moto, bicicleta). Con 27,4 millones de parametros, alcanza un mIoU de 66,25 sobre el split de validacion, frente a los 50,97 obtenidos por los pesos iniciales de Cityscapes.

Es relevante para desarrolladores que trabajan en vision por computador aplicada a conduccion autonoma, porque ofrece un punto de partida reproducible, ligeramente pesado, con codigo de carga directa a traves de `segmentation_models_pytorch` y metricas detalladas por clase publicadas en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (encoder MiT-B2 + decoder MLP de 768 canales) |
| Parametros totales | 27.362.771 (27,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1312 x 736 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | NVIDIA Source Code License for SegFormer (uso solo para investigacion y evaluacion, sin uso comercial) |
| Formato de pesos | safetensors (carga mediante `smp.from_pretrained`) |

## Arquitectura y entrenamiento

SegFormer emplea un encoder transformer jerarquico (MiT-B2) que extrae caracteristicas a multiples escalas, seguido de un decoder basado en MLP que fusiona esas representaciones sin mecanismos de atencion adicionales, lo que reduce el coste computacional frente a alternativas tipo SETR o UPerNet. El encoder MiT-B2 tiene 27,4 M de parametros y el decoder produce mapas de segmentacion con 19 clases de salida.

El ajuste se realizo sobre 6.996 imagenes de BDD100K durante 30 epocas (mejor epoca: 27), con batch de 3, optimizador Adam con learning rate 6e-5 decreciente de forma lineal hasta 0, funcion de perdida de entropia cruzada y sin tecnicas de aumento de datos. La entrada es de 1312 x 736 RGB, normalizada con media y desviacion de ImageNet. No se indica el uso de RLHF, DPO ni tecnicas equivalentes, ya que se trata de un modelo de vision supervisado con etiquetas de segmentacion.

## Capacidades

- Segmentacion semantica densa en escenas de conduccion con 19 clases definidas por BDD100K.
- Inferencia en una sola pasada sobre imagenes RGB de resolucion 1312 x 736 (redimensionables desde otros tamanos).
- Salida por pixel con IDs de clase alineados con la tabla oficial de BDD100K (road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle, bicycle).
- Ejecucion directa con `segmentation_models_pytorch` y `torchvision`, sin dependencias de frameworks pesados.
- Compatible con cuantizacion u optimizacion externa del runner (no declarada por el autor).
- No es un modelo de lenguaje: no soporta tool calling, agentes, texto ni generacion generativa.

## Casos de uso

- Analisis de escenas de trafico: segmentar automaticamente imagenes de dashcam o camaras de carretera para extraer superficies transitables (carretera, acera, carril) y obstaculos, util en sistemas de asistencia a la conduccion en fase de prototipado.
- Etiquetado asistido de datasets: el modelo puede preanotar mascaras de segmentacion sobre frames de BDD100K o datasets propios, reduciendo el trabajo manual de revision.
- Percepcion de entorno para robos o vehiculos autonomos de investigacion: alimentar modulos de planificacion de trayectorias con mapas de clases por pixel (coche, persona, semaforo, senal).
- Estudios de dominios de conduccion dia/noche: el autor publica demos con clips de validacion diurnos y nocturnos, lo que permite evaluar la robustez bajo cambios de iluminacion.
- Benchmark local de segmentacion: integrar el modelo en un pipeline de evaluacion contra otros modelos (DeepLabV3, FPN) usando las mismas imagenes y el toolkit del autor.
- Docencia en vision por computador: punto de partida ligero (0,1 GB en repo) para explicar arquitecturas transformer jerarquicas aplicadas a segmentacion.
- Analisis de ocupacion de espacio vial: cuantificar proporciones de carretera, cielo, vegetacion y edificio sobre frames capturados para estudios urbanisticos o de trafico, siempre en contextos de investigacion por restriccion de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente) sobre 998 imagenes del split de validacion de BDD100K, a altura de entrada 736, escala unica y sin flip:

| Modelo | mIoU | Category mIoU | fIoU | Pixel accuracy |
|---|---:|---:|---:|---:|
| Antes (pesos Cityscapes) | 50,97 | 78,30 | 82,26 | 89,66 |
| **SegFormer B2 (este modelo)** | **66,25** | **85,98** | **89,67** | **94,32** |

Desglose por clase (IoU / precision / recall) segun la model card:

| ID | Clase | IoU | Precision | Recall |
|---:|---|---:|---:|---:|
| 0 | road | 95,67 | 97,23 | 98,35 |
| 1 | sidewalk | 69,32 | 85,48 | 78,56 |
| 2 | building | 88,04 | 93,09 | 94,20 |
| 3 | wall | 41,59 | 62,77 | 55,22 |
| 4 | fence | 53,98 | 75,66 | 65,32 |
| 5 | pole | 57,13 | 78,34 | 67,84 |
| 6 | traffic light | 61,54 | 77,06 | 75,34 |
| 7 | traffic sign | 61,11 | 80,80 | 71,49 |
| 8 | vegetation | 88,04 | 92,80 | 94,50 |
| 9 | terrain | 53,51 | 70,42 | 69,01 |
| 10 | sky | 95,84 | 98,16 | 97,60 |
| 11 | person | 76,47 | 87,70 | 85,65 |
| 12 | rider | 56,51 | 71,87 | 72,55 |
| 13 | car | 91,14 | 94,75 | 95,99 |
| 14 | truck | 56,81 | 80,47 | 65,90 |
| 15 | bus | 86,97 | 94,91 | 91,22 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 58,87 | 76,94 | 71,48 |
| 18 | bicycle | 66,28 | 77,53 | 82,05 |

La clase `train` obtiene 0,00 porque solo aparece en 7 de las 998 imagenes de validacion. El autor advierte que la mejor epoca se selecciono sobre las mismas imagenes, por lo que las puntuaciones pueden ser ligeramente optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (27,4 M parametros) cabe en cualquier GPU con al menos 2-4 GB en FP32 a resolucion 1312 x 736.
- GPU recomendadas: no disponibles especificadas por el autor; por tamano encaja en RTX 3060, RTX 4070, RTX 4090, A100, H100 sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna, y tambien en CPU para inferencia puntual.
- Opciones de despliegue: `segmentation_models_pytorch` (carga via `smp.from_pretrained`), PyTorch, exportacion a ONNX u otros runtimes no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Datos del Model Zoo publicado por el autor, todos ajustados con BDD100K-Toolkit y evaluados sobre las mismas imagenes:

| Modelo | mIoU | Category mIoU | Pixel accuracy | Parametros | Altura de entrada |
|---|---:|---:|---:|---:|---:|
| SegFormer B3 | 66,95 | 86,59 | 94,47 | 47,2 M | 736 |
| **SegFormer B2** | **66,25** | **85,98** | **94,32** | **27,4 M** | **736** |
| DeepLabV3 ResNet-18 | 62,05 | 84,19 | 93,49 | 15,9 M | 1024 |
| DeepLabV3+ ResNet-18 | 61,13 | 83,91 | 93,14 | 12,3 M | 1024 |
| DeepLabV3+ ResNet-50 | 59,99 | 83,73 | 93,53 | 26,7 M | 1024 |
| FPN ResNet-18 | 58,53 | 82,23 | 92,67 | 13,0 M | 1024 |

SegFormer B2 ofrece el mejor compromiso entre precision y tamano: supera a DeepLabV3+ ResNet-50 (26,7 M) en mIoU con un numero casi identico de parametros, mientras que SegFormer B3 (47,2 M) mejora solo 0,70 puntos de mIoU a cambio de casi duplicar parametros.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo hereda la NVIDIA Source Code License for SegFormer, que limita su uso a investigacion y evaluacion; **no se permite uso comercial**.
- BDD100K tiene sus propios terminos: uso gratuito para fines educativos, de investigacion y sin animo de lucro.
- La clase `train` no se detecta en absoluto en validacion (IoU 0,00) por su rareza en el conjunto.
- El autor advierte que el epoch optimo se selecciono sobre las mismas imagenes de validacion, por lo que las metricas pueden estar ligeramente sesgadas al alza.
- El entrenamiento no uso tecnicas de aumento de datos, lo que puede limitar la generalizacion a condiciones no representadas en BDD100K (lluvia intensa, niebla, camaras no de dashcam).
- La evaluacion se realizo sobre 998 imagenes en lugar de 1.000: dos imagenes se excluyeron porque sus mascaras no encajaban con las imagenes (`80a9e37d-e4548ac1`, `9342e334-33d167eb`).
- Es un modelo puramente de vision: no tiene capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- Los resultados de benchmarks no estan verificados por un tercero (`verified: false` en el model-index).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dronefreak/bdd100k-semseg-segformer-b2)
- [Dataset BDD100K Semantic Segmentation](https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation)
- [Repositorio BDD100K-Toolkit](https://github.com/dronefreak/bdd100k-toolkit)
- [Pesos base Cityscapes](https://huggingface.co/smp-hub/segformer-b2-1024x1024-city-160k)
- [Paper SegFormer (arXiv:2105.15203)](https://arxiv.org/abs/2105.15203)
- [Licencia NVIDIA Source Code License for SegFormer](https://github.com/NVlabs/SegFormer/blob/master/LICENSE)
