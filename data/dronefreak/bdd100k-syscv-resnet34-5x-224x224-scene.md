# dronefreak/bdd100k-syscv-resnet34-5x-224x224-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet34-5x-224x224-scene` es un clasificador de imágenes basado en ResNet-34 que asigna a cada fotograma de conducción una única etiqueta de escena entre siete categorías: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista. Lo desarrolla el autor de Hugging Face `dronefreak` como espejo (mirror) de un checkpoint original del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo host `dl.cv.ethz.ch` está fuera de servicio; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025 y se verificaron contra los ficheros MD5 y las predicciones originales.

Se trata de un modelo puramente de visión por computador, no de un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su relevancia práctica está en el etiquetado automático de escenas de conducción para pipelines de datos de automoción, minería de datasets y preprocesado de vídeo a bordo. El checkpoint tiene 21.305.287 parámetros (ResNet-34 con cabeza lineal de 7 clases), un tamaño de repositorio de 0,2 GB y se distribuye en `safetensors` junto con el `.pth` original, la configuración de SysCV y un script `infer.py` con entorno fijado.

La arquitectura es una CNN residual clásica (ResNet-34, CVPR 2016) sin mecanismos de atención ni contexto largo; la entrada es un recorte central de 224×224 píxeles tras redimensionar el lado corto a 256. El modelo se entrenó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas con el esquema "5x" de mmclassification.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual) con LinearClsHead, librería mmcls |
| Parámetros totales | 21.305.287 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224×224 px) |
| Tipos de cuantización | no disponible (pesos en FP32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original, `config.json`, `original_config.py` |
| Tarea | image-classification (scene tagging, 7 clases) |
| Entrada | lado corto a 256, recorte central 224×224, RGB con media y desviación de ImageNet |
| Clases | tunnel, residential, parking lot, undefined, city street, gas stations, highway |
| Dataset | BDD100K (train 70k imágenes; validación 10k) |
| Tamaño del repositorio | 0,2 GB |
| Versión de librerías | torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10 |

## Arquitectura y entrenamiento

El modelo es un ResNet-34 estándar con una cabeza de clasificación lineal (`LinearClsHead`) de 7 salidas, implementado en mmclassification 0.25.0. No incorpora innovaciones de atención, decodificación especulativa ni mecanismos híbridos: es una CNN convolucional con conexiones residuales, tal como se describe en el paper original de He et al. (CVPR 2016). La configuración no fija una inicialización explícita del backbone (`Backbone init: none set in the config`), por lo que el entrenamiento parte de los pesos por defecto de mmcls.

El entrenamiento se realizó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (esquema "5x"), con SGD de learning rate 0,1, momentum 0,9, weight decay 0,0001, decaimiento del LR en las épocas 30 y 45, batch de 128 (4 GPUs × 32 imágenes) y aumentación consistente en recortes aleatorios redimensionados a 224×224 y volteos horizontales. No se documenta uso de RLHF, DPO ni ajuste por preferencias, lo cual es esperable en un clasificador de visión. El autor verificó la fidelidad del espejo comparando etiquetas y puntuaciones con las predicciones originales de SysCV sobre las 10.000 imágenes de validación (diferencias máximas de 2e-06 en GPU y 7e-07 en CPU) y comprobando el MD5 de los pesos (`e0bb1cef561169010ffb2dfa272974ff`).

## Capacidades

- Clasificación de escena de conducción: asigna una etiqueta única por imagen entre 7 clases (túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera, autopista).
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y webcam mediante `infer.py`.
- Salida JSON con la etiqueta y todas las puntuaciones por clase (`--json out.json`).
- Inferencia rápida: 0,006 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,02 s/imagen en 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje: es exclusivamente un clasificador visual.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo permite anotar a escala las 7 categorías de escena sobre grandes volúmenes de vídeo o imágenes de BDD100K y datasets propios, reduciendo el coste de anotación manual antes de entrenar modelos mayores.
- Filtrado y segmentación de corpus para entrenamiento: en un pipeline de datos de automoción se puede usar para separar clips de autopista, calle urbana o túnel y balancear la distribución de escenas del conjunto de entrenamiento.
- Preprocesado en vehículo o en borde: con 0,006 s/imagen en una RTX 4070 SUPER y 0,02 s/imagen en CPU de 8 hilos, es viable para etiquetar fotogramas en tiempo real en un sistema embebido con GPU de consumo.
- Indexación y búsqueda de vídeo a bordo: generar metadatos de escena por fotograma para permitir búsquedas del tipo "todos los tramos de túnel" o "gasolineras nocturnas" en archivos de dashcam.
- Validación de cobertura de datasets: comprobar si un dataset propio contiene suficientes ejemplos de cada escena antes de entrenar un modelo de percepción o planificación.
- Detección de deriva de dominio: monitorizar la distribución de etiquetas de escena en producción para detectar cuándo el vehículo entra en entornos poco representados (por ejemplo, túneles o aparcamientos) y activar salvaguardas.
- Docencia y reproducción de experimentos: al incluir configuración original, pesos verificados por MD5 y script de inferencia con entorno fijado, sirve como referencia reproducible para comparar clasificadores de escena en BDD100K.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuación de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,77 | 64,96 | 49,08 | 49,94 |
| test | 77,34 | 49,71 | 43,23 | 44,23 |

El autor indica que la métrica de validación está marcada como `verified: false` en el model-index, aunque la verificación manual descrita en la model card reproduce exactamente el 77,77 % sobre las 10.000 imágenes de validación. No se han publicado en la información disponible resultados comparativos con otros clasificadores de escena sobre BDD100K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 21,3 M de parámetros en FP32 (aproximadamente 85 MB de pesos); la VRAM necesaria es mínima, del orden de cientos de MB incluyendo activaciones y el runtime de PyTorch.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor reporta 0,006 s/imagen en una RTX 4070 SUPER. Funciona igualmente en GPUs de gama baja y en CPU.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 4070 SUPER, RTX 3060, GTX 1650 o superiores; también en CPU (0,02 s/imagen con 8 hilos).
- Opciones de despliegue: el repositorio incluye `infer.py` con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU) sobre torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,006 s/imagen en RTX 4070 SUPER (incluye decodificación JPEG) y 0,02 s/imagen en CPU de 8 hilos; equivale aproximadamente a 166 imágenes/s en GPU y 50 imágenes/s en CPU.
- Carga de pesos con `torch.load(weights_only=True)`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros clasificadores de escena sobre BDD100K ni de sus especificaciones, por lo que no es posible establecer una comparativa numérica fiable. Como referencia cualitativa de la misma familia:

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (ResNet-34 scene tagging) | 21,3 M | 224×224 px | bdd100k (uso no comercial) | Hugging Face, espejo verificado |
| Otros checkpoints del zoo SysCV BDD100K | no disponible | no disponible | Apache-2.0 (config) / bdd100k (datos) | Host original `dl.cv.ethz.ch` fuera de servicio |
| Clasificadores de escena alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena únicamente con BDD100K, por lo que hereda los sesgos geográficos y de condiciones de captura del dataset (predominantemente entornos urbanos y de autopista de determinadas regiones); el rendimiento puede degradarse en escenas no representadas.
- Riesgo de alucinación: al ser un clasificador, no "alucina" texto, pero puede asignar etiquetas erróneas con alta confianza; la precisión y el recall macro son moderados (64,96 y 49,08 en validación), lo que indica confusión entre clases minoritarias como gasolinera, túnel o aparcamiento.
- Limitaciones de contexto e idioma: no aplica contexto textual ni idioma; la entrada es una única imagen de 224×224, sin información temporal entre fotogramas, lo que puede provocar etiquetas inestables en vídeo.
- Restricciones de licencia: la licencia bdd100k limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos y obtener las autorizaciones correspondientes. La configuración de SysCV es Apache-2.0, pero los pesos y los datos subyacentes están sujetos a la licencia de BDD100K.
- Caveat para producción: el autor no garantiza soporte ni mantenimiento del espejo; el host original está caído y la reproducibilidad depende de la captura de Wayback Machine y de las versiones fijadas de torch/mmcv/mmcls.
- El modelo no detecta objetos, no segmenta, no estima profundidad ni realiza ninguna otra tarea de percepción; su única salida es una etiqueta de escena por imagen.
- No se han publicado variantes cuantizadas ni formatos alternativos (GGUF, ONNX) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-5x-224x224-scene
- Zoo de modelos BDD100K de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet34_5x_224x224_scene_tag_bdd100k.py
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-5x-224x224-scene/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
