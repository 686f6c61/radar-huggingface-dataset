# dronefreak/bdd100k-syscv-cascade-rcnn-swin-s-fpn-fp16-3x

## Resumen

Cascade R-CNN Swin-S-FPN FP16 3x es un detector de objetos de dos etapas entrenado sobre el conjunto de datos BDD100K para 10 clases de escenas de conduccion (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). Lo desarrolla SysCV (grupo de vision por computador de ETH Zurich) dentro de su model zoo de referencia para BDD100K, y este repositorio de Hugging Face es un espejo mantenido por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, ya que el host `dl.cv.ethz.ch` de SysCV esta fuera de linea.

El modelo combina un backbone Swin Transformer Small (Swin-S) con un cuello FPN y una cabeza Cascade R-CNN, todo ello en precision FP16 y con un schedule de entrenamiento 3x (36 epocas). Cuenta con aproximadamente 93,95 millones de parametros y procesa imagenes a su resolucion nativa de BDD100K, 1280 x 720, sin reescalado. Es relevante porque constituye una referencia reproducible y verificada (MD5 y predicciones coincidentes con las de SysCV) para tareas de deteccion en conduccion autonoma, en un momento en el que los pesos originales de muchos baselines academicos se han vuelto dificiles de obtener.

El checkpoint se distribuye en formato safetensors junto con la configuracion de mmdetection y un script `infer.py` que permite ejecutarlo sobre imagenes, video o webcam. Su licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro, lo que condiciona su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone Swin Transformer Small y FPN (mmdetection) |
| Parametros totales | 93.953.310 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | FP16 (entrenamiento e inferencia); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config.json, original_config.py |
| Tarea | object-detection (10 clases de BDD100K) |
| Resolucion de entrada | 1280 x 720 (nativa, sin resize); RGB, media y desviacion tipica de ImageNet |
| Post-procesado | umbral de score 0.05, NMS IoU 0.5, maximo 100 cajas por imagen |
| Libreria | mmdetection 2.28.2, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de deteccion en dos etapas de Cascade R-CNN, en el que una secuencia de cabezas con umbrales de IoU crecientes refina progresivamente las propuestas de region. El extractor de caracteristicas es un Swin Transformer Small con ventanas desplazadas (shifted windows), inicializado con pesos de ImageNet (`swin_small_patch4_window7_224.pth`), y sobre el se aplica un Feature Pyramid Network (FPN) para obtener representaciones multiescala. La entrada se mantiene a la resolucion nativa de BDD100K, 1280 x 720, sin reescalado, y se normaliza con la media y desviacion tipica de ImageNet.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 36 epocas (schedule 3x), con optimizador AdamW, learning rate 0.0001, weight decay 0.05, decaimiento del learning rate en las epocas 27 y 33, batch de 32 (8 GPUs x 2) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720), todo en FP16. No se documenta RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo puramente perceptivo. La innovacion tecnica destacable es la verificacion de fidelidad del espejo: el MD5 de los pesos coincide con el de SysCV y las predicciones sobre 20 imagenes de validacion reproducen las mismas 610 cajas y scores que las publicadas por el autor original (con la salvedad de que su export resta 1 px a `x2` e `y2`).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Deteccion en imagenes sueltas, carpetas de imagenes, archivos de video y webcam en directo mediante `infer.py`.
- Exportacion de resultados en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de score configurable (por defecto 0.3) para ajustar el equilibrio entre precision y recall.
- Inferencia en GPU (CUDA 11.8) y en CPU; el autor reporta 0,10 s/imagen en una RTX 4070 SUPER y 3,2 s/imagen en 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision por computador.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Deteccion de obstaculos en pipelines de conduccion autonoma: el modelo identifica peatones, vehiculos y senales a 1280 x 720 sin reescalado, lo que permite integrarlo como modulo de percepcion en prototipos de investigacion sobre BDD100K.
- Analisis de video de trafico: `infer.py` acepta archivos de video y genera detecciones por fotograma, util para auditorias de seguridad vial o estudios de flujo de trafico en grabaciones de camara de salpicadero.
- Generacion de etiquetas previas (pre-labeling) para nuevos datasets de conduccion: las detecciones con umbral bajo (0.05 en test) sirven como propuestas iniciales que un anotador humano revisa, acelerando el etiquetado de clases como coche, camion o autobus.
- Evaluacion comparativa de baselines academicos: al reproducir exactamente las predicciones de SysCV (610 cajas identicas en validacion), sirve como referencia fiable para comparar nuevos detectores sobre BDD100K.
- Monitorizacion en tiempo real con webcam: la opcion `python infer.py 0 --show` permite desplegar el detector sobre una camara conectada, adecuado para demos y pruebas de concepto de asistencia a la conduccion.
- Investigacion sobre clases minoritarias o dificiles: las metricas por clase publicadas (por ejemplo, train con AP 10.8 o traffic light con 26.6) permiten estudiar el comportamiento del modelo en categorias con pocos ejemplos y disenar experimentos de mejora.
- Docencia y reproduccion de resultados: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y la verificacion MD5 facilitan la replicacion exacta en cursos o laboratorios de vision por computador.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K reportados por SysCV (ficheros de scores de SysCV), tal como figuran en la model card:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 35.5 | 60.2 | 35.4 | 17.0 | 40.0 | 58.0 |
| test | 34.9 | 58.1 | 35.5 | 17.5 | 40.3 | 53.5 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 38.8 |
| rider | 30.0 |
| car | 53.6 |
| truck | 46.5 |
| bus | 49.5 |
| train | 10.8 |
| motorcycle | 28.1 |
| bicycle | 29.5 |
| traffic light | 26.6 |
| traffic sign | 41.4 |

El valor de mAP de 35.49 registrado en el model-index corresponde al Box AP de validacion. El autor indica que estos resultados no estan verificados de forma independiente mas alla de la comprobacion de predicciones descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta una cifra exacta; con 93,95 millones de parametros en FP16 y entrada de 1280 x 720, el peso de los pesos ronda los 0,19 GB, aunque el consumo real depende del backend y del tamano de batch.
- GPU recomendadas: el autor valida el modelo en una RTX 4070 SUPER (0,10 s/imagen). Por su tamano, cabe en GPUs consumer de gama media-alta con suficiente memoria; no se aportan datos para A100 o H100.
- Cabe en GPU consumer: si, segun la validacion del autor en RTX 4070 SUPER.
- Inferencia en CPU: 3,2 s/imagen con 8 hilos, segun el autor.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU); script `infer.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,10 s/imagen en RTX 4070 SUPER y 3,2 s/imagen en 8 hilos de CPU; no se publica throughput agregado por batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN Swin-S-FPN FP16 3x (este) | 93,95 M | imagen 1280 x 720 | 35.5 | BDD100K (solo investigacion) | Hugging Face (espejo verificado) |
| Otros detectores del model zoo de SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | GitHub de SysCV; pesos originales fuera de linea |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otros detectores comparables sobre BDD100K con los que contrastar de forma rigurosa; la comparativa queda limitada al propio modelo y a la referencia del model zoo de SysCV.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion.
- Sesgos del dataset: BDD100K procede de grabaciones de camara de salpicadero en entornos geograficos y climaticos concretos, por lo que el modelo puede degradarse en condiciones de iluminacion, clima o paises no representados.
- Clases con rendimiento bajo: train (AP 10.8), traffic light (26.6) y motorcycle (28.1) muestran una precision notablemente inferior a car (53.6) o bus (49.5); no es fiable para esas categorias en produccion.
- Objetos pequenos: APs es 17.0 en validacion, muy por debajo de APm (40.0) y APl (58.0), lo que limita su uso en deteccion de objetos lejanos o de pequeno tamano.
- Riesgo de falsos positivos y negativos: como todo detector, puede producir detecciones erroneas; el umbral de score por defecto (0.3) debe calibrarse segun la aplicacion.
- Sin capacidades linguisticas ni de razonamiento: no admite prompts, tool calling ni agentes; su uso esta acotado a deteccion visual.
- Dependencia de un stack antiguo: requiere mmdetection 2.28.2, mmcv-full 1.7.2 y torch 2.0.1, lo que complica la integracion en entornos modernos y su mantenimiento a largo plazo.
- Origen de los pesos: al proceder de la Wayback Machine y no del host original de SysCV, conviene verificar el MD5 (`c70effdbd5571f4878c21e05dbda788f`) antes de usarlos en produccion.
- Resultados no verificados de forma independiente: el autor declara que las metricas provienen de SysCV y no han sido re-evaluadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-s-fpn-fp16-3x
- Model zoo de SysCV para BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_swin-s_fpn_fp16_3x_det_bdd100k.py
- Paper de Swin Transformer (arXiv 2103.14030): https://arxiv.org/abs/2103.14030
- Pesos de inicializacion ImageNet de Swin-S: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_small_patch4_window7_224.pth
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-s-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
