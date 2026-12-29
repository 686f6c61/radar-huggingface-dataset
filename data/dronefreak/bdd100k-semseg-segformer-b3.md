# dronefreak/bdd100k-semseg-segformer-b3

## Resumen

SegFormer B3 fine-tuned on BDD100K Semantic Segmentation es un modelo de segmentacion semantica de imagenes para escenas de conduccion, desarrollado por el usuario dronefreak y publicado en Hugging Face. Parte de los pesos de Cityscapes de NVIDIA (smp-hub/segformer-b3-1024x1024-city-160k) y se ha ajustado sobre las 19 clases del dataset BDD100K Semantic Segmentation mediante la herramienta BDD100K-Toolkit. El modelo resuelve el problema de etiquetado denso pixel a pixel de escenas viales (carretera, acera, edificio, vegetacion, vehiculos, peatones, senalizacion, etc.) en condiciones de conduccion real, incluyendo escenas diurnas y nocturnas.

La arquitectura es SegFormer, un transformer jerarquico con encoder MiT-B3 y un decoder MLP de 768 canales, con 47,2 millones de parametros. El modelo acepta entradas RGB de 1312 x 736 (formato 16:9 de dashcam) y produce 19 clases. Su relevancia radica en que mejora de forma sustancial el punto de partida: pasa de 54,59 mIoU con los pesos de Cityscapes a 66,95 mIoU tras el fine-tuning, con una precision por pixel del 94,47 %. Es un modelo de investigacion y evaluacion, no apto para uso comercial por la licencia heredada de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (encoder MiT-B3 jerarquico + decoder MLP de 768 canales) |
| Parametros totales | 47.238.611 (47,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1312 x 736 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | NVIDIA Source Code License for SegFormer (solo investigacion y evaluacion, sin uso comercial) |
| Formato de pesos | safetensors (carga con `smp.from_pretrained`) |

## Arquitectura y entrenamiento

SegFormer es un transformer jerarquico para segmentacion semantica que combina un encoder sin positional encoding (MiT-B3) con un decoder ligero basado en MLP. El encoder produce representaciones multi-escala y el decoder fusiona esas escalas para generar el mapa de segmentacion. En esta variante, el modelo tiene 47,2 M de parametros y un decoder de 768 canales. La entrada de inferencia es de 1312 x 736 RGB, normalizada con media y desviacion estandar de ImageNet.

El fine-tuning se realizo con BDD100K-Toolkit sobre 6.996 imagenes durante 30 epocas (mejor epoca: 27), con batch de 2, optimizador Adam, learning rate de 6e-5 con decaimiento lineal hasta 0, funcion de perdida de entropia cruzada y sin aumento de datos. El modelo parte de los pesos de Cityscapes de NVIDIA. La evaluacion se hizo sobre 998 imagenes de validacion (el split oficial tiene 1.000; se excluyen dos por mascaras que no encajan con las imagenes), a altura de entrada 736, escala unica y sin flip.

## Capacidades

- Segmentacion semantica densa de escenas de conduccion en 19 clases: road, sidewalk, building, wall, fence, pole, traffic light, traffic sign, vegetation, terrain, sky, person, rider, car, truck, bus, train, motorcycle y bicycle.
- Inferencia pixel a pixel con salida de IDs de clase de 0 a 18.
- Funciona sobre imagenes RGB 16:9 de dashcam a 1312 x 736.
- Evaluado en escenas diurnas y nocturnas (la demo del autor muestra mapas de clase en clips de dia y de noche).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Etiquetado automatico de escenas viales en investigacion: el modelo genera mascaras densas de 19 clases sobre imagenes de BDD100K, lo que permite pre-anotar datasets de conduccion y reducir el coste de etiquetado manual en estudios academicos.
- Analisis de ocupacion de carretera: la clase road alcanza 95,86 IoU y sky 95,99 IoU, por lo que el modelo es adecuado para medir superficie transitable y contexto de cielo en pipelines de analisis offline de clips de dashcam.
- Deteccion de peatones y ciclistas en evaluacion de seguridad: person (77,58 IoU), rider (60,32) y bicycle (63,58) permiten construir metricas de exposicion de usuarios vulnerables en estudios de investigacion sobre escenas de conduccion.
- Segmentacion de vehiculos para analisis de trafico: car (91,39 IoU) y bus (84,22) son clases bien resueltas, utiles para contar y localizar vehiculos en imagenes de validacion de BDD100K.
- Benchmarking de modelos de segmentacion: al estar evaluado con el mismo protocolo que otros modelos del Model Zoo del autor (SegFormer B2, DeepLabV3, FPN), sirve como referencia reproducible para comparar arquitecturas en el mismo conjunto de validacion.
- Prototipado de sistemas ADAS en entorno academico: el modelo se integra con `segmentation_models_pytorch` y PyTorch, lo que permite incorporarlo rapidamente en cuadernos de investigacion para experimentar con post-procesado, fusion de escalas o analisis de errores por clase.
- Analisis de errores por clase en estudios de dominio: las clases con bajo rendimiento (wall 37,52 IoU, train 0,00 IoU) permiten estudiar limitaciones de los modelos de segmentacion en clases raras o poco representadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 998 imagenes de validacion de BDD100K Semantic Segmentation, a altura de entrada 736, escala unica y sin flip:

| Modelo | mIoU | Category mIoU | fIoU | Pixel accuracy |
|---|---:|---:|---:|---:|
| Antes (pesos Cityscapes) | 54,59 | 80,29 | 83,82 | 90,78 |
| SegFormer B3 (fine-tuned) | 66,95 | 86,59 | 89,92 | 94,47 |

IoU por clase del modelo fine-tuned:

| ID | Clase | IoU | Precision | Recall |
|---:|---|---:|---:|---:|
| 0 | road | 95,86 | 97,40 | 98,38 |
| 1 | sidewalk | 70,12 | 85,52 | 79,57 |
| 2 | building | 88,26 | 92,98 | 94,55 |
| 3 | wall | 37,52 | 65,13 | 46,96 |
| 4 | fence | 55,19 | 74,56 | 67,99 |
| 5 | pole | 58,81 | 78,70 | 69,95 |
| 6 | traffic light | 63,59 | 80,62 | 75,06 |
| 7 | traffic sign | 62,99 | 84,13 | 71,48 |
| 8 | vegetation | 88,41 | 93,12 | 94,59 |
| 9 | terrain | 53,18 | 70,62 | 68,29 |
| 10 | sky | 95,99 | 98,35 | 97,57 |
| 11 | person | 77,58 | 88,38 | 86,39 |
| 12 | rider | 60,32 | 74,57 | 75,95 |
| 13 | car | 91,39 | 94,80 | 96,21 |
| 14 | truck | 58,22 | 82,03 | 66,73 |
| 15 | bus | 84,22 | 91,31 | 91,55 |
| 16 | train | 0,00 | 0,00 | 0,00 |
| 17 | motorcycle | 66,87 | 85,68 | 75,28 |
| 18 | bicycle | 63,58 | 79,14 | 76,39 |

Nota del autor: la clase train es muy rara (aparece en solo 7 de las imagenes de validacion) y la mejor epoca se selecciono sobre esas mismas imagenes, por lo que las cifras pueden ser ligeramente optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 47,2 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 189 MB, y el pico de memoria depende del tamano de la imagen de entrada (1312 x 736) y de los mapas de activacion intermedios del encoder jerarquico.
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeno para ejecutarse en GPU consumer; no se documentan requisitos especificos.
- Cabe en GPU consumer: si, por el numero de parametros (47,2 M) y el tamano del repositorio (0,2 GB); no se especifica un modelo concreto de GPU.
- Opciones de despliegue: `segmentation_models_pytorch` con PyTorch (`smp.from_pretrained`), tal como muestra el quick start de la model card. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Model Zoo del autor, todos fine-tuned con BDD100K-Toolkit y evaluados sobre las mismas imagenes. "Before" es el mIoU de los pesos de partida (DeepLabV3+ ResNet-50 parte de ImageNet):

| Modelo | mIoU | Before | Category mIoU | Pixel accuracy | Parametros | Altura de entrada |
|---|---:|---:|---:|---:|---:|---:|
| SegFormer B3 | 66,95 | 54,59 | 86,59 | 94,47 | 47,2 M | 736 |
| SegFormer B2 | 66,25 | 50,97 | 85,98 | 94,32 | 27,4 M | 736 |
| DeepLabV3 ResNet-18 | 62,05 | 43,41 | 84,19 | 93,49 | 15,9 M | 1024 |
| DeepLabV3+ ResNet-18 | 61,13 | 45,25 | 83,91 | 93,14 | 12,3 M | 1024 |
| DeepLabV3+ ResNet-50 | 59,99 | none | 83,73 | 93,53 | 26,7 M | 1024 |
| FPN ResNet-18 | 58,53 | 41,85 | 82,23 | 92,67 | 13,0 M | 1024 |

SegFormer B3 obtiene el mejor mIoU del conjunto, con una ventaja de 0,70 puntos sobre SegFormer B2 y de casi 5 puntos sobre DeepLabV3 ResNet-18, a costa de un mayor numero de parametros (47,2 M frente a 15,9 M). Todos los modelos comparten la misma licencia derivada de sus pesos de partida y el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Licencia: NVIDIA Source Code License for SegFormer, que restringe el uso a investigacion y evaluacion; no se permite uso comercial. BDD100K tambien es gratuito solo para uso educativo, de investigacion y sin animo de lucro.
- Sesgos y clases raras: la clase train tiene IoU 0,00 (aparece en solo 7 imagenes de validacion) y wall tiene 37,52 IoU, lo que indica bajo rendimiento en clases poco representadas o de apariencia variable.
- Riesgo de sobreajuste en la seleccion: la mejor epoca se eligio sobre las mismas imagenes de validacion usadas para reportar resultados, por lo que las cifras pueden ser ligeramente optimistas.
- Dominio limitado: el modelo esta entrenado sobre escenas de conduccion de BDD100K; no se garantiza su rendimiento en otros dominios visuales (interiores, imagenes aereas, etc.).
- Sin aumento de datos durante el fine-tuning, lo que puede limitar la robustez ante variaciones de iluminacion, clima o camara no presentes en el conjunto de entrenamiento.
- Modelo de vision puro: no procesa texto, no soporta tool calling ni razonamiento multi-paso; cualquier aplicacion que requiera comprension semantica o lenguaje debe combinarse con otro modelo.
- Evaluacion no verificada: los resultados del model-index estan marcados como `verified: false`.
- Dos imagenes del split oficial de validacion se excluyeron por mascaras inconsistentes, por lo que los resultados no cubren el split completo de 1.000 imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-semseg-segformer-b3
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Modelo base (Cityscapes): https://huggingface.co/smp-hub/segformer-b3-1024x1024-city-160k
- Paper de SegFormer: https://arxiv.org/abs/2105.15203
- Licencia de SegFormer (NVIDIA): https://github.com/NVlabs/SegFormer/blob/master/LICENSE
- Demo (video): https://huggingface.co/dronefreak/bdd100k-semseg-segformer-b3/resolve/main/assets/demo_banner.mp4
