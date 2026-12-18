# carlanomaly/deeplabv3-resnet50-carla

## Resumen

DeepLabV3 con backbone ResNet-50 entrenado por carlanomaly para segmentacion semantica de imagenes de camara del simulador CARLA, con 29 clases semanticas. Es el modelo mas pequeno y rapido de los dos modelos de camara CARLA publicados por el autor (el otro es Mask2Former Swin-Large), y esta pensado para tareas de conduccion autonoma simulada y deteccion de anomalias sobre datos sinteticos.

El modelo parte de los pesos COCO_WITH_VOC_LABELS_V1 de torchvision, reemplaza las cabezas por 29 clases CARLA 0.9.14 y se entrena sobre el split de entrenamiento de CarlAnomaly (camara frontal, 1920x1080, FOV de 105 grados). Alcanza 81.2 mIoU y 97.0% de precision por pixel en 107 conducciones de test nunca vistas, con 32.100 frames y seis pueblos.

Es relevante porque ofrece un baseline ligero (42M parametros, repo de 0.2 GB) para segmentacion semantica en CARLA, con pesos en safetensors, integracion directa con torchvision y soporte para el benchmark CarlAnomaly de deteccion de anomalias mediante MaxLogit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone ResNet-50 (torchvision) |
| Parametros totales | 42.065.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada RGB redimensionada a 960x540) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0.2 GB) |

## Arquitectura y entrenamiento

DeepLabV3 estandar de torchvision con backbone ResNet-50 y cabeza auxiliar (aux_loss=True). La entrada es una imagen RGB redimensionada a 960x540, normalizada en [0, 1] sin media/desviacion de ImageNet. La salida son logits por pixel para 29 clases CARLA 0.9.14, que se interpolan bilinealmente a la resolucion original y se reducen con argmax.

El entrenamiento parte de los pesos COCO_WITH_VOC_LABELS_V1 de torchvision con cabezas nuevas de 29 clases. Se optimiza con Adam (lr 1e-4) y schedule coseno durante 375.000 pasos, aproximadamente 54 horas en una sola A100. La funcion de perdida es entropia cruzada mas 0.4 veces la perdida de la cabeza auxiliar. Los datos provienen del split de entrenamiento de CarlAnomaly: camara frontal, 1920x1080, FOV de 105 grados, CARLA 0.9.14. El codigo de entrenamiento esta en el repositorio baselines/rgb_deeplabv3 del autor.

## Capacidades

- Segmentacion semantica por pixel en 29 clases CARLA (road, sidewalk, building, car, pedestrian, sky, etc.).
- Acepta imagenes PIL, arrays uint8 (H, W, 3), tensores float (3, H, W) o (B, 3, H, W) en [0, 1] y listas de imagenes del mismo tamano.
- Integracion directa con el simulador CARLA: incluye utilidad para convertir la salida BGRA de sensor.camera.rgb a RGB.
- Uso sin trust_remote_code mediante torchvision estandar y safetensors.
- Soporte para deteccion de anomalias en el benchmark CarlAnomaly mediante MaxLogit.
- No soporta texto, codigo, tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Segmentacion semantica en pipelines de conduccion autonoma simulada: el modelo etiqueta cada pixel de la camara frontal de CARLA con una de las 29 clases, lo que permite construir mapas de ocupacion, analizar escenas y alimentar modulos de planificacion en entornos sinteticos.
- Deteccion de anomalias en datos sinteticos: combinado con MaxLogit sobre los logits por pixel, sirve para identificar objetos o regiones fuera de distribucion en el benchmark CarlAnomaly, util para validar modelos de percepcion antes de pasar a datos reales.
- Generacion de ground truth auxiliar para entrenamiento: al ser rapido y ligero, puede pre-etiquetar frames de CARLA en grandes volumenes para entrenar o aumentar otros modelos de segmentacion.
- Prototipado rapido en investigacion: con 42M parametros y carga via torchvision, es adecuado como baseline de referencia frente a arquitecturas mas pesadas como Mask2Former Swin-Large en experimentos de segmentacion.
- Analisis de escenas por region: las IoU altas en car (98.7), road (97.5) y sky (95.9) lo hacen util para extraer estadisticas de ocupacion de calzada, vehiculos y cielo en estudios de simulacion.
- Integracion en herramientas de anotacion y visualizacion: la salida (H, W) de ids CARLA y el mapeo id2label permiten renderizar mascaras por grupos (objetos en color, superficies en gris) para revision humana.
- Evaluacion de robustez de percepcion: comparar su rendimiento por pueblo (Town01 a Town10HD) ayuda a detectar escenarios donde el modelo falla, como Town04 con 61.1 mIoU.

## Benchmarks y rendimiento

Evaluacion sobre 107 conducciones de test sin anomalias de CarlAnomaly (32.100 frames, seis pueblos no vistos en entrenamiento), a 1920x1080. No se puntuan unlabeled, bus ni train (menos de 1.000 pixeles de ground truth en total).

Resultado global: **81.2 mIoU, 97.0% pixel accuracy**.

| Pueblo (conducciones) | mIoU | Pixel accuracy |
|---|---:|---:|
| Town01 (22) | 81.7 | 97.7 |
| Town02 (20) | 82.8 | 98.5 |
| Town03 (17) | 74.8 | 97.0 |
| Town04 (15) | 61.1 | 93.9 |
| Town05 (8) | 77.4 | 97.3 |
| Town10HD (25) | 77.7 | 96.7 |

| Clase | IoU |
|---|---:|
| road | 97.5 |
| sidewalk | 95.6 |
| building | 95.0 |
| wall | 88.2 |
| fence | 88.4 |
| pole | 67.2 |
| traffic-light | 79.6 |
| traffic-sign | 65.4 |
| vegetation | 90.3 |
| terrain | 79.8 |
| sky | 95.9 |
| pedestrian | 70.5 |
| rider | 64.6 |
| car | 98.7 |
| truck | 95.1 |
| motorcycle | 68.9 |
| bicycle | 54.6 |
| static | 81.6 |
| dynamic | 71.9 |
| other | 89.0 |
| water | 57.2 |
| road-line | 78.7 |
| ground | 87.1 |
| bridge | 87.2 |
| rail-track | 86.5 |
| guard-rail | 75.6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 42M parametros (unos 168 MB en fp32, 84 MB en fp16). Con activaciones a 960x540, la inferencia cabe holgadamente en menos de 2 GB de VRAM en fp32.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una A100, pero la inferencia es viable en GPUs consumer.
- Cabe en GPU consumer: si, en practicamente cualquier RTX (desde RTX 3050 en adelante) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: carga directa con transformers (AutoModel con trust_remote_code) o con torchvision estandar y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican a este modelo de vision).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deeplabv3-resnet50-carla | 42M | imagen 960x540 | 81.2 mIoU en CarlAnomaly | CC BY 4.0 | Hugging Face |
| mask2former-swin-large-carla | no disponible | no disponible | aproximadamente igual en global, mejor en peatones y ciclistas, peor en agua y puentes | no disponible | Hugging Face (carlanomaly) |
| DeepLabV3 ResNet-50 (torchvision, COCO/VOC) | 42M | imagen variable | no comparable (clases VOC/COCO, no CARLA) | licencia torchvision (BSD) | torchvision |

El autor indica que Mask2Former Swin-Large es aproximadamente igual de preciso en global y mejor en peatones y riders, mientras que este DeepLabV3 es mejor en water y bridges y mas rapido y pequeno. No se dispone de datos numericos de Mask2Former en la informacion proporcionada.

## Limitaciones y advertencias

- Otras configuraciones de camara o versiones de CARLA distintas de la usada en entrenamiento (frontal, 1920x1080, FOV 105 grados, CARLA 0.9.14) pueden reducir la precision.
- Solo se entrena con seis pueblos; Town04 tuvo unicamente 2 conducciones de entrenamiento y es el pueblo mas debil (61.1 mIoU), con confusiones entre puentes y edificios y peatones frecuentemente omitidos.
- Clases con IoU baja: bicycle (54.6), water (57.2), rider (64.6), traffic-sign (65.4), pole (67.2) y motorcycle (68.9), lo que limita su uso en tareas que dependan de estas categorias.
- El tag 0 (unlabeled) no se entrena, por lo que no debe esperarse una prediccion fiable de esa clase.
- Riesgo de alucinacion entendido como falsos positivos o confusiones de clase en pixeles ambiguos; no es un modelo generativo, pero la segmentacion puede ser incorrecta en escenas fuera de distribucion.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero requiere citar al autor y la licencia.
- Requiere trust_remote_code si se usa la API AutoModel del autor, o bien cargar manualmente con torchvision y safetensors.
- Modelo especializado exclusivamente en imagenes CARLA; no es adecuado para imagenes reales de camara sin reentrenamiento o validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carlanomaly/deeplabv3-resnet50-carla
- Modelo Mask2Former relacionado: https://huggingface.co/carlanomaly/mask2former-swin-large-carla
- Repositorio de codigo (baseline rgb_deeplabv3): https://github.com/carlanomaly/baselines/tree/main/baselines/rgb_deeplabv3
- Paper CarlAnomaly: https://arxiv.org/abs/2612.06583
- Simulador CARLA: https://carla.org
- Sitio del autor: https://carlanomaly.de
