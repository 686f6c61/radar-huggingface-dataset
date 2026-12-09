# coder543/parakeet-v3-coreai

## Resumen

Parakeet V3 Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) NVIDIA Parakeet TDT 0.6B V3, publicada por el usuario coder543 bajo el identificador `coder543/parakeet-v3-coreai`. No se trata de un modelo entrenado desde cero, sino de una cuantización y reempaquetado del checkpoint original de NVIDIA, fijado al commit `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`, orientado a su ejecución sobre el framework Core AI de Apple en hardware Apple silicon (macOS 27 e iOS 27).

La conversión ofrece dos paquetes autocontenidos con políticas de ejecución distintas: `fast`, pensado para baja latencia con chunks fijos de 15 segundos y atención relativa de Fourier finita sobre 192 posiciones de encoder, y `quality`, que emplea atención relativa sinusoidal completa con pesos compartidos para 576 y 3.008 posiciones de encoder (entradas de 45 segundos y cuatro minutos), submuestreo convolucional con teselado exacto y chunks fijos de 240 segundos. Ambos usan pesos de encoder en W8A16 con determinadas proyecciones sensibles retenidas en FP16.

El modelo base es un sistema ASR de tipo Token-and-Duration Transducer (TDT) con aproximadamente 0,6 mil millones de parámetros, capaz de emitir tokens junto con duraciones predichas, lo que permite obtener marcas temporales nativas a nivel de token y palabra con un paso de trama de 80 ms. La relevancia de esta ficha radica en que documenta una ruta de despliegue muy específica: no es un modelo genérico de Hugging Face consumible con `transformers`, sino un conjunto de grafos y metadatos que requieren un runtime anfitrión específico del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) sobre encoder Transformer con atencion relativa; dos variantes de atencion (Fourier finita en `fast`, sinusoidal completa en `quality`) |
| Parametros totales | aproximadamente 0,6 mil millones (heredados de nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `fast`: 192 posiciones de encoder, chunks fijos de 15 s; `quality`: 576 y 3.008 posiciones de encoder (45 s y 4 min), chunks fijos de 240 s |
| Tipos de cuantizacion | W8A16 en pesos de encoder con proyecciones sensibles en FP16; decoder FP16 (ANE) en `fast` y FP32 (CPU) en `quality` |
| Idiomas soportados | no disponible de forma enumerada; la model card menciona comprobaciones en ingles, aleman y ucraniano |
| Licencia | CC BY 4.0 (heredada del modelo upstream) |
| Formato de pesos | grafos Core AI con metadatos `metadata.json` y `runtime.json`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un TDT, una variante de transducer que predice conjuntamente el token emitido y su duracion (valores 0, 1, 2, 3 y 4), lo que elimina la necesidad de alineamiento forzado posterior. El vocabulario consta de 8.192 tokens no vacios, con ID de blank 8.192, y un maximo de diez simbolos por trama. El encoder procesa caracteristicas acusticas mediante submuestreo convolucional y atencion relativa; el decoder genera pares de IDs locales y de particion para reconstruir IDs superiores a 2.048 sin perdida de redondeo en FP16.

Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF o DPO); esos datos corresponden al modelo de NVIDIA y no se detallan en la model card de la conversion. La innovacion tecnica aqui es la conversion en si: cuantizacion W8A16 selectiva, comparticion de pesos entre funciones estaticas, contrato de escalado potencia de dos (`subsampling_output_scale = 16`) para proteger la proyeccion FP16 de desbordamientos, y un bucle TDT voraz implementado en el anfitrion. El estado recurrente es independiente entre chunks, y ninguno de los dos paquetes trunca la atencion dentro de su chunk ni descarta audio de entrada.

## Capacidades

- Reconocimiento automatico del habla con salida de transcripcion y marcas temporales nativas a nivel de token y palabra (paso de trama de 80 ms).
- Emision conjunta de tokens y duraciones mediante el mecanismo TDT, sin alineamiento forzado.
- Procesamiento por chunks de duracion fija: 15 s en `fast`, 240 s en `quality`, con seleccion de la forma de encoder mas pequena que encaje en cada chunk.
- Ejecucion sobre Apple Neural Engine (ANE) para encoder y submuestreo, y decoder en ANE (FP16, hasta 128 chunks independientes) o CPU (FP32, hasta cuatro chunks).
- Soporte multilingue parcial: verificaciones exactas de tokens en muestras en aleman y ucraniano, ademas de ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en dispositivos Apple: el paquete `fast` procesa 18 minutos y 15 segundos de audio en 1,942 s sobre un M3 MacBook Air, lo que permite transcripcion casi en tiempo real en local sin enviar audio a la nube.
- Subtitulado y generacion de marcas temporales: las duraciones predichas por el TDT producen timings de palabra nativos con paso de 80 ms, utiles para subtitulos sincronizados sin un paso separado de alineamiento forzado.
- Procesamiento por lotes de archivos largos: el paquete `quality` con chunks de 240 segundos y decoder FP32 en CPU reduce el numero de chunks (cinco para el audio de 18 minutos) y mantiene la atencion completa dentro de cada chunk.
- Aplicaciones iOS con dictado offline: al requerir Apple silicon fisico y iOS 27, encaja en apps de dictado o busqueda por voz que necesiten privacidad y funcionamiento sin red.
- Indexacion y busqueda de archivos de audio: la transcripcion con timings permite construir indices searchables sobre grabaciones largas, con throughput de 563,9x en el caso `fast`.
- Evaluacion comparativa de cuantizacion ASR: sirve como referencia para medir el impacto de W8A16 frente a FP32 en WER y en decisiones de token, dado que la model card publica errores de encoder relativos (2,52 % en `quality` y 2,99 % en `fast` frente a FP32).

## Benchmarks y rendimiento

Rendimiento medido en un M3 MacBook Air (16 GB), macOS 27 build 26A428, medianas de tres ejecuciones tras calentamiento, incluyendo frontend, encoder, reescalado en anfitrion y decodificacion:

| Paquete | Duracion del audio | Transcripcion | Audio / tiempo |
|---|---:|---:|---:|
| fast | 20 s | 0,129 s | 155,5x |
| fast | 18 min 15 s | 1,942 s | 563,9x |
| quality | 20 s | 0,189 s | 106,0x |
| quality | 18 min 15 s | 7,973 s | 137,4x |

WER normalizado al estilo Whisper contra la referencia del audio largo:

| Paquete / referencia | Errores de palabra | WER |
|---|---:|---:|
| fast | 79/2220 | 3,56 % |
| Fuente FP32, mismos cortes de 15 s | 77/2220 | 3,47 % |
| quality | 81/2220 | 3,65 % |
| Fuente FP32, mismos cortes de 4 min | 96/2220 | 4,32 % |

Con la normalizacion mas simple del benchmark, `fast` obtiene 95/2219 frente a 94/2219 de su fuente, y `quality` 91/2219 frente a 107/2219 de su fuente. Se trata de una unica grabacion en ingles y no de un ranking general de precision. El error relativo RMS del encoder frente a FP32 es del 2,52 % en `quality` y del 2,99 % en `fast`; en muestras adicionales en aleman y ucraniano el rango es de 2,33 % a 3,60 %. La memoria pico del cliente mas la memoria neural atribuida en `quality` es de aproximadamente 1,29 GB, excluyendo memoria no atribuida de compilador, driver y sistema.

## Requisitos de hardware

- Hardware obligatorio: Apple silicon fisico con macOS 27 o iOS 27; no se contempla ejecucion en GPU NVIDIA, AMD ni en CPU x86.
- Runtime: se requiere un runtime anfitrion especifico del modelo que implemente el frontend, el bucle TDT voraz y el tokenizador descritos en los metadatos y sidecars; los grafos aceptan caracteristicas del modelo y estados recurrentes, no archivos de audio.
- Memoria: aproximadamente 1,29 GB de memoria pico cliente mas neural atribuida en el paquete `quality`; el tamano del repositorio es de 1,5 GB.
- GPU recomendadas: no aplica; la ejecucion usa el Apple Neural Engine para encoder y submuestreo, con decoder en ANE (FP16) o CPU (FP32).
- Cabe en equipos de consumo Apple: medido en un MacBook Air M3 con 16 GB.
- Opciones de despliegue: Core AI con los paquetes `fast` o `quality`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 155,5x a 563,9x en tiempo real segun paquete y duracion del audio; latencia de 0,129 s y 0,189 s para un clip de 20 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| coder543/parakeet-v3-coreai (`fast`/`quality`) | ~0,6 B | 15 s / 240 s por chunk | CC BY 4.0 | Hugging Face, requiere Core AI y Apple silicon |
| nvidia/parakeet-tdt-0.6b-v3 (modelo base FP32) | ~0,6 B | no disponible en esta ficha | CC BY 4.0 (heredada) | Hugging Face, checkpoint original de NVIDIA |
| Ejemplo Core AI Parakeet V3 de Apple (`coreai-models`, commit e7b24da) | ~0,6 B | no disponible | no disponible | Repositorio de Apple; referencia de comparacion citada por el autor |

La model card indica que la comparacion con la implementacion de Apple se midio el 28 de septiembre de 2026 en el mismo M3 MacBook Air, pero el texto proporcionado se interrumpe antes de exponer los resultados numericos de esa comparacion, por lo que no se dispone de cifras para contrastar.

## Limitaciones y advertencias

- La conversion no esta avalada por NVIDIA; el autor lo declara explicitamente.
- Requiere Apple silicon fisico, macOS 27 o iOS 27 y un runtime anfitrion especifico; no es un modelo portable a otras plataformas.
- La evaluacion de precision se basa en una unica grabacion en ingles; los propios autores advierten que no constituye un ranking general de exactitud.
- La cuantizacion y el orden de las operaciones en coma flotante pueden alterar decisiones de token, incluido un nombre propio en la prueba en ingles de `quality`.
- El contexto mas largo no mejoro el WER en la grabacion inglesa medida, por lo que la etiqueta `quality` describe politica de ejecucion y contexto, no una superioridad universal de precision.
- No se midio la precision humana de los limites de palabra en los timings generados.
- Los idiomas soportados no se enumeran; las comprobaciones en aleman y ucraniano no garantizan precision en todos los idiomas del modelo base.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero obliga a conservar los avisos de licencia y NOTICE del modelo upstream.
- No se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/parakeet-v3-coreai
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia Creative Commons Attribution 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio de referencia de Apple Core AI: https://github.com/apple/coreai-models/tree/e7b24da85ea64a77d26324d7ce9607de
- Referencia del transcript del benchmark: https://github.com/coder543/stt-bench-matrix/blob/4689df1aec5dd0e96b223caf3a9a176675c10fa5/samples/jfk_rice_16k.txt
