# cattworks/kiita-nano-gguf

## Resumen

Kiita Nano GGUF (`cattworks/kiita-nano-gguf`) es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Kiita Nano v1.4.1, desarrollado por cattworks y derivado de `CohereLabs/cohere-transcribe-2.0-nano`. Se trata de un modelo de transcripcion de voz multilingue de aproximadamente 454 millones de parametros, disenado para inferencia nativa en C++ mediante CrispASR y `ggml`, con soporte para Apple Metal, Vulkan (NVIDIA, AMD, Intel) y CPU AVX2.

Su relevancia principal reside en el consumo de memoria extremadamente bajo (menos de 500 MiB en escritorio) combinado con una capacidad de "spotting" contextual de mas de 10.000 terminos en una sola pasada, con latencias de entre 1,8 y 6,8 ms mediante una cabeza CTC embebida en la capa 12. Ademas, conserva marcas de tiempo de palabras a 80 ms gracias a una cabeza de alineamiento CTC en la capa 8. No es un modelo basado en LLM (etiqueta `no-llm`), sino un encoder-decoder ASR especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR derivada de Cohere Transcribe 2.0 Nano, con cabezas CTC embebidas (capa 8 para timestamps, capa 12 para spotting) |
| Parametros totales | 454.078.341 (~454 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; el runtime recomienda chunks de 12-15 s) |
| Tipos de cuantizacion | Q4_K, Q8_0, IQ4_XS (combinaciones encoder/decoder) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

Variantes GGUF disponibles:

| Fichero | Tamano | Receta | Cabezas embebidas |
|---|---:|---|---|
| `kiita-nano-v1.4.1-q4k_enc_q8_dec-rec_ctc.gguf` (recomendado) | 305,6 MiB | Q4_K enc · Q8_0 dec | CTC capa 8 (80 ms) + `rec_ctc` capa 12 (spotter 10k) |
| `kiita-nano-v1.4.1-q4k_enc_q8_dec.gguf` | 293,2 MiB | Q4_K enc · Q8_0 dec | CTC capa 8 (80 ms) |
| `kiita-nano-v1.4.1-iq4xs_enc_q8_dec.gguf` | 282,6 MiB | IQ4_XS enc · Q8_0 dec | CTC capa 8 (80 ms) |
| `kiita-nano-v1.4.1-q4k_all.gguf` | 252,8 MiB | Q4_K enc + dec | CTC capa 8 (80 ms) |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada del ASR `CohereLabs/cohere-transcribe-2.0-nano`, con una arquitectura encoder-decoder de tipo transformer orientada a transcripcion de voz. Sobre esa base, cattworks anade dos cabezas CTC especializadas: una en la capa 8 para alineamiento temporal (marcas de palabra a 80 ms, vocabulario de 14.965 clases) y otra en la capa 12 (`RecognitionCtcHead`, 16.385 clases SentencePiece completas en Q8_0) que habilita el spotting de diccionario en una sola pasada.

La cuantizacion se aplica de forma diferenciada: el encoder se cuantiza a Q4_K o IQ4_XS y el decoder a Q8_0 para preservar calidad en la generacion, mientras que las cabezas CTC se mantienen en Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el mecanismo de biasing contextual via CTC spotting (denominado `ctc-spotting` y `contextual-biasing`), que permite inyectar diccionarios personalizados de mas de 10.000 terminos sin necesidad de reentrenar ni de prompts extensos.

## Capacidades

- Transcripcion automatica del habla multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Spotting contextual de diccionario personalizado en una sola pasada con mas de 10.000 terminos, con latencias de 1,8 a 6,8 ms.
- Marcas de tiempo a nivel de palabra con resolucion de 80 ms mediante la cabeza CTC de la capa 8.
- Biasing estatico mediante prompts con etiquetas de contexto (hasta 60 terminos) como alternativa al spotter.
- Ejecucion nativa en C++ con `ggml` sobre Apple Metal, Vulkan (NVIDIA, AMD, Intel) y CPU AVX2.
- Identidad de transcripcion del 100 % verificada entre backends (Vulkan NVIDIA, Vulkan AMD iGPU y CPU AVX2 en Windows).
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (no es un LLM).
- Sin capacidades de vision ni audio mas alla de la transcripcion de voz.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el modelo procesa audio en chunks de 12-15 s a 51x-57x tiempo real en GPU de escritorio, lo que permite transcripcion casi instantanea con marcas de tiempo de 80 ms utiles para alineacion de subtitulos y actas.
- Subtitulado y generacion de transcripciones con timestamps: la cabeza CTC de la capa 8 conserva marcas de palabra a 80 ms, adecuada para sincronizar subtitulos en video o para indexacion temporal de contenido audiovisual.
- Reconocimiento de entidades y terminologia tecnica en dominios especializados: el spotter de 10.000 terminos permite sesgar la transcripcion hacia vocabulario medico, legal, farmaceutico o de producto sin reentrenamiento, reduciendo el B-WER de 50,22 % (sin biasing) a 24,22 % y elevando el Entity F1 de 59,79 % a 82,55 %.
- Asistentes de voz en dispositivos con recursos limitados: el footprint de 468,7 MiB en Apple M4 y 501 MiB de VRAM en RTX 3060 Ti lo hace viable en portatiles, mini-PC y sistemas embebidos con GPU integrada (AMD Radeon iGPU a 17x tiempo real).
- Pipelines de transcripcion en servidor con CPU: en Windows x64 con AVX2 y 8 hilos mantiene 17x tiempo real con un pico de 716 MiB, lo que permite desplegar transcripcion multilingue sin GPU dedicada.
- Dictado y entrada de voz en aplicaciones de escritorio: la variante `q4k_all` con 394 MiB de pico en Metal y 252,8 MiB en disco es adecuada para integrarse en aplicaciones nativas C++ con requisitos estrictos de memoria.
- Analisis de llamadas de atencion al cliente con vocabulario de productos: el spotter permite detectar nombres de producto, referencias o codigos postales en la transcripcion con Exact-Form del 70,74 %, util para extraccion posterior y control de calidad.

## Benchmarks y rendimiento

Resultados verificados en CATT 114x2 con spotting de 10.000 terminos (`kiita-nano-v1.4.1-q4k_enc_q8_dec-rec_ctc.gguf`, Apple M4 Metal):

| Estrategia | WER | U-WER | B-WER | Entity F1 | Exact-Form | Neg-Trap FPR | SilH | Spot p50 | Total p50 (RTFx) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Empty greedy (sin biasing) | 20,10 % | 2,96 % | 50,22 % | 59,79 % | 30,74 % | 0,0 % | 0,0 % | — | 95,3 ms (60,7x) |
| Prompt estatico top-60 (`space_60`) | 12,20 % | 3,97 % | 26,67 % | 79,34 % | 66,32 % | 0,0 % | 0,0 % | — | 118,2 ms (44,3x) |
| C++ Spotter (deck CATT completo) | 10,59 % | 2,83 % | 24,22 % | 82,55 % | 70,74 % | 7,7 % | 0,0 % | 1,25 ms | 116,0 ms (50,1x) |
| C++ Spotter 10k Tier-3 (0 starred) | 11,99 % | 3,00 % | 27,79 % | 79,48 % | 67,21 % | 0,0 % | 0,0 % | 1,78 ms | 104,5 ms (56,6x) |

Comparativa entre variantes de cuantizacion (CATT 114x2, Apple M4 Metal):

| Variante | Tamano | Pico Metal 8 s | Empty WER | Prompted `space_60` WER | B-WER | Entity F1 | Exact-Form | FPR / SilH |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `q4k_enc_q8_dec-rec_ctc` (+spotter 10k) | 305,6 MiB | 468,7 MiB | 20,10 % | 12,20 % / 10,59 % spot | 26,67 % / 24,22 % | 79,34 % / 82,55 % | 66,32 % / 70,74 % | 0,0 % / 0,0 % |
| `q4k_enc_q8_dec` | 293,2 MiB | 434,1 MiB | 20,18 % | 12,10 % | 26,37 % | 79,58 % | 66,62 % | 0,0 % / 0,0 % |
| `iq4xs_enc_q8_dec` | 282,6 MiB | 423,9 MiB | 19,53 % | 12,55 % | 27,34 % | 78,95 % | 66,03 % | 0,0 % / 0,0 % |
| `q4k_all` | 252,8 MiB | 394,0 MiB | 20,15 % | 12,77 % | 27,56 % | 78,50 % | 65,74 % | 0,0 % / 0,0 % |

Velocidad y footprint multiplataforma (`q4k_enc_q8_dec-rec_ctc.gguf`, 10.022 terminos Tier-3):

| Hardware / Backend | Transcribe 8 s (RTFx) | Spotter 10k 8 s | Transcribe 25 s (RTFx) | Spotter 10k 25 s | Memoria pico (8 s / 25 s) |
|---|---:|---:|---:|---:|---:|
| Apple M4 (Metal, CLI nativa) | 140 ms (56,8x) | 2,52 ms | 410 ms (60,4x) | 6,81 ms | 468,7 / 490,1 MiB (phys_footprint) |
| NVIDIA RTX 3060 Ti (Vulkan) | 155 ms (51,6x) | 5,40 ms | 477 ms (52,4x) | 14,74 ms | 501,0 / 622,0 MiB (delta VRAM) |
| AMD Radeon iGPU (Vulkan UMA) | 459 ms (17,4x) | 4,21 ms | 1636 ms (15,3x) | 11,57 ms | 448,1 / 517,3 MiB (peak WS) |
| Windows x64 CPU (AVX2, 8 hilos) | 466 ms (17,2x) | 4,98 ms | 1426 ms (17,5x) | 13,81 ms | 716,4 / 716,4 MiB (peak WS) |

## Requisitos de hardware

- VRAM estimada para inferencia: 394-501 MiB en las variantes mas ligeras (8 s de audio); hasta 622 MiB en RTX 3060 Ti Vulkan con 25 s de audio y spotter de 10k terminos.
- GPU recomendadas: Apple M4 (Metal, 56,8x tiempo real), NVIDIA RTX 3060 Ti (Vulkan, 51,6x), AMD Radeon iGPU (Vulkan UMA, 17,4x).
- Cabe en cualquier GPU consumer moderna con al menos 1 GiB de VRAM disponible, incluidas iGPU AMD; tambien funciona en CPU x64 AVX2 con 8 hilos (17x tiempo real) y en Apple Silicon.
- Opciones de despliegue: CrispASR (`kiita_cohere_v2`) como runtime nativo C++ sobre `ggml` con backends Metal, Vulkan y AVX2. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI, dado que no es un LLM.
- Latencia y throughput estimados: 140 ms para 8 s de audio en M4 (56,8x), 155 ms en RTX 3060 Ti (51,6x), 459 ms en Radeon iGPU (17,4x) y 466 ms en CPU AVX2 (17,2x). El spotter de 10k terminos anade 2,5-5,4 ms en GPU y 5 ms en CPU.
- Configuracion de bajo consumo: variables de entorno recomendadas (`CRISPASR_COHERE_V2_KSTEP=0`, `KSTEP_PIPE=0`, `BATCH=1`, `CROSS_F16=1`, `CHUNK_SECONDS=15`, `ENC_FLASH=1` en Metal) eliminan 141 MiB de overhead de buckets cacheados sin cambiar la transcripcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kiita Nano GGUF (este) | ~454 M | chunks de 12-15 s recomendados | 14 | Apache 2.0 | GGUF (ggml) | Spotter 10k terminos, timestamps 80 ms, <500 MiB |
| Cohere Transcribe 2.0 Nano (modelo base) | no disponible | no disponible | no disponible | no disponible | safetensors (presumible) | Modelo original del que deriva; sin cuantizar |
| Kiita Nano v1.4.1 (original, `cattworks/kiita-nano`) | ~454 M | no disponible | 14 | Apache 2.0 | safetensors (presumible) | Pesos sin cuantizar; el GGUF es su version cuantizada |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa frente a alternativas como Whisper, Parakeet o Canary.

## Limitaciones y advertencias

- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad; la model card reporta SilH del 0,0 % en las pruebas, pero no se detallan condiciones adversas.
- El spotter completo presenta un 7,7 % de falsos positivos en trampas negativas (Neg-Trap FPR); el tier de 10k sin terminos destacados reduce ese FPR a 0,0 % a costa de un WER ligeramente mayor (11,99 % frente a 10,59 %).
- La cabeza de timestamps a 10 ms (`wb.*`) se omite en estos ficheros GGUF para reducir el footprint; solo se conservan marcas a 80 ms.
- El rendimiento en CPU AVX2 es aproximadamente 3 veces mas lento que en GPU (17x frente a 51x-57x tiempo real).
- El chunking recomendado de 12-15 s limita la transcripcion de audio largo a procesamiento por segmentos, con posible perdida de contexto entre chunks.
- El modelo no es un LLM: no soporta razonamiento, tool calling ni generacion de texto libre; su unica funcion es ASR.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Cohere Transcribe 2.0 Nano y conviene verificar las condiciones de la licencia del modelo base antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo reciente y sin validacion externa amplia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/cattworks/kiita-nano-gguf
- Modelo base Kiita Nano v1.4.1: https://huggingface.co/cattworks/kiita-nano
- Modelo original Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
