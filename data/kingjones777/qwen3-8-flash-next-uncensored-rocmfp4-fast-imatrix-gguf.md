# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF es una cuantizacion GGUF de 4 bits del modelo Qwen3.8-Flash-Next en su variante "uncensored", publicada por el usuario kingjones777. El modelo base es Qwen/Qwen3.8-Flash-Next, un modelo de la familia Qwen con arquitectura `qwen4exp` (experimental), del que se ha eliminado el comportamiento de rechazo (refusal) mediante una variante intermedia (orcarouter/Qwen3.8-Flash-Next-Uncensored) y se ha cuantizado con una matriz de importancia (imatrix) calibrada para reducir la perdida de calidad.

La ficha se centra en el artefacto cuantizado, no en el modelo original: el repositorio pesa 95.3 GB, el archivo principal ocupa 87.9 GiB a 4.27 bits por peso y esta optimizado especificamente para AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con tipos de tensor ROCmFP4. No es un GGUF estandar: requiere un fork concreto de llama.cpp (ROCmFPX) que incluya tanto la arquitectura `qwen4exp` como los tipos ROCmFP4, por lo que stock llama.cpp no puede cargarlo.

Su relevancia es doble: por un lado, demuestra una receta de cuantizacion de 4 bits con imatrix que reduce la perplejidad un 5.9% respecto a la misma receta sin imatrix; por otro, incluye parches para decodificacion especulativa MTP (multi-token prediction) que elevan la aceptacion de 0.36 a 0.94 y el throughput un 27.7%. Es un artefacto de investigacion, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer experimental de Qwen; sin detalle completo en la informacion disponible) |
| Parametros totales | no disponible (recuento de parametros sin verificar; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (contexto cargado en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (4 bits, 4.27 bpw), head protegida en Q6_K, mmproj en BF16, cabeza MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` / `license:other`) |
| Formato de pesos | GGUF (sharded, 3 archivos; `Q4_0-ROCmFP4-FAST-imatrix-00001-of-00003.gguf` y siguientes) |

Datos adicionales del repositorio: tamano del repo 95.3 GB, archivo principal 87.9 GiB, pipeline `text-generation`, libreria `gguf`, 893 descargas y 3 likes en el momento de la consulta. Creado el 2026-09-16, actualizado el 2026-12-14.

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen4exp`, una variante experimental de la familia Qwen que el autor trata como arquitectura propia en llama.cpp (de ahi que necesite un fork). La model card menciona una tabla PLE de 51.2B (probablemente "per-layer embeddings" o similar) y hyper-connection streams, lo que sugiere un diseno con componentes adicionales al transformer clasico, pero no se detalla la composicion completa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion relevante de este artefacto es la cuantizacion. Se aplica una matriz de importancia (imatrix) calibrada con el corpus `calibration_datav3` de bartowski, lo que reduce la perplejidad en WikiText-2 raw (contexto 512) de 5.3465 ± 0.034 (receta FAST sin imatrix) a 5.0337 ± 0.031, una mejora del 5.9%. Ambas builds usan la misma receta de 4 bits y el mismo peso por bit (4.27 bpw), de modo que la velocidad de decodificacion es identica y la ganancia es puramente de calidad. La imatrix se calculo sobre el modelo de 4 bits, no sobre BF16, porque la tabla PLE de 51.2B y el limite de 128 GB de GTT impiden una pasada forward en BF16 en Strix Halo. La cabeza de salida se mantiene protegida en Q6_K; bajarla a 4 bits completos costaria solo un +1.5% de perplejidad (5.1075 medido con imatrix).

El repositorio incluye ademas parches para decodificacion especulativa MTP: el grafo MTP de `qwen4exp` venia con un combinador roto que hacia mean-pooling de los hyper-connection streams, dejando la aceptacion en ~0.36. Con el parche `qwen4exp-mtp-graph.patch` y la cabeza MTP Q8_0, la aceptacion sube a 0.94 y el throughput pasa de 24.9 a 31.80 tok/s (+27.7%) en una completion de 160 tokens con contexto corto (-c 2048), prompt neutro y `cache_prompt:false`.

## Capacidades

- Generacion de texto en modo chat y completion, con modo "thinking" activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Razonamiento multi-paso y soporte de tool calling / function calling: la medicion reporta 7/8 en tool calls requeridos y 7/8 en automaticos.
- Capacidad de vision: el repositorio incluye `mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf` y la prueba de vision figura como "pass".
- Cache de prompt: en el segundo turno se reutilizaron 6961 de 6986 tokens de prompt.
- Decodificacion especulativa MTP opcional (`--spec-type draft-mtp`) con cabeza drafter Q8_0.
- Comportamiento "uncensored": se ha eliminado el rechazo (refusal) del modelo base; esto no anade capacidad, solo retira salvaguardas.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).

## Casos de uso

- Inferencia local en AMD Ryzen AI Max+ 395 (Strix Halo, 128 GB): el artefacto esta calibrado para gfx1151 y ROCm, con 1449.9 tok/s de prompt processing (p1k) y 34.03 tok/s de generacion, lo que permite ejecutar un modelo de contexto 131072 en un equipo de escritorio sin GPU dedicada.
- Asistente de programacion local: 33.3 tok/s medios en dos prompts de codigo y soporte de tool calling (7/8) permiten integrarlo en editores o agentes de codigo que necesiten llamadas a herramientas en local.
- Analisis de documentos largos con vision: la ventana de 131072 tokens y el mmproj BF16 habilitan tareas de extraccion y resumen sobre documentos e imagenes sin trocear el contexto.
- Investigacion sobre cuantizacion: el par de repositorios (FAST vs FAST imatrix) permite reproducir el efecto de la matriz de importancia a igualdad de bits por peso, util para estudiar tecnicas de cuantizacion de 4 bits.
- Evaluacion de decodificacion especulativa MTP: los parches incluidos y las cifras de aceptacion (0.36 -> 0.94) sirven como banco de pruebas para tecnicas de drafting en arquitecturas experimentales.
- Agentes multi-turno con cache de prompt: la reutilizacion de 6961/6986 tokens en el segundo turno reduce el coste de conversaciones largas con historial estable.
- Entornos de investigacion sin filtros de rechazo: el autor lo etiqueta explicitamente como artefacto de investigacion para contextos donde la ausencia de guardrails sea deliberada y controlada.

## Benchmarks y rendimiento

Calidad (WikiText-2 raw, held-out, `-c 512`):

| Build | PPL | Delta |
|---|---|---|
| FAST sin imatrix (repo hermano) | 5.3465 ± 0.034 | — |
| FAST imatrix (este repo) | 5.0337 ± 0.031 | -5.9% |
| Head 4-bit completa con imatrix (referencia) | 5.1075 | +1.5% frente a head Q6_K |

Rendimiento medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una peticion a la vez (2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 1449.9 |
| Prompt tok/s (p8k) | 1558.4 |
| Generacion tok/s (p1k) | 34.03 |
| Generacion tok/s (p8k) | 33.15 |
| Generacion de codigo tok/s | 33.3 (media de 2 prompts) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |

Decodificacion especulativa MTP (completion de 160 tokens, `-c 2048`, prompt neutro, `cache_prompt:false`, cabeza Q8_0):

| Modo | Aceptacion | tok/s |
|---|---|---|
| Sin draft | — | 24.9 |
| `--spec-type draft-mtp` | 0.94 | 31.80 (+27.7%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/GTT estimada: el archivo principal ocupa 87.9 GiB (4.27 bpw) y el repositorio completo 95.3 GB; se necesita un equipo con al menos 128 GB de memoria unificada para cargar el modelo con contexto de 131072 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con ROCm. No hay datos de funcionamiento en NVIDIA ni en GPUs dedicadas.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.) por el tamano de 87.9 GiB; el caso de uso previsto es un SoC con memoria unificada de 128 GB.
- Despliegue: requiere el fork `kingjones30/ROCmFPX` de llama.cpp (rama `main`) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`; stock llama.cpp no carga el archivo. El autor ofrece tambien Super Roc (`superroc serve`) y soporte via Lemonade (`lemonade pull Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix`).
- Parches obligatorios antes de compilar: `qwen4exp-qsa-checkpoint-fix.patch` siempre, y `qwen4exp-mtp-graph-fork.patch` si se usa `--spec-type draft-mtp`.
- Latencia y throughput: 1449.9-1558.4 tok/s de prompt processing, 33.15-34.03 tok/s de generacion, 13 s de carga en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (FAST imatrix, ROCmFP4) | no disponible | 131072 | 5.0337 ± 0.031 | qwen-community-1.0 | GGUF para ROCmFPX / Strix Halo |
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF (repo hermano) | no disponible | 131072 | 5.3465 ± 0.034 | qwen-community-1.0 | GGUF para ROCmFPX / Strix Halo |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | qwen-community-1.0 | pesos originales en Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | modelo intermedio sin cuantizar |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos base, por lo que la comparativa se limita a variantes de la misma familia y a la receta de cuantizacion.

## Limitaciones y advertencias

- Artefacto de investigacion: el comportamiento de rechazo ha sido eliminado. Esto no anade capacidad, solo retira salvaguardas; el autor advierte de usarlo de forma deliberada y asumir la responsabilidad de la salida.
- No es compatible con llama.cpp estandar: requiere el fork ROCmFPX con la arquitectura `qwen4exp` y los tipos ROCmFP4, ademas de los parches obligatorios. Cualquier intento de carga con binarios upstream fallara.
- Plataforma muy restringida: solo hay mediciones en Ryzen AI Max+ 395 (gfx1151) con ROCm; no hay datos de otros aceleradores.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; el modelo base es experimental (`qwen4exp`).
- Idiomas: no se informa de los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Licencia: qwen-community-1.0 (etiquetada como `other`); deben revisarse las condiciones de uso comercial de esa licencia comunitaria antes de desplegar en produccion. La variante "uncensored" puede ademas incumplir las politicas de uso aceptable del modelo original.
- La imatrix se calculo sobre el modelo de 4 bits y no sobre BF16 por limitaciones de memoria (tabla PLE de 51.2B y techo de 128 GB de GTT); una fuente de mayor precision probablemente mejoraria algo mas la perplejidad.
- Las cifras de rendimiento corresponden a una sola peticion concurrente y a un binario concreto (Super Roc 0.20.2); no hay datos de concurrencia ni de latencia bajo carga.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo intermedio uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Repo hermano (FAST sin imatrix): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Cabezas MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork de llama.cpp (ROCmFPX): https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Corpus de calibracion (bartowski): https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
