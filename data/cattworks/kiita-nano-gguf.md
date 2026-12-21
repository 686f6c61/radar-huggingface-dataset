# cattworks/kiita-nano-gguf

## Resumen

Kiita Nano GGUF (`cattworks/kiita-nano-gguf`) es la distribucion cuantizada en formato GGUF de Kiita Nano v1.7.0, un modelo de reconocimiento automatico del habla (ASR) multilingue de unos 459,6 millones de parametros desarrollado por cattworks. Se construye sobre los pesos base de `CohereLabs/cohere-transcribe-2.0-nano` (arquitectura Cohere Transcribe 2, tipo encoder-decoder) e incorpora adaptadores LoRA de decodificador y un modulo CTC de "spotting" contextual para sesgar el reconocimiento hacia diccionarios y entidades personalizadas.

Su relevancia radica en que resuelve un problema practico del ASR contextual: sesgar la transcripcion hacia vocabulario propio (nombres, terminos tecnicos, jerga) sin degradar el rendimiento en audio no sesgado. La version 1.7.0 introduce un mecanismo de LoRA con puerta por contexto que, cuando no se aporta contexto, se bypassa estructuralmente, logrando identidad bit a bit con los pesos upstream en los 14 idiomas soportados. Ademas, el modelo esta disenado para inferencia nativa en C++ mediante CrispASR/ggml (Metal, Vulkan, CPU AVX2), sin necesidad de un LLM externo, con un peso de unos 350,2 MiB en la cuantizacion Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Cohere Transcribe 2 (base `cohere-transcribe-2.0-nano`), con LoRA de decodificador y modulo CTC (`rec_ctc`) |
| Parametros totales | 459.557.767 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix; cuantizacion de referencia Q5_K_M (tamano ~350,2 MiB); factores LoRA en F16 sin fusionar; `rec_ctc` opcional en Q8_0 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml); el modelo base tambien en safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder derivado de `CohereLabs/cohere-transcribe-2.0-nano`. La distribucion GGUF conserva los 915 tensores base sin modificar (SHA-256 identicos a la version upstream `v0-R2`), junto con 88 tensores de factores LoRA de decodificador en F16 sin fusionar (error relativo de Frobenius de 0,0178%) y un modulo `rec_ctc` v3 en la capa 18 para reconocimiento de entidades por CTC.

La innovacion principal de la version 1.7.0 es el "context-gated LoRA": cuando la etiqueta de contexto de inicio no contiene tokens de contexto, el LoRA se bypassa de forma estructural, lo que produce identidad bit a bit en los logits crudos respecto al modelo upstream en los 14 idiomas. En decodificacion verificada `vp5`, la primera pasada opera sin LoRA y la puntuacion de candidatos activa el LoRA, lo que mantiene la precision del sesgado contextual. La rama de pesos fusionados (`v7-optq-merged`) emplea un adaptador de 36 lineas, entrenado con KL dual-mode de 4 celdas, 5.512 anclas espontaneas de `espnet/yodas2` (CC-BY-4.0) en 14 idiomas, regularizacion K-FAC en fp64 y fusion OPTQ en BF16 con Hessiano amortiguado por Cholesky (err_ratio 0,5096). No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Sesgado contextual (contextual biasing) mediante diccionario personalizado y reconocimiento de entidades con CTC spotting.
- Dos modos de decodificacion: `verbatim` y `clean`, con preservacion de la diferencia entre ambos.
- Deteccion de idioma automatica (`language=auto`).
- Inferencia nativa en C++ con CrispASR/ggml sobre Metal (Apple), Vulkan (NVIDIA/AMD/Intel) y CPU AVX2.
- Funcionamiento sin LLM externo (etiqueta `no-llm`).
- Decodificacion verificada `vp5` con LoRA activado solo en la puntuacion de candidatos.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision ni tool calling: es exclusivamente un modelo de transcripcion de voz.

## Casos de uso

- Transcripcion de reuniones y llamadas con vocabulario propio: el modelo permite aportar un diccionario de nombres de personas, productos y terminos internos para que el sesgado contextual aumente la exactitud de entidades (en Voice Arena Entity ASR alcanza 90,47% de exactitud de entidades en modo strict) sin degradar el WER en audio no sesgado.
- Subtitulado y transcripcion de contenido multimedia en 14 idiomas: con deteccion automatica de idioma y modos `verbatim`/`clean`, es adecuado para generar subtitulos que respeten muletillas o que las eliminen segun el caso.
- Atencion al cliente y centros de contacto: la transcripcion de llamadas con sesgado hacia nombres de clientes y productos mejora la precision de entidades en entornos donde los terminos son conocidos de antemano.
- Documentacion clinica o legal dictada: el sesgado contextual permite reconocer terminologia especializada y nombres propios que un ASR generico tiende a confundir.
- Despliegue en dispositivos de borde: con unos 350,2 MiB en Q5_K_M y soporte Metal/Vulkan/CPU AVX2, cabe en portatiles y equipos sin GPU dedicada para transcripcion local sin conexion.
- Pipelines de analitica de audio a gran escala: la inferencia nativa en C++ con CrispASR facilita el procesamiento por lotes de horas de audio con latencia controlada (el modelo reporta 85,5x en MonsoonASR en-IN y 37,0x en Earnings-21 sobre Apple M4).
- Accesibilidad y transcripcion en tiempo real: el tamano reducido y la ausencia de dependencia de un LLM permiten integrarlo en aplicaciones de escritorio o moviles para dictado y transcripcion en directo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron sobre el GGUF Q5_K_M de 350,2 MiB con CrispASR (`kiita-vp5`) en RTX 3060 Ti (Vulkan) o Apple M4 (Metal), segun se indica.

| Benchmark y ambito | Metrica | Upstream `v0-R2` | Kiita `v1.6.0` | Kiita `v1.7.0` (vp5 strict) | Kiita `v1.7.0` (vp5 balanced) |
|---|---|---|---|---|---|
| FLEURS 14 idiomas sin prompt (420 clips x 4 celdas, M4) | Drift vs `v0-R2` (dWER) | 0,00% (5,72% macro) | 0,80-0,89% dWER | 0,000% (1.680/1.680 bit a bit) | 0,000% (1.680/1.680 bit a bit) |
| MonsoonASR `en-IN` (2.102 clips, 5,62 h, M4) | OpenASR v1.18 / WN | 2,84% / 3,63% | 2,95% / 3,74% | 2,84% / 3,63% (85,5x) | 2,84% (identico en vacio) |
| MonsoonASR `pt-BR` (513 clips, 1,00 h) | VA-WER / CER | 12,37% / 6,72% | 13,15% / 7,40% (+0,78 pp) | 12,37% / 6,72% (-0,78 pp) | 12,37% / 6,72% |
| Voice Arena Entity ASR (931 clips, 7 acentos, 3.619 entidades) | EntAcc / TSR / WER | 53,6% / 9,8% / 11,73% | 90,61% / 68,53% (strict) | 90,47% / 68,42% / 4,35% | 91,52% / 70,78% / 4,12% |
| Contextual Earnings-22 (772 clips, 3,22 h) | WER / B-WER / F1 | 11,80% / 40,25% / 70,7% | 10,75% / 23,09% (strict) | 10,44% / 22,96% / 84,8% | 10,32% / 21,48% / 85,9% |
| Earnings-21 `eval10` (11 llamadas, 10,32 h, M4) | WER / B-WER / F1 | 6,67% / 17,08% / 85,0% | 7,09% / 11,39% / 89,2% | 6,57% / 11,19% / 89,3% (37,0x) | No disponible |
| LibriSpeech `test-other` (2.939 utts, N=1000) | WER / B-WER (precision) | 3,73% / 15,82% | 3,23% / 11,44% (99,96% P, 2 FP) | 3,25% / 11,46% | No disponible |

## Requisitos de hardware

- VRAM estimada: unos 350,2 MiB para la cuantizacion Q5_K_M de referencia, mas el overhead de runtime de CrispASR/ggml; el repositorio completo ocupa 5,7 GB.
- GPU recomendadas: el modelo se ha validado en RTX 3060 Ti (Vulkan) y Apple M4 (Metal); al ser un modelo de ~460M de parametros, no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU con soporte Vulkan (NVIDIA, AMD, Intel) o en equipos Apple con Metal; tambien en CPU con AVX2.
- Opciones de despliegue: CrispASR (`kiita-vp5`) sobre ggml con backends Metal, Vulkan y CPU AVX2; los pesos GGUF tambien son compatibles con el ecosistema ggml/llama.cpp, aunque la model card no documenta un flujo de despliegue concreto fuera de CrispASR.
- Latencia y throughput: en la model card se reportan factores de 85,5x (MonsoonASR en-IN) y 37,0x (Earnings-21) en Apple M4; el LoRA del scorer en modo verificado anade un +2,42% de latencia en Metal M4. No se detallan cifras absolutas de latencia ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiita Nano GGUF v1.7.0 | 459,6M | No disponible | ASR multilingue con sesgado contextual y CTC spotting | Apache-2.0 | GGUF en Hugging Face |
| Cohere Transcribe 2.0 Nano (`CohereLabs/cohere-transcribe-2.0-nano`) | No disponible | No disponible | ASR multilingue base sobre el que se construye Kiita | No disponible | Hugging Face |
| Kiita Nano v1.7.0 (safetensors, rama `v7-optq-merged`) | 459,6M | No disponible | Misma familia, pesos fusionados para `transformers` | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de otros modelos ASR comparables en la informacion proporcionada, por lo que la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- Es un modelo exclusivamente de transcripcion de voz: no genera texto libre, no razona, no escribe codigo y no soporta tool calling ni vision.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar cargas de audio largas.
- El sesgado contextual mejora la exactitud de entidades, pero la model card reporta falsos positivos ocasionales (1 FP en el modo balanced de Contextual Earnings-22); en produccion conviene validar el diccionario y medir el impacto en el WER.
- Los benchmarks reportados se han medido sobre una cuantizacion concreta (Q5_K_M) y con CrispASR; el rendimiento puede variar con otros backends, cuantizaciones o runtimes.
- La rama de pesos fusionados (`v7-optq-merged`) presenta un pequeno drift en contexto vacio (MonsoonASR pt-BR +0,11 pp tras la mejora del 84%), por lo que para maxima fidelidad con el modelo upstream conviene usar la variante GGUF con LoRA con puerta por contexto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se construye sobre pesos de CohereLabs cuyo termino de licencia no se detalla en la informacion disponible; conviene verificar la licencia del modelo base antes de distribuirlo en produccion.
- El modelo esta orientado a 14 idiomas; no se documenta soporte para otros idiomas fuera de esa lista.
- Como todo sistema ASR, puede alucinar o transcribir incorrectamente audio con ruido, acentos no representados o solapamiento de hablantes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/cattworks/kiita-nano-gguf
- Modelo base Kiita Nano v1.7.0: https://huggingface.co/cattworks/kiita-nano
- Modelo upstream Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio CrispASR (rama `kiita-vp5`): https://github.com/cattworks-studio/CrispASR/tree/kiita-vp5
