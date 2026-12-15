# gegegi/cohere-transcribe-2.0-p150

## Resumen

Cohere Transcribe 2.0 para Tenstorrent P150 es un port independiente del checkpoint CohereLabs/cohere-transcribe-2.0, publicado por el usuario gegegi, que permite ejecutar reconocimiento automático de voz (ASR) en local sobre una única tarjeta Tenstorrent P150. El paquete incluye los pesos originales sin modificar (BF16, 2.147.302.279 parámetros, fichero `model.safetensors` de 4.294.823.566 bytes) junto con un runtime TT-NN instalable mediante pip, de modo que la inferencia se ejecuta de forma offline usando los ficheros del directorio descargado.

El modelo resuelve tres tareas sobre audio: transcripción directa, transcripción con marcas de tiempo a nivel de palabra y alineamiento forzado de una transcripción existente contra una grabación. Soporta 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh) con selección automática de idioma opcional, y se distribuye con licencia Apache 2.0. Es relevante ahora porque demuestra que un modelo ASR de más de 2.000 millones de parámetros puede portarse a aceleradores Tenstorrent Blackhole/P150 con un runtime propio, sin depender de CUDA.

La arquitectura es un encoder-decoder FastConformer con 48 bloques de encoder, 8 bloques de decoder y un subsampler convolucional de stride 8. El P150 ejecuta los 48 bloques del encoder, el puente del encoder, los 8 bloques del decoder, la proyección de salida y la selección greedy de tokens; la CPU se encarga de la decodificación de audio, las características log-Mel, el subsampler, la tokenización y el alineamiento CTC opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder FastConformer (48 bloques de encoder, 8 bloques de decoder) con subsampler convolucional stride 8 |
| Parametros totales | 2.147.302.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; los audios se trocean en segmentos de 30 a 35 s (corte en puntos de baja energía) y cada trozo admite hasta 506 tokens generados con un prompt de 6 tokens |
| Tipos de cuantizacion | BF16 para los pesos en el P150; residuales del encoder, acumulación de matmul y puntuaciones finales en FP32. No se documentan otras cuantizaciones |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas; selección automática si se omite `--language`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 4.294.823.566 bytes) y tokenizer incluido; runtime TT-NN empaquetado como wheel instalable |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, un sistema ASR encoder-decoder basado en FastConformer. El encoder consta de 48 bloques y el decoder de 8 bloques; el reparto de cómputo en el port es explícito: la CPU procesa la decodificación de audio, el cálculo de características log-Mel, el subsampler convolucional de stride 8, la tokenización y el alineamiento CTC opcional con refinamiento de fronteras, mientras que la P150 ejecuta los 48 bloques del encoder, el puente del encoder, los 8 bloques del decoder, la proyección de salida y la selección greedy de tokens. Cada trozo mantiene su propia máscara de atención, fronteras de convolución y caché de clave/valor.

Los pesos se mantienen en BF16 y los residuales del encoder, la acumulación de las multiplicaciones matriciales y las puntuaciones finales se calculan en FP32. La decodificación es greedy. El port no modifica pesos ni tokenizer respecto al checkpoint original; el autor indica que el checkpoint procede de una revisión concreta del repositorio de Cohere Labs. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El flujo de alineamiento forzado (`--align`) ejecuta únicamente los primeros 25 bloques del encoder y omite la generación de habla, lo que reduce el coste respecto a una transcripción completa.

## Capacidades

- Transcripción automática de voz en 14 idiomas, con selección automática de idioma cuando no se especifica ninguno.
- Dos modos de transcripción: `verbatim` (por defecto) y `clean`.
- Marcas de tiempo a nivel de segmento y, con `--timestamps`, a nivel de palabra con inicio y fin en segundos medidos desde el comienzo del fichero.
- Alineamiento forzado de una transcripción de texto UTF-8 contra una grabación, devolviendo una lista de palabras con tiempos.
- Procesamiento por lotes de hasta 8 trozos (`--batch-size` de 1 a 8; por defecto 8 en `transcribe_batch` y 1 en `transcribe` y en la CLI).
- Entrada de audio desde ficheros (PCM WAV, FLAC u otros formatos soportados por libsndfile, remezclados a mono y re-muestreados a 16 kHz) o desde arrays/tensores float en CPU; se admite `sample_rate=48000` para arrays a 48 kHz.
- Salida en JSON UTF-8, un registro por fichero en orden de entrada, con los campos `text` y `segments`, más `words` si se solicitan marcas de tiempo; campo `alignment_error` para diagnosticar fallos de temporización.
- Ejecución offline en una única P150, con API Python (`Transcriber`, `transcribe`, `transcribe_batch`, `align`) y CLI (`cohere-transcribe-p150`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de entrevistas y podcasts: el modelo trocea automáticamente grabaciones de más de 35 s en cortes de baja energía entre 30 y 35 s y devuelve segmentos con tiempos, lo que permite generar subtítulos o índices navegables sin infraestructura en la nube.
- Subtitulado con marcas de palabra: con `--timestamps` se obtienen tiempos de inicio y fin por palabra sobre una rejilla de 10 ms, adecuados para karaoke, resaltado sincronizado o corrección de subtítulos.
- Alineamiento de guiones y transcripciones existentes: `--align` toma un fichero de texto y una grabación y devuelve las palabras con sus tiempos; al ejecutar solo los primeros 25 bloques del encoder y omitir la generación, es más barato que transcribir de nuevo.
- Procesamiento por lotes en entornos sin GPU: `--batch-size 4` con varios ficheros y `--json` permite integrar la transcripción en un pipeline local sobre una única P150, agrupando audios de duración similar para maximizar el rendimiento.
- Reconocimiento multilingüe en atención al cliente: con 14 idiomas y selección automática, se pueden transcribir llamadas o notas de voz de usuarios sin configurar el idioma por adelantado.
- Archivado y búsqueda de audio corporativo: la salida JSON con texto y segmentos se puede indexar para búsqueda textual sobre grabaciones, manteniendo los datos en local gracias al funcionamiento offline.
- Evaluación de ASR sobre hardware Tenstorrent: el port sirve como referencia para medir el rendimiento de TT-NN en un modelo de 2.147 millones de parámetros y comparar con despliegues en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent P150 (Blackhole) con driver de Tenstorrent, hugepages y TT-Metal/TT-NN instalados; el entorno debe ser Linux y disponer de un entorno Python donde `import ttnn` funcione.
- Memoria: el fichero de pesos ocupa 4.294.823.566 bytes (aproximadamente 4 GB) en BF16; el repositorio completo mide 4,3 GB. No se documenta el consumo total de VRAM del P150 ni el de memoria host.
- CPU: se usan 8 hilos por defecto (`--threads`), que ejecutan decodificación de audio, log-Mel, subsampler, tokenización y alineamiento CTC.
- No se documenta compatibilidad con GPU NVIDIA ni con GPU de consumo; el despliegue descrito es exclusivamente sobre P150 mediante TT-NN.
- Opciones de despliegue: instalación del wheel incluido en el repositorio (`python -m pip install "$MODEL"`), CLI `cohere-transcribe-p150` o API Python `cohere_transcribe_p150.Transcriber`; también `python -m cohere_transcribe_p150`. Se admite instalación offline con `--no-index --no-build-isolation --no-deps`.
- Latencia y throughput: no se publican cifras. El autor advierte de que la primera llamada puede tardar considerablemente más que las siguientes por la compilación de kernels, y que longitudes y tamaños de lote nuevos pueden disparar compilaciones adicionales; reutilizar una misma instancia del modelo amortiza la carga y la compilación. Las llamadas sobre una misma instancia se serializan.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo base CohereLabs/cohere-transcribe-2.0 comparte pesos y tokenizer con este port; la diferencia es el runtime (TT-NN sobre P150 frente al despliegue estándar en transformers).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gegegi/cohere-transcribe-2.0-p150 | 2.147.302.279 | Segmentos de 30-35 s, hasta 506 tokens generados por trozo | Apache 2.0 | Hugging Face, runtime TT-NN para P150 |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Apache 2.0 (según el port) | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La entrada debe contener al menos 20 ms de audio finito; el silencio digital produce un segmento vacío, pero otros sonidos no verbales y el habla repetida pueden provocar inserciones u omisiones.
- Las grabaciones de más de 35 s se cortan en puntos de baja energía entre 30 y 35 s; el habla que cruza un corte puede perder contexto. `align` puede temporizar una transcripción a lo largo de varios cortes.
- El prompt de 6 tokens deja hasta 506 tokens generados por trozo, incluido el token de fin; hay que comprobar `segment.truncated` cuando se alcanza el límite.
- Los tiempos son estimaciones sobre una rejilla de 10 ms y el refinamiento de fronteras puede revertir a intervalos CTC más gruesos. Para chino y japonés las unidades de temporización son tokens, no palabras.
- Una transcripción suministrada que exceda la capacidad de alineamiento del audio lanza `ValueError`.
- La selección automática de idioma no devuelve el idioma detectado (la información disponible se corta en ese punto).
- Los ficheros se leen en memoria host y el reconocimiento es offline; no hay streaming.
- La decodificación es greedy, sin búsqueda por haz.
- El port requiere hardware Tenstorrent P150, driver, hugepages y TT-Metal/TT-NN; el instalador no gestiona driver ni firmware.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del checkpoint base CohereLabs/cohere-transcribe-2.0 antes de un uso comercial.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gegegi/cohere-transcribe-2.0-p150
- Checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión concreta del checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Instrucciones de instalación de TT-Metal y TT-NN: https://github.com/tenstorrent/tt-metal/blob/4d0ca398f8bc6b2822cc58cf40656505e992cd4b/INSTALLING.md
