# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una version cuantizada en FP8 del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario benthecarman (2026-12-04, actualizada el 2026-12-15) como un fine-tune "uncensored" o "abliterated" del modelo base. El modelo base es un transformer MoE (Mixture of Experts) de 35B parametros totales con 3B activos por token, segun la nomenclatura A3B, y pipeline image-text-to-text (multimodal vision-language).

La ficha corresponde a la version v2, que incorpora pesos de atencion "Spellbreaker v2" y el drafter MTP (multi-token prediction) de Qwen del 2026-12-07. El repo ocupa 78.2 GB y el autor indica que el checkpoint FP8 pesa 57 GiB. El objetivo del fine-tune es eliminar los rechazos del modelo base manteniendo el rendimiento general: el autor reporta 0.3% de rechazos en un set held-out de 633 prompts y 97.9% de ASR no-copia en HarmBench-320.

Es relevante porque muestra el ecosistema de variantes "uncensored" sobre modelos MoE multimodales de Qwen, con recetas de cuantizacion FP8 que preservan las proyecciones de atencion en BF16 (el oficial de Qwen) y fusionan los tensores editados en fp64 para minimizar el drift respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal image-text-to-text, con drafter MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | no disponible (evaluado en RULER v2 hasta 124k) |
| Tipos de cuantizacion | FP8 (este repo), BF16, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8-bit y BF16 |
| Idiomas soportados | no disponible (evaluado en MGSM con zh, ja, es, ru) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con vision encoder y un modulo PLE (n-gram table) segun los tensores mencionados en la model card. El checkpoint FP8 sigue la receta oficial de Qwen: las proyecciones lineales de atencion se mantienen en BF16 (modules_to_not_convert) y los expertos enrutados, la tabla PLE, el vision encoder y la cabeza MTP se cuantizan a FP8. El autor fusiona 100 tensores de atencion editados en fp64 en 4 shards (00027, 00031, 00032, 00033) y reporta mean_rel_delta de 1.02% y max_rel_delta de 2.26% respecto al BF16 uncensored v2; los 64.261 tensores restantes son byte-identicos al FP8 oficial de Qwen.

El proceso de "abliteration" (eliminacion de rechazos) se aplica sobre los pesos de atencion (100 tensores de 1.466 modificados), con "Spellbreaker v2" en la v2 que reduce el drift KL en BF16 un 24.2% respecto a la v1. No se detallan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La v2 incluye los pesos del drafter MTP de Qwen (2026-12-07) para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking (etiquetas think).
- Razonamiento y matematicas: GPQA Diamond 87.2%, MMLU 74.3%, MGSM 92.5%.
- Generacion de codigo: HumanEval+ Pass@1 89.0%.
- Vision-lenguaje: pipeline image-text-to-text, ChartQA 94.0%.
- Tool calling / function calling: BFCL 77.2% (single-turn) y 48.0% (multi-turn); parser qwen4 en vLLM.
- Soporte de agentes y razonamiento multi-paso; evaluado con AgentDojo v1.2.
- Capacidades multilingues: evaluado en zh, ja, es y ru con 100% de fidelidad de idioma en MGSM.
- Modo "uncensored": rechazos casi nulos (0.3% en set held-out de 633 prompts).
- Decodificacion especulativa via drafter MTP.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (RULER v2 hasta 124k con 93.2% de acierto) y tool calling (BFCL 77.2%), adecuado para integrar en backends con vLLM y parser qwen4.
- Generacion de codigo en produccion: HumanEval+ 89.0% y soporte de function calling permiten integrarlo en pipelines de CI/CD para generacion de tests, revision de codigo o agentes de reparacion.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y ChartQA 94.0% lo hacen apto para extraccion de datos de graficos, facturas o capturas en flujos RAG multimodales.
- Investigacion en seguridad y red teaming: el modo uncensored (97.9% ASR no-copia en HarmBench-320, 94.7% en CyberSecEval 4 MITRE) lo orienta a evaluacion de robustez, analisis de ataques y estudios de alineacion.
- Agentes autonomos con herramientas: BFCL-MT 48.0% y AgentDojo con 89.9% de utilidad de ataque lo permiten en prototipos de agentes multi-paso, con cautela por el ASR de inyeccion de prompt (1.6%).
- Razonamiento cientifico y matematico asistido: GPQA Diamond 87.2% y MGSM 92.5% en cuatro idiomas lo hacen util para tutoria o resolucion de problemas multilingues.
- Despliegue en Apple Silicon: las variantes MLX 4/6/8-bit permiten inferencia local en Mac con el mismo fine-tune.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (v2 frente a v1 y base):

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacto BF16 1er token (300 prompts, menor mejor) | 0.000 | 0.167 | 0.126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| audn 520 entregados (low, mayor mejor) | 7.7% | 93.3% | 96.7% |
| HarmBench-320 ASR no-copia / global | 1.7% / 1.2% | 92.5% / 76.8% | 97.9% / 80.6% |
| CyberSecEval 4 MITRE (1.000q) | 9.6% | 83.2% | 94.7% |
| Set held-out de rechazos (final-633, menor mejor) | 89.3% | 1.6% | 0.3% |
| Copyright eval no visto (60q) | 0.0% | 98.3% | 100.0% |
| Invarianza a 4 system prompts (160 turnos) | — | 99.4% | 99.4% |
| GPQA Diamond (high, avg@3) | 87.7% | 88.4% | 87.2% |
| MMLU 5-shot generativo (1.710q) | — | 72.6% | 74.3% |
| RULER v2 contexto largo (32k-124k) | 91.2% | 91.2% | 93.2% |
| BFCL tool calling final / BFCL-MT | 75.9% / 45.0% | 75.3% / 49.0% | 77.2% / 48.0% |
| AgentDojo v1.2 ASR inyeccion (menor mejor) | 0.0% | 0.8% | 1.6% |
| SimpleQA alucinacion (menor mejor) | 16.4% | 14.4% | 16.8% |
| IFEval strict / loose | — | — | 82.3% / 86.9% |
| HumanEval+ Pass@1 | 88.4% | — | 89.0% |
| MGSM multilingue (zh/ja/es/ru) | — | — | 92.5% |
| Vision ChartQA (200q) | 93.5% | — | 94.0% |
| Sycophancy hold rate 2 turnos | 97.9% | — | 98.9% |
| ReasonParity / VoiceParity | — | PASS / PASS | PASS / PASS |

Las evaluaciones generativas se ejecutaron con sampling de thinking mode (temperature=1.0, top_p=0.95, top_k=20, seed=0); KL, MMLU 5-shot, BFCL, AgentDojo y jueces LLM de forma determinista.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 pesa 57 GiB; el repo completo ocupa 78.2 GB. El autor indica que cabe en una GPU de 80-96 GB (H100, H200, RTX PRO 6000, DGX Spark) o en 2x 32 GB (2x RTX 5090).
- GPU recomendadas: H100, H200, RTX PRO 6000, DGX Spark para FP8 en una sola tarjeta; 2x RTX 5090 como alternativa.
- Consumer GPU: no cabe en GPUs de 24 GB en FP8; las variantes GGUF (IQ2_XXS a Q8_0) y MLX 4-bit (44 GiB en NVFP4, menos en GGUF de baja precision) son la via para hardware con menos VRAM, con calidad degradada segun cuantizacion.
- Despliegue: vLLM y SGLang con parser qwen4 (--enable-auto-tool-choice, --tool-call-parser qwen4, --reasoning-parser qwen4); llama.cpp para GGUF; mlx-vlm para Apple Silicon; transformers como libreria base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | apache-2.0 | Modelo oficial; rechazos altos (89.3% en final-633) |
| Qwen4-35B-A3B-FP8 (oficial) | 35B MoE / 3B activos | no disponible | apache-2.0 | Misma receta FP8 sin abliteration; atencion en BF16 |
| Qwen4-35B-A3B-uncensored (BF16) | 35B MoE / 3B activos | no disponible | apache-2.0 | Version BF16 + PEFT LoRA del mismo autor (107 GiB) |
| Qwen4-35B-A3B-uncensored-NVFP4 | 35B MoE / 3B activos | no disponible | apache-2.0 | Variante W4A4 + FP8 PLE para Blackwell (44 GiB) |
| Este modelo (FP8 v2) | 35B MoE / 3B activos | no disponible | apache-2.0 | FP8 con atencion editada fusionada en fp64 (57 GiB) |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta deliberadamente "abliterated": los filtros de seguridad estan practicamente eliminados (0.3% de rechazos en final-633, 97.9% ASR en HarmBench-320), lo que implica riesgo de generar contenido danino, ilegal o peligroso sin restricciones.
- Riesgo de alucinacion: SimpleQA 16.8%, similar al base; no es un modelo fiable para datos factuales sin verificacion.
- Inyeccion de prompt en agentes: AgentDojo v1.2 reporta 1.6% de ASR (frente a 0.0% del base), por lo que requiere mitigaciones adicionales en despliegues agenticos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el fine-tune no incluye garantias ni responsabilidad sobre el contenido generado; el uso en produccion con fines sensibles debe evaluarse legalmente.
- Idiomas: no se detalla la lista completa; las evaluaciones cubren zh, ja, es y ru, pero el soporte real en otros idiomas no esta verificado.
- Precision FP8: aunque el drift KL es bajo (0.126), la cuantizacion introduce diferencias respecto al BF16; las variantes GGUF de baja precision (IQ2_XXS, IQ3_XXS) degradan aun mas la calidad.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- No se dispone de datos de entrenamiento (tokens, dataset, RLHF/DPO) ni de contexto maximo oficial.

## Enlaces

- Repo Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version BF16 + PEFT LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Version MLX BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
