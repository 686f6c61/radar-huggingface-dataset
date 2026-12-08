# dronefreak/bdd100k-syscv-resnet18-5x-224x224-weather

## Resumen

Este modelo es un clasificador de imágenes ResNet-18 entrenado para etiquetar las condiciones meteorológicas de fotogramas de conducción del dataset BDD100K. Lo desarrolla el grupo SysCV de la ETH Zurich como parte de su zoo de modelos para BDD100K, y esta ficha corresponde a un espejo publicado por el usuario dronefreak que restaura los pesos originales, ya que el host de descarga de SysCV (`dl.cv.ethz.ch`) está fuera de servicio y los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025.

El modelo resuelve una tarea acotada y bien definida: asignar a cada imagen una de siete etiquetas meteorológicas (rainy, snowy, clear, overcast, undefined, partly cloudy, foggy). No es un modelo generativo ni un modelo de lenguaje: es una CNN de clasificación con 11,19 millones de parámetros y una entrada fija de 224x224 píxeles. Su relevancia actual es práctica, como componente auxiliar en pipelines de conducción autónoma y análisis de vídeo de tráfico, y como referencia reproducible de un modelo del zoo de SysCV que de otro modo sería difícil de obtener.

La arquitectura es un ResNet-18 estándar con cabeza lineal (LinearClsHead) sobre la librería mmcls 0.25.0. El espejo incluye un script de inferencia (`infer.py`) con entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, Python 3.10) y verificación de que las predicciones coinciden con las originales de SysCV sobre las 10.000 imágenes de validación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual) con LinearClsHead, librería mmcls |
| Parametros totales | 11.189.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` original) |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas en inglés) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original |

## Arquitectura y entrenamiento

El modelo es un ResNet-18 clásico (Deep Residual Learning for Image Recognition, CVPR 2016) adaptado a clasificación de 7 clases meteorológicas. La entrada se normaliza llevando el lado corto a 256 píxeles (una imagen 1280x720 pasa a 455x256) y aplicando un recorte central de 224x224; la normalización usa media y desviación estándar de ImageNet en RGB. La cabeza es una capa lineal sobre el vector de características del backbone.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 60 épocas (el esquema "5x" del zoo de SysCV), con SGD de tasa de aprendizaje 0,1, momento 0,9, weight decay 0,0001, decaimiento de la tasa en las épocas 30 y 45, batch de 128 (4 GPU x 32 imágenes) y aumentación de datos consistente en recortes aleatorios redimensionados a 224x224 y volteos horizontales. La configuración no especifica inicialización del backbone desde pesos preentrenados de ImageNet, por lo que se entrena desde cero. No se documenta RLHF, DPO ni ninguna innovación de decodificación: es un clasificador supervisado convencional.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y flujo de webcam mediante `infer.py`.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases, exportable a JSON con `--json`.
- Ejecución en GPU (CUDA 11.8) y en CPU, con entornos de dependencias separados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de generación de texto, de código, de matemáticas, de visión general ni de audio.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo permite anotar meteorología en grandes lotes de fotogramas de BDD100K o de datasets propios con el mismo dominio, a 0,005 s/imagen en una RTX 4070 SUPER, lo que hace viable procesar decenas de miles de imágenes en minutos.
- Filtrado y selección de clips por condición meteorológica: en un pipeline de vídeo de tráfico, se puede clasificar cada fotograma y agrupar secuencias por lluvia, nieve o niebla para análisis posteriores o para construir subconjuntos de evaluación.
- Enriquecimiento de metadatos en sistemas de gestión de vídeo: añadir una etiqueta meteorológica a cada fotograma permite búsquedas y alertas (por ejemplo, detectar tramos con niebla) sin intervención manual.
- Componente auxiliar en pipelines de percepción para conducción autónoma: la etiqueta meteorológica puede condicionar la selección de modelos o umbrales de detección aguas abajo, ya que las condiciones de lluvia o nieve degradan la visibilidad.
- Monitorización de condiciones en flotas o infraestructuras: procesar imágenes de cámaras de carretera para generar series temporales de estado meteorológico con un coste computacional muy bajo.
- Validación y reproducción de investigación: al ser un espejo verificado del zoo de SysCV, sirve como referencia reproducible para comparar resultados de tagging meteorológico en BDD100K, con predicciones idénticas a las originales sobre las 10.000 imágenes de validación.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), sobre BDD100K, con precisión, recall y F1 como medias macro sobre las 7 clases (incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,66 | 72,48 | 64,17 | 66,76 |
| test | 81,14 | 72,25 | 63,29 | 66,04 |

Verificación del espejo: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre las 10.000 imágenes de validación, la etiqueta coincide con las predicciones de SysCV en todas las imágenes y las puntuaciones difieren en menos de 2e-06; en CPU, sobre 20 imágenes, las puntuaciones difieren en menos de 1e-06. El MD5 de los pesos (`a61274223387f083feadca3fa128dac4`) coincide con el archivo MD5 de SysCV. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,19 millones de parámetros en fp32 los pesos ocupan aproximadamente 45 MB, por lo que cualquier GPU con 1 GB o más de memoria es suficiente.
- GPU recomendadas: RTX 4070 SUPER (medido a 0,005 s/imagen incluyendo decodificación JPEG), y en general cualquier GPU NVIDIA con CUDA 11.8; también funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 o superiores; no requiere GPU de datacenter.
- Opciones de despliegue: el repositorio incluye `infer.py` con entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y requirements para CUDA 11.8 o CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión de este tipo).
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluye decodificación JPEG) y 0,01 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia de categoría, el propio zoo de SysCV contiene otros clasificadores de tagging de BDD100K (por ejemplo, variantes de backbone y de resolución), pero no se han facilitado sus especificaciones ni resultados, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Top-1 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet-18, 224, 5x) | 11,19 M | no aplica | 81,66 | bdd100k | Hugging Face (espejo) |
| Otras variantes del zoo SysCV | no disponible | no aplica | no disponible | Apache-2.0 (config) | host original caído |
| Alternativas de la misma tarea | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del dataset y de la licencia, que no es Apache-2.0 (solo la configuración de SysCV lo es).
- Modelo de dominio muy específico: entrenado únicamente con imágenes de conducción de BDD100K; su rendimiento fuera de ese dominio (otras cámaras, otras geografías, otras condiciones de iluminación) no está validado.
- Clase `undefined`: el modelo incluye una séptima clase para imágenes sin etiqueta meteorológica clara, lo que reduce la precisión efectiva en escenarios ambiguos; la precisión macro (72,48) y el recall macro (64,17) son notablemente inferiores a la accuracy top-1, lo que indica desequilibrio entre clases.
- Riesgo de confusión entre clases visualmente próximas (por ejemplo, overcast frente a partly cloudy, o niebla frente a lluvia), no cuantificado en la información disponible.
- Sin datos de sesgo demográfico ni geográfico más allá de la composición de BDD100K; el dataset original está sesgado hacia escenas de conducción de determinadas regiones.
- Dependencias antiguas y fijadas (PyTorch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), lo que puede complicar su integración en entornos modernos.
- El host original de los pesos está caído; la reproducibilidad depende de este espejo y de la captura de Wayback Machine.
- No es un modelo generativo: no produce texto ni razonamiento, por lo que no debe emplearse para tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-5x-224x224-weather
- Repositorio del zoo de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet18_5x_224x224_weather_tag_bdd100k.py
- Paper del backbone (ResNet): https://arxiv.org/abs/1512.03385
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-resnet18-5x-224x224-weather/blob/main/LICENSE.txt
