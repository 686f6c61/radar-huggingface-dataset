# dronefreak/bdd100k-syscv-cascade-rcnn-convnext-b-fpn-fp16-3x

## Resumen

Cascade R-CNN ConvNeXt-B-FPN FP16 3x es un detector de objetos de dos etapas entrenado sobre el dataset BDD100K para diez clases propias de escenas de conduccion (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). Lo publica el usuario dronefreak como espejo (mirror) del modelo oficial del zoo de modelos de SysCV (ETH Zurich), ya que el host original `dl.cv.ethz.ch` esta fuera de servicio y los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025.

El modelo combina una backbone ConvNeXt-Base inicializada con pesos de ImageNet-21k con una cabeza Cascade R-CNN sobre FPN, entrenada en FP16 durante 36 epocas (3x) a resolucion nativa de 1280x720. Tiene 132.748.220 parametros y un tamano de repositorio de 2,3 GB, con pesos en `safetensors` y configuracion compatible con mmdetection 2.28.2.

Su relevancia es practica: permite reproducir un resultado de referencia (35,8 AP en validacion, 35,0 AP en test) sobre un dataset de conduccion autonomo ampliamente usado, con un entorno fijado y un script de inferencia que acepta imagen, carpeta, video o webcam. Es una pieza util para evaluar pipelines de deteccion en escenas de trafico sin depender de infraestructura caida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ConvNeXt-Base y FPN (detector de dos etapas) |
| Parametros totales | 132.748.220 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | bdd100k (educational, research y not-for-profit; config de SysCV Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

La arquitectura es un Cascade R-CNN de tres etapas de refinamiento sobre una Feature Pyramid Network, con backbone ConvNeXt-Base. ConvNeXt se describe en el paper "A ConvNet for the 2020s" (CVPR 2022), citado en la model card con el identificador arXiv 2201.03545. La backbone se inicializa con pesos de ImageNet-21k preentrenados (`convnext-base_in21k-pre-3rdparty_32xb128_in1k_20220124-eb2d6ada.pth`). La entrada es RGB a 1280x720, la resolucion nativa de BDD100K, sin redimensionado, normalizada con media y desviacion tipica de ImageNet.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (3x), con AdamW, learning rate 1e-4, weight decay 0.05, decaimiento del learning rate en las epocas 27 y 33, batch de 32 (8 GPUs x 4) y precision FP16. Se emplea multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video y webcam (indice de dispositivo).
- Salida en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (entorno CUDA 11.8) y en CPU (entorno CPU con 8 hilos).
- Carga segura de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un detector de objetos.

## Casos de uso

- Evaluacion de referencia en BDD100K: sirve como baseline reproducible para comparar nuevos detectores sobre el split de validacion con la metrica Box AP, usando la configuracion y el entorno fijados del repositorio.
- Analisis de video de trafico: `infer.py drive.mov` procesa un video completo y genera detecciones por fotograma, util para estudiar la densidad de vehiculos y peatones en grabaciones de camara de salpicadero.
- Prototipado de sistemas ADAS: el modelo detecta peatones, ciclistas y vehiculos a 1280x720, lo que permite construir alertas basicas de colision o de presencia de usuarios vulnerables en un entorno de laboratorio.
- Auditoria de datos de conduccion: aplicar el detector a un conjunto de imagenes propio para etiquetar automaticamente cajas y revisar la calidad del etiquetado manual existente.
- Demostraciones en tiempo real con webcam: `infer.py 0 --show` permite visualizar detecciones en directo, adecuado para demos o docencia.
- Investigacion en vision nocturna y diurna: la model card incluye ejemplos sobre clips de dia y de noche del split de validacion, lo que facilita estudiar el comportamiento del detector en condiciones de iluminacion distintas.
- Integracion en pipelines de mmdetection: al conservar `original_config.py` y `config.py`, el checkpoint se puede cargar en flujos de entrenamiento o evaluacion existentes de mmdetection 2.x.

## Benchmarks y rendimiento

Resultados declarados por SysCV y recogidos en la model card (Box AP en BDD100K, en porcentaje):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 35,8 | 61,0 | 35,7 | 17,3 | 38,9 | 59,5 |
| test | 35,0 | 58,7 | 35,4 | 18,1 | 40,3 | 54,1 |

AP por clase en validacion (porcentaje):

| Clase | AP |
|---|---|
| pedestrian | 39,4 |
| rider | 30,1 |
| car | 53,4 |
| truck | 46,3 |
| bus | 50,1 |
| train | 12,0 |
| motorcycle | 29,2 |
| bicycle | 29,0 |
| traffic light | 26,7 |
| traffic sign | 41,4 |

Rendimiento medido en la verificacion del espejo: 0,13 s/imagen en una RTX 4070 SUPER y 3,9 s/imagen en CPU con 8 hilos. La verificacion reporta 561 cajas coincidentes a IoU >= 0,5 con las predicciones de SysCV (562 en la reproduccion), con scores dentro de 0,05; solo 76 cajas son identicas en GPU y 74 en CPU, diferencia cuya causa el autor desconoce. El MD5 de los pesos (`9d2c9b409365621fdcac8eed50357ade`) coincide con el de SysCV.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 132,7 M de parametros en FP16 los pesos ocupan aproximadamente 265 MB, y el consumo real dependera del tamano de lote y de las activaciones a 1280x720.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (0,13 s/imagen). Cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia en FP16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, la RTX 4070 SUPER es el caso verificado; el modelo es pequeno y no requiere hardware de datacenter.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, mmcls 0.25.0, PyTorch 2.0.1 y Python 3.10; entornos de requisitos para CUDA 11.8 o CPU incluidos en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,13 s/imagen en RTX 4070 SUPER; 3,9 s/imagen en CPU con 8 hilos. No se publica throughput agregado por lote.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma directa. Como referencia estructural, este modelo se puede situar frente a alternativas genericas de deteccion, pero sin cifras verificadas:

| Modelo | Parametros | Contexto/entrada | AP en BDD100K | Licencia |
|---|---|---|---|---|
| Cascade R-CNN ConvNeXt-B-FPN FP16 3x (este) | 132,7 M | 1280x720 | 35,8 (val), 35,0 (test) | bdd100k (uso educativo/investigacion) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | no disponible |
| Detectores genericos tipo YOLO o Faster R-CNN | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido segun los terminos enlazados en `LICENSE.txt`. La config de SysCV es Apache-2.0, pero los pesos y el dataset quedan sujetos a la licencia BDD100K.
- El modelo solo detecta las 10 clases de BDD100K; no cubre otras categorias de objetos ni tareas como segmentacion o profundidad.
- El rendimiento es bajo en clases poco representadas: train obtiene 12,0 AP y traffic light 26,7 AP en validacion, lo que limita su uso en escenarios donde estas clases sean criticas.
- El autor documenta una discrepancia no explicada frente a las predicciones de SysCV: solo 76 de 561 cajas son identicas en GPU (74 en CPU), aunque todas coinciden a IoU >= 0,5. Conviene tenerlo en cuenta si se requiere reproducibilidad exacta.
- Los pesos provienen de una captura de Wayback Machine del host original, no del servidor oficial de SysCV; el MD5 coincide, pero la procedencia es un espejo.
- No se documentan sesgos especificos, pero al entrenarse solo con BDD100K hereda los sesgos de ese dataset (predominantemente escenas de conduccion en Estados Unidos y con ciertas condiciones de iluminacion y clima).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en detecciones con scores bajos; el umbral por defecto de 0.3 es un compromiso que conviene ajustar por caso de uso.
- No se documenta soporte oficial para aceleradores distintos de CUDA 11.8 o CPU, ni cuantizaciones ligeras para despliegue en dispositivos embebidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-b-fpn-fp16-3x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_convnext-b_fpn_fp16_3x_det_bdd100k.py
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-b-fpn-fp16-3x/blob/main/LICENSE.txt
- Pesos de inicializacion ImageNet-21k: https://download.openmmlab.com/mmclassification/v0/convnext/convnext-base_in21k-pre-3rdparty_32xb128_in1k_20220124-eb2d6ada.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
