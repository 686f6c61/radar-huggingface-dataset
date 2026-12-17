# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA, del que aquí se presenta una conversión comunitaria a formato MLX cuantizada a 6 bits. El modelo está diseñado para transcripción en streaming: el texto se genera mientras el hablante aún está hablando, lo que lo hace adecuado para aplicaciones en tiempo real. Con 0,6 mil millones de parámetros, es un modelo compacto orientado a entornos con recursos limitados, como dispositivos Apple (iOS, macOS) mediante el framework MLX.

Esta versión concreta, publicada por el usuario cagataydev, pesa 617 MB y es una de las cuatro variantes de cuantización disponibles (4, 5, 6 y 8 bits). Aunque el modelo base está publicado por NVIDIA bajo licencia OpenMDW-1.1, esta conversión no ha sido evaluada con el método de medición de precisión que el autor aplicó a las variantes de 8 bits, por lo que su exactitud exacta en el conjunto de pruebas no está documentada.

El modelo soporta 35 idiomas, incluyendo español, inglés, alemán, francés, italiano, árabe, japonés, coreano, portugués, ruso, hindi, chino, vietnamita, hebreo, neerlandés y una amplia lista de lenguas europeas, lo que lo convierte en una opción interesante para aplicaciones multilingües en dispositivos con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla, familia Nemotron ASR; detalles de arquitectura interna no publicados en la información disponible) |
| Parametros totales | 0,6 mil millones (según nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta versión); variantes disponibles en 4, 5 y 8 bits |
| Idiomas soportados | 35 idiomas: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | openmdw-1.1 (OpenMDW-1.1, heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors (formato MLX), 617 MB en repositorio |
| Libreria | mlx / mlx-audio |
| Pipeline | automatic-speech-recognition |
| Modelo base | nvidia/nemotron-3.5-asr-streaming-0.6b |

## Arquitectura y entrenamiento

No se dispone de información detallada en la documentación proporcionada sobre la arquitectura interna del modelo base (tipo de encoder/decoder, mecanismo de atención, etc.). Se trata de un modelo de la familia Nemotron ASR de NVIDIA, diseñado específicamente para transcripción en streaming, lo que implica que el modelo procesa audio de forma incremental y emite texto parcial conforme avanza la locución.

El modelo original fue desarrollado por NVIDIA. Esta versión concreta ha sido convertida a formato MLX y cuantizada a 6 bits por el autor cagataydev. La model card indica que los cambios respecto al original son únicamente la conversión a MLX y la cuantización. No se especifican en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo streaming: el texto aparece mientras el hablante sigue hablando.
- Soporte de 35 idiomas, con detección automática del idioma (el modelo detecta el idioma en las pruebas reportadas).
- Transcripción de audio limpio y de habla leída (evaluado en FLEURS).
- Ejecución en dispositivos Apple mediante MLX (iOS, macOS), incluyendo modelos Apple Silicon.
- Integración con la librería `mlx-audio` (versión 0.6.10 en las pruebas reportadas).
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio más allá de ASR, ni modos de razonamiento especiales.

## Casos de uso

- Transcripción en tiempo real en aplicaciones iOS: el modelo está pensado para ejecutarse en dispositivos Apple con MLX y emitir texto mientras se habla, lo que permite subtítulos en vivo o dictado en apps nativas sin depender de la nube.
- Dictado multilingüe en macOS: con soporte para 35 idiomas y detección automática del idioma, puede integrarse en herramientas de escritorio que transcriban reuniones o notas de voz en varios idiomas.
- Subtitulado de vídeo y audio en directo: su naturaleza streaming lo hace adecuado para generar subtítulos incrementales en retransmisiones o grabaciones, reduciendo la latencia respecto a modelos que requieren el audio completo.
- Asistentes de voz en el borde (edge): al pesar 617 MB en 6 bits, puede desplegarse en dispositivos con memoria limitada, permitiendo asistentes de voz locales sin conexión.
- Transcripción de reuniones y llamadas: la ventana de streaming y el soporte multilingüe permiten transcribir conversaciones largas en tiempo real, aunque se debe validar el rendimiento en frases cortas (ver limitaciones).
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en aplicaciones móviles, aprovechando la ejecución local y la privacidad que ello implica.
- Procesamiento de audio en pipelines de datos: transcripción por lotes de clips de audio en varios idiomas para indexación o análisis, usando la versión MLX en equipos Apple.

## Benchmarks y rendimiento

La model card reporta métricas de precisión (tasa de palabras erróneas, WER, menor es mejor) para el modelo original y la variante de 8 bits, medidas con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS (frases leídas, audio limpio), con detección automática del idioma, ignorando mayúsculas y puntuación:

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 11,9 % | 8,2 % |
| 8 bits | 11,8 % | 8,3 % |

La model card indica explícitamente que esta versión de 6 bits **no ha sido evaluada** con este método, por lo que no hay datos de precisión para esta cuantización concreta. Con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar, según el propio autor.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 617 MB en 6 bits; la memoria en tiempo de ejecución será algo mayor por buffers y el runtime de MLX, pero no se dispone de una cifra oficial.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX. No se dispone de información sobre compatibilidad con GPU NVIDIA o AMD en esta versión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; el tamaño de 617 MB es compatible con dispositivos con 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-audio` (librería oficial para cargar y ejecutar el modelo en MLX), integración en apps iOS/macOS mediante MLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card menciona que el modelo hace streaming (el texto aparece mientras se habla), pero no reporta cifras de latencia ni de velocidad de procesamiento.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (ASR en streaming de tamaño similar) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad. Las únicas variantes conocidas son las otras cuantizaciones del mismo modelo base:

| Version | Tamano | Precision reportada (turco / ingles) |
|---|---|---|
| Original sin cuantizar | no disponible | 11,9 % / 8,2 % |
| 8 bits | 756 MB | 11,8 % / 8,3 % |
| 6 bits (esta version) | 617 MB | no evaluada |
| 5 bits | 547 MB | no disponible |
| 4 bits | 478 MB | no disponible |

Comparativa con modelos alternativos: no disponible.

## Limitaciones y advertencias

- Esta versión de 6 bits no ha sido evaluada con el método de precisión del autor; se desconoce su WER real y puede degradarse respecto a la versión de 8 bits.
- En las pruebas del autor, el modelo a menudo fallaba frases cortas en turco de una a tres segundos, mientras que las frases largas en turco y las cortas en inglés funcionaban bien; conviene validar el rendimiento en español y en frases cortas antes de usarlo en producción.
- La métrica reportada se basa en 100 clips de FLEURS (habla leída, audio limpio); el rendimiento en audio ruidoso, con acentos o en conversación espontánea no está documentado.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en dominios específicos (médico, legal, etc.).
- Riesgo de alucinación en transcripción: no documentado en la información disponible, pero es un riesgo conocido en modelos ASR en streaming.
- Restricciones de licencia: OpenMDW-1.1 (heredada del modelo base de NVIDIA). Es necesario revisar los términos de OpenMDW-1.1 antes de uso comercial; la model card no detalla restricciones específicas.
- Dependencia del ecosistema Apple: al estar en formato MLX, no es directamente utilizable en entornos Linux/Windows con GPU NVIDIA sin conversión adicional.
- La información sobre arquitectura, contexto y datos de entrenamiento no está disponible, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Repositorio Hugging Face (esta versión): https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Modelo base (NVIDIA): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Versión 8 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Versión 5 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Versión 4 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
