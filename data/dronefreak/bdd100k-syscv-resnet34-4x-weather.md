# dronefreak/bdd100k-syscv-resnet34-4x-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet34-4x-weather` es un clasificador de imágenes basado en ResNet-34 que asigna a cada fotograma una única etiqueta meteorológica entre siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo publica el usuario dronefreak como espejo de un checkpoint del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo servidor de descarga original (`dl.cv.ethz.ch`) está fuera de servicio. Los pesos se recuperaron de una captura de la Wayback Machine del 29 de enero de 2025 y se verificaron contra el MD5 publicado por SysCV.

El modelo resuelve una tarea concreta dentro del etiquetado automático de escenas de conducción: la clasificación de condiciones meteorológicas, uno de los tags auxiliares de BDD100K. Con 21.305.287 parámetros, una entrada de recorte central de 640 x 640 píxeles y una arquitectura ResNet clásica con cabeza lineal, está pensado para ejecutarse con la librería mmcls (OpenMMLab) y no para generación de texto ni razonamiento. Su relevancia actual es práctica: permite reproducir exactamente las predicciones del zoo de SysCV en pipelines de etiquetado y análisis de datasets de conducción autónoma.

El repositorio incluye un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), un script `infer.py` para imagen, carpeta de imágenes, vídeo y webcam, y los artefactos originales de verificación. La licencia heredada es la de BDD100K, restringida a uso educativo, de investigación y sin ánimo de lucro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34 con LinearClsHead (mmcls) |
| Parámetros totales | 21.305.287 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada de 640 x 640 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión original; no se documentan variantes GGUF, ONNX ni INT8) |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original), `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-34 estándar, descrita en el paper *Deep Residual Learning for Image Recognition* (CVPR 2016), con conexiones residuales y una cabeza de clasificación lineal (`LinearClsHead`) de siete salidas. La entrada es un recorte central de 640 x 640 píxeles de la imagen completa, sin redimensionado, en RGB y normalizada con media y desviación típica de ImageNet. No se especifica inicialización del backbone desde pesos preentrenados en la configuración original.

El entrenamiento se realizó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 48 épocas (denominado "4x" en el nombre del checkpoint), con SGD de tasa de aprendizaje 0.1, momento 0.9, weight decay 0.0001, decaimiento de la tasa en las épocas 24 y 36, batch de 48 (4 GPU x 12 imágenes) y aumentación consistente en recortes aleatorios de 640 x 640 y volteos horizontales. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un clasificador de visión.

## Capacidades

- Clasificación de condiciones meteorológicas en imágenes de conducción: asigna una de siete etiquetas (rainy, snowy, clear, overcast, undefined, partly cloudy, foggy).
- Procesamiento de imagen individual, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante `infer.py`.
- Salida opcional en JSON con la etiqueta predicha y las puntuaciones de todas las clases por imagen o fotograma (`--json out.json`).
- Inferencia verificada en GPU (RTX 4070 SUPER, CUDA 11.8) y CPU, con coincidencia exacta de etiquetas respecto a las predicciones de SysCV.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; es exclusivamente un modelo de visión.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Etiquetado automático de datasets de conducción: aplicar el modelo sobre las 70.000 imágenes de entrenamiento o los splits de validación y test de BDD100K para generar el tag meteorológico de forma reproducible, con la garantía de coincidir con las predicciones oficiales de SysCV.
- Preprocesado para modelos de percepción: usar la etiqueta meteorológica como variable de estratificación o de enrutamiento antes de alimentar detectores o segmentadores, de modo que las imágenes con lluvia o nieve se traten con umbrales o modelos específicos.
- Análisis de flotas y vídeo de cámaras de salpicadero: procesar vídeos con `infer.py` para obtener la etiqueta por fotograma y construir series temporales de condiciones meteorológicas a lo largo de un trayecto.
- Control de calidad de datasets: detectar imágenes mal etiquetadas o con condiciones ambiguas (clase `undefined`) comparando la predicción del modelo con la anotación humana.
- Filtrado y curación de corpus: seleccionar subconjuntos de imágenes claras, lluviosas o nevadas para entrenar o evaluar otros modelos sin revisión manual exhaustiva.
- Reproducibilidad de investigación: servir como referencia fija y verificada (MD5, predicciones y scores archivados) para replicar resultados del zoo de SysCV cuando el host original no está disponible.
- Demostración en tiempo real: ejecución sobre webcam o vídeo en una GPU de consumo para prototipos de sistemas de asistencia que adapten su comportamiento a la meteorología.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de scores de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,48 | 67,96 | 63,65 | 65,19 |
| test | 81,05 | 69,90 | 64,17 | 66,29 |

Verificación independiente reportada en la model card: sobre las 10.000 imágenes de validación en GPU (RTX 4070 SUPER, TF32 desactivado) se obtiene la misma etiqueta que las predicciones de SysCV para todas las imágenes, con puntuaciones de clase dentro de 2e-06; en CPU, sobre 20 imágenes, las puntuaciones coinciden dentro de 1e-06. El MD5 de los pesos (`6fed27de27b1ca7d7332bba78aba6842`) coincide con el fichero MD5 de SysCV. No se han publicado en la información disponible resultados comparativos con otros clasificadores meteorológicos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 21,3 millones de parámetros en precisión original (FP32) los pesos ocupan aproximadamente 85 MB, más el espacio de activaciones para lotes de imágenes de 640 x 640.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verificó el modelo en una RTX 4070 SUPER. Funciona también en CPU.
- Cabe en cualquier GPU de consumo: el modelo es viable en tarjetas de gama baja y en portátiles, dado su tamaño inferior a 100 MB de pesos.
- Opciones de despliegue: el repositorio proporciona `infer.py` con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU) sobre torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput reportados: 0,008 s/imagen en una RTX 4070 SUPER (incluida la decodificación JPEG) y 0,15 s/imagen con 8 hilos de CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros clasificadores meteorológicos sobre BDD100K con los que comparar de forma rigurosa. La comparación se limita a las características del propio checkpoint y a su relación con el zoo de SysCV:

| Modelo | Parámetros | Entrada | Top-1 val (weather) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-34 4x weather (este modelo) | 21,3 M | 640 x 640 | 81,48 | BDD100K | Hugging Face (espejo verificado) |
| Otros checkpoints del zoo SysCV (tagging) | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original `dl.cv.ethz.ch` fuera de servicio |
| Clasificadores genéricos ImageNet (p. ej. ResNet-34) | ~21,8 M | 224 x 224 | no aplica (no predicen meteorología) | variable | amplia |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con BDD100K (escenas de conducción de determinadas regiones y condiciones de captura), por lo que puede generalizar mal a otras cámaras, países, horarios o dominios visuales.
- Riesgo de error y ambigüedad: la clase `undefined` y las condiciones intermedias (overcast frente a partly cloudy, o lluvia ligera) pueden confundirse; la precisión y el recall macro (67,96 y 63,65 en validación) reflejan este desequilibrio entre clases.
- Limitaciones de contexto e idioma: no procesa texto ni tiene capacidades multilingües; la entrada es un recorte central de 640 x 640, de modo que la información en los bordes de la imagen se descarta.
- Restricciones de licencia: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos y probablemente una licencia aparte. La configuración de SysCV es Apache-2.0, pero los pesos heredan la restricción del dataset.
- Caveat de producción: el modelo depende de versiones antiguas y fijadas de torch, mmcv-full y mmcls (Python 3.10), lo que puede complicar su integración en stacks modernos; conviene aislarlo en un entorno propio.
- Procedencia de los pesos: al tratarse de un espejo recuperado de la Wayback Machine, la confianza depende de la verificación por MD5 documentada; para usos críticos conviene repetir esa comprobación.
- No es un modelo generativo: no debe emplearse para tareas de texto, razonamiento, código ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-4x-weather
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet34_4x_weather_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-4x-weather/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
