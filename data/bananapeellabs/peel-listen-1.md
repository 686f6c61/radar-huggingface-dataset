# BananaPeelLabs/peel-listen-1

## Resumen

Peel Listen 1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por BananaPeelLabs, pensado para ejecutarse en dispositivos locales sin GPU. Está construido sobre SpeedASR-v1-65M de SpeedAudio (65 millones de parámetros) y se distribuye en formato ONNX para su uso con `sherpa-onnx`, con versiones de 46 MB y 71 MB.

El modelo nace de la necesidad de un motor de transcripción preciso y ligero para Peel, un asistente de voz doméstico de BananaPeelLabs. Resuelve el problema de transcribir voz en inglés con alta exactitud en entornos ruidosos y con hardware modesto, algo relevante frente a modelos como Whisper large-v3 o Canary, que ocupan varios gigabytes y requieren GPU para baja latencia.

Su relevancia actual radica en la relación precisión/tamaño: según los datos del autor, la versión de 71 MB promedia un 93,5 % de exactitud en las siete pruebas públicas de inglés del Open ASR Leaderboard, superando a Whisper large-v3 (92,2 %) con un tamaño 67 veces menor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (ASR end-to-end, exportado a ONNX) |
| Parametros totales | 65 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (admite audio de cualquier duración según la model card) |
| Tipos de cuantizacion | no disponible (distribución ONNX en 46 MB y 71 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (integración `sherpa-onnx`); script Python `peel_listen.py` |
| Tamaño del repositorio | 0,1 GB (46 MB / 71 MB según versión) |
| Modelo base | SpeedAudio261119/SpeedASR-v1-65M (fine-tuning) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

Se trata de un transducer Zipformer, una arquitectura de reconocimiento del habla que combina un encoder Zipformer con un predictor y un joiner para decodificación end-to-end sin modelo de lenguaje externo obligatorio. El modelo se exporta a ONNX y se ejecuta con `sherpa-onnx`, lo que permite inferencia en CPU con baja huella de memoria.

El autor partió del modelo SpeedASR-v1-65M de SpeedAudio y lo reentrenó (fine-tuning) con un conjunto de datasets públicos: speechbrain/LoquaciousSet, openslr/librispeech_asr, edinburghcstr/ami, microsoft/NOTSOFAR, keithito/lj_speech, AmazonScience/massive y OpenAssistant/oasst1. Esta mezcla combina voz limpia, conversaciones de reunión (AMI), ruido de fondo (NOTSOFAR) y turnos de asistente (OASST1, MASSIVE), orientada a un asistente de voz doméstico. No se detalla en la información el número de tokens ni el procedimiento exacto de entrenamiento.

## Capacidades

- Transcripción de voz en inglés a texto (ASR) para audio de cualquier duración.
- Decodificación en streaming desde micrófono, con finalización de frase tras 0,8 s de silencio (configurable a 0,5 s).
- Medición de exactitud en entornos ruidosos (81,9 % en comandos de voz con ruido, según el autor).
- Personalización de vocabulario mediante lista de palabras y términos (`words=["Bob Seger", "Kubernetes"]`).
- Control de formato numérico: dígitos ("53") o palabras ("fifty three") mediante `digits=False`.
- Integración con API compatible con la transcripción de OpenAI (`--serve` en `http://127.0.0.1:8123/v1`).
- Soporte de archivos WAV, MP3, FLAC y OGG; M4A mediante ffmpeg.
- No soporta otros idiomas más allá del inglés.

## Casos de uso

- Atención al cliente automatizada: transcripción en tiempo real de llamadas en inglés para generar transcripciones y alimentar agentes de soporte sin GPU.
- Asistentes de voz domésticos: detección de comandos cortos ("Set alarm for 7 am") con baja latencia (≈0,2 s para 10 s de audio en CPU) y streaming por micropausa.
- Subtitulado local de reuniones: uso de los datos de AMI/NOTSOFAR en su entrenamiento para transcribir conversaciones con varios hablantes y ruido de fondo.
- Transcripción de notas de voz en dispositivos mótiles o de baja potencia: 46 MB en ONNX para iOS, Android o Raspberry Pi sin conexión.
- Investigación y pipelines de ASR de código abierto: sustituir Whisper en entornos CPU-only manteniendo precisión comparable según las pruebas del autor.
- Dictado de documentos y nombres propios: la función `words` permite forzar ortografía correcta de nombres y términos técnicos.
- Prototipado rápido en notebooks y demos web: descarga de 61 MB una vez y ejecución local sin tarjeta gráfica.

## Benchmarks y rendimiento

Según la model card, basada en las siete pruebas públicas en inglés del Open ASR Leaderboard:

| Modelo | Tamaño | Exactitud media (%) |
|---|---|---|
| Peel Listen 1 (71 MB) | 71 MB | 93,5 |
| Peel Listen 1 (46 MB) | 46 MB | 93,2 |
| SpeedASR | 77 MB | 93,1 |
| Whisper large-v3 | 3,1 GB | 92,2 |
| Canary | 3,9 GB | 92,1 |
| VibeVoice ASR | 16,7 GB | 91,8 |
| Whisper turbo | 1,6 GB | 91,6 |
| Telegram TinyASR | 32 MB | 85,3 |

En el test de ruido propio del autor (1.880 grabaciones), Peel Listen 1 obtiene 81,9 % de exactitud en comandos con ruido, frente al 71,4 % del siguiente mejor de seis modelos pequeños evaluados. Latencia: ≈0,2 s para 10 s de audio en un PC de escritorio y CPU.

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU.
- Versión ligera: 46 MB de descarga (o 71 MB para la versión de mayor precisión).
- Cabe en cualquier ordenador, portátil, Raspberry Pi o móvil con memoria moderada.
- Despliegue mediante Python con `sherpa-onnx`, `soundfile`, `numpy` y `huggingface_hub`; servidor local con API compatible con OpenAI.
- Latencia estimada: ≈0,2 s para 10 s de audio en PC de escritorio (según la model card).
- Opciones alternativas como llama.cpp, vLLM o TGI no son aplicables a este modelo ONNX; `sherpa-onnx` es la ruta principal.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | Exactitud media (%) |
|---|---|---|---|---|---|
| Peel Listen 1 | 65 M | 46/71 MB | en | Apache 2.0 | 93,2–93,5 |
| SpeedASR-v1-65M | 65 M | 77 MB | en | no disponible | 93,1 |
| Parakeet 110M | 110 M | 136 MB | no disponible | no disponible | no disponible |
| Whisper large-v3 | no disponible | 3,1 GB | multilingüe | MIT (según origen) | 92,2 |
| Telegram TinyASR | no disponible | 32 MB | no disponible | no disponible | 85,3 |

## Limitaciones y advertencias

- Solo reconoce inglés; no es multilingüe.
- Puede transcribir voces de fondo no deseadas ("And what a coat sir. Set alarm for 7 am."), como reconoce el propio autor.
- Riesgo de errores en palabras poco frecuentes, números y nombres propios; se mitiga con la lista `words`.
- Las métricas de benchmarks son autorreportadas por BananaPeelLabs y pueden no coincidir con evaluaciones independientes.
- El modelo es un fine-tuning de un modelo de terceros; la trazabilidad de datos de entrenamiento y posibles sesgos heredados no está detallada.
- Sin documentación sobre sesgos por acento, género o edad.
- La decodificación en streaming depende de pausas de 0,8 s (0,5 s en modo rápido), lo que puede fragmentar comandos continuos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datasets originales.
- Repositorio muy reciente, con 0 descargas y 1 like en el momento de la consulta, por lo que la madurez en producción es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BananaPeelLabs/peel-listen-1
- Demo: https://huggingface.co/spaces/BananaPeelLabs/peel-listen-1
- Modelo base: https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- FFmpeg: https://ffmpeg.org/download.html
- Comunidad del modelo: https://huggingface.co/BananaPeelLabs/peel-listen-1/discussions
