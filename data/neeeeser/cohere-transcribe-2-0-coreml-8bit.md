# neeeeser/cohere-transcribe-2.0-coreml-8bit

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.000 millones de parametros, desarrollado por Cohere y Cohere Labs. Sucede a `cohere-transcribe-03-2026` y anade marcas de tiempo a nivel de palabra, deteccion automatica del idioma hablado y la capacidad de generar transcripciones literales (verbatim) o limpias. Ademas, funciona como alineador forzado. Cubre 14 idiomas y esta publicado bajo licencia Apache 2.0.

La ficha que nos ocupa, `neeeeser/cohere-transcribe-2.0-coreml-8bit`, no es el modelo original, sino una copia sin modificar de la compilacion Core ML de 8 bits realizada por FluidVoice (revision `59bc2dd5f886afe08c6554777625effbc7124f9e`). Esta pensada para ejecutarse en la GPU de Macs con Apple Silicon, con un tamano de 2,1 GB frente a los 4,1 GB del modelo en fp16. La copia existe porque la aplicacion Pipit descarga el modelo desde este repositorio, de modo que los ficheros con los que se midio el rendimiento permanecen estables.

La relevancia de esta variante radica en que permite ejecutar un ASR multilingue de 2B parametros en local, sobre hardware de consumo Apple, con una precision practicamente identica a la del modelo original en fp32: una tasa media de error por palabra (WER) de 3,839 frente a 3,825 en 8 conjuntos de prueba en ingles, y el 99,5% de las marcas de tiempo dentro de 40 ms de las del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (encoder de audio con ventanas de 35 s, atencion cruzada, decoder autorregresivo con cache KV y cabezas de temporizacion) |
| Parametros totales | 2.000 millones (modelo original); el build Core ML ocupa 2,1 GB en 8 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 segundos por el encoder; contexto de texto no disponible |
| Tipos de cuantizacion | 8 bits con tablas de busqueda (lookup tables) por cada 16 filas en encoder, atencion cruzada y decoder; cabezas de temporizacion en fp32 sobre CPU |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`); el modelo base usa safetensors y se ejecuta en Transformers y vLLM |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder para reconocimiento del habla. El encoder procesa el audio en ventanas de 35 segundos; la atencion cruzada genera las claves y valores a partir de la salida del encoder (`CohereCrossKV`), y el decoder avanza paso a paso con una cache de clave/valor (`CohereDecoderStep`). Las cabezas de temporizacion (`CohereTimingHeads`) se mantienen en fp32 sobre CPU para preservar la precision de las marcas de tiempo a nivel de palabra. El front-end incluye los filtros mel (`mel_filters.bin`), el tokenizer y el vocabulario CTC, heredados del modelo original.

En esta variante concreta, la innovacion tecnica es la cuantizacion a 8 bits mediante tablas de busqueda por bloques de 16 filas, aplicada al encoder, la atencion cruzada y el decoder, que reduce el peso a la mitad (de 4,1 GB a 2,1 GB) sin degradar de forma apreciable la calidad. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica del idioma hablado.
- Generacion de marcas de tiempo a nivel de palabra.
- Produccion de transcripciones literales (verbatim, tal como se habla) o limpias.
- Funcion de alineador forzado (forced aligner) para audio y transcripcion dados.
- Manejo de grabaciones largas (probado con ficheros de 1 a 15 minutos).
- Ejecucion local en la GPU de Macs con Apple Silicon mediante Core ML.
- No se menciona soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion local en macOS: la aplicacion Pipit descarga este build y transcribe audio en la GPU del Mac sin enviar datos a la nube, lo que resulta adecuado para material sensible.
- Subtitulado con marcas de tiempo: las cabezas de temporizacion en fp32 permiten generar subtitulos sincronizados a nivel de palabra, utiles en edicion de video o accesibilidad.
- Actas de reuniones y llamadas de resultados: el modelo mantiene o mejora el error en grabaciones largas (por ejemplo, una llamada de resultados en ingles con WER de 12,50 en 8 bits frente a 12,53 en el original).
- Investigacion multilingue: con 14 idiomas y deteccion automatica, sirve para construir corpus transcritos en arabe, japones, chino o vietnamita sin depender de servicios externos.
- Alineacion forzada de corpus: como alineador forzado, permite ajustar transcripciones existentes a su audio para generar datasets de entrenamiento o evaluacion.
- Prototipado en Swift: al estar empaquetado en Core ML con un JSON de configuracion (`cohere_v2.json`), se integra directamente en aplicaciones nativas de Apple sin infraestructura de servidor.
- Transcripcion verbatim para analisis linguistico: la opcion literal conserva muletillas y errores del hablante, util en estudios de habla o forense.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, %) en ingles, 990 clips de 8 conjuntos publicos. Menor es mejor.

| Conjunto | Original (fp32) | 8 bits | Diferencia |
|---|---:|---:|---:|
| AMI | 7,40 | 7,40 | 0,00 |
| GigaSpeech | 8,46 | 8,54 | +0,08 |
| LibriSpeech clean | 0,98 | 0,98 | 0,00 |
| LibriSpeech other | 1,50 | 1,50 | 0,00 |
| Monsoon (ingles indio) | 2,08 | 2,08 | 0,00 |
| SPGISpeech | 2,90 | 2,90 | 0,00 |
| URGENT 2024 (ruidoso) | 5,85 | 5,85 | 0,00 |
| VoxPopuli | 1,43 | 1,46 | +0,03 |
| Media | 3,825 | 3,839 | +0,014 |

Otros idiomas, 250 clips (FLEURS y clips de paridad de Cohere):

| Conjunto | Original | 8 bits |
|---|---:|---:|
| FLEURS aleman | 3,383 | 3,383 |
| FLEURS ingles | 4,074 | 4,074 |
| FLEURS frances | 6,452 | 6,592 |
| FLEURS japones (CER) | 2,597 | 2,597 |
| FLEURS chino (CER) | 7,013 | 7,013 |
| Clips de paridad de Cohere | 10,061 | 10,061 |

Grabaciones largas (11 ficheros de 1 a 15 minutos): error igual o menor que el original en los 11; por ejemplo, llamada de resultados en ingles 12,50 frente a 12,53, y japones 2,87 frente a 3,05. En total, 982 de 990 clips en ingles y 244 de 250 en otros idiomas producen exactamente los mismos tokens que el original.

## Requisitos de hardware

- VRAM/almacenamiento: 2,1 GB de pesos en 8 bits (frente a 4,1 GB en fp16).
- Hardware objetivo: GPU de Macs con Apple Silicon; las cabezas de temporizacion se ejecutan en CPU.
- GPU de consumo: si, en equipos Apple Silicon; no se indica compatibilidad con GPU NVIDIA.
- Despliegue: Core ML para esta variante; el modelo base se ejecuta en Transformers y vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (8 bits, Core ML) | 2B | 14 | Si, a nivel de palabra | Apache 2.0 | Core ML |
| Cohere Transcribe 2.0 (original) | 2B | 14 | Si | Apache 2.0 | safetensors |
| Cohere Transcribe 2.0 Nano | 450M | mismas funciones | Si | Apache 2.0 | no disponible |
| Cohere Transcribe 03-2026 (predecesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El WER en llamadas de resultados en ingles ronda el 12,5%, notablemente superior al de otros dominios; conviene revisar transcripciones de audio con ruido o solapamiento de hablantes.
- Solo se han publicado evaluaciones detalladas en ingles y en un conjunto reducido de otros idiomas; el rendimiento en arabe, griego, coreano, neerlandes, polaco, portugues o vietnamita no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion y de errores en nombres propios, cifras y terminos tecnicos, habitual en modelos ASR.
- Esta variante es una copia de terceros (FluidVoice) redistribuida por `neeeeser`; no es un artefacto oficial de Cohere. Conviene verificar los digests de `SHA256SUMS` antes de usarla.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` y atribuir el modelo como "Built by Cohere, quantized by FluidVoice".
- El build esta atado a Core ML y Apple Silicon; no es portable a otras plataformas sin reconvertir.
- No se dispone de informacion sobre sesgos demograficos o acentuales mas alla de los conjuntos evaluados.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/neeeeser/cohere-transcribe-2.0-coreml-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Build original de FluidVoice: https://huggingface.co/FluidVoice-Labs/cohere-transcribe-2.0-coreml-8bit
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Aplicacion Pipit: https://github.com/Neeeser/Pipit
- Cohere: https://cohere.com
- FluidVoice: https://fluidvoice.com
