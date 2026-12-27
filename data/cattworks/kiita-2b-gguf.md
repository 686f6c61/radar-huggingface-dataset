# cattworks/kiita-2b-gguf

## Resumen

Kiita 2B v1.7.0 es una cuantizacion GGUF de un modelo de reconocimiento automatico del habla (ASR) de 2,15 mil millones de parametros derivado de CohereLabs/cohere-transcribe-2.0 (Apache 2.0). Lo publica el usuario cattworks y esta disenado para transcripcion multilingue de alta precision con sesgo contextual (contextual biasing) sobre vocabulario personalizado y reconocimiento de entidades en 14 idiomas.

Su aportacion tecnica principal es un esquema de "zero drift": los pesos base cuantizados se mantienen sin modificar y se anade un adaptador LoRA de decoder en F16 sin fusionar, conmutado en tiempo de ejecucion mediante un mecanismo de compuerta (context-gated LoRA). Esto permite que, sin contexto, la salida sea bit a bit identica a la del modelo base, eliminando la deriva que suele introducir el ajuste fino.

Es relevante ahora porque combina un modelo acustico puro (sin LLM traductor externo) con una cabeza auxiliar CTC en la capa 24 para deteccion de entidades en una sola pasada, y porque el empaquetado GGUF esta preparado para ejecutarse en Apple Silicon Metal a velocidades de 14-21x RTFx, lo que lo hace apto para transcripcion en tiempo real en equipos de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico (encoder-decoder) con cabeza CTC auxiliar en capa 24 en variantes `rec_ctc`; adaptador LoRA de decoder (rango 32, alpha 64) con compuerta en tiempo de ejecucion |
| Parametros totales | 2.153.331.591 (2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS (LoRA del decoder y tensores de word-boundary `wb.*` conservados en precision alta; `wb.*` en F32) |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; origen safetensors BF16 (cattworks/kiita-2b) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de CohereLabs/cohere-transcribe-2.0, un modelo ASR acustico puro de 2,0B que no recurre a un LLM traductor externo ni a una pasada de correccion gramatical. Sobre esa base, Kiita incorpora un LoRA de decoder sin fusionar de 144 tensores (72 proyecciones lineales del decoder, rango 32, alpha 64, 6.029.312 parametros) que se activa en tiempo de ejecucion mediante compuertas `cohere_transcribe_v2.lora.*` cuando se proporciona contexto.

Las variantes `rec_ctc` anaden una cabeza CTC auxiliar en la capa 24 compuesta por RMSNorm(1280) + Linear(1280, 16385), entrenada sobre 36.568 clips multilingues, que permite deteccion de diccionario y decodificacion con precision verificada (`vp5`) en una sola pasada. Los 31 tensores de word-boundary (`wb.*`) se mantienen en F32 nativo para preservar las marcas de tiempo por palabra.

Los pesos base se han cuantizado con una calibracion imatrix y se conservan sin modificar; la verificacion reportada por el autor muestra 0,0 de diferencia maxima en logits sin contexto (`bit_eq = true`) en 10 de 10 sondas de idioma/modo sobre Apple Silicon Metal, con un delta de activacion de 3,15 al activar el prompt de contexto. No se documentan detalles del dataset de entrenamiento base (composicion, tokens, tecnicas de RLHF/DPO), por lo que se considera no disponible.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Sesgo contextual (contextual biasing) activable mediante diccionario: mejora el reconocimiento de entidades, nombres propios y terminos de dominio.
- Reconocimiento de entidades en una sola pasada mediante la cabeza CTC de la capa 24 (variantes `rec_ctc`).
- Marcas de tiempo por palabra preservadas (`wb.*` en F32).
- Modo de precision verificada (`strict` y `balanced`) con decodificacion `vp5` en CrispASR.
- Garantia de zero drift: sin contexto proporcionado, la salida coincide bit a bit con el modelo base.
- Modelo acustico puro: no incluye LLM traductor ni pasada de correccion gramatical externa.
- No dispone de capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tiempo real en escritorio: con 14,34-20,95x RTFx sobre Mac Mini M4 Metal, el modelo procesa audio en streaming mas rapido que tiempo real, apto para actas automaticas.
- Reconocimiento de entidades en atas de atencion al cliente (CRMs): usando el diccionario local (`vp5 strict`) se obtiene 90,77% de precision exacta de entidad y 94,78% de F1 de entidad sobre Voice Arena `Entity_ASR_Dataset`, adecuado para extraer nombres, productos y referencias.
- Subtitulado con marcas de tiempo: los tensores `wb.*` en F32 permiten generar subtitulos sincronizados por palabra sin postprocesado adicional.
- Dictado medico o legal con vocabulario especializado: el contextual biasing con terminologia del dominio reduce el B-WER de 23,47% a 5,47% segun las mediciones del autor.
- Transcripcion de contenido multilingue en plataformas de medios: soporte nativo de 14 idiomas con un solo modelo acustico, sin necesidad de un pipeline de traduccion aparte.
- Despliegue en equipos sin GPU dedicada: la variante IQ4_XS ocupa 1.142,1 MiB y se ejecuta por CPU/Metal en portatiles Apple, util para aplicaciones de escritorio con privacidad local.
- Deteccion de palabras clave y directorios telefonicos: la cabeza CTC `rec_ctc` permite hacer spotting de diccionario en una sola pasada sobre audio en streaming, sin necesidad de segmentacion previa.

## Benchmarks y rendimiento

Resultados reportados por el autor para `kiita-2b-v1.7.0-rec_ctc-Q5_K_M.gguf` en Mac Mini M4 Metal.

**CATT Multilingual Precision Gate (228 clips, mezcla limpia + livestream ruidoso):**

| Modo | WER | B-WER | U-WER | Entity P | Entity R | Entity F1 | Exact Match | Neg Traps | Silence Halluc | RTFx |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Contexto vacio (`v0` bit-exact) | 17,54% | 44,25% | 1,84% | 100,00% | 48,29% | 65,13% | 37,46% | 0/26 | 0/4 | 20,95x |
| Precision verificada (`strict`) | 10,26% | 24,89% | 1,67% | 100,00% | 73,79% | 84,92% | 71,79% | 0/26 | 0/4 | 14,34x |
| Precision verificada (`balanced`) | 9,75% | 23,51% | 1,67% | 100,00% | 75,50% | 86,04% | 73,50% | 0/26 | 0/4 | 14,39x |

**Voice Arena `Entity_ASR_Dataset` (931 clips, 5,92 horas, 7 acentos, `strict`):**

| Brazo | WER | U-WER | B-WER | Aligned P | Aligned R | Aligned F1 | Entity Exact Acc | Task Success Rate | RTFx |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Contexto vacio (`v0` bit-exact) | 10,54% | 5,74% | 23,47% | 100,00% | 54,16% | 70,26% | 56,84% | 10,85% | 26,32x |
| Diccionario local (`vp5` strict) | 3,61% | 2,91% | 5,47% | 99,94% | 90,14% | 94,78% | 90,77% | 69,39% | 18,79x |
| Diccionario de dominio (`vp5` strict) | 3,61% | 2,91% | 5,47% | 99,94% | 90,14% | 94,78% | 90,77% | 69,39% | 18,50x |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) por tratarse de un modelo especializado en ASR. Los datos anteriores son mediciones del propio autor con conjuntos propios o de terceros (Voice Arena) y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada segun variante GGUF (tamano de archivo, mas overhead de contexto):
  - `kiita-2b-v1.7.0-IQ4_XS.gguf`: 1.142,1 MiB (~1,12 GiB).
  - `kiita-2b-v1.7.0-rec_ctc-Q4_K_M.gguf`: 1.245,5 MiB (~1,22 GiB).
  - `kiita-2b-v1.7.0-Q5_K_M.gguf`: 1.458,6 MiB (~1,42 GiB).
  - `kiita-2b-v1.7.0-rec_ctc-Q5_K_M.gguf`: 1.498,7 MiB (~1,46 GiB).
- Cabe en GPU de consumo: si, la variante IQ4_XS y Q4_K_M caben en tarjetas con 4 GB o mas de VRAM (RTX 3050 6GB, RTX 4060, Apple M1/M2/M4 con memoria unificada).
- El autor ha validado el rendimiento sobre Apple Silicon Metal (Mac Mini M4); no se han publicado mediciones sobre NVIDIA/cuDNN.
- Opciones de despliegue: motor CrispASR (integrado con decodificacion `vp5` para las variantes `rec_ctc`); al ser GGUF, es compatible con llama.cpp en la medida en que soporte el operador de compuerta LoRA `cohere_transcribe_v2.lora.*` y el cabezal CTC.
- Latencia y throughput medidos: 14,34x RTFx (strict) y 20,95x RTFx (contexto vacio) en CATT; 18,79x RTFx con diccionario local en Voice Arena. No se reportan latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Kiita 2B v1.7.0 (este) | 2,15B | No disponible | 14 | Apache 2.0 | WER 3,61% (diccionario) / 10,54% (vacio) en Voice Arena `Entity_ASR_Dataset` | GGUF + safetensors en HF |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2,0B | No disponible | 14 | Apache 2.0 | Sin sesgo contextual; referencia bit-exact del autor | Safetensors en HF |
| cattworks/kiita-nano-gguf | ~450M | No disponible | No disponible | Apache 2.0 | No disponible | GGUF en HF |
| Whisper large-v3 | 1,55B | 30 s por ventana | ~99 | MIT | No comparable con la medicion del autor | OpenAI, safetensors/GGUF |

La comparativa se limita a los modelos enlazados por el autor y a Whisper large-v3 como referencia de categoria; no hay benchmarks cruzados independientes disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones de rendimiento han sido realizadas por el propio autor sobre conjuntos propios (CATT) y un conjunto de terceros (Voice Arena); no existe verificacion independiente publicada.
- El modelo tiene 0 descargas y 0 likes en el Hub, creado en diciembre de 2026; es un lanzamiento muy reciente y sin historial de uso en produccion.
- El modelo es acustico puro: no incorpora traduccion ni correccion gramatical, por lo que la calidad de la transcripcion depende enteramente del audio y del diccionario de contexto.
- El mecanismo de compuerta LoRA y la cabeza CTC pueden no estar soportados por todos los motores GGUF (por ejemplo, versiones de llama.cpp sin las extensiones `cohere_transcribe_v2.lora.*`); la adopcion de CrispASR como motor recomendado reduce la portabilidad.
- No hay informacion publicada sobre sesgos por acento, dialecto o genero, ni sobre tasas de alucinacion fuera de las pruebas de "Neg Traps" (0/26) y "Silence Halluc" (0/4) del conjunto CATT.
- La longitud de contexto del modelo no esta documentada.
- La deteccion de entidades en variantes `rec_ctc` requiere el diccionario en el prompt; sin el, la cobertura de entidades cae a 48-54% segun los datos del autor.
- Uso comercial permitido bajo Apache 2.0; se recomienda revisar `LICENSE` y `NOTICE` del repositorio para atribucion al modelo base de Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cattworks/kiita-2b-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante safetensors BF16 + adaptador + `rec_ctc`: https://huggingface.co/cattworks/kiita-2b
- Modelo ligero 450M companero: https://huggingface.co/cattworks/kiita-nano-gguf
