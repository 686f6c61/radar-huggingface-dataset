# DictionLabs/tinyasr-fa-engine-coreml

## Resumen

TinyASR Persian para Core ML es una conversión no oficial del paquete persa (`fa`) de TinyASR, el modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram, a formato Core ML para su ejecución en iPhone, iPad y Mac. Lo publica DictionLabs y ocupa unos 77 MB, lo que lo convierte en una opción de ASR en dispositivo (on-device) muy ligera, pensada para aplicaciones que necesitan transcribir voz en persa sin depender de la nube. Se basa en el modelo `TelegramMessenger/TinyASR` (commit `0b8ad96c02`), concretamente en el pack cuantizado a 4 bits `models/fa.tzf.gz`.

La relevancia de esta versión radica en que aprovecha el Neural Engine de Apple: el encoder se almacena en pesos de 8 bits con cómputo en 16 bits, mientras que los tres modelos restantes (Features, Prediction y Joint) usan floats de 32 bits. No se ha realizado ningún entrenamiento adicional; se trata de una conversión de pesos y formatos. Incluye un clip de verificación (`check.wav`, 7,3 s) para que la aplicación compruebe tras la carga que el dispositivo calcula correctamente el modelo.

El modelo está especializado exclusivamente en persa (`fa`) y procesa hasta 15 s de audio a 16 kHz por pasada. Solo se ha probado en Mac, no en iPhone ni con dictado real, y no incluye la búsqueda por haz, la detección de voz ni el postprocesado de texto de Telegram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de tipo encoder + predictors/joint, heredado de TinyASR; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de audio: hasta 15 s de 16 kHz por pasada) |
| Tipos de cuantizacion | Encoder en pesos de 8 bits con computo en 16 bits; Features, Prediction y Joint en float de 32 bits; pack origen cuantizado a 4 bits |
| Idiomas soportados | Persa (`fa`) unicamente |
| Licencia | Apache-2.0 (archivos del modelo); `check.wav` en CC0 1.0 |
| Formato de pesos | Core ML (`.mlmodelc`); `vocab.json` con 1.055 tokens (blank = 1055) |

## Arquitectura y entrenamiento

El modelo deriva de `TelegramMessenger/TinyASR` (pack persa cuantizado a 4 bits), del que se han expandido los pesos y se ha convertido a Core ML en cuatro componentes: `Features.mlmodelc` (transforma 15 s de audio mono a 16 kHz y su longitud en características), `Encoder.mlmodelc` (produce una fila cada 40 ms, con pesos de 8 bits y cómputo en 16 bits, destinado al Neural Engine), y `Prediction.mlmodelc` junto a `Joint.mlmodelc` (reciben los ultimos seis tokens y una fila y devuelven el siguiente token, su probabilidad y los frames a saltar). No se ha realizado entrenamiento en esta conversión.

Segun Telegram, los datos de entrenamiento proceden principalmente de YODAS v3 de ESPnet, un corpus de audio de YouTube con licencias Creative Commons (CC BY 3.0). El bucle de lectura decodifica de forma voraz: un blank avanza al menos un frame; hasta cinco tokens pueden permanecer en un mismo frame antes de avanzar uno; un ultimo token que se prolonga mas alla del final cuenta. No se incluyen la busqueda por haz, la deteccion de voz ni el acabado de texto del runtime original de Telegram.

## Capacidades

- Reconocimiento automatico del habla en persa a partir de audio de 16 kHz mono.
- Procesamiento de audio de hasta 15 s por pasada; grabaciones mas largas se segmentan en tramos de aproximadamente 9 s de audio nuevo, cortando en puntos silenciosos y con 2 s de solapamiento a ambos lados.
- Decodificacion voraz con vocabulario de 1.055 tokens (blank = 1055), gestionando los frames a saltar.
- Verificacion de integridad en dispositivo mediante `check.wav` (transcripcion esperada: "برای کمینه کردن زیان، کارخانه نصف کارگران خود را بیکار کرد.").
- No dispone de tool calling, function calling, modo razonamiento, vision, audio bidireccional ni otras capacidades generales; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en aplicaciones nativas de Apple en persa: el modelo puede integrarse en apps de iPhone, iPad o Mac para transcribir voz de forma local sin enviar audio a la nube, aprovechando su tamano de 77 MB y su ejecucion en el Neural Engine.
- Notas de voz largas: grabaciones de 50 a 88 s (o mayores) se transcriben segmentando en tramos de 9 s con 2 s de solapamiento y cortes en silencios; en las pruebas del autor se midio un 11,2 % de palabras erroneas en grabaciones concatenadas de un solo hablante.
- Asistentes y comandos de voz sin conexion: por su reducido tamano y soporte en dispositivo, permite reconocimiento de comandos en persa en contextos sin conectividad (viajes, aviones, zonas rurales).
- Subtitulado y archivado de audio en persa: util para transcripciones de contenido en lengua persa en flujos donde se prioriza el procesamiento local y la privacidad sobre la precision absoluta.
- Investigacion y desarrollo de pipelines ASR en Apple Silicon: el modelo sirve como referencia convertida a Core ML para estudiar el rendimiento de decodificadores tipo joint en el Neural Engine.
- Control de calidad de grabaciones: integrando `check.wav` como norma de verificacion, una app puede comprobar tras cargar el modelo que el dispositivo calcula correctamente, lo que ayuda en pruebas de despliegue entre dispositivos.

## Benchmarks y rendimiento

Resultados medidos por el autor en el Neural Engine de un Mac, porcentaje de palabras erroneas con lectura voraz:

| Conjunto | Este build | Runtime de Telegram (mismo pack, voraz) |
|---|---|---|
| FLEURS test, 100 clips | 10,9 | 10,8 |
| Common Voice 17 test, 200 clips de 200 hablantes | 18,0 | 17,9 |
| Common Voice, 56 grabaciones de un hablante, concatenadas, 50-88 s | 11,2 | 12,0 |

En 93 de 95 clips sin habla (silencio, ruido, calle, voces de cafe, metro) no se genero texto; dos clips de metro produjeron algunas palabras.

## Requisitos de hardware

- Ejecucion en Apple Silicon mediante Core ML; requiere iOS 17 o macOS 14 o superior.
- Tamano del modelo: 77 MB (repositorio de 0,1 GB), por lo que cabe en dispositivos consumer Apple sin problema de capacidad de memoria.
- Usa el Neural Engine para el encoder (`Encoder.mlmodelc`); el resto de componentes usa GPU/CPU del dispositivo.
- Solo se ha probado en Mac; no se ha probado en iPhone ni con dictado real.
- No hay datos de latencia o throughput publicados.
- Despliegue mediante Core ML en apps nativas; no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no procede para este formato).

## Comparativa con modelos similares

| Aspecto | Este build | Runtime de Telegram (TinyASR `fa`) | Modelos ASR generales (p. ej. Whisper) |
|---|---|---|---|
| Formato | Core ML (`.mlmodelc`) | Runtime propietario de Telegram | Pesos PyTorch/GGUF, no especificado aqui |
| Tamano | 77 MB | No disponible (mismo pack) | No disponible |
| Idiomas | Persa | Persa | Multilingue (segun modelo) |
| Precision (FLEURS, WER) | 10,9 % | 10,8 % | No disponible |
| Preinstalacion necearia | iOS 17 / macOS 14 | Runtime de Telegram | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en un Mac: no se ha validado en iPhone ni con dictado real.
- Los resultados se obtuvieron con habla leida; la conversacion libre producira mas errores.
- En ocasiones una frase clara no genera texto: 1 de 960 clips grabados y 2 de 100 muy silenciosos; el runtime de Telegram falla de forma vacia con frecuencia similar.
- Con ruido de cafe mezclado 5 dB por debajo de la voz, las palabras erroneas suben del 20 al 31 %, y 3 de 100 clips no generan texto.
- Algunos numeros grandes se transcriben mal (p. ej. 10.000 como 1000), igual que en el runtime de Telegram.
- Solo persa: el habla en ingles se transcribe como palabras erroneas.
- Conversion no oficial: Telegram no la ha revisado ni respaldado.
- No incluye busqueda por haz, deteccion de voz ni acabado de texto del runtime original.
- Requiere iOS 17 o macOS 14.
- Licencia Apache-2.0 para los archivos del modelo; `check.wav` es CC0 1.0 y los datos de entrenamiento (YODAS v3) tienen CC BY 3.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/tinyasr-fa-engine-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento (YODAS v3): https://huggingface.co/datasets/espnet/yodas3
- Common Voice (origen de `check.wav`): https://commonvoice.mozilla.org
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
