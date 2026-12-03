# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-1x

## Resumen

Faster R-CNN R50-FPN 1x sobre BDD100K es un detector de objetos de dos etapas entrenado para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original alojado en `dl.cv.ethz.ch` dejo de estar disponible, y este repositorio recupera los pesos desde una captura de la Wayback Machine del 19 de febrero de 2025, junto con la configuracion y los resultados publicados por SysCV en GitHub. El autor del espejo es el usuario `dronefreak`, que anade un entorno fijado e `infer.py` para ejecucion directa sobre imagen, video o webcam.

Tecnicamente es un Faster R-CNN con backbone ResNet-50 inicializado con pesos de ImageNet y cuello FPN, entrenado durante 12 epocas (esquema 1x) sobre las 70.000 imagenes de entrenamiento de BDD100K. Detecta 10 clases de escena de conduccion: peatones, ciclistas, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. El modelo tiene 41,4 millones de parametros y opera a resolucion nativa de 1280 x 720 sin redimensionado.

Su relevancia actual es practica: permite reproducir exactamente las predicciones del zoo de SysCV en un stack moderno y verificado (mismo MD5 de pesos, mismas 730 cajas en 20 imagenes de validacion), algo util para lineas base de deteccion en conduccion autonoma, comparativas academicas y pipelines de investigacion que ya no pueden descargar los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 y FPN (dos etapas, region proposals + clasificacion/regresion) |
| Parametros totales | 41.447.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original), mas `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red troncal convolucional extrae caracteristicas, un modulo FPN construye una piramide multiescala, una Region Proposal Network genera propuestas de regiones y una cabeza de clasificacion y regresion refina cada propuesta. El backbone es ResNet-50 inicializado con pesos `torchvision://resnet50` de ImageNet. La entrada es la resolucion nativa de BDD100K (1280 x 720) sin redimensionado, en RGB con media y desviacion tipica de ImageNet.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD de tasa de aprendizaje 0,04, weight decay 0,0001, decaimiento en las epocas 8 y 11 y batch de 32 (8 GPUs x 4), segun el README de SysCV. En inferencia aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. El espejo fija torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2 y Python 3.10, y carga los pesos con `torch.load(weights_only=True)`. La verificacion del autor confirma que el MD5 de los pesos coincide con el de SysCV y que las predicciones sobre 20 imagenes de validacion reproducen las mismas 730 cajas y scores, tanto en GPU (RTX 4070 SUPER) como en CPU.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video y webcam en directo mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`, con umbral de score configurable (`--score-thr`, por defecto 0,3).
- Deteccion multiescala gracias al FPN, con rendimiento declarado en objetos pequenos (APs 14,7), medianos (APm 36,0) y grandes (APl 50,9) en validacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision por computador.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Linea base academica en deteccion para conduccion autonoma: sirve como referencia reproducible con AP conocido (31,0 en val, 29,8 en test) para comparar nuevos detectores sobre BDD100K sin depender del host original de SysCV, que esta caido.
- Reproduccion de resultados publicados: investigadores que necesiten verificar cifras de SysCV pueden cargar este checkpoint y obtener exactamente las mismas cajas y scores, gracias a la comprobacion de MD5 y a la comparacion frame a frame documentada.
- Preetiquetado de datos de conduccion: el modelo puede generar cajas candidatas sobre nuevos clips de video para acelerar el etiquetado humano, con umbral de score ajustable para controlar falsos positivos.
- Analisis de trafico offline: procesar grabaciones de camara de salpicadero o de vigilancia vial para contar vehiculos, peatones y ciclistas por fotograma y construir series temporales de ocupacion.
- Prototipos de ADAS en investigacion: integracion en pipelines de percepcion para experimentar con deteccion de peatones y senales de trafico en condiciones de dia y noche (el autor incluye una demo con clips diurnos y nocturnos).
- Docencia en vision por computador: ejemplo completo y ligero (0,5 GB) de un detector de dos etapas con mmdetection, util para practicas de entrenamiento, evaluacion y despliegue con un entorno fijado y reproducible.
- Auditoria de modelos del zoo de SysCV: al conservar en `original/` el MD5, las predicciones de validacion y los scores archivados, permite auditar la integridad de pesos y resultados de terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV; la metrica principal figura como no verificada en el model-index). Box AP (%) sobre BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,0 | 55,9 | 29,4 | 14,7 | 36,0 | 50,9 |
| test | 29,8 | 53,1 | 28,9 | 15,0 | 36,4 | 45,7 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 33,9 |
| rider | 24,9 |
| car | 51,0 |
| truck | 44,2 |
| bus | 46,1 |
| train | 0,0 |
| motorcycle | 23,1 |
| bicycle | 24,2 |
| traffic light | 24,5 |
| traffic sign | 38,6 |

Rendimiento de inferencia declarado: 0,07 s/imagen en una RTX 4070 SUPER y 1,6 s/imagen en 8 hilos de CPU, con umbral de score 0,05, NMS IoU 0,5 y maximo de 100 cajas por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 41,4 millones de parametros en precision FP32 los pesos ocupan aproximadamente 166 MB, y el consumo real dependera del tamano de lote y de las activaciones a 1280 x 720.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado). Cualquier GPU consumer con al menos 8 GB de VRAM deberia ser suficiente para lotes pequenos; A100 o H100 no son necesarias para este modelo.
- Cabe en GPU consumer: si, segun la verificacion del autor en una RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entornos `env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER y 1,6 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores sobre BDD100K (por ejemplo, variantes de YOLO, RetinaNet o modelos del propio zoo de SysCV). Los unicos datos comparativos son los dos splits del mismo modelo (val y test) recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del fichero `LICENSE.txt` y, probablemente, obtener permiso adicional.
- El modelo detecta solo 10 clases de escena de conduccion; no cubre otras categorias de objetos ni dominios fuera de la conduccion.
- AP bajo en clases poco frecuentes: train obtiene 0,0 y motorcycle, bicycle, traffic light y rider quedan entre 23 y 25, lo que limita su uso en esos casos sin ajuste fino.
- Rendimiento modesto en objetos pequenos (APs 14,7 en val), relevante para senales y semaforos lejanos.
- Riesgo de falsos positivos y negativos en condiciones no representadas en BDD100K (clima extremo, camaras no automotrices, angulos atipicos); no hay validacion fuera del dataset.
- El espejo depende de una unica fuente (Wayback Machine) para los pesos originales; la integridad se garantiza por MD5, pero no hay mantenimiento activo documentado mas alla de la actualizacion de diciembre de 2025.
- El stack fijado (mmdetection 2.x, torch 2.0.1, Python 3.10) esta congelado; migrar a versiones mas recientes de mmdetection o torch puede requerir adaptaciones de la configuracion.
- No se documentan sesgos demograficos ni geograficos mas alla de los propios de BDD100K (dataset recogido principalmente en Estados Unidos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-1x
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Zoo de modelos de SysCV (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_1x_det_bdd100k.py
- Paper de Faster R-CNN: https://arxiv.org/abs/1506.01497
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
