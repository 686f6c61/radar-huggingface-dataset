# Janat96/qwen3-reranker-0.6b-48k-quant-ladder

## Resumen

`Janat96/qwen3-reranker-0.6b-48k-quant-ladder` es un conjunto de exportaciones GGUF cuantizadas con AutoRound del modelo `Qwen/Qwen3-Reranker-0.6B` de Qwen, publicadas por el usuario Janat96. Está pensado como segunda etapa (reranker) de un pipeline local de recuperación de código y documentación denominado Cerberus, que combina un embedder de etapa 1 y un modelo guardián.

La particularidad técnica del repositorio es que parte de una versión del tokenizador con el vocabulario podado de 151.669 a 49.152 entradas (conservando el suelo ASCII de 256 bytes, los tokens `yes`/`no`/`Yes`/`No`, tokens especiales de plantilla y merges BPE cerrados sobre un corpus de 192 fragmentos de código y documentación). Sobre esa base se aplican cuantizaciones AutoRound (`SignRoundConfig`, 120 iteraciones) exportadas en formato GGUF en varios niveles (q2_k_s, q3_k_m, q4_k_m), lo que reduce el peso en disco hasta 181 MiB en el nivel más agresivo.

Es relevante porque demuestra que un reranker de 0,6 mil millones de parámetros con vocabulario podado puede superar a la versión Q8_0 sin poda en un benchmark de recuperación de 100 ficheros (92/100 R@1 frente a 86/100), con un coste de memoria que cabe en una GTX 1080 Ti (434–541 MiB RSS en `llama-server`). El modelo base tiene 28 capas, `hidden_size` 1024, `intermediate_size` 3072 y pesos ligados (`tie_word_embeddings`). La ventana de contexto no está especificada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (`Qwen3ForCausalLM`), 28 capas, hidden_size 1024, intermediate_size 3072, tie_word_embeddings |
| Parámetros totales | 490.799.104 (metadatos del Hub, modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF AutoRound con `SignRoundConfig`: `ar-q2_k_s`, `ar-q3_k_m`, `ar-q4_k_m` (y baseline `Q8_0-48k`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`safetensors` no incluido en el repo) |

Metadatos adicionales del repositorio: 0 descargas, 0 likes, tamaño del repo 0,8 GB, librería `gguf`, pipeline `text-ranking`, etiquetas `reranker`, `code-retrieval`, `vocab-pruned`, `autoround`, `signround`, `qwen3`, `cerberus`, `text-ranking` y `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3-Reranker-0.6B`, un `Qwen3ForCausalLM` con 28 capas, dimensión oculta 1024, dimensión intermedia 3072 y pesos de entrada/salida ligados. La cabeza de ranking no se entrena en este repositorio: se reutiliza el comportamiento de generación del modelo base preguntando "yes" o "no" a si un documento cumple un requisito respecto a una consulta, y se puntúa con `logsumexp(lp("yes"), lp("Yes")) - logsumexp(lp("no"), lp("No"))`.

La innovación principal del export es la poda de vocabulario de 151.669 a 49.152 entradas. Se conservan los 256 bytes ASCII, los tokens `"yes"`, `"no"`, `"Yes"`, `"No"`, `<|endoftext|>`, `<|im_start|>`, `<|im_end|>` y las etiquetas think (mencionadas en la model card como etiquetas de razonamiento), además de la plantilla completa del sistema de instrucciones del reranker; el resto se rellena por frecuencia en un corpus Cerberus de 192 fragmentos de código y documentación con cierre de merges BPE (48.880 merges retenidos). Se eliminaron las claves multimodales de `tokenizer_config.json` para que `len(tokenizer)` sea exactamente 49.152.

La cuantización se realizó con `auto-round==0.17.0` y `SignRoundConfig(iters=120, enable_alg_ext=True)`, con `nsamples=64`, `seqlen=512`, `batch_size=4`, `model_dtype="float32"`, sobre una NVIDIA GeForce GTX 1080 Ti con un pico de VRAM de unos 1,05 GiB y unos 3 minutos por nivel de cuantización. No se especifica el proceso de entrenamiento del modelo base (datos, RLHF, DPO) en la información proporcionada.

## Capacidades

- Ranking de texto (pipeline `text-ranking`): puntuación de pares consulta-documento mediante la probabilidad del token "yes" frente a "no".
- Recuperación de código y documentación: el export está ajustado a un corpus de chunks de código y documentación para la etapa 2 de reranking.
- Instrucciones guiadas por plantilla: acepta un campo `<Instruct>`, una `<Query>` y un `<Document>` en el prompt, con generación de un solo token (`n_predict=1`) para obtener la puntuación.
- Formato conversacional compatible con la plantilla chat (`<|im_start|>`, `<|im_end|>`).
- Compatible con servidores con endpoint `/completion` (llama-server y similares) y con el campo `endpoints_compatible`.
- Capacidades de generación de texto libre: no disponibles en la práctica, ya que el uso previsto es la puntuación de un único token.
- Soporte multilingüe: limitado al inglés según la model card y el metadato de idioma `en`.
- No consta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reranking en recuperación de código (RAG para repositorios): se usa como etapa 2 tras un embedder que devuelve el top-10 de candidatos por consulta; el modelo puntúa cada par con una única pasada y mejora la precisión en R@1 de 80/100 a 92/100 en el benchmark cerrado de 100 ficheros.
- Búsqueda documental interna: para consultas sobre documentación técnica (por ejemplo, README, páginas de referencia de API), el reranker filtra los candidatos recuperados por la etapa 1 usando la instrucción de "recuperar fragmentos de código o documentación relevantes".
- Despliegue en hardware de consumo: el nivel `ar-q2_k_s` (181,18 MiB) cabría en una GPU con 4 GiB de VRAM (en la práctica, la 1080 Ti con Vulkan consume 434–541 MiB RSS con `llama-server -c 1024 -b 512 -ub 512 -np 1 -ngl 99 --cache-ram 0`), lo que lo hace apto para entornos domésticos o edge.
- Sistemas de atención al cliente con base de conocimiento documental: el modelo puntúa fragmentos candidatos para que la respuesta final seleccione la información más relevante; requiere que la etapa 1 haya recuperado primero los candidatos.
- Filtrado previo en pipelines de CI/CD de documentación: con 1,14 s por consulta (10 pares, 1080 Ti) con `ar-q4_k_m`, se puede ejecutar en un paso de build para validar que las referencias de código y documentación coinciden con las consultas definidas.
- Servicio local con `llama-server`: al usar el endpoint `/completion` con `n_probs=20` y `temperature=0.0`, se integra en un backend de búsqueda de bajo coste sin dependencias de API externas.
- Evaluación de sistemas de recuperación: el benchmark reproducible (seed=4242, consultas por identificador y encabezado, sin fuga de nombre de fichero) sirve como prueba de regresión para comprobar que cambios en el pipeline de recuperación mantienen R@10 y MRR.

## Benchmarks y rendimiento

Resultados del benchmark de dos etapas con 100 ficheros Cerberus (etapa 1: embedder `pplx-embed-v2-context-0.6b-48k-ar-q2_k_s`; los tiempos por consulta se midieron en una GTX 1080 Ti con `llama-server -c 1024 -b 512 -ub 512 -np 1 -ngl 99 --cache-ram 0`):

| Pipeline | Peso total (MiB) | R@1 | R@5 | R@10 | MRR | ms/consulta (1080 Ti) |
|---|---:|---:|---:|---:|---:|---:|
| `Q8_0-48k` solo (baseline) | 295,85 | 86/100 | 93/100 | 95/100 | 0,8917 | no disponible |
| Etapa 1 `ar-q2_k_s` sola | 126,59 | 80/100 | 94/100 | 98/100 | 0,8567 | no disponible |
| Etapa 1 → `ar-q4_k_m` | 418,53 | 92/100 | 97/100 | 98/100 | 0,9437 | 1138 |
| Etapa 1 → `ar-q3_k_m` | 371,25 | 92/100 | 98/100 | 98/100 | 0,9483 | 1221 |
| Etapa 1 → `ar-q2_k_s` | 307,77 | 87/100 | 97/100 | 98/100 | 0,9200 | 2725 |

Comparación con el nivel de cuantización `ar-q3_k_m` como referencia de calidad: 92/100 R@1, 98/100 R@5, 98/100 R@10 y MRR 0,9483; 100/100 puntuaciones distintas. No se han publicado resultados en benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

Verificación de metadatos del GGUF (3/3 PASS): `general.architecture=qwen3`, `qwen3.block_count=28`, `qwen3.embedding_length=1024`, `token_embd.weight=[1024, 49152]`.

## Requisitos de hardware

- VRAM estimada para inferencia: 181,18 MiB en disco para `ar-q2_k_s`, 244,66 MiB para `ar-q3_k_m`, 291,94 MiB para `ar-q4_k_m` y 295,85 MiB para el baseline `Q8_0-48k`. El consumo real medido con `llama-server` en una GTX 1080 Ti es de 434–541 MiB RSS con `--cache-ram 0`.
- GPU recomendadas: NVIDIA GeForce GTX 1080 Ti es la plataforma de referencia de las mediciones (Vulkan, `-ngl 99`). Al ser un modelo de 0,6 mil millones de parámetros cuantizado, cabe en GPUs de consumo con 4 GiB o más de VRAM; no hay mediciones publicadas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, incluso en una GTX 1080 Ti; no se especifican requisitos mínimos para otras tarjetas.
- Opciones de despliegue: `llama-server` (endpoint `/completion`, con `--cache-ram 0` para reranking sin estado). Se menciona `llama.cpp` implícitamente por el formato GGUF; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 1138 ms por consulta (10 pares) con `ar-q4_k_m`, 1221 ms con `ar-q3_k_m` y 2725 ms con `ar-q2_k_s` en una GTX 1080 Ti; `n_predict=1`, `temperature=0.0`, `n_probs=20`.
- Requisito de cuantización para reproducir: `auto-round==0.17.0` pico de 1,05 GiB de VRAM durante el proceso (GTX 1080 Ti).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Cerberus R@1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este export (`ar-q3_k_m`) | ~0,49 B (base) | no disponible | 92/100 | Apache 2.0 | GGUF en Hugging Face |
| `Janat96/pplx-embed-v2-context-0.6b-48k-quant-ladder` (etapa 1) | ~0,6 B | no disponible | 80/100 (solo etapa 1), 92/100 combinado | Apache 2.0 | GGUF en Hugging Face |
| `ar-q4_k_m` del mismo repo | ~0,49 B (base) | no disponible | 92/100 | Apache 2.0 | GGUF en Hugging Face |
| `ar-q2_k_s` del mismo repo | ~0,49 B (base) | no disponible | 87/100 | Apache 2.0 | GGUF en Hugging Face |
| `Q8_0-48k` del mismo repo | ~0,49 B (base) | no disponible | 86/100 | Apache 2.0 | GGUF en Hugging Face |

No se dispone de comparativas con otros rerankers externos (por ejemplo, de otros desarrolladores) en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario está podado a 49.152 tokens y optimizado para un corpus concreto de 192 fragmentos de código y documentación; el comportamiento fuera de ese dominio no está medido y puede degradarse.
- El modelo está etiquetado solo para inglés; consultas o documentos en otras lenguas pueden puntuar mal.
- No se informa de la longitud de contexto del modelo base en la información disponible; la evaluación se hizo con `-c 1024` y truncando el documento a 900 caracteres en el ejemplo de puntuación.
- La puntuación depende de los tokens exactos `"yes"`, `"no"`, `"Yes"`, `"No"` (IDs 9693, 9454, 2152, 2753 en el vocabulario podado) y de la plantilla del sistema; cambiar la plantilla o el tokenizador invalida los resultados.
- Riesgo de alucinación bajo: el uso previsto es la puntuación de un solo token, no la generación libre.
- `llama-server` usa por defecto `--cache-ram 8192` (8 GiB de caché en RAM para prompts), lo que infla el RSS de ~434–541 MiB a ~8,5 GiB; es obligatorio pasar `--cache-ram 0` para reranking sin estado.
- En `/completion`, las probabilidades de token se devuelven en `completion_probabilities[0]["top_logprobs"]` con campo `"logprob"`, no en `top_probs`.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero conviene conservar los avisos de atribución y el cumplimiento de las condiciones de la licencia del modelo base.
- El repositorio está marcado como "(Private)" en el título de la model card y tiene 0 descargas y 0 likes; no hay garantía de mantenimiento ni de soporte por parte del autor.
- El benchmark interno de 100 ficheros no es comparable con benchmarks públicos de referencia (MMLU, BEIR, etc.), por lo que la elección frente a otros rerankers debe validarse en el propio corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Janat96/qwen3-reranker-0.6b-48k-quant-ladder
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Embedder de etapa 1 del stack: https://huggingface.co/Janat96/pplx-embed-v2-context-0.6b-48k-quant-ladder
- Modelo guardián del stack: https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf
