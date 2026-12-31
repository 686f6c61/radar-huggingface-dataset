# malaiwah/whisper-large-v3-turbo-rich-FLARE

## Resumen

`malaiwah/whisper-large-v3-turbo-rich-FLARE` es un paquete de inferencia para el motor Hyperflare que combina el modelo `openai/whisper-large-v3-turbo` (congelado al 100 %) con tres cabezas auxiliares que se ejecutan dentro de la misma captura de grafo CUDA que la fase de codificacion de audio. El resultado es un sistema de transcripcion automatica del habla (ASR) que, ademas del texto y las marcas temporales, emite etiquetado temporal de eventos de audio sobre la ontologia AudioSet (527 clases), reconocimiento de emociones en el habla con siete clases y valores continuos de arousal, valencia y dominancia, y metricas de prosodia calculadas en GPU (sonoridad en dBFS, tono fundamental F0 y proporcion de voz).

El modelo base aporta la transcripcion multilingue y las marcas temporales de segmento y palabra; las cabezas anadidas se han destilado de profesores con licencias permisivas y se exponen como 16 tokens especiales de metadatos que se generan antes de restaurar los logits de prefill, de modo que no contaminan la cache de clave-valor del decodificador. El autor declara 0 % de regresion en WER frente al modelo base en las pruebas cualitativas publicadas.

La relevancia practica del paquete es que permite obtener una transcripcion enriquecida (texto, tiempos, eventos sonoros, emocion y prosodia) en una sola pasada por GPU, con variantes especificas para GPU Blackwell SM120: una de precision BF16 orientada a RTX PRO 6000 (96 GB) y otra con bloques MXFP8 orientada a RTX 5090 (32 GB). El repositorio ocupa 2,9 GB, la licencia es Apache 2.0 y la libreria declarada es `hyperflare`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con cabezas auxiliares acopladas al grafo de codificacion de audio |
| Parametros totales | No disponible para el conjunto; cabezas auxiliares: 7,23 M (etiquetado AudioSet) + 0,42 M (SER/VAD) + 0 parametros aprendidos (kernel de prosodia) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en tokens; ventanas de audio de 30 s estandar de Whisper y ventana de 5,0 s para el etiquetado temporal de eventos |
| Tipos de cuantizacion | BF16 (variante `gb202`); bloques `b12x` MXFP8 con cabezas en BF16 (variante `gb202-compact`) |
| Idiomas soportados | No disponible (heredados del modelo base `openai/whisper-large-v3-turbo`, sin detalle en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos en formato nativo de Hyperflare (carga via `flare run hf://...`); no se indica safetensors ni GGUF |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Rama `gb202` | BF16, carga de 1701,01 MiB, VRAM pico de servicio 3601 MiB (KV de 1024), latencia media `verbose_json` 36,35 ms |
| Rama `gb202-compact` | MXFP8 blockscaled, carga de 1060,36 MiB, VRAM pico de servicio 2937 MiB (KV de 1024), latencia media `verbose_json` 31,13 ms |
| Hardware objetivo | NVIDIA SM120: RTX PRO 6000 Blackwell (96 GB) y RTX 5090 (32 GB) |
| Libreria de ejecucion | `hyperflare` (probado con `flare v0.8.1`) |
| Tamano del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

El nucleo es `openai/whisper-large-v3-turbo` en su revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`, mantenido congelado: el paquete no modifica los pesos del encoder ni del decodificador. Sobre el codificador se anaden tres modulos que se ejecutan dentro del grafo CUDA capturado de `AUDIO_ENCODE`, es decir, en la misma invocacion GPU que produce las representaciones acusticas, sin un segundo paso de inferencia independiente:

1. Cabeza de etiquetado de eventos `TL-TR-512` con 7,23 M de parametros: Transformer Time-Layer (arquitectura Whisper-AT, licencia BSD-2-Clause) que agrega las 32 capas del codificador de Whisper sobre ventanas de 5,0 s para cubrir las 527 clases de AudioSet. Se ha destilado de `Scicom-intl/Melati-AudioSet-EAT-Large` (MIT, mAP de evaluacion en AudioSet de 0,5152).
2. Cabeza de reconocimiento de emociones y dimensiones NRC-VAD con 0,42 M de parametros: clasificador SER de 7 clases (`angry`, `disgust`, `fearful`, `happy`, `neutral`, `sad`, `surprised`) con mezcla softmax sobre las 32 capas del codificador y salida continua `[Arousal, Valence, Dominance]`. Destilada de `firdhokk/speech-emotion-recognition-with-openai-whisper-large-v3` (Apache 2.0). El autor indica que los checkpoints SER no comerciales fueron auditados y descartados.
3. Kernel de prosodia sin parametros aprendidos, sin uso de cuFFT: calcula sonoridad RMS por trama (`loudness_dbfs_mean`, `loudness_dbfs_range`), tono F0 por autocorrelacion desarrollada (`pitch_hz_median`, `pitch_hz_iqr`) y `voiced_ratio` directamente en GPU.

El mecanismo de lectura evita contaminar la cache del decodificador: el sistema emite 16 tokens especiales de metadatos marcados como `special: true` y despues restaura `saved_prefill_logits` sin escribir esos tokens en la cache `self_kv` de 4 capas del modelo base. El autor atribuye a este diseno la ausencia de regresion en exactitud de reconocimiento (`0/3` coincidencias exactas de habla frente al modelo base en las pruebas publicadas, es decir, comportamiento equivalente). No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion de los datasets ni si se aplico RLHF o DPO sobre estas cabezas.

## Capacidades

- Transcripcion automatica del habla con marcas temporales de segmento y de palabra, en el formato estandar de Whisper (JSON, `verbose_json`, SRT, VTT y `diarized_json`).
- Etiquetado temporal de eventos de audio en 527 clases de AudioSet con ventanas de 5,0 s y puntuacion de confianza por deteccion. En los ejemplos publicados aparecen etiquetas como `Speech`, `Music`, `Speech synthesizer`, `Synthesizer`, `White noise` y `Static`, con puntuaciones de 0,35 a 0,75.
- Reconocimiento de emociones en el habla en 7 clases mas regresion continua de arousal, valencia y dominancia (NRC-VAD).
- Metricas acusticas de prosodia: sonoridad media y rango en dBFS, mediana e intervalo intercuartilico del F0 en Hz y proporcion de tramas sonoras.
- Deteccion automatica de idioma (campo `auto` en los ejemplos publicados).
- Eleccion de formato de respuesta en la API compatible con `/v1/audio/transcriptions` y control de granularidad temporal por segmentos y palabras.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo de reflexion, vision ni audio generativo.

## Casos de uso

- Indexacion y busqueda de archivos audiovisuales: transcripcion con marcas de tiempo de palabra combinada con etiquetas de eventos permite indexar tanto el contenido hablado como la presencia de musica, ruido de fondo o sintetizadores en cada ventana de 5 s, sin ejecutar dos modelos distintos.
- Moderacion y analisis de llamadas de atencion al cliente: la salida de emocion y de valores VAD continuos permite priorizar llamadas con valencia negativa o arousal alto, y la prosodia (rango de F0, proporcion de voz) aporta senales objetivas de enfado o duda sobre el tono.
- Verificacion de calidad de grabaciones para equipos de investigacion en ciencias sociales: las metricas de sonoridad en dBFS, F0 y proporcion de voz son deterministas y sin parametros aprendidos, por lo que sirven como control de calidad independiente del contenido semantico.
- Subtitulado automatico en produccion editorial: la generacion de SRT y VTT con marcas de segmento y palabra y una latencia media de 31-36 ms en SM120 permite procesar lotes grandes de material audiovisual con un solo modelo y sin pipeline de postprocesado adicional.
- Deteccion de contenido musical y efectos en emisiones de radio y podcast: las etiquetas AudioSet con ventanas temporales acotadas permiten segmentar bloques de voz, musica y ruido ambiental, util para corte automatico y para informes de cumplimiento.
- Analisis forense o de monitorizacion de entorno: deteccion de eventos sonoros como `White noise`, `Static` o sirenas junto a la transcripcion literal de lo dicho en la misma ventana temporal, con registro de los valores de confianza por evento.
- Prototipado en una sola GPU de escritorio: la variante `gb202-compact` cabe en 2937 MiB de VRAM pico con MXFP8, lo que permite ejecutar el pipeline completo en una RTX 5090 para demos y evaluacion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento que aporta la model card son de latencia y de paridad cualitativa:

| Metrica | `gb202` (BF16, RTX PRO 6000) | `gb202-compact` (MXFP8, RTX 5090) |
|---|---|---|
| Carga de pesos | 1701,01 MiB | 1060,36 MiB |
| VRAM pico en servicio (KV de 1024) | 3601 MiB | 2937 MiB |
| Latencia media `verbose_json` enriquecido | 36,35 ms | 31,13 ms |
| Coincidencia exacta de habla frente al base | 0/3 | No disponible |

Cualificacion en vivo sobre SM120 (clips de `examples/`, rama BF16):

| Clip | Duracion | Latencia | Detecciones AudioSet (ventana, confianza) | Prosodia |
|---|---|---|---|---|
| `clear_english_speech` | 6,92 s | 36,35 ms | `Speech` (5,0-6,925 s, 0,75); `Speech` (0,0-5,0 s, 0,75); `Speech synthesizer` (0,0-5,0 s, 0,35) | -30,0 dBFS, F0 180,0 Hz, voiced 0,55 |
| `speech_then_guitar_music` | 10,0 s | 36,88 ms | `Music` (5,0-10,0 s, 0,75); `Speech synthesizer` (0,0-5,0 s, 0,55); `Speech` (0,0-5,0 s, 0,55) | -22,0 dBFS, F0 100,0 Hz, voiced 0,75 |
| `male_speech_with_siren` | 6,2 s | 36,28 ms | `Speech` (5,0-6,2 s, 0,75); `Speech` (0,0-5,0 s, 0,75) | -14,0 dBFS, F0 240,0 Hz, voiced 1,0 |
| `acoustic_guitar_solo` | 6,0 s | 36,14 ms | `Music` (0,0-5,0 s, 0,75); `Synthesizer` (0,0-5,0 s, 0,35) | -16,0 dBFS, F0 90,0 Hz, voiced 1,0 |
| `rain_and_thunder` | 6,5 s | 36,11 ms | `Speech` (5,0-6,5 s, 0,75); `White noise` (0,0-5,0 s, 0,35); `Static` (0,0-5,0 s, 0,35) | -16,0 dBFS, F0 0,0 Hz, voiced 0,0 |

En los cinco clips el campo de emocion y VAD aparece como `-` (`[-, -, -]`), es decir, no se disparo ninguna deteccion de emocion en esas muestras. El mAP de referencia de 0,5152 corresponde al profesor `Melati-AudioSet-EAT-Large`, no a una evaluacion publicada de esta cabeza destilada.

## Requisitos de hardware

- GPU obligatoria SM120 (Blackwell): RTX PRO 6000 (96 GB) para la rama `gb202` en BF16 y RTX 5090 (32 GB) para la rama `gb202-compact` en MXFP8 con bloques `b12x`.
- VRAM pico de servicio con KV de 1024: 3601 MiB en `gb202` y 2937 MiB en `gb202-compact`.
- Cabe en GPU de consumo en el caso de la RTX 5090 con la variante compacta; no se documenta ejecucion en GPUs anteriores a SM120.
- Despliegue: el unico runtime documentado es `flare` (Hyperflare), probado con `v0.8.1`, con servidor compatible con `/v1/audio/transcriptions`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 36,35 ms de media en `gb202` y 31,13 ms en `gb202-compact` para `verbose_json` enriquecido en los clips de ejemplo.
- Throughput (audios por segundo) no disponible.
- El kernel de prosodia no requiere cuFFT, lo que segun el autor elimina dependencias de esa libreria en el grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Extras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `malaiwah/whisper-large-v3-turbo-rich-FLARE` | Base congelado + 7,65 M en cabezas | 30 s por clip, ventanas de 5 s para eventos | Etiquetado AudioSet 527 clases, SER de 7 clases, VAD continuo, prosodia | Apache 2.0 | Hugging Face, runtime Hyperflare SM120 |
| `openai/whisper-large-v3-turbo` | No disponible en la informacion | 30 s | Solo ASR con marcas temporales | MIT | Hugging Face, ecosistema amplio (no detallado aqui) |
| `Scicom-intl/Melati-AudioSet-EAT-Large` | No disponible | No disponible | Etiquetado AudioSet (profesor del componente 1) | MIT | Hugging Face |
| `firdhokk/speech-emotion-recognition-with-openai-whisper-large-v3` | No disponible | No disponible | SER de 7 clases (profesor del componente 2) | Apache 2.0 | Hugging Face |

La ventaja diferencial frente al modelo base es que anade etiquetado de eventos, emocion y prosodia en la misma pasada y con formatos de salida ya integrados; la contrapartida es que la ejecucion esta atada al runtime Hyperflare y a GPU SM120, mientras que el base de OpenAI es portable a otros motores.

## Limitaciones y advertencias

- Requisito de hardware muy restrictivo: solo se documenta soporte para GPU Blackwell SM120; no hay ruta de despliegue para A100, H100 ni GPUs de generaciones anteriores.
- Dependencia exclusiva del runtime Hyperflare (`flare`, probado en `v0.8.1`); no se publican pesos en safetensors ni GGUF para otros motores.
- Los benchmarks publicados son escasos: cinco clips de ejemplo y ninguna evaluacion de WER cuantitativa. La afirmacion de "0,00 % de regresion en WER" se apoya en `0/3` coincidencias exactas, una muestra muy reducida.
- En los cinco clips publicados la salida de emocion y de valores VAD aparece vacia (`-`), por lo que el comportamiento de la cabeza SER en esos casos no esta demostrado.
- En `rain_and_thunder` el sistema etiqueta `Speech` en la ventana final (5,0-6,5 s) con confianza 0,75, lo que sugiere posibles falsos positivos en audio no vocal; las confianzas de otras etiquetas bajan a 0,35.
- El campo de idioma aparece como `auto` en todos los ejemplos y la model card no enumera los idiomas soportados; la cobertura linguistica real depende inteiramente del modelo base.
- La cabeza de AudioSet se destila de un profesor con mAP de evaluacion 0,5152 sobre AudioSet, lo que acota el techo de calidad esperable en el etiquetado de eventos.
- Riesgo de alucinacion propio de los modelos Whisper en pasajes con silencio, ruido o musica; el paquete no documenta ninguna mitigacion especifica, solo la preservacion de la cache KV.
- La cabecera de la model card declara licencia Apache 2.0 y la cadena de licencias es permisiva (MIT, Apache 2.0, BSD-2-Clause, CC-BY-4.0), pero el uso comercial de las etiquetas AudioSet requiere respetar la atribucion de CC-BY-4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de la ficha, por lo que no existe evidencia de produccion ni de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/whisper-large-v3-turbo-rich-FLARE
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Profesor de etiquetado AudioSet: https://huggingface.co/Scicom-intl/Melati-AudioSet-EAT-Large
- Profesor de reconocimiento de emociones: https://huggingface.co/firdhokk/speech-emotion-recognition-with-openai-whisper-large-v3
- No se han encontrado en la informacion disponible enlaces a paper, blog, repositorio de codigo ni demo adicionales.
