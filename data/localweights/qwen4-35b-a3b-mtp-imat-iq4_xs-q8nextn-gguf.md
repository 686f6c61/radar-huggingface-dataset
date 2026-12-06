# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF es una cuantización GGUF de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario localweights. Se trata de una variante MoE (Mixture of Experts) con capacidades de decodificación especulativa mediante MTP (Multi-Token Prediction), diseñada específicamente para ajustarse a 24 GB de VRAM manteniendo un contexto de 128k tokens. El objetivo declarado es igualar o superar en calidad a la cuantización UD-IQ4_XS de Unsloth en tareas de código, tool calling y matemáticas.

La receta de cuantización combina capas del tronco siempre activas en Q8_0, Q5_K y Q6_K, mientras que los expertos MoE se asignan de forma asimétrica: IQ3_S en las capas menos sensibles y q4_K en las capas de salida de expertos. Incluye además una tabla PLE (per-layer embedding) aislada en un segundo shard en Q8_0 y un sidecar FP8 para descarga desde disco. El resultado son dos shards GGUF de 18,617 GiB y 20,276 GiB respectivamente.

El modelo es relevante para quienes necesitan ejecutar un MoE de gran tamaño con contexto largo en una única GPU de consumo o workstation de 24 GB, sacrificando algo de precisión en los expertos menos sensibles a cambio de mantener la calidad global. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (Multi-Token Prediction) y componentes SSM/híbridos (según nombres de tensores: `ssm_out`, `ssm_beta_alpha`) |
| Parametros totales | 99.759.009 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (etiqueta "A3B" sugiere ~3B activos, sin confirmación numérica) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | IQ4_XS mixta: Q8_0, Q5_K, Q6_K, IQ3_S, q4_K en distintas capas; PLE en Q8_0 + sidecar FP8 (float8_e4m3fn) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj F16 + imatrix + sidecar FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos híbridos: los nombres de tensores de la receta (`ssm_out`, `ssm_beta_alpha`, `hc_*_down_inject`, `hc_*_up`, `indexer.{q,k}_proj`) indican la presencia de componentes de espacio de estados (SSM) y capas de inyección/up-projection adicionales, además de un indexador para atención dispersa o selección de tokens. La arquitectura incluye MTP (Multi-Token Prediction) en el bloque `blk.40.*` con tensores `nextn.*`, lo que habilita decodificación especulativa nativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

La cuantización aplicada por localweights es una receta de precisión mixta guiada por un escaneo empírico de sensibilidad por capa (`eval_code_mix`). Las capas del tronco siempre activas se mantienen en Q8_0 (atención q/k/v/output, `ssm_out`, `ffn_*_shexp`, inyecciones `hc_*`), Q5_K (embeddings de token) y Q6_K (output). Los expertos MoE se asignan de forma Pareto: IQ3_S en las capas medias menos sensibles (4 a 13) y q4_K en las proyecciones down de expertos, con Q5_K adicional en capas finales. El bloque MTP se cuantiza en Q8_0 salvo los expertos (`ffn_*_exps` en Q5_K). La tabla PLE se aísla en un segundo shard en Q8_0 y se acompaña de un sidecar FP8 con error RMS relativo de 0,0264.

## Capacidades

- Generación de texto y razonamiento general, con modo de predicción multi-token (MTP) para decodificación especulativa.
- Generación de código y tareas de tool calling, evaluadas en el benchmark `eval_code_mix` del autor.
- Razonamiento matemático (prueba de `127*43=5461` y `df_check` tool call superadas según la model card).
- Capacidades multimodales: el repo incluye `mmproj-Qwen4-35B-A3B-F16.gguf` (858 MiB), lo que sugiere soporte de visión vía proyector multimodal.
- Tool calling / function calling: validado con `df_check` en el entorno de pruebas.
- Contexto largo: recuperación verbatim de aguja en 69.692 tokens de prompt.
- Decodificación especulativa con MTP: tasas de aceptación de 85,60% (d=1) y 49,58% (d=3).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o CLI para autocompletado y generación de funciones, aprovechando la cuantización IQ4_XS que cabe en 24 GB de VRAM y el tool calling validado.
- Agente autónomo con tool calling: la tasa de aceptación MTP del 85,60% y el soporte de function calling permiten construir agentes multi-paso con latencia reducida en una sola GPU.
- Análisis de repositorios largos: con 131.072 tokens de contexto y recuperación verbatim verificada a 69.692 tokens, es adecuado para revisar codebases completas o documentación extensa en una pasada.
- Razonamiento matemático asistido: útil para resolución de problemas paso a paso y verificación de cálculos, con la ventaja de ejecución local sin dependencia de API.
- Procesamiento multimodal local: el `mmproj` F16 incluido permite tareas de visión (descripción de imágenes, OCR, VQA) en el mismo despliegue GGUF.
- Despliegue en workstation de 24 GB: con `vllm-gguf-plugin` y sidecar PLE descargado a disco, se logra contexto 128k con 1,46x concurrencia, apto para servicios internos de inferencia.
- Evaluación e investigación de cuantizaciones: el repo incluye `imatrix.gguf` (381 MiB, 400 x 512 chunks con `--nextn --parse-special`), útil para reproducir o extender la receta de cuantización.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `64 x 512` chunks disjuntos de `eval_code_mix.txt` (código + herramientas + GSM8K test):

| Quant | Shard 1 | Mean KLD | Same Top-1 | d=1 MTP Accept | d=3 MTP Accept |
|---|---:|---:|---:|---:|---:|
| v2_A | 18,60 GiB | 0,0431 | 95,61% | 84,13% (120,3 tok/s) | 48,71% |
| **v2_B (publicado)** | 18,61 GiB | 0,0429 | 95,79% | 85,60% (119,2 tok/s) | 49,58% |
| v2_C | 18,58 GiB | 0,0448 | 95,75% | 85,11% (138,7 tok/s) | 48,99% |
| Unsloth `UD-IQ4_XS` (ref) | 19,10 GiB | 0,0432 | 95,88% | 84,62% (131,7 tok/s) | 48,53% |

Pruebas en RTX 3090 Ti (24 GB VRAM) con `vllm-gguf-plugin`:
- Carga del modelo: 19,13 GiB en 10,83 s con sidecar PLE FP8 descargado a disco.
- Contexto y KV cache: `--max-model-len 131072`, `--kv-cache-memory-bytes 2500M` → 190.909 tokens KV (1,46x concurrencia a 128k).
- Decodificación: 186,88 tok/s en estado estacionario (1024 tok, Rust LRU decode), 78,09% MTP en Rust y 85,60% MTP en A100 con `llama-server`.
- Aguja en contexto largo: recuperación verbatim de 69.692 tokens en 68,55 s, pico de VRAM 24.063 / 24.564 MiB, `VmPin: 0 kB`.

## Requisitos de hardware

- VRAM estimada: ~19,13 GiB en carga para el shard 1 + sidecar PLE descargado a disco; pico de 24.063 MiB en prueba de contexto largo con 128k.
- GPU recomendadas: RTX 3090 Ti (validada por el autor), RTX 4090 (24 GB), A100 (validada para MTP con `llama-server`), H100 para mayor throughput.
- Cabe en GPU de consumo de 24 GB (3090, 4090) siempre que se use el sidecar PLE descargado a disco; sin él, los dos shards suman ~38,9 GiB y no caben en 24 GB.
- Opciones de despliegue: `vllm-gguf-plugin` (validado), `llama-server` (validado en A100 para MTP), llama.cpp y Ollama como alternativas GGUF estándar.
- Latencia y throughput: 186,88 tok/s en RTX 3090 Ti (Rust LRU decode); 119,2 tok/s con MTP d=1 en el benchmark; 138,7 tok/s en la variante v2_C.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-IMAT-IQ4_XS (este) | 99,76 M (safetensors) | 131.072 | Apache 2.0 | GGUF (2 shards) + FP8 sidecar | Mean KLD 0,0429; MTP 85,60% d=1 |
| Unsloth `UD-IQ4_XS` (referencia) | no disponible | no disponible | Apache 2.0 (base) | GGUF | Mean KLD 0,0432; MTP 84,62% d=1; 19,10 GiB |
| v2_A (variante del autor) | idéntico | 131.072 | Apache 2.0 | GGUF | Mean KLD 0,0431; MTP 84,13% d=1 |
| v2_C (variante del autor) | idéntico | 131.072 | Apache 2.0 | GGUF | Mean KLD 0,0448; MTP 85,11% d=1; 138,7 tok/s |

No se dispone de comparación con modelos de otros autores (p. ej. Llama, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Solo 1 descarga y 0 likes en el momento de la ficha: modelo muy reciente y sin validación comunitaria amplia.
- Los benchmarks son del propio autor y sobre un conjunto específico (`eval_code_mix.txt`); no hay evaluación independiente.
- La cuantización IQ3_S en capas medias de expertos puede degradar tareas no cubiertas por el benchmark (código, tools, matemáticas); no hay evaluación de otros dominios.
- El uso de 128k de contexto requiere el sidecar PLE descargado a disco y `vllm-gguf-plugin`; no es un despliegue GGUF estándar en todos los runners.
- El pico de VRAM en contexto largo (24.063 MiB) deja muy poco margen en GPUs de 24 GB; otras cargas concurrentes pueden provocar OOM.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B por si impone condiciones adicionales.
- El número de parámetros reportado (99,76 M) corresponde a safetensors del modelo base y no refleja el tamaño real del MoE; interpretarlo con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
