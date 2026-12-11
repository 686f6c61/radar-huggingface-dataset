# avion23/cohere-transcribe-2.0-ane

## Resumen

Cohere Transcribe 2.0 ANE es un paquete de despliegue precompilado en CoreML para ejecutar los modelos de reconocimiento automatico del habla (ASR) de CohereLabs directamente sobre la Apple Neural Engine (ANE) de chips Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de una exportacion y cuantizacion de los checkpoints oficiales `CohereLabs/cohere-transcribe-2.0` (2.0B) y `CohereLabs/cohere-transcribe-2.0-nano` (0.45B), publicada por el desarrollador avion23 como parte del proyecto `ane-dictate`.

El modelo subyacente es un encoder FastConformer (48 capas en la variante 2.0B, 24 en la nano) emparejado con un decoder GQA (8 y 4 capas respectivamente). La exportacion consigue programar el 100% de las operaciones del encoder en la ANE (5.439 de 5.439 operaciones en el modelo grande), sin fallback a CPU ni GPU, y ofrece tres variantes de cuantizacion (q8, q4 y nano q4) con tamanos que van de 2,10 GiB a 500 MiB.

Su relevancia actual radica en que permite dictado y transcripcion multilingue (14 idiomas) totalmente en dispositivo en macOS e iOS, con latencias de decodificacion de alrededor de 100 ms para clips cortos en un M4 Max y de 235 ms en un iPhone 14 Pro Max, manteniendo verificacion criptografica SHA-256 de cada fichero del bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder GQA (transformer encoder-decoder) |
| Parametros totales | 2.0B (variante grande); 0.45B (variante nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por chunk: `T=112` frames; layout dual_bucket `T=32`/`T=112` en nano) |
| Tipos de cuantizacion | q8 (FP16/Q8 mixto con guardia de saturacion), q4 (FP16/Q8/W4_LUT en tres niveles), decoder INT8 per-row con escalas F32 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (deteccion automatica via token unklang) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`.mlpackage`/`.mlmodelc`), con `bundle_manifest.json` (schema v1) y digests SHA-256 |

## Arquitectura y entrenamiento

La arquitectura corresponde a los checkpoints upstream de CohereLabs: un encoder FastConformer de 48 capas (2.0B) o 24 capas (nano) y un decoder con atencion de consultas agrupadas (GQA) de 8 o 4 capas respectivamente. El trabajo de este repositorio no es de entrenamiento sino de exportacion: los pesos se convierten a CoreML y se cuantizan por etapas para maximizar la ocupacion de la ANE. El encoder se organiza en una cadena escalonada de tres bloques de 16 capas (`staged_chain`, `3x`, `T=112`) en las variantes 2.0B, y en un esquema dual_bucket (`T=32` y `T=112`) en la nano.

Entre las innovaciones tecnicas destacan: el uso de `enable_per_channel_scale=False` para lograr el 100% de scheduling en ANE; una guardia de saturacion MAC `x127` que mantiene en FP16 las operaciones de alta activacion (`fp8_scale >= 150`) para no desbordar el acumulador de punto fijo de ±32.768 de la ANE; y un decoder `cohere_cpu_head_v2` con cuantizacion INT8 por fila mas escalas F32, con overrides F32 exactos para 22 embeddings de control e idioma (`SpecialEmbedTable`). Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se recogen en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 14 idiomas.
- Deteccion automatica de idioma mediante el token especial unklang.
- Transcripcion en tiempo real y por lotes sobre audio corto y largo (benchmarks con clips de 5,6 s y 17,9 s).
- Ejecucion 100% en dispositivo (ANE), sin dependencia de GPU Metal ni de servicios en la nube.
- Verificacion de integridad de los bundles mediante SHA-256 antes de la carga.
- Soporte de despliegue en macOS (C++17 via `ane-dictate`) e iOS (RAM >= 6 GB para q4).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Dictado en macOS: la variante q8 sobre M4 Max decodifica un clip de 5,6 s en 99,7 ms, lo que permite dictado con latencia practicamente imperceptible en editores de texto y terminales.
- Transcripcion en iOS sin conexion: la variante q4 (1,25 GiB) cabe en iPhone con 6 GB o mas de RAM; en un A16 se midio 235 ms para un clip de 5,855 s (24,9x RTFx), adecuado para notas de voz y reuniones offline.
- Subtitulado y actas de reunion: el encoder maneja clips de 17,9 s en 290,5 ms (q8), lo que permite procesar audio por segmentos con throughput alto en portatiles Apple Silicon.
- Aplicaciones de accesibilidad: transcripcion local de voz a texto sin enviar audio a servidores, con licencia Apache-2.0 que facilita su integracion en productos comerciales.
- Asistentes de voz embebidos: la variante nano (500 MiB) con 43 ms por clip corto en M4 Max sirve para wake-word y comandos de baja latencia en dispositivos con poca memoria.
- Pipelines de investigacion en linguistica: cobertura de 14 idiomas con deteccion automatica, util para corpus multilingues y evaluacion de ASR en entornos controlados.

## Benchmarks y rendimiento

Datos medidos por el autor (2026-12-10) sobre hardware Apple real, con medianas en caliente:

| Hardware y bundle | Ops ANE programadas | Carga en caliente | `short_en` (5,6 s) | `long_en` (17,9 s) | Huella pico | WER OpenASR (67 clips, N=1.301) |
|---|---:|---:|---:|---:|---:|---:|
| M4 Max — `coreml_q8` (2.0B) | 5.439/5.439 (100%) | 192 ms | 99,7 ms | 290,5 ms | 282 MB | 4,46% |
| M4 Max — `coreml_q4` (2.0B) | 5.439/5.439 (100%) | 194 ms | 99,3 ms | 295,2 ms | 287 MB | 5,07% |
| M4 Max — `nano/coreml_q4` (0,45B) | 2.240/2.240 (100%) | 89 ms | 43,0 ms | 132,4 ms | 178 MB | 6,38% |
| iPhone 14 Pro Max (A16) — `coreml_q4` (2.0B) | 5.439/5.439 (100%) | 1,86 s | 235,2 ms (24,9x RTFx) | — | seguro frente a Jetsam | 0,0% en `sample_en` |

La comparacion BCa al 95% entre q8 y q4 arroja una diferencia de WER de [-1,21, -0,18] puntos, favorable a q8.

## Requisitos de hardware

- VRAM/espacio: q8 ocupa 2,10 GiB en disco con huella pico de 282 MB; q4 ocupa 1,25 GiB con 287 MB pico; nano q4 ocupa 500 MiB con 178 MB pico.
- GPU: no se usa GPU Metal (0% de ocupacion); el computo va a la Neural Engine.
- Chips recomendados: M4 Max para maximo rendimiento; cualquier Apple Silicon para macOS; iPhone 14 Pro Max (A16) validado para q4.
- Consumer: si, cabe en iPhone con 6 GB o mas de RAM (q4) y en cualquier Mac Apple Silicon.
- Despliegue: exclusivamente mediante `ane-dictate` (macOS C++17 e iOS); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 99,7 ms por clip de 5,6 s en M4 Max (q8), 43,0 ms en nano, 235 ms en A16 (24,9x RTFx).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ANE (este) | 2.0B / 0.45B | no disponible | Apache-2.0 | CoreML ANE (macOS/iOS) | 14 idiomas, 100% ANE, WER 4,46% (q8) |
| Cohere Transcribe 2.0 (upstream) | 2.0B | no disponible | Apache-2.0 | PyTorch/GPU | Checkpoint original sin cuantizar |
| Cohere Transcribe 2.0 nano (upstream) | 0.45B | no disponible | Apache-2.0 | PyTorch/GPU | Version ligera del original |

No se dispone de datos de benchmarks de modelos competidores en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Solo cubre tareas de ASR; no genera texto libre, codigo ni razonamiento.
- Los benchmarks de calidad se limitan a ingles (`short_en`, `long_en`, `sample_en`); no hay evaluacion WER publicada para los otros 13 idiomas.
- La variante q4 presenta un WER ligeramente superior a q8 (5,07% frente a 4,46%), con un intervalo de confianza que no incluye el cero.
- En iOS, q4 requiere al menos 6 GB de RAM; por debajo no se garantiza la carga.
- Dependencia total del runtime `ane-dictate`; no hay soporte para frameworks de inferencia estandar.
- La exportacion esta ligada a revisiones concretas de los pesos upstream; cambios en el checkpoint base invalidarian los digests.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en hardware no validado.
- No se documentan sesgos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/avion23/cohere-transcribe-2.0-ane
- Modelo base 2.0B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de herramienta: https://github.com/avion23/ane-dictate
