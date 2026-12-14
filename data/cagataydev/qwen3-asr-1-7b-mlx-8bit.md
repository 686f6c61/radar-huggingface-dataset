# cagataydev/qwen3-asr-1.7b-mlx-8bit

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático de voz (ASR) desarrollado por Qwen (Alibaba) a partir del cual el usuario cagataydev ha publicado una versión cuantizada a 8 bits para el framework MLX de Apple. Esta ficha describe concretamente la variante `cagataydev/qwen3-asr-1.7b-mlx-8bit`, una conversión del modelo original de 1.700 millones de parámetros orientada a la inferencia en hardware Apple Silicon (Macs con chip M-series y dispositivos iOS).

El problema que resuelve es la transcripción de audio a texto con un modelo de tamano medio que pueda ejecutarse localmente en dispositivos de consumo, sin depender de APIs en la nube. La cuantización a 8 bits reduce el peso del repositorio a aproximadamente 2,46 GB, lo que permite cargar el modelo en memoria unificada de equipos Apple relativamente modestos.

La relevancia de esta variante radica en su equilibrio entre precisión y eficiencia: según la model card, la tasa de error por palabra (WER) en inglés apenas se degrada respecto al modelo original (2,9 % frente a 3,0 %), y en turco la degradación es de una décima (7,8 % frente a 7,7 %). Es, por tanto, una opción práctica para transcripción local en inglés y turco con pérdida de calidad mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits (1.603 MB) |
| Idiomas soportados | no disponible de forma oficial; la model card reporta evaluacion en turco e ingles y deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base Qwen3-ASR-1.7B (tipo de encoder/decoder, atencion, composicion del dataset de entrenamiento, numero de horas de audio ni si hubo etapas de ajuste fino supervisado o RLHF). Lo unico confirmado es que se trata de un modelo de reconocimiento automatico de voz con 1.700 millones de parametros y que incorpora deteccion automatica de idioma, ya que la evaluacion de la model card se realizo "con el idioma detectado por el modelo".

La innovacion tecnica de esta variante concreta es la conversion al framework MLX de Apple y la cuantizacion a 8 bits, que reduce el tamano del repositorio a 2.463 MB manteniendo la precision practicamente intacta. La model card indica que las mediciones se hicieron con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS, audio limpio de frases leidas, ignorando mayusculas y puntuacion.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) a partir de ficheros de audio.
- Deteccion automatica del idioma del audio.
- Evaluado con resultados solidos en ingles y turco (ver seccion de benchmarks).
- Ejecucion local en hardware Apple mediante MLX y la libreria mlx-audio.
- Orientado a despliegue en iOS y macOS.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, marcas de tiempo por palabra ni tool calling.

## Casos de uso

- Transcripcion local en Mac: cargar el modelo con `mlx_audio.stt.load` y transcribir ficheros WAV en equipos Apple Silicon, sin enviar audio a servicios externos. Adecuado por su tamano de 2,46 GB y su precision en ingles (2,9 % WER).
- Aplicaciones iOS de dictado: integrar el modelo en apps nativas para convertir voz en texto en el dispositivo, aprovechando el soporte MLX y el bajo consumo de memoria de la cuantizacion a 8 bits.
- Subtitulado de contenido en ingles y turco: generar transcripciones de audio limpio (podcasts, clases, reuniones) con calidad cercana al modelo sin cuantizar.
- Prototipado de pipelines ASR: usar el modelo como base para experimentar con mlx-audio antes de decidir entre la variante de 8 bits y la de 4 bits (esta ultima pesa 1.603 MB a costa de mayor WER).
- Procesamiento por lotes en local: transcribir colecciones de audios en un Mac sin coste por API, dado que la licencia Apache 2.0 permite uso comercial.
- Investigacion en eficiencia de cuantizacion: servir como punto de comparacion reproducible (8 bits frente a 4 bits frente al original) sobre FLEURS para estudiar el impacto de la cuantizacion en ASR.

## Benchmarks y rendimiento

La model card reporta la tasa de palabras erroneas (WER, menor es mejor) medida con mlx-audio 0.6.10 sobre los primeros 100 clips de los conjuntos de test de FLEURS, con idioma detectado por el modelo, ignorando mayusculas y puntuacion:

| Version | Turco | Ingles |
|---|---|---|
| Original, sin cuantizar | 7,7 % | 3,0 % |
| 8 bits (esta version) | 7,8 % | 2,9 % |
| 4 bits | 10,0 % | 3,5 % |

El propio autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y estos no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 2,5 GB y la model card indica 2.463 MB para la version de 8 bits; la variante de 4 bits ocupa 1.603 MB.
- Hardware objetivo: Apple Silicon (chips M-series) mediante MLX; la model card etiqueta el modelo con `ios`, por lo que esta pensado tambien para dispositivos iOS.
- GPU NVIDIA: no es el objetivo de esta variante; para CUDA habria que usar el modelo base original en otro framework.
- Cabe en equipos Apple de consumo con memoria unificada suficiente para cargar el modelo y el audio (no se especifica el minimo exacto en la informacion disponible).
- Despliegue: libreria `mlx-audio` (funcion `mlx_audio.stt.load`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | WER ingles (FLEURS, 100 clips) | WER turco | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| qwen3-asr-1.7b-mlx-8bit (esta ficha) | 1.7B | 8 bits | 2,9 % | 7,8 % | Apache 2.0 | MLX (Apple) |
| qwen3-asr-1.7b-mlx-4bit | 1.7B | 4 bits | 3,5 % | 10,0 % | Apache 2.0 | MLX (Apple) |
| Qwen3-ASR-1.7B (original) | 1.7B | sin cuantizar | 3,0 % | 7,7 % | Apache 2.0 | no especificado |

No se dispone en la informacion proporcionada de comparaciones con otros modelos ASR de la misma categoria (por ejemplo, Whisper u otros), por lo que no se incluyen datos que no esten verificados.

## Limitaciones y advertencias

- Las mediciones de precision se basan en solo 100 clips por idioma, audio limpio de frases leidas (FLEURS); el rendimiento en audio ruidoso, conversacional o con acentos puede ser peor y no esta documentado.
- Solo se reportan resultados en ingles y turco; el rendimiento en otros idiomas no esta disponible, aunque el modelo detecta el idioma automaticamente.
- La cuantizacion a 8 bits mantiene la precision en ingles y turco, pero la variante de 4 bits degrada notablemente el turco (10,0 % WER), lo que sugiere sensibilidad del modelo a la cuantizacion en algunos idiomas.
- No se documentan sesgos, riesgo de alucinacion en la transcripcion ni limitaciones de contexto en la informacion disponible; como todo modelo ASR, puede producir transcripciones incorrectas o inventar palabras en audio de baja calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base original de Qwen.
- Variante especifica para MLX/Apple; no es directamente utilizable en GPUs NVIDIA sin reconvertir el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/qwen3-asr-1.7b-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/qwen3-asr-1.7b-mlx-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
