# JacobLinCool/TEA-ASR-2612-exp-Nano

## Resumen

TEA-ASR-2612-exp-Nano es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (臺灣華語) con transcripción a chino tradicional que preserva los términos en inglés dentro de la misma frase. Lo desarrolla JacobLinCool y se obtiene por ajuste fino (fine-tuning) del modelo base CohereLabs/cohere-transcribe-2.0-nano, sobre el que publica un check­point experimental con 455.985.527 parámetros de pesos (es decir, aproximadamente 456 M) en un repositorio de 1,9 GB en safetensors.

El problema que aborda es el cambio de código (code-switching) chino-inglés en entornos reales taiwaneses: reuniones, clases magistrales y discusiones técnicas donde los hablantes alternan mandarín y términos ingleses en una misma oración. El modelo resuelve la transcripción en una sola pasada con un único fichero de pesos, carga directa desde Transformers y capacidad opcional de vocabulario personalizado (hotwords) y transcripción incremental en streaming por ventanas de 12 segundos con solapamiento de 2,4 segundos.

Es relevante ahora porque democratiza el ASR de mandarín taiwanés en modelos pequeños: la arquitectura de 456 M parámetros lo hace desplegable en GPUs de consumo o incluso CPU, mientras que el modelo hermano de 2B va dirigido a entornos con más recursos. La licencia Apache-2.0 permite uso comercial y modificación sin restricciones de redistribution más allá de las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo encoder-decoder para speech seq2seq, `cohere_asr_v2` según tags de Hub; uso de `AutoModelForSpeechSeq2Seq` en Transformers) |
| Parametros totales | 455.985.527 (≈456 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (límite de generación por segmento de 512 tokens, incluyendo prompt) |
| Tipos de cuantizacion | no disponible en la información; el ejemplo oficial usa `dtype=torch.bfloat16` |
| Idiomas soportados | zh (mandarín de Taiwán), en (inglés); detección automática con `language=None` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`use_safetensors=True`), un único fichero de pesos |
| Librería | Hugging Face `transformers` (versión recomendada 5.27.1), PyTorch 2.9.1, `torchaudio`, `soundfile` |
| Pipeline | `automatic-speech-recognition` |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (finetune) |
| Repositorio | https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano |

## Arquitectura y entrenamiento

La model card identifica el modelo como un fine-tune de CohereLabs/cohere-transcribe-2.0-nano, con tag de arquitectura `cohere_asr_v2`, y lo describe como un modelo de speech seq2seq que se carga con `AutoModelForSpeechSeq2Seq`. No se detalla en la información disponible la arquitectura interna (encoder de audio, número de capas, mecanismo de atención, tipo de decodificador, etc.). El ejemplo oficial utiliza atención escalada de punto-producto (`attn_implementation="sdpa"`), `dtype=torch.bfloat16` y desactiva kernels personalizados (`use_kernels=False`).

En cuanto al entrenamiento, la model card enumera los datasets utilizados en el ajuste: TEA-ASR-Synthetic-Speech, common_voice_19_0_zh-TW, ASCEND, librispeech_asr, google/fleurs, ML2021_ASR_ST y AISHELL-4. No se proporciona el número total de tokens, la composición exacta por idioma ni detalles sobre etapas de RLHF o DPO. El modelo incluye un procesador específico que gestiona la segmentación de audio largo y la fusión de segmentos mediante `audio_chunk_index`. La generación funciona con tres haces (beam search) por defecto en la evaluación offline; no se detalla decodificación especulativa ni atención lineal. Existe un módulo opcional de "guardia UTF-8" para restringir secuencias de bytes durante la generación y hotwords con boost de logits sobre prefijos de tokens del vocabulario.

## Capacidades

- Reconocimiento de voz a texto en mandarín de Taiwán con salida en chino tradicional.
- Preservación de términos en inglés dentro de frases mixtas (code-switching), incluida la measurement de error por palabras inglesas (WER inglés separado).
- Detección automática de idioma (`language=None`) frente a especificación manual.
- Transcripción verbatim y otros modos controlables mediante el prompt `apply_transcription_request`.
- Hotwords / vocabulario personalizado: refuerzo de logits para prefijos de tokens que coinciden con términos dados, con intensidad configurable (por defecto 2,0) y carga desde fichero UTF-8.
- Streaming incremental: entrada PCM mono 16 kHz 16-bit LE, ventanas de hasta 12 s con solapamiento de 2,4 s y actualizaciones cada 0,48 s, con campos `committed_delta`, `partial`, `final`, `truncated`.
- Decodificación restringida a UTF-8 estricto mediante `UTF8Guard` para evitar secuencias de bytes inválidas durante la generación.
- Segmentación automática de audio largo en el procesador y fusión de segmentos.
- No se describe soporte de visión, audio generativo, tool calling ni agentes en la información disponible.

## Casos de uso

- **Transcripción de reuniones técnicas con términos ingleses intercalados**: uso del prompt de transcripción en modo verbatim con `language=None` y segmentación automática de audio larga; adecuado porque el modelo está entrenado específicamente en cambio de código chino-inglés y reporta MER de 4,53% en su set de prueba sintético de código mixto.
- **Generación de actas de clases universitarias en Taiwán**: la tarjeta reporta evaluación sobre "臺大課程中英混語" (862 segmentos, MER 12,36%); útil para notas de clase donde el docente alterna mandarín y terminología técnica inglesa.
- **Streaming de subtítulos en directo**: con ventanas de 12 s y actualizaciones cada 0,48 s, el modelo encaja en pipelines donde se necesita texto parcial incremental con `partial`/`committed_delta`; está pensado para audio PCM mono 16 kHz.
- **Personalización de vocabulario por dominio (asistencia legal, sanitaria o técnica)**: el mecanismo de hotwords permite sesgar el decodificador hacia jerga específica sin reentrenar. Ejemplo en la tarjeta: términos como "臺積電", "PyTorch", "GPU" con `--hotword`.
- **Despliegue en dispositivos de recursos limitados**: 456 M de parámetros en bfloat16 (≈0,9 GB de pesos) y un único safetensors permiten ejecución en CPU o GPU de consumo, útil para captura de voz en local (offline) con privacidad de datos.
- **Transcripción en inglés puro como subproducto**: la tarjeta reporta WER de 1,94% sobre LibriSpeech (2.420 segmentos), lo que permite usar el mismo modelo en flujos bilingües sin cambiar de check­point.
- **Procesamiento por lotes de音频 de centros de llamadas**: el procesador permite agrupar y segmentar por lotes con una sola llamada a `generate` por lote, reduciendo overhead en pipelines de transcripción masiva.

## Benchmarks y rendimiento

Resultados publicados en la model card (búsqueda en haz nativa de tres haces, sin hotwords ni guardia UTF-8; los tres errores son cuanto más bajos mejor). MER de contenido aplica normalización NFKC, minúsculas y descarta puntuación y espacios; WER inglés se mide por separado.

| Evaluación | Segmentos | MER contenido | MER preservando grafía | WER inglés |
|---|---:|---:|---:|---:|
| TEA 合成語音 | 4.824 | 5,23% | 5,30% | 3,32% |
| TEA 正常音 | 2.412 | 3,05% | 3,12% | 2,90% |
| TEA 氣音 | 2.412 | 7,41% | 7,48% | 3,74% |
| TEA 中英混語 | 2.302 | 4,53% | 4,59% | 3,04% |
| TaiMECS | 100 | 3,81% | 4,01% | 7,58% |
| TaiMECS 真人 | 20 | 3,33% | 3,48% | — |
| TaiMECS 合成 | 80 | 3,93% | 4,14% | 8,95% |
| 臺大課程中英混語 | 862 | 12,36% | 12,37% | 27,23% |
| CSZS | 3.176 | 18,23% | 30,85% | 15,22% |
| CSZS (≥8 palabras en inglés seguidas) | 1.173 | 20,26% | 27,39% | 14,72% |
| ASCEND 中英混語 | 379 | 15,55% | 36,74% | 35,64% |
| ASCEND 單句 | 488 | 15,68% | 35,70% | 32,44% |
| ASCEND 接續語段 | 146 | 13,08% | 33,03% | 25,68% |
| AISHELL-4 遠場會議 | 800 | 17,84% | 29,89% | — |
| 雙人輪替 | 384 | 20,25% | 27,30% | 9,47% |
| 重疊語音 (solo locutor en primer plano) | 128 | 45,94% | 50,81% | 46,41% |
| LibriSpeech inglés | 2.420 | 1,95% | 1,95% | 1,94% |

No se han publicado comparativas numéricas con modelos similares en la información disponible. Los datos de streaming y hotwords solo se describen cualitativamente: la tarjeta indica que una prueba funcional en GPU con 6 segmentos de dos hablantes bajo hotwords y restricción UTF-8 terminó correctamente, pero aclara que esa prueba solo valida formato y condiciones de terminación.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en bfloat16 de ~0,9 GB (455,98 M parámetros × 2 bytes); con KV cache, activaciones y procesador de audio, el consumo efectivo será ligeramente superior, pero del orden de 1–2 GB. No se proporcionan cifras oficiales de memoria.
- GPU recomendadas: no se especifican oficialmente. Dado el tamaño, cualquier GPU con ≥2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100); el ejemplo oficial usa `--device cuda` y, opcionalmente, CUDA graphs para decodificación.
- Cabe en GPU de consumo: sí; también ejecutable en CPU (`--device cpu`, retirando `--cuda-graph` en los ejemplos).
- Opciones de despliegue: la tarjeta recomienda `transformers` 5.27.1 con PyTorch 2.9.1 y `soundfile` para carga local; también `hf download` para descarga íntegra del repositorio. No se menciona soporte oficial de vLLM, llama.cpp, Ollama ni TGI (registrados como no disponibles).
- Latencia y throughput: no se han publicado cifras de latencia ni de tokens por segundo. En streaming se indica una cadencia de actualización de 0,48 s por ventana de hasta 12 s con solapamiento de 2,4 s; no se especifica hardware de referencia.

## Comparativa con modelos similares

No hay datos comparativos publicados con modelos de la misma categoría en la información disponible. Sí se menciona el modelo hermano **TEA-ASR-2612-exp-2B** (https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B) como alternativa para despliegues con más recursos de cálculo, pero sin resultados numéricos comparativos.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---|---|---|---|
| TEA-ASR-2612-exp-Nano | ≈456 M | no disponible (límite de generación 512 tokens) | Apache-2.0 | zh, en | Hugging Face (JacobLinCool) |
| TEA-ASR-2612-exp-2B | no disponible | no disponible | no disponible | no disponible | Hugging Face (JacobLinCool) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (base) |
| Alternativas comerciales de ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Riesgo de alucinación controlada por hotwords**: la propia tarjeta advierte que una preferencia de hotwords demasiado fuerte puede introducir palabras que no se dijeron en el audio. El valor por defecto es 2,0 y conviene calibrarlo por dominio.
- **Límite de 512 tokens por segmento**: las secuencias generadas por segmento se limitan a 512 tokens (incluido el prompt); si un segmento es demasiado largo, la última frase puede quedar incompleta. Se recomienda segmentar por pausas y revisar el final de la transcripción.
- **Degradación en escenarios difíciles**: en ASCEND (código mixto) la MER sube al 15–16% (y 33–37% si se preserva la grafía); en reuniones remotas de larga distancia (AISHELL-4) la MER es del 17,84%; con hablantes solapados la MER alcanza el 45,94% (solo se cuenta al locutor en primer plano). El rendimiento cae notablemente en audio con superposiciones.
- **Reconocimiento del inglés en entornos mixtos**: en el corpus universitario de código mixto el WER inglés es del 27,23%; en ASCEND llega al 35,64%. Aunque el modelo está orientado a preservar términos ingleses, la precisión en palabras inglesas dentro de habla mixta es inferior a la del inglés puro (LibriSpeech: 1,94% de WER).
- **Dependencia del procesador oficial**: la tarjeta exige usar el procesador incluido para recomponer los segmentos (`audio_chunk_index`); usar otro tokenizador o decodificador puede romper la reanudación de segmentos largos.
- **Calidad del audio de entrada**: asume PCM mono a 16 kHz; el ejemplo comprueba explícitamente rate==16000 y audio 1D y lanza `ValueError` en caso contrario.
- **Modo UTF-8 estricto**: la guardia UTF-8 inspecciona todos los tokens candidatos en cada paso y puede aumentar el tiempo de cómputo o alterar el resultado; requiere mantener el prompt estándar y un `max_length` coherente.
- **Licencia Apache-2.0**: permite uso comercial y modificación; incluye obligaciones de atribución y conservación de avisos. No hay restricciones conocidas de tipo no comercial, pero sí que revisar atribuciones de datasets y modelo base en cascada.
- **Estado experimental** ("exp" en el nombre y marca de tiempo 2612): sin garantías de estabilidad de API, ni de resultados reproducibles a largo plazo, ni de soporte mantenido.
- **No se han documentado sesgos demográficos, dialectales ni de género** en la información disponible; el entrenamiento incluye corpora de Taiwán, China continental y audio sintético, por lo que puede haber degradación sobre otros dialectos del chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano
- Modelo hermano 2B: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B
- Fichero de requisitos: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano/blob/main/requirements.txt
- Configuración de generación: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano/blob/main/generation_config.json
- Ejemplos locales (hotwords, streaming, guardia UTF-8): https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano/tree/main/examples
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Datasets citados:
  - https://huggingface.co/datasets/JacobLinCool/TEA-ASR-Synthetic-Speech
  - https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
  - https://huggingface.co/datasets/CAiRE/ASCEND
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/ky552/ML2021_ASR_ST
  - https://huggingface.co/datasets/shenyunhang/AISHELL-4
