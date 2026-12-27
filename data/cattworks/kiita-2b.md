# cattworks/kiita-2b

## Resumen

Kiita 2B v1.7.0 es un modelo de reconocimiento automático del habla (ASR) multilingüe de 2.000 millones de parámetros, publicado por cattworks como un ajuste fino (finetune) de `CohereLabs/cohere-transcribe-2.0`. Se distribuye en formato Transformers con pesos safetensors, licencia Apache 2.0 y soporte para 14 idiomas, entre ellos el español.

Su rasgo diferencial es que no es un modelo basado en LLM ("no-llm"): es un sistema puramente acústico con un encoder FastConformer de 48 capas congelado al que se le ha añadido un adaptador LoRA de decodificador (rank 32, alpha 64, 6.029.312 parámetros) fusionado en el checkpoint raíz, más una cabeza CTC de reconocimiento (`rec_ctc`, 40 MiB) entrenada sobre 36.568 clips. El objetivo es mejorar la precisión en transcripción contextual, es decir, el reconocimiento de entidades y vocabulario propio (nombres, términos técnicos, diccionarios personalizados) sin degradar el resto de la transcripción.

La relevancia práctica radica en sus resultados verificados de sesgo contextual: en el conjunto Voice Arena `Entity_ASR_Dataset` (931 clips, 5,92 h) reduce el WER del 10,54 % al 3,61 % y el B-WER del 23,47 % al 5,47 %, con una precisión de entidad del 90,77 % y una tasa de éxito de tarea del 69,39 %. Existen además pesos GGUF listos para ejecutar en CrispASR (`Q5_K_M` + `rec_ctc`: 1498,7 MiB) orientados a equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer de 48 capas congelado + puente proyector + decoder con cross-attention (K/V congeladas) + LoRA de decodificador fusionada (72 lineales, rank 32, alpha 64) + cabeza CTC `RecognitionCtcHead` v3 (RMSNorm(1280) + Linear(1280, 16385)) |
| Parametros totales | 2,0 B (según la model card); LoRA del decodificador: 6.029.312; cabeza `rec_ctc`: 40,0 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos nativos en BF16 (1744), F32 (33), I64 (48); GGUF CrospASR con flagship `Q5_K_M` + `rec_ctc` (1498,7 MiB) y LoRA F16 embebida |
| Idiomas soportados | 14: árabe (ar), alemán (de), griego (el), inglés (en), español (es), francés (fr), italiano (it), japonés (ja), coreano (ko), neerlandés (nl), polaco (pl), portugués (pt), vietnamita (vi), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint raíz), adaptador separado en `adapter/` (11,5 MiB), GGUF (repositorio `cattworks/kiita-2b-gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0` y mantiene congelado al 100 % el encoder FastConformer de 48 capas, el proyector puente, las proyecciones K/V de cross-attention y las cabezas de alineamiento y detección de límites de palabra. Sobre esa base se entrenó un LoRA de decodificador ("Context-LoRA", versión v7, rank 32, alpha 64, 6.029.312 parámetros) que abarca 72 capas lineales y excluye explícitamente `encoder_attn.{k,v}_proj`; este LoRA se fusionó (OPTQ-merge, Track-B) en el `model.safetensors` raíz. Se ofrece además un adaptador independiente en `adapter/` para inferencia con "context-gating" y deriva cero verificada bit a bit.

La cabeza `rec_ctc/` es un `RecognitionCtcHead` v3 (RMSNorm de 1280 dimensiones más una lineal de 1280 a 16.385) a nivel de capa 24, con el vocabulario completo AED multilingüe, entrenada sobre 36.568 clips. Los conjuntos de datos declarados para el ajuste son `google/fleurs`, `openslr/librispeech_asr`, `edinburghcstr/ami`, `facebook/voxpopuli` y `espnet/yodas2`; la model card no detalla el número total de tokens de audio ni si hubo etapas de RLHF/DPO (en un modelo ASR acústico no es esperable). La innovación técnica principal es el sesgo contextual (*contextual-biasing*) con diccionario personalizado aplicado a nivel de decodificador, combinado con la cabeza CTC para una precisión alta de entidades.

## Capacidades

- Transcripción de voz a texto multilingüe automática en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Sesgo contextual y diccionario personalizado: refuerza el reconocimiento de nombres propios, entidades y vocabulario técnico específico del dominio sin requerir reentrenamiento del encoder.
- Decodificación con detector de límites de palabra y cabezas de alineamiento para segmentación a nivel de palabra.
- Modo "context-gated" con adaptador separado que permite inferencia sin deriva sobre los pesos congelados.
- No es un LLM: no realiza generación de texto libre, razonamiento simbólico, código, matemáticas, visión ni tool calling.
- No se declaran capacidades de agentes ni de razonamiento multi-paso.
- No se declaran modos especiales de "thinking" ni funciones de audio aparte de la transcripción.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con la librería `transformers` (pipeline `automatic-speech-recognition`).

## Casos de uso

- Transcripción de reuniones corporativas: el modelo procesa audio de reuniones (como las de AMI, presente en su dataset) y, gracias al sesgo contextual, transcribe correctamente nombres de participantes, productos y siglas internas que un ASR genérico suele fallar.
- Atención al cliente con sustitución o complemento de ASR tradicional: en llamadas con términos de contrato y códigos de producto, la reducción del B-WER de 23,47 % a 5,47 % observada en el conjunto de entidades reduce la necesidad de corrección manual posterior.
- Dictado clínico o técnico con diccionario personalizado: alimentando el diccionario con terminología médica o de ingeniería, la cabeza CTC y el LoRA contextual elevan la precisión de entidades (100 % de Entity Precision declarada en la prueba *CATT Multilingual Precision Gate*).
- Subtitulado y transcripción de contenido audiovisual multilingüe: los 14 idiomas soportados permiten un único modelo en pipelines de subtitulado para plataformas con catálogo internacional, evitando mantener un modelo por idioma.
- Telefonía y contact center analítica: la tasa de éxito de tarea del 69,39 % en el conjunto `Entity_ASR_Dataset` lo hace apto para extracción automática de entidades en grabaciones de servicio al cliente sobre voz telefónica.
- Despliegue en equipos de consumo o *edge*: los GGUF CrispASR `Q5_K_M` + `rec_ctc` (1498,7 MiB) permiten ejecución local en un Mac Mini M4 (Metal), útil para transcripción on-premise en un portátil o mini-pc sin GPU dedicada.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones en archivos con vocabulario específico (entidades) para indexación posterior y búsqueda de texto completo.
- Pipeline de evaluación de calidad de voz y sesgos de entidad: por su salida de B-WER y Entity Precision, sirve como modelo de referencia para medir cuánto mejora un diccionario frente a una línea base.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre los GGUF `kiita-2b-v1.7.0-rec_ctc-Q5_K_M.gguf` en Mac Mini M4 (Metal). Se comparan la línea base (*baseline*, sin contextual) y la variante Kiita v1.7.0:

| Benchmark | Metrica | Baseline | Kiita v1.7.0 strict | Kiita v1.7.0 balanced |
|---|---|---|---|---|
| CATT Multilingual Precision Gate (228 clips) | WER | 17,54 % | 10,26 % | 9,75 % |
| CATT Multilingual Precision Gate | B-WER | 44,25 % | 24,89 % | no disponible |
| CATT Multilingual Precision Gate | Entity Precision | no disponible | 100,00 % | 100,00 % |
| CATT Multilingual Precision Gate | F1 | no disponible | 84,92 % | 86,04 % |
| CATT Multilingual Precision Gate | Negative traps | no disponible | 0/26 | no disponible |
| CATT Multilingual Precision Gate | Silence hallucinations | no disponible | 0/4 | no disponible |
| Voice Arena Entity_ASR_Dataset (931 clips, 5,92 h) | WER | 10,54 % | 3,61 % | no disponible |
| Voice Arena Entity_ASR_Dataset | B-WER | 23,47 % | 5,47 % | no disponible |
| Voice Arena Entity_ASR_Dataset | Entity Exact Acc | 56,84 % | 90,77 % | no disponible |
| Voice Arena Entity_ASR_Dataset | Task Success Rate | 10,85 % | 69,39 % (99,94 % precisión) | no disponible |

No se han publicado resultados de benchmarks estándar (FLEURS, LibriSpeech, Common Voice) en la model card, ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no declara el tamaño de los pesos de inferencia y el recuento de parámetros no está verificado. Como referencia orientativa, un checkpoint de ~2 B parámetros en BF16 ocupa ~4 GB y en GGUF `Q5_K_M` los pesos de ejecución declarados son 1498,7 MiB (incluyendo `rec_ctc`). No debe inferirse VRAM exacta a partir del recuento de parámetros.
- GPU recomendadas: no disponibles; la única ejecución documentada es Mac Mini M4 con Metal mediante CrispASR GGUF.
- ¿Cabe en GPU de consumo? Con los GGUF declarados (~1,5 GiB), es plausible en GPUs de consumo de 4-8 GB o en Apple Silicon siempre que el runtime soporte CrispASR GGUF; no hay medición oficial de VRAM por GPU.
- Opciones de despliegue: Transformers (`automatic-speech-recognition`) con el checkpoint safetensors, el adaptador separado en `adapter/`, y GGUF mediante CrispASR (repositorio `cattworks/kiita-2b-gguf`). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo (no es un LLM y el formato safetensors es de decoder ASR).
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia, solo la referencia de plataforma (Mac Mini M4, Metal).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Kiita 2B v1.7.0 (`cattworks/kiita-2b`) | 2,0 B (declarados; no verificados) | No disponible | 14 | Apache 2.0 | WER 3,61 % en Entity_ASR_Dataset; F1 84,92 % | Hugging Face + GGUF CrispASR |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | No disponible | Apache 2.0 | No disponible | Hugging Face (modelo base) |
| Whisper (familia OpenAI, ASR multilingüe) | No disponible en la fuente | No disponible | ~99 idiomas (referencia externa, no en la fuente) | MIT (referencia externa) | No disponible en la fuente | Hugging Face / múltiples runtimes |
| Wav2Vec2 / HuBERT (ASR acústico) | No disponible en la fuente | No disponible | No disponible | MIT (referencia externa) | No disponible en la fuente | Hugging Face |

No hay datos comparativos publicados por el autor; la tabla recoge únicamente lo declarado en la ficha y el modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos; al tratarse de un ASR entrenado sobre FLEURS, LibriSpeech, AMI, VoxPopuli y YODAS2, es esperable un rendimiento desigual según acento, género y calidad de canal, aunque no hay medición oficial.
- Riesgo de alucinación: el autor reporta 0/4 de alucinaciones en silencio y 0/26 en trampas negativas en su propia prueba de 228 clips, pero el alcance es limitado y no garantiza comportamiento sin alucinaciones en otros dominios o audios ruidosos.
- Diferencia notoria entre modos `strict` y `balanced` (F1 84,92 % frente a 86,04 %, WER 10,26 % frente a 9,75 %): conviene fijar el modo en producción y evaluar el coste de falsos positivos en entidades.
- Los benchmarks publicados (CATT Multilingual Precision Gate, Voice Arena Entity_ASR_Dataset) son conjuntos propios del autor y no conjuntos estándar; no son directamente comparables con FLEURS o LibriSpeech.
- La cifra de 2 B parámetros no está verificada por el recuento automático de parámetros; el tamaño de repo es de 8,7 GB, que incluye múltiples artefactos (checkpoint, adaptador, `rec_ctc`, GGUF), no solo pesos de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `CohereLabs/cohere-transcribe-2.0` impone sus propias condiciones (NOTICE y LICENSE del repositorio); revísense antes de distribuir.
- No hay soporte documentado en runtimes habituales de ASR (vLLM, Whisper-family runners); el único runtime de producción documentado es CrispASR GGUF y Transformers, lo que limita la portabilidad.
- El modelo es "acoustic-only" y "no-llm": no permite corrección post-hoc basada en LLM, ni instrucciones en lenguaje natural, ni capacidades de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cattworks/kiita-2b
- Repositorio GGUF: https://huggingface.co/cattworks/kiita-2b-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Datasets de entrenamiento declarados:
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/edinburghcstr/ami
  - https://huggingface.co/datasets/facebook/voxpopuli
  - https://huggingface.co/datasets/espnet/yodas2
- Adapter y `rec_ctc` (dentro del repositorio del modelo): https://huggingface.co/cattworks/kiita-2b/tree/main/adapter y https://huggingface.co/cattworks/kiita-2b/tree/main/rec_ctc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
