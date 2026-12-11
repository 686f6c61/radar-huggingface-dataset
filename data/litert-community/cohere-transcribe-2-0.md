# litert-community/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 para LiteRT-LM y MediaPipe es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, empaquetada por la comunidad litert-community en un único fichero `.litertlm` de 2,15 GB. El objetivo es ejecutar transcripción de voz en inglés directamente en dispositivo (CPU de móvil, servidor x86-64 o Android), sin depender de servicios en la nube ni de frameworks de inferencia de gran tamaño. Se distribuye bajo licencia Apache 2.0 y está pensada para el runtime `AudioTranscriber` de MediaPipe y el motor speech-to-text de LiteRT-LM.

La conversión mantiene el modo verbatim del modelo original, es decir, conserva muletillas como "uh", y produce texto con puntuación y mayúsculas. Acepta audio de 16 kHz mono con una ventana de entrada de 30 segundos. El repositorio ocupa 2,2 GB y el fichero cuantizado int8 resultante pesa 2,15 GB. En el momento de la publicación se ha validado sobre la CPU de un Pixel 8a con LiteRT-LM v0.19.0 y sobre la CPU de un servidor Ubuntu 24.04 x86-64 con MediaPipe 1.2.0.

La relevancia actual radica en que permite integrar ASR de calidad en aplicaciones móviles y de escritorio sin GPU dedicada, con un único artefacto portable y un pipeline de conversión reproducible. No obstante, el alcance está acotado: solo inglés, sin timestamps a nivel de palabra, sin soporte GPU verificado en Android y sin benchmarks de velocidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 convertido a LiteRT-LM / TFLite para MediaPipe) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por inferencia |
| Tipos de cuantizacion | int8 (fichero `cohere-transcribe-2.0_int8.litertlm`) |
| Idiomas soportados | ingles (el conversor permite generar variantes para ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh y auto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe); el conversor intermedio genera `.tflite` int8 |
| Tamano del artefacto | 2,15 GB (repo de 2,2 GB) |
| Frecuencia de muestreo de entrada | 16 kHz mono |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |
| Libreria | litert-lm |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Cohere Transcribe 2.0 en la documentación proporcionada. El repositorio litert-community es una conversión cuantizada a int8 del checkpoint original de CohereLabs, empaquetada como un único fichero `.litertlm` compatible con el runtime `AudioTranscriber` de MediaPipe 1.2.0 y con el motor speech-to-text de LiteRT-LM v0.19.0.

El pipeline de conversión documentado en el repositorio `john-rocky/hf-to-litertlm` emplea dos scripts: `asr/export_cohere_asr_v2.py` para exportar el checkpoint a un `.tflite` int8 y `asr/pack_speech2text.py` para empaquetar el modelo, el tokenizer y los metadatos en el fichero `.litertlm` final. El tokenizer del fichero tiene un vocabulario de 16.384 tokens y no incluye el token `<|translate|>` de Whisper, lo que condiciona la integración con sesiones que reconstruyan el prompt a partir de tokens de control. La conversión conserva el modo verbatim del modelo original y descarta las cabeceras de timestamps, por lo que no se generan marcas temporales a nivel de palabra.

## Capacidades

- Transcripción de voz en inglés con puntuación y mayúsculas automáticas.
- Modo verbatim: conserva muletillas y disfluencias del habla original.
- Procesamiento de audio de 16 kHz mono en ventanas de hasta 30 segundos.
- Ejecución en CPU en dispositivos móviles Android (arm64, API 31 o superior) mediante LiteRT-LM.
- Ejecución en CPU en servidores x86-64 Linux mediante MediaPipe.
- Conversión a otros idiomas (ar, de, el, es, fr, it, ja, ko, nl, pl, pt, vi, zh y detección automática) mediante reexportación con el script `asr/export_cohere_asr_v2.py`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No incluye timestamps a nivel de palabra.
- No incluye capacidades de visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el fichero `.litertlm` se ejecuta en la CPU de un Pixel 8a con LiteRT-LM v0.19.0, lo que permite transcribir grabaciones de hasta 30 segundos sin enviar audio a la nube y sin GPU.
- Subtitulado de reuniones y entrevistas en inglés: procesando el audio en fragmentos de 30 segundos con MediaPipe en un servidor x86-64, se obtienen transcripciones con puntuación y mayúsculas listas para revisión.
- Accesibilidad para personas con discapacidad auditiva: integración en aplicaciones de escritorio Linux mediante MediaPipe 1.2.0 para transcribir en tiempo casi real el habla capturada por micrófono.
- Documentación clínica o legal con requisito de verbatim: el modo verbatim conserva muletillas y disfluencias, lo que resulta adecuado cuando se necesita una transcripción fiel de lo pronunciado y no una versión editada.
- Preprocesado de corpus de voz para investigación: transcripción por lotes de clips cortos en inglés (hasta 30 segundos) en servidores sin GPU, con un WER medido del 3,04 % sobre 73 clips de LibriSpeech dev-clean.
- Prototipado de asistentes de voz locales: combinación del transcriptor con un LLM pequeño en el mismo dispositivo, aprovechando que el artefacto es único y portable y que no requiere conexión de red.
- Generación de variantes multilingües para mercados concretos: reexportación del modelo base con `--language es`, `--language fr`, etc., para producir ficheros `.litertlm` específicos por idioma cuando se disponga del checkpoint original.

## Benchmarks y rendimiento

Los únicos datos publicados son de precisión (WER) sobre el conjunto `hf-internal-testing/librispeech_asr_dummy` (73 clips de LibriSpeech dev-clean, entre 1,6 y 29,4 segundos, 1.150 palabras en total):

| Entorno | Que se ejecuto | Audio | WER |
|---|---|---|---|
| Ubuntu 24.04 x86-64 CPU | modelo base en transformers (float32, main en `4d3c8dc`) | 73 clips | 2,96 % (34 errores / 1.150 palabras) |
| Ubuntu 24.04 x86-64 CPU | este fichero con MediaPipe 1.2.0 | 73 clips | 3,04 % (35 errores / 1.150 palabras) |
| Pixel 8a CPU | este fichero con LiteRT-LM v0.19.0 `omni_runner` | primeros 3 clips | 0 % (0 errores / 59 palabras) |

No se han publicado benchmarks de velocidad (throughput, latencia) ni de uso de memoria. El autor indica explícitamente que la velocidad aún se está ajustando y que el consumo de memoria durante la transcripción no se ha medido. Tampoco hay resultados comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para ejecución en CPU. No se ha medido el uso de memoria durante la transcripción.
- GPU: no se requiere. En Android, el backend GPU (`--backend=gpu`) falló en 4 de 4 intentos en un Pixel 8a con LiteRT-LM v0.19.0, con errores `Failed to compile model` y `Failed to modify graph with delegate`.
- CPU validada: Pixel 8a (Android arm64, API 31+) y servidor Ubuntu 24.04 x86-64.
- Cabe en dispositivos de consumo: sí, el artefacto pesa 2,15 GB y se ejecuta en la CPU de un Pixel 8a.
- Opciones de despliegue: MediaPipe 1.2.0 (`AudioTranscriber`, Python) y LiteRT-LM v0.19.0 (`omni_runner`, Android arm64). Requiere `libEGL.so.1`, `libGLESv2.so.2` y `libGL.so.1` en Linux (paquetes `libegl1`, `libgles2`, `libgl1` en Debian/Ubuntu).
- Latencia y throughput: no disponibles.
- NPU, iOS y MediaPipe en sistemas distintos de x86-64 Linux: no probados.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de parámetros del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper, Distil-Whisper o modelos ASR on-device. A modo orientativo, se indican las diferencias cualitativas conocidas:

| Modelo | Idiomas | Formato on-device | Timestamps | Licencia | Estado |
|---|---|---|---|---|---|
| litert-community/cohere-transcribe-2.0 | ingles (variantes reexportables) | `.litertlm` (LiteRT-LM / MediaPipe) | no | Apache 2.0 | disponible |
| Whisper (OpenAI) | multilingue | requiere conversion a GGUF/TFLite | si | MIT | disponible |
| Distil-Whisper | ingles | requiere conversion | si | MIT | disponible |

La comparativa de parámetros, contexto y rendimiento con estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado con audio en inglés; el fichero está configurado para inglés y no se ha validado ningún otro idioma.
- No genera timestamps a nivel de palabra: las cabeceras de timestamps del modelo base no se exportaron.
- Ventana de entrada limitada a 30 segundos; no se ha probado audio de mayor duración.
- En Android con LiteRT-LM v0.19.0, el backend GPU falla en un Pixel 8a; debe usarse `--backend=cpu`.
- El runner de LiteRT-LM carga `libwebgpu_dawn.so` incluso en backend CPU, y en el repositorio es un fichero Git LFS que debe descargarse con su contenido real, no como puntero.
- Si una `Speech2TextSessionConfig` de LiteRT-LM fija `language` (incluso `en`), la sesión reconstruye el prompt con tokens de control de Whisper; como el tokenizer de este fichero no incluye `<|translate|>`, cae en la tabla de idiomas de Whisper (ids desde 50258), fuera del vocabulario de 16.384 tokens del fichero. Debe dejarse el idioma de sesión sin fijar.
- No se ha probado en NPU, iOS, ni MediaPipe en sistemas distintos de x86-64 Linux; tampoco LiteRT-LM dentro de una aplicación (solo la herramienta de línea de comandos `omni_runner`).
- No hay benchmarks de velocidad ni medición de memoria; el rendimiento en producción es incierto.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El artefacto depende de versiones concretas (MediaPipe 1.2.0, LiteRT-LM v0.19.0); cambios en el runtime pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Notas del pipeline ASR: https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Script de evaluación: https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/asr/smoke.py#L37
- Dataset de evaluación: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy/tree/5be91486e11a2d616f4ec5db8d3fd248585ac07a
