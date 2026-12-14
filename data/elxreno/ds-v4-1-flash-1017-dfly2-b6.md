# ElXreno/DS-V4.1-Flash-1017-DFly2-B6

## Resumen

DS-V4.1-Flash-1017-DFly2-B6 es un modelo borrador (draft model) de decodificacion especulativa por bloques, desarrollado por ElXreno y publicado en Hugging Face. No es un modelo de lenguaje generalista, sino un componente auxiliar disenado para acelerar la inferencia del modelo objetivo `deepseek-ai/DeepSeek-V4.1-Flash-1017` mediante la tecnica DFly2, que propone bloques de hasta 5 tokens candidatos por cada pasada de verificacion. Su funcion es reducir el coste computacional de la generacion autoregresiva sin alterar la distribucion de salida del modelo principal.

El modelo parte del checkpoint `AngelSlim/DS-V4.1-Flash-DFly2-B6`, entrenado contra una version anterior del tronco DeepSeek-V4.1-Flash, y se reajusta sobre trayectorias generadas por el tronco `1017` actualizado. Este reajuste corrige el desajuste de distribucion que sufria el borrador original en tareas de invocacion de herramientas con etiquetas DSML, donde la divergencia KL del primer slot caia a niveles que degradaban la aceptacion de tokens.

La relevancia del modelo reside en su especializacion: recupera la ventaja de aceptacion de DFly2 en contextos largos (hasta 28K-30K tokens) y en flujos agenticos con multiples herramientas, manteniendo la ventaja de MLA KV a contexto completo que otros borradores de ventana local no ofrecen. Se distribuye con licencia Apache 2.0 y con sidecars cuantizados para distintos runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlyDeepseekV41DraftModel` (borrador especulativo por bloques, `block_size = 6`, 5 propuestas + 1 ancla) |
| Parametros totales | 810.948.450 entrenables (0.811B) + 13.589.544.960 congelados (13.59B en expertos enrutados) |
| Parametros activos | 810.948.450 entrenables; los 384 expertos enrutados (13.59B) permanecen congelados en FP4 |
| Longitud de contexto | Hasta 512K-1M tokens de visibilidad via taps MLA KV e indexer (capas 28, 32, 36; `index_topk = 512` + ventana local de 128) |
| Tipos de cuantizacion | FP32 (maestros), BF16 (mezcla), FP4 e2m1 + ue8m0 (expertos enrutados), MXFP4 (GGUF), Q8_0 / F32 (densos GGUF), EXL3 trellis K=1..4 |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards canonicos), GGUF, EXL3 |

## Arquitectura y entrenamiento

El modelo implementa la clase `DFlyDeepseekV41DraftModel` con `block_size = 6`, lo que significa que genera 5 propuestas de tokens mas un token ancla por cada pasada de verificacion. La pila de bloques consta de 3 capas bidireccionales mHC (`hc_mult = 4`, Sinkhorn con 20 iteraciones) con atencion MLA y MoE: 128 expertos enrutados por capa con enrutamiento `top-3` mediante `sqrtsoftplus`, `moe_intermediate_size = 2304`, un experto compartido por capa y `swiglu_limit = 10.0`. La cabeza autorregresiva emplea Gated Attentive Hidden Correction, que combina `hidden_norm`, `embed_norm`, un delta SwiGLU y atencion cruzada a la KV de la capa 36, con atencion intra-bloque de sesgo relativo con compuertas, proyectando sobre el `output.weight` compartido del tronco.

El entrenamiento se realizo sobre un corpus 100% permisivo de codigo y tareas tecnicas de fuentes MIT, Apache-2.0 y BSD-3-Clause (biblioteca estandar de Go, `ggml-org/llama.cpp`, `aaif-goose/goose`, `Tencent/AngelSpec`, `NixOS/nixpkgs`), abarcando ingenieria de software en ingles y ruso, flujos agenticos DSML multi-herramienta, derivaciones STEM y sintesis arquitectonica entre archivos de 16K-28K tokens. Se usaron 111.511 anclas de entrenamiento (557.555 objetivos de slot en 196 trayectorias on-policy) y 14.190 anclas de validacion no vistas en 24 trayectorias. El objetivo combina destilacion de distribucion del profesor con normalizacion log-sum-exp top-64, mezclando KL forward y solapamiento TV (`0.85 * KL + 0.30 * TV`) ponderado por slots 1..5 mediante `dpace` (`alpha = 0.50`), con AdamW (`lr = 2.0e-5 -> 2.0e-6`, decaimiento coseno, warmup del 8%, batch efectivo de 64 anclas, maestros FP32 con mezcla BF16).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa por bloques (hasta 5 tokens por pasada de verificacion).
- Alineacion especifica con el tronco `DeepSeek-V4.1-Flash-1017` para trayectorias de invocacion de herramientas con etiquetas DSML.
- Soporte de contexto largo mediante taps MLA KV e indexer en las capas 28, 32 y 36 del tronco, con visibilidad de hasta 512K-1M tokens.
- Capacidad multilingue limitada a ingles y ruso en el corpus de entrenamiento.
- Integracion con runtimes AngelSpec, vLLM y SGLang mediante safetensors canonicos.
- Compatibilidad con Xolotl (rama `feat/dfly2-serve-exl3`) mediante sidecars GGUF y EXL3.
- No es un modelo de generacion autonoma: requiere el tronco objetivo para producir texto final.

## Casos de uso

- Aceleracion de inferencia en produccion: se despliega junto al tronco `DeepSeek-V4.1-Flash-1017` en vLLM o SGLang para reducir el numero de pasadas de verificacion por token generado, aprovechando los 4.656 tokens/pass en llamadas agenticas a 28K de contexto.
- Flujos agenticos con multiples herramientas: el reajuste sobre trayectorias DSML reduce la KL del primer slot de 4.379 a 0.060, lo que lo hace adecuado para pipelines donde el modelo principal invoca herramientas de forma encadenada.
- Refactorizacion de codigo entre archivos: con 5.495 tokens/pass en GGUF y 5.333 en EXL3 sobre contextos de 30K, es util en tareas de sintesis arquitectonica que requieren coherencia entre multiples ficheros.
- Servicio de bajo VRAM: el sidecar EXL3 (`dfly2-1017.exl3`, 3.10 GiB) combinado con densos `q6_K` reduce la residencia total del borrador de 8.09 GB a 4.01 GB, permitiendo desplegarlo en GPUs de gama media.
- Despliegue en entornos con restricciones de memoria: el GGUF denso (`0.87 GB`) emparejado con el pack EXL3 permite separar pesos densos y expertos segun la VRAM disponible.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible para comparar DFly2 frente a borradores de ventana local como `V41-MTP-Vision-1017` DSpark en tareas de contexto largo.

## Benchmarks y rendimiento

Resultados sobre validacion retenida (24 shards no vistos, todos los slots):

| Checkpoint | Val loss | Slot-1 KL | Suma 5-slot `1 - TV` | Tokens/pass autoregresivo |
|---|---|---|---|
| `AngelSlim/DS-V4.1-Flash-DFly2-B6` (step 0) | 0.9996 | 1.1322 | 2.9565 | 3.015 |
| `DS-V4.1-Flash-1017-DFly2-B6` (mejor) | 0.6181 | 0.5912 | 3.3153 (+0.359) | 3.366 (+0.351) |

Resultados sobre `en_agent_tool` retenido (trayectorias de invocacion DSML):

| Metrica | Antes | Despues |
|---|---|---|
| Slot-1 KL | 4.379 | 0.060 (-98.6%) |
| Suma 5-slot `1 - TV` | 2.192 | 4.613 (+2.421) |
| Tokens/pass greedy | 2.297 | 5.115 (+2.818) |

Aceptacion en contextos largos: 5.495 tokens/pass (GGUF) y 5.333 tokens/pass (EXL3) en refactorizacion entre archivos a 30K, frente a 4.971 tokens/pass del borrador `V41-MTP-Vision-1017` DSpark con ventana local de 128 tokens.

## Requisitos de hardware

- VRAM estimada: 8.09 GB para el sidecar GGUF completo con expertos MXFP4; 4.01 GB con el pack EXL3 (`3.10 GiB`) mas densos `q6_K`; 0.87 GB para el GGUF denso aislado.
- El repositorio safetensors canonico ocupa 8.8 GB en disco (8.847.248.264 bytes).
- GPUs recomendadas: A100 o H100 para despliegue con safetensors y vLLM/SGLang; RTX 4090 o similar de 24 GB para el sidecar GGUF completo; GPUs de 8-12 GB para la configuracion EXL3 reducida.
- Cabe en GPUs de consumo: si, en configuracion EXL3 o GGUF denso; el pack completo requiere al menos 8-9 GB libres.
- Opciones de despliegue: AngelSpec, vLLM, SGLang (safetensors); Xolotl rama `feat/dfly2-serve-exl3` (GGUF y EXL3).
- Latencia y throughput: no disponibles de forma absoluta; los datos publicados son de aceptacion (tokens/pass), no de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens/pass (30K refactor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DS-V4.1-Flash-1017-DFly2-B6` | 0.811B entrenables + 13.59B congelados | 512K-1M | 5.495 (GGUF) / 5.333 (EXL3) | Apache 2.0 | Hugging Face |
| `AngelSlim/DS-V4.1-Flash-DFly2-B6` | no disponible | no disponible | 3.015 (validacion general) | no disponible | Hugging Face |
| `V41-MTP-Vision-1017` DSpark | no disponible | ventana local de 128 | 4.971 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el tronco `DeepSeek-V4.1-Flash-1017` para generar texto final; su salida son propuestas de tokens.
- El corpus de entrenamiento solo cubre ingles y ruso; el rendimiento en otros idiomas no esta garantizado.
- La aceptacion depende del alineamiento exacto con el tronco `1017`; emparejarlo con versiones anteriores reintroduce el desajuste de distribucion documentado.
- El modelo no ha sido evaluado con benchmarks estandar de conocimiento (MMLU, HumanEval, GSM8K); los datos publicados son de aceptacion especulativa, no de calidad generativa.
- Riesgo de alucinacion heredado del tronco objetivo, no del borrador en si.
- La licencia Apache 2.0 cubre el borrador, pero el uso comercial del tronco DeepSeek-V4.1-Flash depende de su propia licencia.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Los sidecars GGUF y EXL3 se publican en un repositorio separado y requieren un runtime especifico (Xolotl en rama de desarrollo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElXreno/DS-V4.1-Flash-1017-DFly2-B6
- Sidecars GGUF y EXL3: https://huggingface.co/ElXreno/DS-V4.1-Flash-1017-DFly2-B6-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint de partida: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Runtime Xolotl (rama `feat/dfly2-serve-exl3`): https://github.com/ElXreno/Xolotl/tree/feat/dfly2-serve-exl3
- Paper DFly2 (referencia arXiv 2611.34776): https://arxiv.org/abs/2611.34776
- Paper AngelSpec (referencia arXiv 2607.25852): https://arxiv.org/abs/2607.25852
