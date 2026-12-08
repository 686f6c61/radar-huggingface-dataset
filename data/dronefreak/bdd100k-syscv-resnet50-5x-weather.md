# dronefreak/bdd100k-syscv-resnet50-5x-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet50-5x-weather` es un clasificador de imágenes basado en ResNet-50 que asigna a cada fotograma de conducción una de siete etiquetas meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. No es un modelo de lenguaje generativo, sino un clasificador de visión por computador entrenado sobre el conjunto de datos BDD100K (Berkeley DeepDrive), un corpus de referencia para conducción autónoma con 100.000 imágenes etiquetadas. El checkpoint original procede del zoo de modelos de SysCV (ETH Zurich), y este repositorio es un espejo que restaura los pesos desde la Wayback Machine ante la caída del host original `dl.cv.ethz.ch`.

La arquitectura es una ResNet-50 clásica (23,57 millones de parámetros) con cabeza lineal de clasificación (`LinearClsHead`) implementada en MMClassification (mmcls). El entrenamiento se realizó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (configuración "5x"), con recortes aleatorios de 640×640 y volteo horizontal. La entrada en inferencia es un recorte central de 640×640 píxeles de la imagen completa, sin redimensionado, normalizado con media y desviación estándar de ImageNet.

Su relevancia actual es acotada pero concreta: proporciona un etiquetador meteorológico reproducible y verificado (coincidencia exacta con las predicciones de referencia de SysCV sobre las 10.000 imágenes de validación) para pipelines de datos de conducción, con un rendimiento de 0,010 s/imagen en una RTX 4070 SUPER. La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN, Deep Residual Learning), cabeza LinearClsHead |
| Parametros totales | 23.575.495 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes; entrada 640×640 px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` |

## Arquitectura y entrenamiento

ResNet-50 con conexiones residuales, tal como se describe en "Deep Residual Learning for Image Recognition" (CVPR 2016). La cabeza de clasificación es lineal y produce 7 logits, uno por clase meteorológica. El preentrenamiento del backbone no está fijado en la configuración (campo `backbone init` sin valor), por lo que el entrenamiento parte de inicialización estándar según la config de SysCV.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas (la variante "5x" respecto a la programación base), con SGD de lr 0.1, momentum 0.9, weight decay 0.0001, decaimiento de lr en las épocas 30 y 45, batch de 48 (4 GPU × 12 imágenes), recortes aleatorios de 640×640 y volteo horizontal. En inferencia se aplica un recorte central de 640×640 sin redimensionado, con normalización ImageNet. No se documenta RLHF, DPO ni técnicas de decodificación especulativa, por tratarse de un clasificador. La verificación del espejo confirma MD5 idéntico al original, carga estricta en la config de SysCV y coincidencia de etiquetas con las predicciones de referencia en las 10.000 imágenes de validación (diferencia de scores ≤ 1e-06 en GPU y ≤ 5e-07 en CPU).

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy, foggy.
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeo y webcam mediante `infer.py`.
- Salida de la etiqueta top-1 y de todas las puntuaciones por clase en JSON (`--json`).
- Funcionamiento en GPU (CUDA 11.8) y en CPU (multi-hilo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Etiquetado automático de datasets de conducción: clasificar meteorología en grandes volúmenes de fotogramas de BDD100K o de cámaras de vehículo para segmentar escenas por condiciones climáticas antes de entrenar modelos de percepción.
- Filtrado de datos para entrenamiento: descartar o agrupar imágenes con etiqueta `undefined` o `foggy` para equilibrar la distribución de un dataset de detección de objetos o segmentación.
- Preprocesado en pipelines de conducción autónoma: usar la etiqueta meteorológica como señal de contexto que active o desactive módulos (por ejemplo, ajustar umbrales de detección en condiciones de lluvia o nieve).
- Análisis de vídeo de flotas: procesar grabaciones de dashcam a 0,010 s/imagen en GPU para generar informes de condiciones meteorológicas por trayecto.
- Validación de modelos de percepción: comprobar el comportamiento de un detector bajo distintas condiciones clasificadas previamente, aislando el efecto del clima en métricas de evaluación.
- Investigación en visión por computador: reproducir experimentos de tagging sobre BDD100K con un checkpoint verificado y entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10).
- Monitorización en tiempo real desde webcam o cámara de vehículo (`python infer.py 0 --show`) para prototipos de sistemas de alerta meteorológica.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV), con precisión, recall y F1 como medias macro sobre las 7 clases:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,94 | 67,74 | 63,92 | 65,47 |
| test | 81,56 | 69,68 | 63,61 | 65,62 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 23,57 M de parámetros y entrada 640×640; el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; verificado en RTX 4070 SUPER. A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo moderna (RTX 20/30/40, GTX 16 series con suficiente memoria) y funciona en CPU.
- Velocidad medida: 0,010 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG); 0,21 s/imagen en CPU con 8 hilos.
- Opciones de despliegue: script `infer.py` del repo con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Throughput estimado: ~100 imágenes/s en RTX 4070 SUPER; ~4,8 imágenes/s en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| bdd100k-syscv-resnet50-5x-weather (este) | 23,57 M | Clasificación meteorológica BDD100K (7 clases) | 640×640 px | Top-1 val 81,94 % | BDD100K (no comercial) |
| Otras variantes del zoo SysCV BDD100K tagging | no disponible | Tagging BDD100K (weather, scene, timeofday) | no disponible | no disponible | Apache-2.0 (config) / BDD100K |
| ResNet-50 ImageNet estándar | ~25,6 M | Clasificación ImageNet (1000 clases) | 224×224 px | no comparable (otra tarea) | BSD/Apache según implementación |

No se dispone en la información proporcionada de resultados de modelos alternativos específicos de etiquetado meteorológico sobre BDD100K para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro; el uso comercial requiere licencia aparte.
- El modelo solo clasifica meteorología; no detecta objetos, no segmenta, no genera texto y no razona.
- La clase `undefined` forma parte de las 7 clases y degrada las métricas macro (F1 de 65,47 % frente a una accuracy top-1 de 81,94 %), lo que indica desequilibrio entre clases.
- Entrada fija de recorte central 640×640 sin redimensionado: objetos o condiciones en los bordes de la imagen pueden no influir en la predicción.
- Riesgo de confusión entre clases visualmente próximas (overcast, partly cloudy, foggy) y de etiquetas erróneas en condiciones ambiguas.
- Sesgos del dataset BDD100K: geografía limitada (principalmente Estados Unidos), condiciones de captura concretas y posible infrarrepresentación de ciertas condiciones meteorológicas.
- No hay información sobre sesgos demográficos ni de otro tipo más allá de los del propio dataset.
- El host original de SysCV está caído; la reproducibilidad depende de este espejo y de la Wayback Machine.
- Requiere un entorno Python 3.10 con versiones fijadas de torch, mmcv-full y mmcls; incompatibilidades de versión pueden impedir la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-weather
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet50_5x_weather_tag_bdd100k.py
- Zoo de modelos SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-weather/blob/main/LICENSE.txt
