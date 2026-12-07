# dronefreak/bdd100k-syscv-resnet50-4x-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet50-4x-scene` es un clasificador de imagenes basado en ResNet-50 que asigna a cada fotograma de conduccion una unica etiqueta de escena entre siete posibles: tunel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. Lo publica el usuario dronefreak como espejo (mirror) del modelo original del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich). El checkpoint original ya no es descargable porque el host `dl.cv.ethz.ch` esta fuera de linea, y estas pesas se recuperaron de una captura de Wayback Machine del 29 de enero de 2025.

Se trata de un modelo puramente de vision por computador, no de un modelo de lenguaje: no genera texto ni razona, sino que produce una distribucion de probabilidad sobre siete clases de escena a partir de un recorte central de 640 x 640 pixeles de la imagen de entrada. Su relevancia es practica: permite etiquetar contexto de conduccion (urbano, autopista, tunel, etc.) en pipelines de conduccion autonoma o analisis de video de trafico, y ahora esta disponible en formato `safetensors` con un entorno fijado y un script de inferencia reproducible.

El modelo tiene 23.575.495 parametros, ocupa 0,2 GB en el repositorio y reporta una precision top-1 del 77,92 % en la particion de validacion de BDD100K. La licencia es la de BDD100K, restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) con LinearClsHead |
| Parametros totales | 23.575.495 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible (solo pesas en safetensors y .pth originales) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original en `original/` |
| Entrada | recorte central de 640 x 640 px, RGB, normalizacion ImageNet |
| Numero de clases | 7 (tunel, residencial, aparcamiento, indefinida, calle urbana, gasolinera, autopista) |
| Libreria | mmcls 0.25.0, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica, descrita en el paper "Deep Residual Learning for Image Recognition" (CVPR 2016), con una cabeza de clasificacion lineal (`LinearClsHead`) que mapea el vector de caracteristicas a las siete clases de escena. No hay mecanismos de atencion, ni componentes MoE, ni modulos de lenguaje: es una CNN estandar de vision.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 48 epocas (la variante "4x" del zoo de SysCV), con SGD de tasa de aprendizaje 0,1, momento 0,9, decaimiento de pesos 0,0001, reducciones de tasa en las epocas 24 y 36, y un tamano de lote de 48 (4 GPU x 12 imagenes). La aumentacion de datos consistio en recortes aleatorios de 640 x 640 y volteos horizontales. En la configuracion no se fijo ninguna inicializacion del backbone. La inferencia usa un recorte central de 640 x 640 sin redimensionado, con media y desviacion tipica de ImageNet. El autor verifico que las pesas coinciden con el MD5 de SysCV y que las predicciones sobre las 10.000 imagenes de validacion coinciden con las publicadas por SysCV.

## Capacidades

- Clasificacion de escena de conduccion en siete categorias discretas a partir de una imagen.
- Generacion de puntuaciones de probabilidad por clase (el script `infer.py` permite exportar todas las puntuaciones en JSON).
- Procesamiento de imagenes sueltas, carpetas de imagenes, ficheros de video y flujo de webcam.
- Etiquetado por fotograma en video, lo que permite analizar la evolucion temporal de la escena.
- Inferencia en GPU (CUDA 11.8) y en CPU (entorno separado).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingues, ni vision general mas alla de la clasificacion de escena.

## Casos de uso

- Etiquetado automatico de contexto en conjuntos de datos de conduccion: el modelo asigna una etiqueta de escena a cada imagen de BDD100K o de un dataset propio, lo que permite segmentar por tipo de entorno (urbano, autopista, tunel) antes de entrenar otros modelos.
- Filtrado y curacion de datos de camara de trafico: al procesar carpetas de imagenes con `infer.py`, se pueden separar automaticamente fotogramas de aparcamiento, gasolinera o autopista para tareas de anotacion o auditoria.
- Analisis de video de trafico: procesando un fichero `.mov` fotograma a fotograma se obtiene la secuencia de etiquetas de escena, util para detectar transiciones (por ejemplo, entrada en tunel o incorporacion a autopista).
- Preetiquetado en pipelines de conduccion autonoma: la etiqueta de escena puede condicionar la seleccion de modelos posteriores (detectores de peatones en urbano, detectores de vehiculos en autopista) y reducir el espacio de busqueda.
- Monitorizacion de flotas o sistemas ADAS: con 0,010 s por imagen en una RTX 4070 SUPER, el modelo puede clasificar el contexto de video en tiempo real y activar reglas de negocio segun la escena detectada.
- Docencia e investigacion en vision por computador: al ser un ResNet-50 estandar con entorno fijado y verificacion de reproducibilidad, sirve como linea base solida para experimentos de clasificacion de escenas de conduccion.
- Despliegue en CPU para entornos sin GPU: con 0,21 s por imagen en 8 hilos de CPU, es viable para procesamiento por lotes no critico en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuacion de SysCV) sobre BDD100K, con precision, exhaustividad y F1 como medias macro sobre las 7 clases, incluida `undefined`:

| Particion | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,92 | 52,42 | 46,89 | 48,75 |
| test | 77,35 | 52,34 | 43,70 | 45,20 |

El autor indica que la metrica top-1 de validacion no esta verificada de forma independiente en el model-index, aunque la verificacion manual reproduce exactamente las predicciones de SysCV sobre las 10.000 imagenes de validacion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision completa, dado que el modelo tiene unos 23,6 millones de parametros (aproximadamente 94 MB en FP32).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor reporta 0,010 s por imagen en una RTX 4070 SUPER (incluida la decodificacion JPEG).
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4070, RTX 4090, etc.) e incluso en GPUs de gama baja.
- Despliegue: el repositorio incluye `infer.py` con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU) sobre mmcls 0.25.0, mmcv-full 1.7.2 y torch 2.0.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,010 s por imagen en RTX 4070 SUPER y 0,21 s por imagen en CPU con 8 hilos. El throughput no se publica de forma explicita, pero se deduce aproximadamente 100 imagenes por segundo en la GPU citada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio zoo de SysCV incluye otras variantes de ResNet-50 para tareas de BDD100K (deteccion, segmentacion, etc.), pero no se aportan sus metricas de clasificacion de escena. Tampoco se proporcionan resultados de alternativas como EfficientNet, ViT o ConvNeXt entrenadas sobre BDD100K para esta tarea.

| Modelo | Parametros | Contexto/entrada | Top-1 (BDD100K val) | Licencia |
|---|---|---|---|---|
| Este modelo (ResNet-50 4x scene) | 23,6 M | 640 x 640 | 77,92 | BDD100K (no comercial) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia de BDD100K solo permite uso educativo, de investigacion y sin animo de lucro; no esta permitido el uso comercial sin autorizacion adicional.
- Sesgo del dataset: BDD100K se recopilo principalmente en entornos de conduccion de Estados Unidos (con presencia de otras regiones), por lo que el modelo puede degradarse en escenas de otras geografias, climatologias o tipos de via no representados.
- Ambiguedad entre clases: la precision y la exhaustividad macro son notablemente bajas (52,42 y 46,89 en validacion) pese a la precision top-1 del 77,92 %, lo que indica confusion entre clases minoritarias y con la clase `undefined`.
- Entrada fija: el modelo espera un recorte central de 640 x 640 sin redimensionado; imagenes con relaciones de aspecto muy distintas o resoluciones muy bajas pueden perder informacion relevante en los bordes.
- Sin capacidades de texto ni de razonamiento: no es un modelo de lenguaje y no admite prompts, tool calling ni agentes.
- Riesgo de etiquetado erroneo en condiciones adversas (noche, lluvia, nieve), no cuantificado en la informacion disponible.
- El checkpoint original de SysCV ya no esta accesible; este espejo depende de una captura de Wayback Machine y de la verificacion manual del autor, no de una infraestructura oficial mantenida.
- No se documentan procesos de calibracion ni umbrales de confianza recomendados para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-4x-scene
- Repositorio del zoo de modelos de BDD100K (SysCV, ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet50_4x_scene_tag_bdd100k.py
- Paper de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
- Licencia del modelo (BDD100K): https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-4x-scene/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
