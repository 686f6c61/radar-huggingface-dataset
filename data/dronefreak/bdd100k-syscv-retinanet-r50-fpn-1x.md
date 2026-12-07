# dronefreak/bdd100k-syscv-retinanet-r50-fpn-1x

## Resumen

RetinaNet R50-FPN 1x sobre BDD100K es un detector de objetos de una etapa (one-stage) entrenado para escenas de conduccion autonoma. Lo desarrolla el grupo SysCV de la ETH Zurich como parte de su zoo de modelos para BDD100K, y esta ficha corresponde a un espejo publicado por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, dado que el host `dl.cv.ethz.ch` de SysCV ya no esta operativo. El checkpoint detecta 10 clases de trafico: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico.

Arquitectonicamente es una red convolucional clasica: backbone ResNet-50 inicializado con pesos de ImageNet, cuello Feature Pyramid Network (FPN) y cabecera de deteccion densa con Focal Loss. No es un modelo generativo ni un transformer: es un detector puro de vision por computador con 36,5 millones de parametros y entrada nativa de 1280 x 720 pixeles, sin reescalado.

Su relevancia actual es de tipo practico y de reproducibilidad. El espejo restaura un checkpoint que se habia vuelto inaccesible, documenta el entorno exacto (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y verifica bit a bit las predicciones contra las originales de SysCV. Es una referencia util para experimentos con BDD100K, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet con backbone ResNet-50 y cuello FPN (one-stage detector denso) |
| Parametros totales | 36.569.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original en `original/` |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que resuelve el desbalanceo extremo entre anclas positivas y negativas mediante Focal Loss, publicada en el paper "Focal Loss for Dense Object Detection" (ICCV 2017). El backbone ResNet-50 se inicializa con pesos de ImageNet (`torchvision://resnet50`), sobre el que se construye una FPN con niveles de prediccion a varias escalas. La entrada es la resolucion nativa de BDD100K, 1280 x 720, con normalizacion ImageNet (media y desviacion estandar), sin redimensionado.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (el esquema "1x" de mmdetection), con SGD de learning rate 0.02, weight decay 0.0001, batch de 32 (8 GPU x 4) y decaimientos en las epocas 8 y 11. No se menciona RLHF, DPO ni tecnicas de alineacion, logicamente, por tratarse de un modelo discriminativo. En inferencia aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

Una innovacion tecnica relevante del espejo es la restauracion del criterio de seleccion de candidatos previo a NMS de mmdetection anterior a 2.18 (top 1000 anclas por nivel segun score de clase, multiplicado por centerness en FCOS, y luego umbral 0.05). Con la version 2.28 estandar, un pequeno porcentaje de cajas difiere en imagenes con mucha densidad de objetos; el script `infer.py` reproduce la regla original mediante una funcion comentada.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases cerradas.
- Procesamiento de imagen suelta, carpeta de imagenes, archivo de video o flujo de webcam.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3) y limite de 100 cajas por imagen.
- Deteccion a resolucion nativa 1280 x 720 sin reescalado, lo que preserva objetos pequenos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: es exclusivamente vision.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Investigacion academica sobre BDD100K: sirve como baseline reproducible de RetinaNet para comparar nuevas arquitecturas con las mismas condiciones de entrenamiento y evaluacion.
- Reproduccion de resultados de SysCV: el espejo incluye predicciones originales y MD5 de los pesos, lo que permite validar pipelines de evaluacion contra el benchmark publicado.
- Prototipado de sistemas ADAS: deteccion de peatones, vehiculos y senales en video de camara frontal para experimentos de percepcion en conduccion asistida.
- Analisis offline de grabaciones de trafico: procesar carpetas de imagenes o videos con `infer.py` y exportar detecciones en JSON para estudios de densidad de trafico o conteo de objetos.
- Docencia en vision por computador: ejemplo completo de detector one-stage con mmdetection, con entorno fijado y verificacion de pesos, ideal para practicas de deteccion.
- Pruebas de integracion de mmdetection 2.x: al fijar torch 2.0.1, mmcv-full 1.7.2 y mmdetection 2.28.2, sirve para validar compatibilidades de stacks antiguos.
- Demo en tiempo real con webcam: el modo `infer.py 0 --show` permite visualizar detecciones en directo con latencia de decodificacion baja en GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun los ficheros de score de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 28.6 | 52.1 | 26.6 | 10.6 | 34.6 | 49.6 |
| test | 27.1 | 49.2 | 25.5 | 10.8 | 34.4 | 44.1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 29.9 |
| rider | 20.8 |
| car | 48.9 |
| truck | 42.4 |
| bus | 43.9 |
| train | 0.0 |
| motorcycle | 19.9 |
| bicycle | 21.7 |
| traffic light | 22.5 |
| traffic sign | 35.8 |

El modelo-index de la model card declara un Box AP de 28.58 en validacion, marcado como no verificado (`verified: false`). La latencia medida es de 0.05 s/imagen en una RTX 4070 SUPER y 1.1 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 36,5 millones de parametros y entrada 1280 x 720, el modelo es ligero y cabe holgadamente en GPU consumer, aunque no se publican cifras de consumo de memoria.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifica en una RTX 4070 SUPER.
- Cabe en GPU consumer: si, por el tamano del checkpoint (0.7 GB de repo) y el numero de parametros.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; scripts `infer.py` con soporte de imagen, video y webcam; entornos CUDA 11.8 y CPU incluidos en `env/`.
- Latencia: 0.05 s/imagen en RTX 4070 SUPER (TF32 desactivado); 1.1 s/imagen en CPU con 8 hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet R50-FPN 1x (este) | 36,5 M | 1280 x 720 | 28,6 | BDD100K (no comercial) | Hugging Face (espejo) |
| RetinaNet R50-FPN 1x (original SysCV) | 36,5 M | 1280 x 720 | 28,6 | BDD100K | Host original offline |
| Otros detectores del zoo SysCV (FCOS, Faster R-CNN) | no disponible | no disponible | no disponible | BDD100K | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al propio checkpoint original de SysCV, del que este es un espejo fiel verificado.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido y requiere atencion a los terminos del dataset.
- Conjunto de clases cerrado (10 clases): no detecta objetos fuera de esas categorias y no admite vocabulario abierto.
- Rendimiento bajo en clases raras: `train` obtiene AP 0.0 y clases como `motorcycle`, `rider` o `bicycle` rondan AP 20, con APs (objetos pequenos) de solo 10,6 en validacion.
- Riesgo de falsos negativos y positivos en escenas densas o nocturnas; la seleccion de candidatos previa a NMS debe reproducirse con la funcion comentada de `infer.py` para igualar las predicciones originales.
- Dependencia de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1): puede requerir contenedores o entornos aislados en produccion.
- El host original de SysCV esta offline; la procedencia de los pesos es la Wayback Machine (captura de 2025-02-19), aunque el MD5 coincide con el oficial.
- No es un modelo generativo: no sirve para texto, razonamiento ni tareas multimodales mas alla de la deteccion visual.
- Sesgos potenciales derivados del dataset BDD100K (principalmente escenas urbanas de Estados Unidos), no documentados explicitamente por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-1x
- Repositorio de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_r50_fpn_1x_det_bdd100k.py
- Paper de RetinaNet (Focal Loss): https://arxiv.org/abs/1708.02002
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Licencia BDD100K del repo: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
