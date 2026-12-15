# litert-community/cohere-transcribe-2.0-nano

## Resumen

`litert-community/cohere-transcribe-2.0-nano` es una conversión del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano` a un único fichero `.litertlm` de 451 MB, pensado para ejecutarse en dispositivo (on-device) mediante LiteRT-LM y MediaPipe. Lo publica la comunidad `litert-community` y está orientado a la transcripción de voz en inglés con puntuación, procesando el audio en ventanas de 30 segundos.

El modelo deriva de la familia Cohere Transcribe 2 nano de Cohere Labs y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que empaqueta un modelo ASR en un formato ligero y portable (LiteRT-LM de tipo Whisper) que funciona en CPU de móviles Android y en servidores x86-64, sin necesidad de GPU, lo que facilita la transcripción local con baja latencia y sin dependencia de la nube.

La conversión se realizó con la herramienta `hf-to-litertlm` a partir de la revisión `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` del modelo fuente. El fichero resultante tiene un vocabulario de 16.384 tokens y está configurado exclusivamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tipo Whisper (encoder-decoder de atención) exportado a LiteRT-LM; reconstruido en PyTorch sobre los pesos del checkpoint |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos |
| Tipos de cuantización | int8 (fichero `cohere-transcribe-2.0-nano_int8.litertlm`, 451 MB) |
| Idiomas soportados | Inglés (el fichero está fijado a inglés; el modelo fuente soporta 14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite para MediaPipe) |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | automatic-speech-recognition |
| Librería | litert-lm |

## Arquitectura y entrenamiento

El fichero utiliza el tipo de modelo Whisper de LiteRT-LM, es decir, una arquitectura encoder-decoder de atención estándar del tipo Transformer aplicada a ASR. La conversión se llevó a cabo con `hf-to-litertlm`: el conversor reconstruye el modelo en PyTorch plano sobre los pesos del checkpoint y lo exporta a un único fichero `.litertlm` cuantizado a int8. El proceso es reproducible: `scripts/verify_lock.py` reconstruyó el fichero desde su build lock y obtuvo los mismos bytes en un checkout limpio del commit `3c4dc07`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla. Como innovación técnica destacable, la exportación omite las cabezas CTC y de límites del modelo fuente, por lo que este fichero no proporciona marcas de tiempo a nivel de palabra. El vocabulario del tokenizador es de 16.384 tokens.

## Capacidades

- Reconocimiento automático del habla en inglés con puntuación.
- Procesamiento de audio en ventanas de 30 segundos; admite ficheros más largos divididos en fragmentos consecutivos.
- Ejecución on-device en CPU (Android y servidores x86-64) mediante LiteRT-LM y MediaPipe.
- Integración con el `AudioTranscriber` de MediaPipe (Python) y con el `omni_runner` de LiteRT-LM.
- No incluye marcas de tiempo a nivel de palabra (cabezas CTC y de límites no exportadas).
- No soporta otros idiomas en este fichero (fijado a inglés; el modelo fuente cubre 14 idiomas).
- No es un modelo generativo general: su tarea es exclusivamente ASR.

## Casos de uso

- Transcripción local en móviles Android: el fichero se ejecuta en CPU de dispositivos como Pixel 11 Pro o Snapdragon Galaxy S26 con LiteRT-LM, permitiendo dictado y notas de voz sin conexión a la nube.
- Notas de voz y actas en aplicaciones móviles: la muestra Verbatim Notes transcribió 108 s de audio en 11,7–11,9 s por ejecución en un Galaxy S26 en modo avión, lo que lo hace adecuado para apps de grabación y resumen de reuniones.
- Servidores de transcripción sin GPU: en un servidor Ubuntu x86-64 con MediaPipe 1.2.0 transcripciones de 73 clips de LibriSpeech dev-clean en 93,8 s, útil para pipelines por lotes en CPU.
- Subtitulado y transcripción de contenido en inglés: la puntuación incluida y la ventana de 30 s encajan con la generación de subtítulos de audio en inglés.
- Integración en aplicaciones de escritorio o edge computing: al ser un único fichero de 451 MB, se despliega en entornos con recursos limitados y sin acelerador.
- Transcripción de audiolibros y lecturas: la muestra de Verbatim Notes transcribió un fragmento de LibriVox en cinco piezas de hasta 30 s, mostrando viabilidad para contenido de voz largo en inglés.
- Prototipado de ASR en Python: la API de MediaPipe permite integrar la transcripción en scripts con pocas líneas de código para pruebas y validación.

## Benchmarks y rendimiento

| Dispositivo y runtime | Audio | WER |
|---|---|---|
| Servidor Ubuntu CPU (Intel Xeon Platinum 8488C, 16 vCPU), MediaPipe 1.2.0 | 73 clips de LibriSpeech dev-clean (1,6–29,4 s; 481,0 s en total) | 2,78 % (32 errores en 1.150 palabras) |
| Mismo servidor | 3 ficheros de 59,6–70,1 s (clips consecutivos con 0,3 s de separación) | 2,01 % (9 errores en 448 palabras) |
| Pixel 11 Pro CPU (Android 17), LiteRT-LM v0.19.0 | 3 primeros de los 73 clips | 0 % (3 transcripciones coincidentes con la referencia) |

Además, frente al modelo fuente en transformers (greedy, float32, mismo prompt en inglés) sobre los 8 primeros de los 73 clips: 7 transcripciones idénticas y el clip de 29,4 s difiere en 3 ediciones de palabra respecto a las 66 palabras del modelo fuente. En un Galaxy S26 (Snapdragon), la app Verbatim Notes transcribió 108 s de una lectura de LibriVox en 11,7–11,9 s por ejecución (cinco ejecuciones con el modelo cargado y modo avión). El rendimiento en GPU no se ha probado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el fichero ocupa 451 MB en disco y se ejecuta en CPU (no se han probado GPUs).
- GPU recomendadas: no disponible (no se ha probado ninguna GPU).
- Cabe en GPU de consumo: no disponible; sí cabe en CPU de móviles Android (Pixel 11 Pro, Galaxy S26) y en servidores x86-64.
- Opciones de despliegue: LiteRT-LM v0.19.0 (`omni_runner` con `--backend=cpu --model_name=whisper`), MediaPipe 1.2.0 (`AudioTranscriber` en Python) y aplicación Android.
- Latencia y throughput estimados: en servidor Ubuntu, 73 llamadas de transcripción en 93,8 s; en Galaxy S26, 108 s de audio en 11,7–11,9 s por ejecución. La velocidad sigue en ajuste según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/cohere-transcribe-2.0-nano | no disponible | Ventanas de 30 s | WER 2,78 % en LibriSpeech dev-clean (CPU, MediaPipe) | Apache 2.0 | LiteRT-LM / MediaPipe (on-device) |
| CohereLabs/cohere-transcribe-2.0-nano (fuente) | no disponible | no disponible | Coincide en 7 de 8 clips con la conversión; soporta 14 idiomas | Apache 2.0 | Hugging Face (transformers) |
| Whisper (tipo LiteRT-LM) | no disponible | Ventanas de 30 s | no disponible | no disponible | LiteRT-LM (`--model_name=whisper`) |

La comparación con modelos concretos de tamaño equivalente no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el idioma se fija al escribir el fichero; otro de los 14 idiomas del modelo fuente requiere generar un nuevo fichero con la opción `--language` del exportador `asr/export_cohere_asr_v2.py`. Solo se probó audio en inglés.
- Sin marcas de tiempo a nivel de palabra: las cabezas CTC y de límites del modelo fuente no se exportaron.
- Incompatibilidad con el idioma de sesión de LiteRT-LM: si un `Speech2TextSessionConfig` fija `language` (incluso `en`), la sesión Whisper reconstruye el prompt con tokens de control de Whisper; el tokenizador de este fichero no tiene `<|translate|>` y recurre a la tabla de idiomas de Whisper (ids desde 50258), fuera del vocabulario de 16.384 tokens. Debe dejarse el idioma de sesión sin fijar. LiteRT-LM v0.19.0 y MediaPipe 1.2.0 leen el prompt solo del fichero.
- No probado en GPU, iOS ni MediaPipe fuera de Linux.
- Riesgo de errores de transcripción en audio ruidoso o con acentos no representados en el conjunto de evaluación (los WER publicados son sobre LibriSpeech dev-clean).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo fuente y de las dependencias (MediaPipe, LiteRT-LM).
- En producción, el rendimiento depende del backend CPU y del dispositivo; la velocidad de inferencia aún está en ajuste según el autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano
- Modelo fuente: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Notas del conversor (ruta ASR): https://github.com/john-rocky/hf-to-litertlm/blob/3c4dc07bd240fc003ab346ead7dfa27185c8484c/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Muestra Android Verbatim Notes: https://github.com/john-rocky/LiteRT-Models/tree/main/verbatim-notes
- APK de depuración: https://github.com/john-rocky/LiteRT-Models/releases/tag/verbatim-notes-nano-0.1
- Dataset de evaluación LibriSpeech dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
