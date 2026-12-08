# litert-community/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 para LiteRT-LM y MediaPipe es una conversión del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, empaquetado en un único fichero `.litertlm` de 2,15 GB. Lo publica la comunidad litert-community con el objetivo de ejecutar transcripción de voz en inglés directamente en dispositivos, sin depender de servidores externos. Está pensado para los runtimes `AudioTranscriber` de MediaPipe y el motor de voz a texto de LiteRT-LM.

El modelo transcribe voz en inglés con puntuación y mayúsculas, y emplea el modo verbatim del modelo original, que conserva muletillas como "uh". Acepta audio a 16 kHz y trabaja con una ventana de entrada de 30 segundos. Se ha verificado su funcionamiento en la CPU de un Pixel 8a con LiteRT-LM v0.19.0 y en la CPU de un servidor x86-64 con Ubuntu 24.04 y MediaPipe 1.2.0.

La relevancia de esta ficha radica en que demuestra una ruta práctica para llevar un modelo ASR de calidad a entornos de borde (móvil y servidor sin GPU) mediante cuantización int8 y empaquetado en formato LiteRT. La licencia Apache 2.0 facilita su adopción comercial, aunque las capacidades quedan restringidas al inglés y a la transcripción sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de CohereLabs/cohere-transcribe-2.0; empaquetado para LiteRT-LM/MediaPipe) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ventana de audio de 30 segundos |
| Tipos de cuantizacion | int8 (fichero `cohere-transcribe-2.0_int8.litertlm`) |
| Idiomas soportados | inglés (solo inglés probado; el conversor permite otros códigos de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (2,15 GB); conversión a partir del checkpoint original |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0 en la documentación proporcionada. El artefacto publicado es una conversión cuantizada a int8 del checkpoint original, empaquetada en un único fichero `.litertlm` para su uso con los runtimes de LiteRT-LM y MediaPipe. El proceso de conversión se realiza mediante el script `asr/export_cohere_asr_v2.py` del repositorio hf-to-litertlm, que genera un `asr_model_int8.tflite` y posteriormente lo empaqueta con `asr/pack_speech2text.py` junto con el tokenizer y los metadatos.

El modelo conserva el modo verbatim del original, que mantiene muletillas y transcripciones literales. El tokenizer incluido tiene un vocabulario de 16.384 tokens y no incorpora el token `<|translate|>` de Whisper, lo que condiciona su integración con sesiones que reconstruyan el prompt a partir de tokens de control. No se han publicado detalles sobre el dataset de entrenamiento, número de tokens, ni sobre si hubo RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y mayúsculas.
- Modo verbatim: conserva muletillas como "uh".
- Entrada de audio a 16 kHz mono con ventana de 30 segundos.
- Ejecución en CPU de dispositivos móviles (Pixel 8a) y servidores x86-64.
- Soporte de otros idiomas mediante reconversión con el script del repositorio hf-to-litertlm (códigos `ar`, `de`, `el`, `es`, `fr`, `it`, `ja`, `ko`, `nl`, `pl`, `pt`, `vi`, `zh`, `auto`), aunque solo se ha probado inglés.
- Integración con MediaPipe `AudioTranscriber` (Python) y LiteRT-LM `omni_runner` (Android arm64, API 31+).
- No incluye marcas de tiempo por palabra: los cabezales de timestamp del modelo original no se exportaron.
- No soporta tool calling ni razonamiento multi-step; es un modelo especializado en ASR.

## Casos de uso

- Transcripción de notas de voz en movilidad: el modelo cabe en un fichero de 2,15 GB y se ejecuta en la CPU de un Pixel 8a, lo que permite transcribir grabaciones de hasta 30 segundos sin conexión ni servidor.
- Subtitulado de reuniones cortas: con ventanas de 30 segundos y salida con puntuación y mayúsculas, se puede segmentar una reunión en fragmentos y transcribir cada uno en local.
- Dictado en aplicaciones Android: mediante LiteRT-LM `omni_runner` en arm64 (API 31+), se puede integrar la transcripción en flujos de entrada de texto sin enviar audio a la nube.
- Procesamiento por lotes en servidor sin GPU: con MediaPipe 1.2.0 en Ubuntu 24.04 x86-64, se pueden transcribir lotes de clips cortos en CPU, útil para entornos con restricciones de hardware.
- Investigación en ASR de borde: sirve como referencia para evaluar la pérdida de precisión al cuantizar a int8 (WER de 3,04 % frente a 2,96 % del modelo original en LibriSpeech dev-clean).
- Prototipado de asistentes de voz en inglés: la salida verbatim con muletillas permite analizar el habla natural en estudios de lingüística o en la evaluación de sistemas de diálogo.
- Despliegue en dispositivos sin conectividad: al ser un fichero autónomo con licencia Apache 2.0, encaja en productos que requieren privacidad del audio y funcionamiento offline.

## Benchmarks y rendimiento

| Ejecución | Qué se ejecutó | Audio | Tasa de error de palabra (WER) |
|---|---|---|---|
| Ubuntu 24.04 x86-64 CPU | modelo original en transformers (rama main `4d3c8dc`), float32 | 73 clips de LibriSpeech dev-clean, 1,6–29,4 s | 2,96 % (34 errores en 1.150 palabras) |
| Ubuntu 24.04 x86-64 CPU | este fichero, MediaPipe 1.2.0 | los mismos 73 clips | 3,04 % (35 errores en 1.150 palabras) |
| Pixel 8a CPU | este fichero, LiteRT-LM v0.19.0 `omni_runner` | los 3 primeros de los 73 clips | 0 % (0 errores en 59 palabras) |

El modelo original se ejecutó con decodificación greedy y el mismo prompt verbatim en inglés que lleva este fichero. La puntuación en Ubuntu aplica la función `words()` de `asr/smoke.py` a las referencias humanas y a las transcripciones. No se han publicado datos de velocidad ni de uso de memoria; el autor indica que la velocidad aún se está ajustando.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en CPU y no se ha probado en GPU ni NPU.
- GPU recomendadas: no disponible; no se ha probado ninguna GPU.
- Cabe en consumer GPU: no disponible; no se ha verificado.
- Despliegue en CPU móvil: Pixel 8a con LiteRT-LM v0.19.0 (`omni_runner`, Android arm64, API 31 o superior).
- Despliegue en CPU servidor: x86-64 con Ubuntu 24.04 y MediaPipe 1.2.0 (requiere `libegl1`, `libgles2`, `libgl1` en Debian/Ubuntu).
- Opciones de despliegue: MediaPipe `AudioTranscriber` (Python) y LiteRT-LM `omni_runner` (Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; el autor indica que la velocidad sigue en ajuste.
- Uso de memoria durante la transcripción: no medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/cohere-transcribe-2.0 | no disponible | ventana de audio de 30 s | inglés (probado) | Apache 2.0 | Hugging Face, formato `.litertlm` |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | multilingüe (según conversor) | no disponible | Hugging Face, transformers |
| Whisper (referencia de tokens de control) | no disponible | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Solo se ha probado con audio en inglés; el fichero está configurado para inglés y no se garantiza su funcionamiento con otros idiomas sin reconversión.
- No genera marcas de tiempo por palabra: los cabezales de timestamp del modelo original no se exportaron.
- Ventana de entrada limitada a 30 segundos; no se ha probado audio más largo.
- No se ha probado en GPU, NPU, iOS, ni con MediaPipe en sistemas distintos de x86-64 Linux.
- No se ha probado LiteRT-LM dentro de una aplicación, solo su herramienta de línea de comandos `omni_runner`.
- El tokenizer carece del token `<|translate|>`; si una sesión de LiteRT-LM configura un idioma, la sesión reconstruye el prompt con tokens de Whisper fuera del vocabulario de 16.384 tokens. Se recomienda no fijar el idioma de sesión.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico: no se han publicado evaluaciones en dominios distintos de LibriSpeech dev-clean.
- No se han medido velocidad ni uso de memoria, lo que dificulta estimar costes en producción.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- El modelo base es una conversión cuantizada a int8; la precisión puede degradarse respecto al original en condiciones distintas de las evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Notas de la ruta ASR: https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Script de evaluación `asr/smoke.py`: https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/asr/smoke.py#L37
- Dataset de evaluación LibriSpeech dev-clean (dummy): https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy/tree/5be91486e11a2d616f4ec5db8d3fd248585ac07a
