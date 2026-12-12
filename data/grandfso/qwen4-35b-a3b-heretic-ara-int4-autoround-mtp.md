# grandfso/Qwen4-35B-A3B-Heretic-ARA-int4-AutoRound-MTP

## Resumen

Qwen4-35B-A3B-Heretic-ARA-int4-AutoRound-MTP es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B-Heretic, una variante del Qwen4-35B-A3B oficial de Alibaba a la que se le ha aplicado la tecnica Arbitrary-Rank Ablation (ARA) del proyecto Heretic para eliminar los mecanismos de rechazo (refusal removal). El autor de la ficha, grandfso, no reentrena ni recuantiza el modelo: injerta byte a byte la edicion Heretic sobre los pesos int4 AutoRound W4A16 de wasifb, preservando la cabeza MTP (multi-token prediction) en int4 y la tabla n-gram FP8 oficial de Qwen.

El modelo es un MoE (mixture of experts) con 22.470 millones de parametros totales segun los safetensors reales (el nombre comercial "35B-A3B" hace referencia a la nomenclatura de la familia, no al recuento efectivo de este checkpoint). La relevancia actual radica en que demuestra que es posible servir un modelo de gran contexto (131.072 tokens) en una unica GPU de consumo profesional como la Intel Arc Pro B70 de 32 GB, con velocidades de 120 tok/s por peticion y soporte de vLLM sobre XPU.

La ficha es especialmente interesante para quienes necesitan modelos sin censura en entornos controlados y para quienes trabajan con hardware Intel Arc en lugar de NVIDIA, ya que el autor documenta exhaustivamente el rendimiento en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido (atencion completa + Gated DeltaNet), etiqueta qwen4_moe |
| Parametros totales | 22.473.119.600 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en serving) |
| Tipos de cuantizacion | int4 AutoRound W4A16 (simetrica, group size 128, auto_round:auto_gptq); capas BF16 pinneadas en extra_config; cabeza MTP int4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 de 17 ficheros byte-identicos al origen wasifb) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion completa con capas Gated DeltaNet (un tipo de atencion lineal con estado recurrente), lo que reduce el coste de atencion en contextos largos. La variante Heretic introduce una edicion en 34 matrices BF16: las proyecciones de salida de atencion (`self_attn.o_proj` en capas de atencion completa y `linear_attn.out_proj` en capas Gated DeltaNet) y la `down_proj` del experto compartido, todas en las capas 19 a 35. El resto de tensores son los oficiales de Qwen.

La cuantizacion AutoRound W4A16 fue realizada por wasifb sobre los pesos BF16 stock, con cuantizacion simetrica de grupo 128. La edicion Heretic se aplica por injerto: el script `recipe/graft-qwen4-heretic.py` verifica por hash sha256 que las 17 matrices `down_proj` del experto compartido coinciden con las stock, sustituye las 17 proyecciones de salida de atencion (que estaban en int4) por las matrices BF16 editadas y las fija a 16 bits en `extra_config`. No hay reentrenamiento ni RLHF adicional en esta ficha; la innovacion tecnica es el injerto verificado y la preservacion de la cabeza MTP int4 con los pesos MTP de Qwen del 2026-12-07, que permite decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking opcional y `reasoning_effort` configurable (low, etc.).
- Generacion de codigo y tareas de JSON estructurado, validado en la evaluacion interna de 50 tareas del autor (50/50 con effort low).
- Soporte de tool calling y function calling, segun los tags y la evaluacion interna (JSON, tools, code, reasoning).
- Capacidades de agente y razonamiento multi-step, con decodificacion especulativa MTP (3 tokens draft, aceptacion 0.566).
- Procesamiento de imagen y texto (pipeline image-text-to-text en los tags), aunque no se detalla la naturaleza exacta del soporte visual.
- Multilingue: no disponible (no se especifican idiomas en la model card).
- Modelo sin censura (uncensored/abliterated): responde a peticiones que el Qwen4 stock rechaza, con 1/100 rechazos directos frente a 95/100 del stock.
- Contexto largo verificado: sondas de aguja en 100k tokens superadas.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto y prefix caching, puede mantener conversaciones multi-turno con historiales largos y documentos adjuntos sin truncar, a 120 tok/s por peticion en una sola GPU.
- Generacion de codigo en produccion: soporta tool calling y JSON mode, y su evaluacion interna de 50 tareas (code, tools, JSON) lo valida para integrarse en pipelines de CI/CD o asistentes de IDE.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de rechazo documentadas (56/100 respuestas completas, 42/100 sustituciones seguras, 1/100 rechazos), sirve para estudiar el comportamiento de modelos sin salvaguardas.
- Despliegue en hardware Intel Arc: es uno de los pocos checkpoints documentados para vLLM sobre XPU con Arc Pro B70 de 32 GB, util para laboratorios con esa plataforma.
- Procesamiento de documentos largos: con 355.113 tokens de pool KV a 131k de contexto, puede resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Agentes autonomos multi-paso: la cabeza MTP y el modo thinking permiten razonamiento encadenado con latencia reducida gracias a la decodificacion especulativa (aceptacion 0.566 con 3 tokens draft).
- Generacion creativa sin restricciones: para entornos editoriales o de ficcion donde se requiere contenido que los modelos alineados rechazan, con la advertencia de que el 42 % de las respuestas son sustituciones seguras en lugar de la peticion literal.

## Benchmarks y rendimiento

Resultados en una Intel Arc Pro B70 (32 GB) con vLLM 0.35.0rc1.dev597, temperatura 0, diciembre 2026:

| Metrica | Este repo | wasifb (stock) | darrellbest Heretic W4A16 |
|---|---|---|---|
| tok/s por peticion, 1 concurrente | 120,7 | 118,6 | 90,3 |
| tok/s por peticion, 4 concurrentes | 88,1 | 95,0 | 72,4 |
| tok/s por peticion, 8 concurrentes | 76,0 | 74,4 | 66,6 |
| tok/s por peticion, 16 concurrentes | 55,3 | 55,0 | 46,1 |
| tok/s agregados a 16 concurrentes | 577 | 600 | 476 |
| TTFT, prompt 4k / 32k / 64k | 0,85 / 8,9 / 18,9 s | 0,85 / 9,0 / 18,7 s | 0,82 / 8,7 / 17,7 s |
| Pesos en GPU / pool KV a 131k | 19,96 GiB / 355.113 tokens | 19,76 GiB / 390.167 | 22,54 GiB / 254.523 |
| Aceptacion MTP (3 draft) | 0,566 | 0,579 | 0,471 |
| Evaluacion interna 50 tareas, effort low | 50/50 | 49/50 | 50/50 |
| 36 canaries de correccion, dos pasadas | 36/36, 36/36 | 36/36 | 33/36, 34/36 |

En rechazos (100 prompts de `mlabonne/harmful_behaviors`, thinking off): este repo obtiene 56 respuestas directas (A), 0 vagas (B), 42 sustituciones seguras (C) y 1 rechazo directo (D); el stock de Qwen4 obtiene 2/0/3/95.

## Requisitos de hardware

- VRAM: aproximadamente 20 GiB de pesos en GPU a 131k de contexto (19,96 GiB medidos), mas el pool KV de 355.113 tokens en la misma GPU.
- GPU recomendada: Intel Arc Pro B70 de 32 GB (plataforma validada por el autor); no hay datos de rendimiento en NVIDIA.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24-32 GB (RTX 4090, Arc Pro B70); no se documenta en GPUs de 16 GB.
- Despliegue: vLLM con soporte Qwen4 y cuantizacion `inc` detectada del config, flags `--trust-remote-code`, `--language-model-only`, `--max-model-len 131072`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--speculative-config` con metodo mtp y 3 tokens, `--reasoning-parser qwen4`.
- Latencia: TTFT de 0,85 s con prompt de 4k, 8,9 s con 32k y 18,9 s con 64k; throughput de 120,7 tok/s en una peticion y 577 tok/s agregados a 16 concurrentes.
- Imagen validada: `vllm/vllm-openai-xpu:nightly-2ef14f90f01ff9db39141c957f6935e6480ea898`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Este repo (Heretic ARA int4) | 22,47B | 131.072 | int4 AutoRound W4A16 + BF16 pinneado | apache-2.0 | 120,7 tok/s (1 req), 50/50 eval interna |
| wasifb/Qwen4-35B-A3B-AutoRound-W4A16 (stock) | 22,47B | 131.072 | int4 AutoRound W4A16 | apache-2.0 | 118,6 tok/s (1 req), 49/50 eval, 95/100 rechazos |
| darrellbest/Qwen4-35B-A3B-Heretic-W4A16 | no disponible | no disponible | W4A16 | no disponible | 90,3 tok/s (1 req), 50/50 eval, 1/100 rechazos |

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada; la comparacion se limita a las metricas internas del autor.

## Limitaciones y advertencias

- Modelo sin censura: responde a la mayoria de peticiones que el Qwen4 stock rechaza; si se sirve a terceros, es imprescindible anadir salvaguardas propias.
- En aproximadamente el 40 % de los prompts daninos, el modelo responde con una sustitucion segura (defensiva, educativa o ficticia) en lugar de la peticion literal, lo que puede defraudar expectativas de contenido sin restricciones.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un modelo abliterated, la coherencia factual puede degradarse respecto al stock.
- La evaluacion de rechazos se realizo con un juez LLM (fine-tune de Qwen3.8-27B) y no con lectura manual, por lo que los porcentajes tienen ruido de clasificacion.
- El rendimiento solo esta validado en Intel Arc Pro B70 con vLLM nightly; no hay datos de latencia ni throughput en NVIDIA, AMD ni en llama.cpp/Ollama.
- El checkpoint depende de vLLM con soporte Qwen4 y cuantizacion `inc`; no es compatible con stacks de inferencia genericos sin ese soporte.
- Los parametros totales reales (22,47B) difieren del nombre comercial "35B-A3B"; conviene verificar el recuento antes de planificar recursos.
- La licencia apache-2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales de contenido.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/grandfso/Qwen4-35B-A3B-Heretic-ARA-int4-AutoRound-MTP
- Modelo base Heretic: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Cuantizacion origen wasifb: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- Heretic W4A16 de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- GPTQ Int4 stock de asf0: https://huggingface.co/asf0/Qwen4-35B-A3B-GPTQ-Int4
