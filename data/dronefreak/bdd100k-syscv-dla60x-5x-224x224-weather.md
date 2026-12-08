# dronefreak/bdd100k-syscv-dla60x-5x-224x224-weather

## Resumen

El modelo `bdd100k-syscv-dla60x-5x-224x224-weather` es un clasificador de imágenes especializado en el etiquetado meteorológico de escenas de conducción. Lo publica el usuario de Hugging Face `dronefreak` como espejo del modelo original del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich). Asigna a cada fotograma una de siete etiquetas de tiempo atmosférico: `rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy` y `foggy`.

El modelo emplea la arquitectura DLA-X-60 (Deep Layer Aggregation, CVPR 2018) como backbone de clasificación, con una cabeza `ClsHead` de mmclassification. Cuenta con 16.690.487 parámetros y trabaja sobre recortes de 224 x 224 píxeles. Su relevancia actual es fundamentalmente práctica: el host original de SysCV (`dl.cv.ethz.ch`) está fuera de línea, y este espejo recupera los pesos desde la Wayback Machine (captura del 29 de enero de 2025) con un entorno fijado y un script de inferencia reproducible, lo que permite seguir usando el checkpoint en investigación sobre datos de conducción.

No se trata de un modelo generativo ni de un LLM: es un clasificador de visión por computador pensado para anotación automática de datasets y para pipelines de percepción en conducción autónoma. Su valor está en la reproducibilidad verificada (coincidencia exacta con las predicciones originales de SysCV) y en su bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-X-60 (Deep Layer Aggregation) con ClsHead de mmclassification |
| Parametros totales | 16.690.487 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 x 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | BDD100K (`license: other`, uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; código DLA en Python |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en DLA-X-60, una red convolucional con agregación profunda de capas presentada en CVPR 2018. Sobre el backbone se sitúa una `ClsHead` de mmclassification que produce las siete clases meteorológicas. La entrada se normaliza con media y desviación estándar de ImageNet en RGB: el lado corto se redimensiona a 256 (una imagen 1280 x 720 pasa a 455 x 256) y se aplica un recorte central de 224 x 224.

El entrenamiento se realizó sobre el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas (configuración "5x"), con SGD de learning rate 0,1, momentum 0,9 y weight decay 0,0001, decaimiento de la tasa en las épocas 30 y 45, y batch de 128 (4 GPU x 32 imágenes). Se usaron recortes aleatorios redimensionados a 224 x 224 y volteos horizontales como aumento de datos. La configuración no especifica inicialización del backbone. No se documenta RLHF, DPO ni ningún proceso de ajuste por preferencias, algo esperable en un clasificador.

## Capacidades

- Clasificación de imágenes en siete categorías meteorológicas: `rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy` y `foggy`.
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeos y webcam mediante `infer.py`.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases por imagen o fotograma (opción `--json`).
- Etiquetado automático de escenas de conducción para anotación de datasets y control de calidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general ni audio.

## Casos de uso

- Anotación automática de datasets de conducción: el modelo asigna una etiqueta meteorológica a cada imagen de BDD100K o de datasets propios, reduciendo el coste de etiquetado manual en pipelines de investigación.
- Filtrado y segmentación de datasets por condiciones meteorológicas: permite separar subconjuntos de imágenes lluviosas, nevadas o con niebla para entrenar o evaluar otros modelos de percepción.
- Preprocesado en pipelines de percepción autónoma: la etiqueta de tiempo puede condicionar la selección de modelos o umbrales de detección posteriores, ya que la lluvia o la niebla degradan la calidad de la imagen.
- Análisis de vídeo de flotas o vehículos: con `infer.py` se procesa un vídeo fotograma a fotograma y se obtiene la evolución temporal de la condición meteorológica, útil para estudios de siniestralidad o de comportamiento de sensores.
- Validación de modelos de predicción meteorológica o de clasificación de escenas: sirve como referencia reproducible (coincidencia verificada con las predicciones de SysCV) para comparar implementaciones.
- Docencia y reproducción de experimentos: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y la verificación de MD5 facilitan reproducir resultados en cursos de visión por computador.
- Etiquetado en tiempo real desde webcam o cámara de vehículo: con 0,005 s/imagen en una RTX 4070 SUPER, es viable en aplicaciones embebidas o de prototipado rápido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card), sobre BDD100K. Precisión, exhaustividad y F1 son medias macro sobre las siete clases (incluida `undefined`).

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 80,22 | 64,09 | 59,61 | 61,45 |
| test | 79,80 | 73,19 | 60,53 | 63,66 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, por no ser aplicables a este tipo de modelo. La verificación del autor confirma que, en las 10.000 imágenes de validación, la etiqueta coincide con las predicciones de SysCV para todas las imágenes y las puntuaciones de clase difieren en menos de 4e-06.

## Requisitos de hardware

- VRAM estimada: muy baja; con 16,7 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA 11.8; el autor reporta 0,005 s/imagen (incluida decodificación JPEG) en una RTX 4070 SUPER. GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos pocos GB de VRAM (RTX 3060, 4070, etc.).
- CPU: 0,03 s/imagen con 8 hilos; existe un entorno `requirements-cpu.txt`.
- Opciones de despliegue: script `infer.py` del repositorio con mmcls 0.25.0, mmcv-full 1.7.2 y torch 2.0.1; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 200 imágenes/s en RTX 4070 SUPER y unas 33 imágenes/s en CPU de 8 hilos, según las cifras del autor.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros clasificadores meteorológicos comparables (por ejemplo, variantes ResNet o Swin del mismo zoo de SysCV) con sus métricas, parámetros y licencias. Por tanto:

| Modelo | Parametros | Contexto/entrada | Top-1 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLA-X-60 weather (este modelo) | 16,69 M | 224 x 224 px | 80,22 | BDD100K (uso no comercial) | Hugging Face (espejo) |
| Alternativas del zoo SysCV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del archivo `LICENSE.txt`.
- Una sola etiqueta por imagen entre siete clases, incluida `undefined`, lo que puede generar ambigüedad en escenas con condiciones mixtas o transitorias.
- El recall macro (59,61 en validación) es notablemente inferior a la accuracy top-1, lo que indica dificultad para clases minoritarias; conviene revisar la matriz de confusión antes de usarlo en producción.
- Riesgo de error en condiciones poco representadas o extremas (niebla densa, nieve nocturna), no cuantificado en la información disponible.
- Sesgos del dataset BDD100K: procedencia geográfica y demográfica limitada, lo que puede reducir la generalización a otras regiones o condiciones de captura.
- Dependencia de un backbone sin inicialización declarada en la configuración y de versiones antiguas de mmcv/mmcls, lo que puede complicar la integración en entornos modernos.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento; cualquier uso debe limitarse a clasificación de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla60x-5x-224x224-weather
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/dla60x_5x_224x224_weather_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de Deep Layer Aggregation: https://arxiv.org/abs/1707.06484
- Paper de BDD100K: https://arxiv.org/abs/1707.06484 (referencia del dataset en la model card: Yu et al., CVPR 2020)
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-dla60x-5x-224x224-weather/blob/main/LICENSE.txt
