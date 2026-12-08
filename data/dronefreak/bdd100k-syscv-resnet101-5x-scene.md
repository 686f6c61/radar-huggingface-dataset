# dronefreak/bdd100k-syscv-resnet101-5x-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet101-5x-scene` es un clasificador de imagenes basado en ResNet-101 que asigna a cada fotograma una unica etiqueta de escena de conduccion entre siete posibles: tunel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. No es un modelo de lenguaje ni un transformer generativo, sino una red convolucional pura de vision por computador entrenada especificamente para la tarea de scene tagging del conjunto de datos BDD100K.

Los pesos originales proceden del zoo de modelos de SysCV (ETH Zurich) para BDD100K. El repositorio de Hugging Face es un espejo creado por el usuario `dronefreak` que recupera los pesos desde la Wayback Machine (captura del 29 de enero de 2025), ya que el host original `dl.cv.ethz.ch` esta fuera de linea. El espejo anade un entorno fijado con versiones concretas de PyTorch, mmcv y mmcls, ademas de un script `infer.py` para imagenes, video y webcam.

El modelo tiene 42.619.847 parametros, ocupa 0,4 GB en el repositorio y se distribuye en formato safetensors. Su relevancia actual es practica: permite recuperar un checkpoint historico de referencia para la tarea de clasificacion de escenas de conduccion, con verificacion de equivalencia numerica frente a las predicciones originales de SysCV (mismas etiquetas en las 10.000 imagenes de validacion y puntuaciones dentro de 1e-06).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101 (CNN) con LinearClsHead, framework mmcls |
| Parametros totales | 42.619.847 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-101 clasica, descrita en el paper "Deep Residual Learning for Image Recognition" (CVPR 2016), adaptada con una cabeza de clasificacion lineal (`LinearClsHead`) dentro del framework mmclassification. La entrada es un recorte central de 640 x 640 pixeles sin redimensionado, en RGB y normalizado con media y desviacion tipica de ImageNet. La red produce una distribucion sobre las siete clases de escena.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 60 epocas (el esquema denominado 5x), con SGD de learning rate 0,1, momento 0,9, weight decay 0,0001, decaimiento del learning rate en las epocas 30 y 45, y batch de 48 (4 GPUs x 12 imagenes). Se aplicaron recortes aleatorios de 640 x 640 y volteos horizontales como aumento de datos. El config original no especifica inicializacion del backbone desde pesos preentrenados. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de imagenes en siete clases de escena de conduccion: tunel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida JSON opcional (`--json out.json`) con la etiqueta asignada y las puntuaciones de todas las clases por imagen o fotograma.
- Inferencia verificada en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) y en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de vision generativa; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Etiquetado automatico de escenas en pipelines de datos de conduccion: el modelo clasifica cada fotograma de un video de dashcam en una de las siete categorias, lo que permite segmentar y filtrar grandes volumenes de grabaciones por tipo de entorno antes de tareas de anotacion o entrenamiento posteriores.
- Preprocesado para sistemas ADAS de investigacion: la etiqueta de escena (autopista, calle urbana, tunel) puede condicionar la seleccion de submodelos o heuristicas de percepcion en prototipos academicos.
- Analisis de flotas y telemetria visual: procesar imagenes subidas por vehiculos para clasificar el contexto de conduccion y generar estadisticas de distribucion de escenas por ruta o franja horaria.
- Curacion de datasets de vision: identificar y separar imagenes de BDD100K u otros conjuntos por escena para construir subconjuntos equilibrados o evaluar sesgos de representacion.
- Demostraciones y docencia en vision por computador: el repositorio incluye un entorno fijado y un script de inferencia que facilitan reproducir resultados y comparar con las predicciones originales de SysCV.
- Recuperacion de checkpoints historicos: sirve como referencia reproducible para validar implementaciones propias de la tarea de scene tagging de BDD100K frente a las puntuaciones oficiales del zoo de SysCV.
- Clasificacion en tiempo real en dispositivos con GPU de consumo: con 0,015 s por imagen en una RTX 4070 SUPER (incluyendo decodificacion JPEG), es viable en prototipos de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV), sobre BDD100K. La precision, el recall y el F1 son medias macro sobre las siete clases, incluida `undefined`.

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,51 | 47,50 | 48,43 | 47,40 |
| test | 77,06 | 53,07 | 46,09 | 46,14 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision FP32 para un unico recorte de 640 x 640; el checkpoint completo pesa aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; verificado en RTX 4070 SUPER. Para lotes grandes, A100 o H100 no son necesarias pero acelerarian el throughput.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el repositorio proporciona un entorno con PyTorch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0, con requisitos separados para CUDA 11.8 y CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,015 s por imagen en RTX 4070 SUPER (incluyendo decodificacion JPEG) y 0,34 s por imagen en 8 hilos de CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos comparables de scene tagging sobre BDD100K (por ejemplo, variantes ResNet-50 o Swin del mismo zoo de SysCV). Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-101, 5x) | 42,6 M | no aplica | 77,51 | bdd100k | Hugging Face (espejo) |
| Alternativas del zoo SysCV | no disponible | no aplica | no disponible | Apache-2.0 (config) | host original fuera de linea |
| Otros clasificadores de escena | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con datos de BDD100K, centrado en escenas de conduccion de determinadas regiones; puede degradarse en entornos no representados (clima extremo, paises distintos, camaras con otra perspectiva).
- Riesgo de confusion: la clase `undefined` y las metricas macro bajas (F1 en torno a 47) indican dificultad para separar clases minoritarias o ambiguas; la precision y el recall macro son notablemente inferiores a la accuracy top-1.
- Limitacion de entrada: espera un recorte central de 640 x 640 sin redimensionado; imagenes con otra relacion de aspecto o resolucion pueden requerir preprocesado manual para replicar los resultados.
- Restricciones de licencia: la licencia BDD100K limita el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del fichero `LICENSE.txt`. El config de SysCV es Apache-2.0, pero los pesos heredan la licencia del dataset.
- Procedencia de los pesos: al tratarse de un espejo recuperado de la Wayback Machine, conviene verificar el MD5 (`be32ef1b99765429f158e30061552f76`) antes de usarlo en produccion.
- Entorno fijado: las versiones antiguas de PyTorch y mmcv pueden presentar incompatibilidades con stacks modernos; el script de inferencia esta pensado para el entorno incluido.
- No apto para tareas generativas, de texto ni multimodales mas alla de la clasificacion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-scene
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet101_5x_scene_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Paper de BDD100K: https://arxiv.org/abs/1805.04687 (referencia del dataset citado en la model card)
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-resnet101-5x-scene/blob/main/LICENSE.txt
