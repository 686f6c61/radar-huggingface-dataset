# BellXP/IncoherentFeedback

## Resumen

IncoherentFeedback es un repositorio de checkpoints de preentrenamiento en abierto publicado por BellXP (Peng Xu y Jiacheng Sun) que acompaña al articulo arXiv:2612.31016, titulado "Incoherent Feedback: Decoupling Common-Mode Gradients at Softmax Boundaries". No es un unico modelo, sino dos suites controladas de arquitectura MoE: una suite de 9B con tres brazos (~48 GB) y una suite de 3B-A0.5B con quince brazos (~83 GB), disenadas para aislar experimentalmente el efecto de tecnicas como HadaSmooth (transformada de Hadamard antes de la LM head), router-EMA y distintas politicas de enrutamiento (Softmax sin aux-loss, 1-Shared + Top-7, Switch Softmax+Aux y DeepSeek Sigmoid+ALF).

La relevancia actual reside en que el repositorio publica pesos completos de preentrenamiento junto con cargadores en PyTorch puro (`modeling_mhc_moe.py` y `modeling_3b_moe.py`), lo que permite reproducir los experimentos del articulo y estudiar fenomenos de "massive activations" y gradientes de modo comun en la frontera softmax. La suite de 9B emplea 8.02B parametros totales con 1.24B activos y contexto de 4.096 tokens; la suite de 3B-A0.5B ronda los 2.95B-3.00B totales con 0.49B activos.

El modelo esta orientado exclusivamente a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0. Su publico natural es investigador: los checkpoints `*-pinned` estan marcados explicitamente como diagnosticos y no recomendados para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con sandwich-norm RMSNorm; suite 9B con mHC (4-stream) y Multi-Latent Attention; suite 3B con Pre-RMSNorm RoPE |
| Parametros totales | 9B: 8.022.518.373 (8.02B); 3B-A0.5B: 2.95B-3.00B segun brazo |
| Parametros activos | 9B: 1.239.542.373 (1.24B; 908.6M sin embeddings); 3B-A0.5B: ~0.49B |
| Longitud de contexto | 4.096 tokens (suite 9B, `max_position_embeddings = 4,096`) |
| Tipos de cuantizacion | PTQ con transformada de Hadamard (HadaSmooth); no se detallan formatos concretos (GGUF, AWQ, etc.) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards de hasta 4.5 GB en 9B y 3.1 GB en 3B), cargadores PyTorch puros |

## Arquitectura y entrenamiento

La suite de 9B usa un backbone de 24 capas con sandwich-norm RMSNorm, `hidden_size = 1.280` y 4-stream identity-H_res mHC. La atencion es Multi-Latent Attention con 32 cabezas, `q_lora_rank = 384`, `kv_lora_rank = 512`, `qk_nope = 128`, `qk_rope = 64` y `v = 128`. La capa 0 es un SwiGLU denso (6.400) y las capas 1-23 son MoE con 128 expertos enrutados (640), top-8 con routing sigmoide sin sesgo y `expert_bias` en fp32 con `scaling_factor = 2.5`, mas un experto compartido sin compuerta (1.280). El tokenizador es el de DeepSeek-V3 (`vocab_size = 129.280`, embeddings no atados). El entrenamiento cubre 16.000 pasos x 2.048 x 4.096 = 134.2B tokens con Muon en las matrices del tronco y AdamW en LM head, embeddings, normas, routers y parametros mHC, con inicializacion identica (`seed=1234`).

La suite de 3B-A0.5B emplea Pre-RMSNorm RoPE estandar y cubre 15 brazos entrenados durante 9.536 pasos con 10.0B tokens de FineWeb-Edu por brazo. Los datasets citados en las etiquetas son `allenai/dolma3_mix-6T`, `allenai/olmo-mix` y `HuggingFaceFW/fineweb-edu`. La innovacion tecnica central es HadaSmooth: aplicar una transformada de Hadamard (`H_1280 = H_20 ⊗ H_64` en 9B, `H_1024` en 3B) antes de la LM head, lo que reduce la participacion del pico de activacion en la capa 24 (54x menor con HadaSmooth y 207x menor con HadaSmooth + gamma congelada). En los brazos 9B el peso se exporta en crudo y requiere llamar a `fold_hadamard()`; en algunos brazos 3B el peso ya viene plegado (`W_deploy = W @ H_1024`).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y evaluacion zero-shot en tareas estandar de `lm-evaluation-harness` (lambada_openai, arc_challenge, arc_easy, entre otras del conjunto de 8 tareas citado).
- Enrutamiento MoE configurable: Softmax sin aux-loss, 1-Shared + Top-7, Switch Softmax+Aux y DeepSeek Sigmoid+ALF.
- Capacidad de investigacion reproducible: aislamiento de efectos causales (HadaSmooth, router-EMA, gamma congelada) con inicializacion y orden de datos identicos entre brazos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion academica sobre gradientes de modo comun: usar los brazos 9B-baseline, 9B-hadasmooth y 9B-hadasmooth-frozen-gamma para reproducir la Tabla 1 del articulo y medir la participacion del pico de activacion en la capa 24.
- Estudio de politicas de enrutamiento MoE: comparar los 15 brazos 3B-A0.5B (noaux, shared, switch, sigmoid-alf) bajo el mismo presupuesto de 10.0B tokens para evaluar diferencias de loss y estabilidad.
- Validacion de tecnicas de cuantizacion PTQ con Hadamard: emplear los brazos con pesos pre-plegados (`switch-hadasmooth`, `sigmoid-alf-hadasmooth`) para medir el impacto de la transformada en la precision de inferencia.
- Reproduccion de resultados con `lm-evaluation-harness`: los checkpoints 9B estan preparados para evaluacion zero-shot en 8 tareas, util para replicar cifras publicadas.
- Analisis de patologias de entrenamiento (massive activations): los checkpoints diagnosticos `*-pinned` permiten observar el colapso de routers Sigmoid+ALF no invariantes al desplazamiento cuando se fija una EMA de media cero (empeora la loss en +0.016 nat).
- Desarrollo de cargadores y tooling PyTorch: los scripts `modeling_mhc_moe.py` y `modeling_3b_moe.py` sirven como referencia para implementar mHC, MLA y MoE con routing sigmoide en PyTorch puro.
- Experimentos de continuacion de preentrenamiento: al estar bajo Apache 2.0 y en safetensors, los brazos pueden usarse como punto de partida para fine-tuning en dominios en ingles.

## Benchmarks y rendimiento

La model card menciona una evaluacion zero-shot de 8 tareas con `lm-evaluation-harness` para la suite 9B, pero el texto proporcionado se corta antes de mostrar la tabla de resultados. No se han publicado cifras numericas de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 136.9 GB; cada brazo 9B pesa ~16 GB en bf16 (48 GB para los tres) y cada brazo 3B-A0.5B ~5.5 GB en bf16. La inferencia en bf16 del 9B requiere aproximadamente 16-18 GB de VRAM; el 3B-A0.5B, unos 6-8 GB.
- GPU recomendadas: para el 9B en bf16, A100 40GB, H100 80GB o RTX 4090 24GB; para el 3B-A0.5B, RTX 4090, RTX 3090 o GPUs con 8 GB o mas.
- Cabe en GPU de consumo: si, el 3B-A0.5B en bf16 cabe en RTX 3090/4090 y en GPUs de 8-12 GB con cuantizacion; el 9B cabe en RTX 4090 en bf16 y en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: cargadores PyTorch puros incluidos (`modeling_mhc_moe.py`, `modeling_3b_moe.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IncoherentFeedback 9B | 8.02B total / 1.24B activos | 4.096 | Apache 2.0 | Suite controlada con mHC + MLA, foco en investigacion de HadaSmooth |
| IncoherentFeedback 3B-A0.5B | ~3B total / 0.49B activos | no disponible | Apache 2.0 | 15 brazos para comparar politicas de enrutamiento MoE |
| DeepSeek-V3 (tokenizador) | 671B total / 37B activos | 128K | MIT | Referencia de arquitectura MLA y routing sigmoide; no comparable en escala |
| OLMo / OLMo 2 | 7B-13B | 4.096 | Apache 2.0 | Modelos abiertos comparables en tamano y licencia, sin suite MoE controlada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse solo en ingles y con datasets web (FineWeb-Edu, Dolma, OLMo-mix), es esperable sesgo de dominio y de idioma.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se trata de checkpoints de preentrenamiento sin ajuste por instrucciones ni RLHF.
- Limitaciones de contexto e idioma: contexto maximo de 4.096 tokens en la suite 9B y solo ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los checkpoints `*-pinned` estan marcados como diagnosticos y no recomendados para despliegue.
- Caveats para produccion: los pesos 9B con HadaSmooth requieren llamar a `fold_hadamard()` antes de la inferencia o aplicar la transformada en tiempo de ejecucion; el repositorio completo ocupa 136.9 GB y conviene descargar solo el brazo necesario con `allow_patterns` o `subfolder`. No hay soporte documentado para motores de inferencia estandar (vLLM, llama.cpp), lo que limita su uso fuera de PyTorch puro. La evaluacion zero-shot de 8 tareas aparece truncada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/IncoherentFeedback
- Articulo: https://arxiv.org/abs/2612.31016
- Codigo: https://github.com/BellXP/IncoherentFeedback
- Dataset: https://huggingface.co/datasets/allenai/dolma3_mix-6T
- Dataset: https://huggingface.co/datasets/allenai/olmo-mix
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
