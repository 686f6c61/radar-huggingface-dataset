# dronefreak/bdd100k-syscv-resnet18-4x-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet18-4x-scene` es un clasificador de imágenes basado en ResNet-18 que asigna a cada fotograma una etiqueta de escena de conducción entre siete categorías posibles: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista. Lo desarrolla el autor de Hugging Face `dronefreak` como espejo del modelo oficial publicado por SysCV (ETH Zurich) en su zoo de modelos BDD100K, ya que el host original `dl.cv.ethz.ch` está fuera de servicio y los pesos se recuperaron de una captura de la Wayback Machine del 29 de enero de 2025.

Se trata de un modelo de visión por computador de tamaño muy reducido (11,19 millones de parámetros, unos 0,1 GB de repositorio) pensado para etiquetado de escenas en el dataset BDD100K, un conjunto de referencia para conducción autónoma con 70.000 imágenes de entrenamiento y 10.000 de validación. La entrada es un recorte central de 640x640 píxeles de la imagen completa, sin reescalado, y la salida es una única etiqueta de escena con las puntuaciones de las siete clases.

Su relevancia actual es fundamentalmente práctica: permite reproducir exactamente los resultados del modelo original de SysCV (78,07 % de top-1 en validación) con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) y un script de inferencia que acepta imágenes, vídeos y webcam. No es un modelo generativo ni un LLM: es un clasificador CNN clásico para una tarea acotada de etiquetado de escenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales) + LinearClsHead, framework mmcls |
| Parametros totales | 11.189.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 640x640 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar (paper "Deep Residual Learning for Image Recognition", CVPR 2016) con una cabeza de clasificación lineal (`LinearClsHead`) de siete clases, implementada en el framework mmcls. El backbone no tiene inicialización preentrenada fijada en la configuración. La entrada es un recorte central de 640x640 píxeles de la imagen completa, sin reescalado, en RGB y normalizado con media y desviación típica de ImageNet.

El entrenamiento se realizó sobre el split de entrenamiento de BDD100K (70.000 imágenes) durante 48 épocas (la variante "4x" del zoo de SysCV), con SGD de learning rate 0,1, momento 0,9, weight decay 0,0001, decaimiento del learning rate en las épocas 24 y 36, batch de 48 (4 GPUs x 12 imágenes), recortes aleatorios de 640x640 y volteos horizontales. No se menciona RLHF, DPO ni técnicas de decodificación especulativa, al no tratarse de un modelo de lenguaje. La innovación destacable es la verificación de fidelidad: el espejo reproduce exactamente las predicciones de SysCV en las 10.000 imágenes de validación (misma etiqueta para cada imagen, puntuaciones con diferencia máxima de 2e-06 en GPU y 7e-07 en CPU), y el MD5 de los pesos coincide con el archivo original de SysCV.

## Capacidades

- Clasificación de escenas de conducción en siete categorías: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista.
- Etiquetado por fotograma en vídeo, con salida de la etiqueta y las puntuaciones de todas las clases en formato JSON (`--json out.json`).
- Inferencia sobre imágenes individuales, carpetas de imágenes, archivos de vídeo y webcam en directo (`infer.py 0 --show`).
- Salida de las tres mejores etiquetas de escena por fotograma, útil para análisis temporal de clips.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo asigna una etiqueta de escena a cada imagen de un conjunto propio o de BDD100K, lo que permite organizar y filtrar grandes volúmenes de fotogramas por tipo de entorno (por ejemplo, separar clips de autopista de clips urbanos) antes de entrenar otros modelos.
- Preprocesado en pipelines de percepción para conducción autónoma: la etiqueta de escena se puede usar como señal de contexto para seleccionar o ponderar módulos posteriores (detección de objetos, segmentación) según si el vehículo circula por túnel, aparcamiento o autopista.
- Análisis de vídeo de flotas o dashcams: con `infer.py drive.mov` se procesa un vídeo completo y se obtiene la etiqueta y las puntuaciones por fotograma, lo que permite generar un resumen temporal de los entornos recorridos.
- Verificación y reproducción de resultados de investigación: al ser un espejo fiel del modelo de SysCV, sirve para reproducir el 78,07 % de top-1 en validación y comparar implementaciones propias con una referencia verificada.
- Prototipado rápido en CPU: con 0,08 s por imagen en 8 hilos de CPU y 0,007 s por imagen en una RTX 4070 SUPER, es adecuado para demos, pruebas de concepto y entornos sin GPU dedicada.
- Filtrado de datos para anotación humana: las imágenes con etiqueta "indefinido" o con baja confianza se pueden derivar a revisión manual, reduciendo el coste de anotación en proyectos de conducción autónoma.
- Monitorización en webcam o streaming: el modo webcam (`infer.py 0 --show`) permite una demo en directo del etiquetado de escenas con latencia muy baja en GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index), medidos sobre BDD100K; precisión, recall y F1 son medias macro sobre las siete clases (incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 78,07 | 49,86 | 48,25 | 48,33 |
| test | 77,48 | 56,14 | 44,87 | 46,08 |

El autor indica que estos valores proceden de los ficheros de puntuaciones de SysCV y que la verificación propia reproduce la misma etiqueta que las predicciones de validación de SysCV para las 10.000 imágenes, con una top-1 accuracy de 78,07 %. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el modelo en precisión completa (11,19 M de parámetros); no se publican cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU con CUDA 11.8 compatible; el autor verificó con una RTX 4070 SUPER (0,007 s por imagen incluyendo decodificación JPEG). No se requieren A100 ni H100.
- Cabe holgadamente en GPU consumer: RTX 4070 SUPER verificada; por tamaño, cualquier GPU consumer moderna con suficiente VRAM para el runtime de PyTorch es suficiente.
- Opciones de despliegue: el repositorio incluye `infer.py` con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU) sobre PyTorch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,007 s por imagen en RTX 4070 SUPER (con decodificación JPEG incluida) y 0,08 s por imagen en CPU con 8 hilos. Los pesos se cargan con `torch.load(weights_only=True)`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables del zoo de SysCV (por ejemplo, variantes de ResNet-50 u otras arquitecturas para scene tagging en BDD100K) ni de sus métricas, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto/entrada | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-18 scene tagging 4x (este modelo) | 11,19 M | 640x640 px | 78,07 | bdd100k (uso no comercial) | Hugging Face (espejo) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | no disponible | host original fuera de servicio |
| Alternativas de scene tagging en BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo con BDD100K, hereda los sesgos de distribución geográfica y de condiciones de captura de ese dataset (principalmente entornos de EE. UU. y condiciones diurnas y nocturnas limitadas).
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clase `undefined` y la baja precisión/recall macro (en torno al 48-56 %) indican confusión entre clases en escenarios ambiguos; la etiqueta de escena debe tratarse como señal débil, no como verdad absoluta.
- Limitaciones de contexto o idioma: no procesa texto ni mantiene contexto conversacional; la entrada es un recorte central de 640x640 píxeles, por lo que la información de los bordes de la imagen se descarta.
- Restricciones de licencia: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del dataset y de la licencia `LICENSE.txt` del repositorio. La configuración de SysCV es Apache-2.0, pero los pesos derivados del dataset quedan sujetos a la licencia BDD100K.
- Caveats para producción: el host original de SysCV está fuera de servicio y los pesos proceden de una captura de Wayback Machine; el entorno está fijado a versiones antiguas (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), lo que puede complicar el despliegue en stacks modernos. El modelo tiene solo 45 descargas y 0 likes, sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-4x-scene
- Repositorio de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet18_4x_scene_tag_bdd100k.py
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-4x-scene/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
