# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantización GGUF del modelo Qwen3.8-27B, publicada por el usuario 1bit-MONSTER. Se trata de una cuantización k-quant estándar Q4_K_M del modelo completo —incluida la cabeza de predicción multi-token (MTP, bloque `blk.64`)— con ese bloque MTP fijado en Q6_K en lugar de Q4_K_M. El resultado ocupa 15,73 GiB en disco y está pensado para decodificación especulativa con el drafter integrado en el propio archivo.

El modelo base es Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parámetros con vocabulario de 248.320 tokens y licencia Apache 2.0. La cuantización está orientada a hardware de consumo y a iGPU (el autor la valida en un Strix Halo con Radeon 8060S, gfx1151), y su interés principal es que permite activar decodificación especulativa MTP sin un modelo drafter separado, lo que eleva la velocidad de decodificación de 12,51 a 18,93 tok/s en esa plataforma.

Es relevante ahora porque el autor publica métricas reproducibles de fidelidad (KLD frente a BF16) y de velocidad, y porque documenta explícitamente que esta variante prioriza velocidad de prefill y decodificación con drafting sobre la fidelidad por byte: el propio autor recomienda `UD-Q4_K_M` de Unsloth o `Q5_K_M` + MTP `Q6_K` si lo que importa es la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con cabeza de predicción multi-token (MTP) en el bloque `blk.64` |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el autor evalúa con `-c 512` y sirve con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M para el tronco; Q6_K para el bloque MTP (`blk.64`, 15 tensores, 8 cuantizables) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15,73 GiB en disco; repo de 16,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B parámetros de la familia Qwen3.8, con un vocabulario de 248.320 tokens. Esta publicación no entrena el modelo: es una cuantización k-quant del checkpoint BF16 fusionado (`Qwen3.8-27B-BF16-merged.gguf`), que el autor usa como referencia de fidelidad. El tronco completo se cuantiza a Q4_K_M y el bloque MTP `blk.64` (15 tensores, de los cuales 8 son cuantizables) se mantiene a Q6_K, con un coste de 0,08 GiB adicional sobre un Q4_K_M plano.

La innovación técnica destacable es el uso de la cabeza MTP integrada en el archivo como drafter para decodificación especulativa: con `--spec-type draft-mtp --spec-draft-n-max 3`, el servidor verifica hasta tres posiciones draft por paso. El autor señala que un tronco Q4_K uniforme verifica las posiciones draft de forma más barata que un tronco con cuantización mixta (i-quant), lo que explica que esta variante logre la mayor velocidad de decodificación con drafting medida en su escalera de cuantizaciones (19,18 tok/s frente a 14,17 tok/s de `UD-Q4_K_M`) y un 62 % más de prefill (609 frente a 376 pp512). No se dispone de datos sobre el corpus de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa con drafter MTP embebido en el GGUF, sin necesidad de un modelo draft separado.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de cuantización k-quant y ejecución en llama.cpp / 1bit engine.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Servicio de chat local en iGPU: el archivo cabe en 15,73 GiB y el autor lo valida en un Strix Halo (Radeon 8060S) con `llama-server -ngl 99 -c 4096`, alcanzando 18,93 tok/s con drafting MTP activado, adecuado para asistentes conversacionales de un solo usuario.
- Decodificación especulativa sin drafter externo: al incluir la cabeza MTP en el propio GGUF, se puede activar `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp sin gestionar un segundo modelo, lo que simplifica el despliegue en entornos con memoria limitada.
- Procesamiento por lotes con prefill intensivo: el autor mide 560,3 tok/s de prefill (pp512) y un 62 % más que `UD-Q4_K_M`, lo que lo hace adecuado para tareas de resumen o clasificación con prompts largos donde el coste dominante es el prefill.
- Evaluación y benchmarking reproducible de cuantizaciones: el autor publica el protocolo exacto (`llama-perplexity` con `--kl-divergence`, 16 chunks × 512 posiciones sobre `wiki.test.raw`, referencia BF16 con sha256), lo que permite replicar la comparación de fidelidad en otras máquinas.
- Prototipado de agentes o pipelines de generación de texto en inglés: el modelo base es de 27B con vocabulario de 248.320 tokens y licencia Apache 2.0, por lo que puede integrarse en prototipos comerciales; las capacidades de tool calling no están confirmadas en la información disponible.
- Despliegue en hardware consumer con cuantización agresiva: Q4_K_M reduce el peso a 15,73 GiB, lo que permite ejecutar un modelo de 27B en GPUs de 16-24 GB de VRAM o en iGPU con memoria unificada.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización y de velocidad:

| Metrica | Valor |
|---|---|
| Mean KLD (vs BF16) | 0,020742 ± 0,000743 |
| Same top-1 token | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| Mean PPL(Q) | 7,510092 ± 0,296156 |
| Mean PPL(base) | 7,457703 ± 0,293709 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |
| Prefill pp512 | 560,3 ± 65,5 tok/s |
| Decode plano (sin drafter) | 12,51 tok/s |
| Decode con drafting MTP | 18,93 tok/s |
| Aceptación de draft | 335 / 885 = 37,85 % |

Instrumento: `llama-perplexity` 0.8.0-dev (commit `8a263c4fa`), solo CPU (`-ngl 0`, 16 hilos), 16 chunks × 512 = 4.080 posiciones sobre `wiki.test.raw`, contra el vocabulario completo de 248.320 tokens. Velocidad medida en Strix Halo (Radeon 8060S, gfx1151) con el mismo build. El autor advierte de que `llama-perplexity` no carga el bloque `blk.64`, por lo que la columna KLD no refleja el efecto de fijar el MTP a Q6_K.

## Requisitos de hardware

- VRAM estimada: 15,73 GiB de pesos en disco; con overhead de contexto y KV cache, el autor sirve con `-c 4096` en un Strix Halo con memoria unificada. No se especifica el consumo total de VRAM.
- GPU recomendadas: el autor valida en iGPU Radeon 8060S (Strix Halo, gfx1151). No se publican mediciones en A100, H100 ni RTX 4090.
- GPU consumer: por tamaño (15,73 GiB) cabe en GPUs de 16 GB o más (por ejemplo, RTX 4080/4090 de 16-24 GB), aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-perplexity`) y el 1bit engine en la ruta GGUF; el autor menciona "HRX GPU (llama.cpp GGUF route in the 1bit engine)". No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 560,3 tok/s de prefill y 12,51 tok/s de decode plano o 18,93 tok/s con drafting MTP en Strix Halo, con aceptación de draft del 37,85 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (same top-1) | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B Q4_K_M + MTP Q6_K (este) | 27B | No disponible | 93,627 % | 15,73 GiB | Apache 2.0 | Rápido con drafting (18,93 tok/s) y prefill (560,3 tok/s) |
| Unsloth UD-Q4_K_M | 27B | No disponible | 95,980 % | 15,43 GiB | Apache 2.0 | 0,31 GiB más pequeño, 2,13× menor KLD, +2,35 pt top-1 |
| Q5_K_M + MTP Q6_K (k-quant) | 27B | No disponible | 95,833 % | 18,23 GiB | Apache 2.0 | Mejor fidelidad entre k-quants planos |
| Q4_K_M plano | 27B | No disponible | No disponible | 15,65 GiB (implícito) | Apache 2.0 | Control de prefill: 563,8 ± 79,2 pp512 |

Los datos de comparación proceden de la propia model card del autor. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Fidelidad por debajo del umbral de calidad del autor: 93,627 % same top-1 frente a un listón del 95 %; el autor lo describe como "below our quality bar" y lo recomienda para velocidad, no para calidad.
- `UD-Q4_K_M` de Unsloth es 0,31 GiB más pequeño, tiene 2,13× menor KLD (0,009719 frente a 0,020742) y +2,35 puntos de same top-1, con +0,30 tok/s en decode plano.
- El instrumento de fidelidad (`llama-perplexity`) no carga el bloque `blk.64`, por lo que la métrica KLD no evalúa la cabeza MTP; fijarla a Q6_K solo afecta a bytes y comportamiento de drafting.
- Solo inglés declarado; no hay datos de rendimiento multilingüe.
- No hay benchmarks de tareas (razonamiento, código, matemáticas) publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Las mediciones de velocidad se tomaron en una máquina compartida (Strix Halo) usando el máximo de 5 repeticiones; el autor advierte de que las muestras bajas son contaminación.
- Longitud de contexto máxima del modelo base: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página del autor: https://huggingface.co/1bit-MONSTER
