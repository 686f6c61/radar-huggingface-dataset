# cloudnathan5/Dory2.0-4B-Omni-GGUF

## Resumen

Dory2.0-4B Omni GGUF es una conversión cuantizada en formato GGUF del modelo multimodal `cloudnathan5/Dory2.0-4B-Omni-BF16`, publicada por el mismo autor (`cloudnathan5`) para su uso con `llama.cpp`. El modelo es de tipo any-to-any: procesa texto, imagen (con resolución dinámica mediante el codificador `C-RADIOv4-H`) y audio (con `Parakeet-TDT-0.6B-v2` para ASR), y genera texto como salida. Incluye un proyector multimodal compartido (`mmproj-dory2-omni-v3-f16.gguf`, 2,88 GiB) que da servicio tanto a la torre de visión como a la de audio.

El paquete se distribuye como un "8-pack" de GGUFs del LLM (desde BF16 hasta Q2_K) más el `mmproj` común. Según la model card, el modelo retiene el rendimiento de razonamiento textual de Dory 2.0 y compite con baselines multimodales de 12B–30B en visión y audio con un total de 5,56B de parámetros (4.116.202.816 en el LLM según los metadatos del Hub). Es relevante porque permite ejecutar un modelo omni en hardware de consumo mediante cuantización agresiva (Q4_K_M ocupa 2,51 GiB, ~5,4 GiB en total con el `mmproj`).

Para utilizarlo es obligatorio compilar `llama.cpp` con un parche específico (`dory2_omni_mtmd.patch`) sobre la rama `shan18/llama.cpp@nemotron-academia`, ya que el soporte de Dory 2.0 (`ggml-org/llama.cpp#32766`) aún no está fusionado en upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: LLM base (familia Dory2/Nemotron) + torre de visión `C-RADIOv4-H` (resolución dinámica) + torre de audio `Parakeet-TDT-0.6B-v2` (ASR), unidas mediante proyector multimodal compartido (`mmproj` dual-tower) |
| Parametros totales | 5,56B en total (LLM: 4.116.202.816 parámetros según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Contexto de entrenamiento no disponible; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (LLM); mmproj en F16/F32 |
| Idiomas soportados | No disponible |
| Licencia | `openmdw-1.1-and-nvidia-open-model-agreement` (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0-4B Omni combina un LLM de la familia Dory2/Nemotron con dos torres perceptivas: `C-RADIOv4-H` para visión, con soporte de resolución dinámica, y `Parakeet-TDT-0.6B-v2` para audio y ASR. Ambas torres se conectan al LLM mediante un único archivo `mmproj` dual-tower (1.080 tensores, F16/F32) que actúa como proyector compartido, de modo que el modelo puede consumir imágenes y audio en la misma sesión. El pipeline declarado en el Hub es `any-to-any`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO; esos datos figuran como no disponibles. Sí se documentan parámetros de inferencia específicos del modelo, como el número de "loops" (`dory2.num_loops`, entre 1 y 4) y el modo de caché KV recurrente (`dory2.recurrent_kv_cache_mode`: `per_loop` o `last_loop`), configurables mediante `--override-kv`. La conversión a GGUF se realizó con el patch `dory2_omni_mtmd.patch` (+177/-4 líneas sobre 5 archivos, 18 líneas de C++) para `llama.cpp`, con soporte de `--jinja` y del modo de razonamiento (`--reasoning on|off`, `enable_thinking`).

## Capacidades

- Generación de texto y razonamiento textual (heredados de Dory 2.0).
- Comprensión de imágenes con resolución dinámica mediante la torre de visión `C-RADIOv4-H`: descripción, captioning y respuesta a preguntas visuales.
- Procesamiento de audio y reconocimiento automático de habla (ASR) con transcripción literal mediante `Parakeet-TDT-0.6B-v2` (evaluado con WER en LibriSpeech clean).
- Pipeline `any-to-any`: entrada de texto, imagen y audio, salida de texto.
- Modo de razonamiento conmutable (`--reasoning on|off`, `chat_template_kwargs.enable_thinking`).
- Compatibilidad con la API OpenAI de `llama-server` (`/v1/chat/completions`) para partes de contenido `image_url` (data URI base64) e `input_audio` (WAV base64).
- Conversaciones multi-turno verificadas: sesión de 2 turnos (imagen seguida de audio) devuelve caption y transcripción exactos.
- Parámetros de inferencia ajustables: `num_loops` (1–4) y modo de caché KV recurrente (`per_loop`/`last_loop`).
- Capacidad de transcripción verbatim de audio en inglés (según los ejemplos y benchmarks).
- Multiidioma: no disponible.

## Casos de uso

- **Descripción y análisis de imágenes en local**: ejecutar `llama-cli` con `--image` y el `mmproj` para generar captions o responder preguntas sobre imágenes en equipos con GPU de consumo, gracias a que el paquete Q4_K_M ocupa unos 5,4 GiB en total.
- **Transcripción de audio y ASR offline**: procesar archivos WAV con `--audio` para obtener transcripciones verbatim; el WER de 3,40% en LibriSpeech clean con BF16 (y 5,73% con Q4_K_M) lo hace viable para actas, notas de voz o subtitulado en local.
- **Servicio multimodal compatible con OpenAI**: desplegar `llama-server` con el `mmproj` y exponer `/v1/chat/completions` para que aplicaciones existentes que usan `image_url` e `input_audio` (base64) funcionen sin cambios en el cliente.
- **Flujos multi-turno que combinan imagen y audio**: sesiones de dos turnos verificadas (imagen + audio) devuelven caption y transcripción exactos, útil para asistentes que primero describen una captura y luego procesan un clip de voz relacionado en la misma conversación.
- **Evaluación e investigación de modelos omni**: el paquete permite reproducir benchmarks de visión (MMStar) y ASR (LibriSpeech) en 8 niveles de cuantización distintos, desde BF16 (referencia sin pérdida) hasta Q2_K, para estudiar el efecto de la cuantización en tareas multimodales.
- **Prototipado con presupuesto de memoria ajustado**: en GPU con poca VRAM, las variantes IQ4_XS (2,24 GiB), Q3_K_M (2,04 GiB) y Q2_K (1,61 GiB) permiten inferencia multimodal con más de 30 tok/s de decodificación en DGX Spark GB10.
- **Transcripción y captioning en pipelines de accesibilidad**: generar descripciones de imágenes y transcripciones de audio a partir de contenidos multimedia en lotes mediante `llama-server`, aprovechando la API estándar.

## Benchmarks y rendimiento

Resultados publicados en la model card (DGX Spark GB10, `sm_121a-real`, K=4). El GSM8K y MMStar se reportan con muestras pequeñas (5/5, 3/3, 1/1), por lo que su interpretación estadística es limitada. El WER de audio se midió sobre LibriSpeech clean con un número de clips variable por cuantización.

| Archivo (quant) | Tamano (GiB) | BPW | Decode (tok/s) | GSM8K | Vision (MMStar) | Audio WER (LibriSpeech clean) |
|---|---:|---:|---:|---|---|---|
| `dory2-omni-v3-BF16.gguf` (BF16) | 7,68 | 16,01 | 12,8 | 5/5 | 5/5 accurate | 3,40% (15/441, 20 clips) |
| `dory2-omni-v3-Q8_0.gguf` (Q8_0) | 4,08 | 8,51 | 19,9 | 5/5 | 3/3 accurate | 5,73% (9/157, 5 clips) |
| `dory2-omni-v3-Q6_K.gguf` (Q6_K) | 3,16 | 6,57 | 16,3 | 1/1 | 1/1 accurate | 0,00% (0/8, 1 clip) |
| `dory2-omni-v3-Q5_K_M.gguf` (Q5_K_M) | 2,82 | 5,88 | 18,7 | 1/1 | 1/1 accurate | 0,00% (0/8, 1 clip) |
| `dory2-omni-v3-Q4_K_M.gguf` (Q4_K_M) | 2,51 | 5,22 | 22,7 | 5/5 | 3/3 accurate | 5,73% (9/157, 5 clips) |
| `dory2-omni-v3-IQ4_XS.gguf` (IQ4_XS) | 2,24 | 4,66 | 30,6 | 1/1 | 1/1 accurate | 0,00% (0/8, 1 clip) |
| `dory2-omni-v3-Q3_K_M.gguf` (Q3_K_M) | 2,04 | 4,24 | 32,6 | 1/1 | 1/1 accurate | 0,00% (0/8, 1 clip) |
| `dory2-omni-v3-Q2_K.gguf` (Q2_K) | 1,61 | 3,34 | 40,8 | 1/1 | 1/1 coarse | 0,00% (0/8, 1 clip) |
| `mmproj-dory2-omni-v3-f16.gguf` (F16/F32) | 2,88 | — | — | — | — | — |

Notas de la model card: el WER BF16 (3,40%) supera el baseline BF16 en vLLM (3,63%, 16/441) sobre los mismos 20 clips de LibriSpeech clean; con Q2_K la descripción de `img_00.png` empeora ("A car in a car trunk." frente a "A red suitcase with stickers and a magazine." en BF16–Q3_K_M). Para benchmarks completos se remite al modelo base `cloudnathan5/Dory2.0-4B-Omni-BF16`.

## Requisitos de hardware

- **VRAM estimada**: Q4_K_M (recomendado por defecto) ocupa 2,51 GiB de pesos LLM y ~5,4 GiB en total sumando el `mmproj` de 2,88 GiB (sin contar la caché KV). BF16 requiere 7,68 GiB de LLM más el `mmproj`. Q2_K se queda en 1,61 GiB de LLM.
- **GPU de referencia**: los benchmarks se generaron en NVIDIA DGX Spark GB10 (`sm_121a-real`, K=4), con 12,8 tok/s en BF16 hasta 40,8 tok/s en Q2_K.
- **GPU de consumo**: cabe en consumer GPU gracias a las variantes de 4 bits y menos (Q4_K_M ~5,4 GiB total, IQ4_XS ~5,1 GiB total, Q2_K ~4,5 GiB total), por lo que modelos como RTX 4060 Ti/4070/4080/4090 pueden alojarlo; las pruebas publicadas son en DGX Spark, no en GPUs consumer.
- **Opciones de despliegue**: `llama.cpp` como librería base, con `llama-cli` y `llama-server` (API compatible OpenAI). Requiere compilar `shan18/llama.cpp@nemotron-academia` (commit `98738892f86939ae07284cf42bee617f5e3fa748`) más `dory2_omni_mtmd.patch` hasta que se fusione `ggml-org/llama.cpp#32766`. Compilación CMake con `GGML_CUDA=ON` (o quitar ese flag para Metal/macOS o CPU-only). No hay soporte publicado para vLLM, Ollama ni TGI en esta ficha.
- **Latencia y throughput**: decodificación de 12,8 tok/s (BF16) a 40,8 tok/s (Q2_K) en GB10; latencia de preprocesado de imagen/audio no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Audio/ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dory2.0-4B Omni (GGUF) | 5,56B totales (LLM 4,116B) | No disponible (ejemplos a 4096) | `C-RADIOv4-H`, resolución dinámica | `Parakeet-TDT-0.6B-v2` | openmdw-1.1 + NVIDIA Open Model Agreement | Hugging Face (GGUF) |
| Dory2.0-4B Omni BF16 | 5,56B totales | No disponible | Igual | Igual | openmdw-1.1 + NVIDIA Open Model Agreement | Hugging Face (safetensors) |
| Baselines multimodales 12B–30B | No disponible | No disponible | Según baseline | Según baseline | Variada | Variada |

La model card únicamente indica que el modelo "compite con baselines multimodales de 12B–30B en visión y audio" con 5,56B totales; no se nombran modelos concretos ni se ofrecen cifras comparativas en la información disponible.

## Limitaciones y advertencias

- **Requisito de parche**: no funciona con `llama.cpp` upstream actual; requiere compilar `shan18/llama.cpp@nemotron-academia` más `dory2_omni_mtmd.patch` hasta que se fusione `ggml-org/llama.cpp#32766`.
- **Fallos en prompt combinado**: en un único turno con imagen y audio a la vez, BF16 codifica ambas torres pero solo responde el bullet de imagen; es necesario separar en turnos distintos (multi-turno verificado y correcto).
- **Cuanto menor, más degradación**: Q2_K y las variantes sin importance matrix (IQ4_XS, Q3_K_M, Q2_K) degradan prompts complejos; Q2_K ya produce captions imprecisos en `img_00.png`.
- **Muestras de benchmark pequeñas**: GSM8K y MMStar se reportan con 1/1, 3/3 o 5/5 de acierto, y el WER con 1 a 20 clips según cuantización; las cifras no son estadísticamente robustas.
- **Idiomas**: no se especifican idiomas soportados; la evaluación de ASR es en inglés (LibriSpeech clean) y la transcripción de ejemplo es en inglés.
- **Licencia**: compuesta por OpenMDW 1.1 y NVIDIA Open Model Agreement; hay que revisar restricciones de uso comercial y redistribución antes de producción.
- **Riesgo de alucinación**: no se documenta; por el tamaño (4B de LLM) es esperable en tareas abiertas, aunque no hay datos publicados.
- **Repositorio del checkpoint**: 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el mismo día); no es un checkpoint con validación de terceros.
- **Formato GGUF**: no se indica soporte directo con cuantizaciones Mixtral/MoE (no aplica) ni imatrix; las cuantizaciones IQ sin imatrix pueden ser menos estables que las cuantizadas con importancia.

## Enlaces

- Modelo GGUF: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-GGUF
- Modelo base BF16: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de `llama.cpp` parcheado: https://github.com/shan18/llama.cpp
- Pull request upstream de referencia (`ggml-org/llama.cpp#32766`): https://github.com/ggml-org/llama.cpp/pull/32766
