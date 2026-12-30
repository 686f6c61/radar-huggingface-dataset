# Igor282/gemma-4-e4b-it-abliterated-pruned-ru-Q4_K_M

## Resumen

`Igor282/gemma-4-e4b-it-abliterated-pruned-ru-Q4_K_M` es una cuantizacion GGUF en Q4_K_M de una variante "abliterated" del modelo Gemma 4 E4B instruct de Google, modificada por el usuario Igor282 mediante una poda agresiva del vocabulario: de 262 144 tokens se reduce a 135 238, orientada a ruso y codigo. La poda no altera los pesos del modelo, solo el tokenizador y las dos matrices de embedding (`embed_tokens` y `embed_tokens_per_layer`, PLE), de modo que la perdida queda practicamente intacta en los dominios objetivo (perplejidad -0.056 % en ruso y -0.185 % en codigo) a costa de degradar el ingles en un +39.3 % de perplejidad.

El paquete incluye ademas un segundo GGUF especifico de decodificacion especulativa (`draft-mtp`, ~95 MiB) que segun el autor eleva el throughput de 75.9 a 158.6 t/s en una RTX 3060 de 6 GB con contexto de 131 072 tokens. El modelo base `huihui-ai/Huihui-gemma-4-E4B-it-abliterated` es una version sin rechazos ("abloating") de Gemma 4 E4B-it, es decir, un asistente conversacional con las capas de alineacion relajadas. Es relevante para desarrolladores que necesitan inferencia local en GPUs de gama media con un backend llama.cpp y quieran un tokenizador reducido que acelera la generacion, con el compromiso explicito de perder calidad en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E4B, con Per-Layer Embeddings / PLE) |
| Parametros totales | 5.828.696.618 (metadatos del Hub; el Q4_K_M ocupa 3.66 GiB, 5.39 BPW) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131 072 tokens (en la ejecucion de ejemplo se usa `--ctx-size 128512` repartido en 2 slots) |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; F16 para el draft especulativo |
| Idiomas soportados | Ruso y codigo como dominios objetivo; ingles degradado (~+39 % de perplejidad); CJK eliminado del vocabulario |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 E4B: un transformer con Per-Layer Embeddings (PLE), que introduce una matriz de embedding adicional por capa para reducir el coste de las capas de entrada. Sobre ese base, Igor282 aplica una poda de vocabulario que pasa de 262 144 a 135 238 entradas (-48.4 %) y de 514 906 a 302 731 merges BPE. Se conservan las piezas que cubren el ruso y un corpus de codigo, se eliminan la prosa en ingles y los alfabetos CJK, y la latinizacion sobrevive via el corpus de codigo y los byte-fallbacks. Solo se modifican el tokenizador y las dos matrices de embedding mencionadas; el resto de pesos queda intacto.

El modelo base, `huihui-ai/Huihui-gemma-4-E4B-it-abliterated`, deriva de `google/gemma-4-E4B-it` mediante una tecnica de "abliteration" que reduce la tasa de rechazos del modelo. El autor no detalla en la ficha los datos de entrenamiento del modelo original ni del proseso de abliteration. La novedad tecnica principal del paquete es la inclusion de un draft MTP (multi-token prediction) especifico con el mismo vocabulario podado, disenado para `--spec-type draft-mtp`, que actua como modelo auxiliar de decodificacion especulativa. Adicionalmente, la matriz `token_embd.weight` del target tiene forma [2560, 135238, 1, 1] por las unidades sobrantes del conversor; el layout se mantiene compatible con llama.cpp.

## Capacidades

- Generacion de texto conversacional en ruso con calidad practically identica al control (perplejidad -0.056 %).
- Generacion y edicion de codigo, incluido soporte implicito de thokens latinos conservados a traves del corpus de codigo (perplejidad -0.185 %).
- Sin capacidad de prosa en ingles de calidad: el vocabulario ingles fue eliminado y la decodificacion se realiza por byte-fallback (+39.3 % de perplejidad).
- Sin soporte de CJK: los alfabetos chino, japones y coreano se retiraron del vocabulario.
- Decodificacion especulativa con el draft incluido: acelera la generacion en mas del doble segun el autor.
- Contexto largo de 131 072 tokens, util para ficheros de codigo extensos y conversaciones multi-turno largas.
- Comportamiento menos restrictivo que la variante instruct original por efecto de la abliteration (recomendado validar sesgos y contenidos antes de produccion).
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ruso en local: adecuado porque la calidad de perplejidad en ruso se mantiene identica al control y la poda acelera la generacion con el draft MTP.
- Generacion y autocompletado de codigo en IDE con llama.cpp: el vocabulario conserva el corpus de codigo sin perdida apreciable y el formato GGUF Q4_K_M permite ejecutarlo en GPUs de 6 GB.
- Revisoria de codigo y explicaciones tecnicas en ruso: la ventana de 131 072 tokens permite procesar ficheros completos o repositorios pequenos en una sola pasada.
- Inferencia local en equipos de gama media (RTX 3060 6 GB) con contexto largo: el autor documenta 158.6 t/s con draft-mtp y `--ctx-size 128512` repartido en 2 slots.
- Aplicaciones con contexto documental extenso en ruso: actas, contratos o manuales tecnicos por debajo del limite de 128k tokens.
- Servido con la API de llama.cpp (`llama-server`): el modelo esta marcado como `endpoints_compatible` en el Hub y puede servirse con las flags de la ficha.
- Prototipado de agentes que requieren menor tasa de rechazo que un instruct convencional: la base abliterated reduce filtros, aunque esto exige controles de seguridad adicionales.
- Evaluacion comparativa de la poda de vocabulario en ruso: los tres modelos parejos (`pruned-ru`, `pruned-ru-en`, y la version no abliterated) permiten medir el impacto de cada configuracion.

## Benchmarks y rendimiento

| Prueba | Control (base sin podar) | Modelo podado | Delta |
|---|---|---|---|
| Perplejidad ruso (`llama-perplexity -ngl 99`, ctx 1024) | 28.3707 | 28.3548 | -0.056 % |
| Perplejidad codigo (ctx 1024) | 7.5048 | 7.4909 | -0.185 % |
| Perplejidad ingles (ctx 512) | 27.8675 | 38.8192 | +39.3 % |

| Configuracion de generacion (RTX 3060 6 GB, temp 0.6, 256 tokens) | Velocidad |
|---|---|
| Sin draft | 75.9 t/s |
| Con draft-mtp | 158.6 t/s (+109 %) |

No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia Q4_K_M: unos 3.66 GiB de pesos, mas cache KV (`-ctk q8_0 -ctv q8_0` recomendado). El autor lo ejecuta en una RTX 3060 de 6 GB con contexto de ~131k repartido en 2 slots.
- GPU recomendadas: RTX 3060 6 GB (configuracion documentada); GPUs con 8 GB o mas dan margen para contextos mas largos o mas slots. A100/H100 solo son utiles para batch grande; el modelo es pequeno para ese hardware.
- Cabe en GPU de consumo: si, al menos en RTX 3060 6 GB, en GPUs de 8 GB con holgura, y en GPUs de 12 GB o mas sin restriccion practica.
- Despliegue: llama.cpp (llama-cli, llama-server), con soporte nativo del draft MTP via `--spec-type draft-mtp`. No se documentan configuraciones para vLLM, TGI ni Ollama.
- Latencia y throughput: 75.9 t/s sin draft y 158.6 t/s con draft en RTX 3060 6 GB, temp 0.6, 256 tokens generados.
- Opciones recomendadas del autor: `--spec-type draft-mtp --spec-draft-n-max 3 --ctx-size 128512 --flash-attn on -np 2 -b 512 -ub 512 -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vocabulario | Perplejidad ruso | Perplejidad codigo | Perplejidad ingles | Uso |
|---|---|---|---|---|---|---|---|---|
| `Igor282/gemma-4-e4b-it-abliterated-pruned-ru-Q4_K_M` | 5.83 B | 131 072 | Apache-2.0 | 135 238 | 28.3548 | 7.4909 | 38.8192 | Local llama.cpp, ruso + codigo, abliterated |
| `Igor282/gemma-4-e4b-pruned-ru-Q4_K_M` | 5.83 B | 131 072 | Apache-2.0 | 135 238 | no disponible | no disponible | no disponible | Misma poda, base Google sin abliteration |
| `Igor282/gemma-4-e4b-pruned-ru-en-Q4_K_M` | 5.83 B | 131 072 | Apache-2.0 | 190 421 | no disponible | no disponible | no disponible | Poda ruso + ingles (lossless en ingles) |
| `Igor282/gemma-4-e4b-abliterated-pruned-ru-en-Q4_K_M` | 5.83 B | 131 072 | Apache-2.0 | 191 221 | no disponible | no disponible | no disponible | Misma base abliterated, poda ruso + ingles |
| `google/gemma-4-E4B-it` | no disponible | no disponible | no disponible | 262 144 (vocabulario original) | control de referencia (28.3707) | control de referencia (7.5048) | control de referencia (27.8675) | Modelo original instruct |

## Limitaciones y advertencias

- Perdida sustancial de calidad en ingles: la perplejidad sube un +39.3 %, por lo que el modelo no es adecuado para tareas en ingles de produccion.
- Sin soporte de lenguaje natural CJK: los alfabetos chino, japones y coreano se han eliminado del vocabulario; los byte-fallbacks dan resultados pobres.
- La abliteration reduce las capas de rechazo del modelo base: conviene anadir filtros y politicas propias antes de exponerlo a usuarios finales, y revisar sesgos.
- La adaptacion del tokenizador puede afectar a prompts y plantillas sospechosas de depender del vocabulario original de Gemma 4.
- El draft MTP solo es compatible con este modelo (vocabularios identicos); no sirve para otros checkpoints.
- La matriz `token_embd.weight` tiene forma [2560, 135238, 1, 1] por el conversor: layout compatible con llama.cpp pero conviene validar en otras herramientas GGUF.
- Al ser una cuantizacion Q4_K_M, no se ofrecen variantes Q8_0, Q5_K_M ni F16 del target en este repositorio.
- La licencia Apache-2.0 se aplica al paquete publicado, pero los pesos derivan de `google/gemma-4-E4B-it`; revisar los terminos de la licencia original de Gemma antes de uso comercial.
- No hay datos de benchmark estandarizados (MMLU, HumanEval, etc.); la unica medida disponible es perplejidad y velocidad de generacion.
- Repositorio con 0 descargas y 1 like: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Igor282/gemma-4-e4b-it-abliterated-pruned-ru-Q4_K_M
- Variante sin abliteration: https://huggingface.co/Igor282/gemma-4-e4b-pruned-ru-Q4_K_M
- Variante ruso + ingles sin abliteration: https://huggingface.co/Igor282/gemma-4-e4b-pruned-ru-en-Q4_K_M
- Variante ruso + ingles abliterated: https://huggingface.co/Igor282/gemma-4-e4b-abliterated-pruned-ru-en-Q4_K_M
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Modelo asistente (origen del draft): https://huggingface.co/google/gemma-4-E4B-it-assistant
