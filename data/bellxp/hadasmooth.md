# BellXP/HadaSmooth

## Resumen

HadaSmooth (repositorio BellXP/HadaSmooth en Hugging Face, asociado al trabajo *Incoherent Feedback: Decoupling Common-Mode Gradients at Softmax Boundaries*, arXiv:2612.31016) es un conjunto de checkpoints de preentrenamiento bajo licencia Apache-2.0 que giran en torno a una innovacion concreta: aplicar una transformada de Hadamard (HadaSmooth) en la frontera softmax de la LM-head para reducir las "massive activations" y desacoplar los gradientes de modo comun. El repositorio publica dos familias: una suite de 9B MoE (8,02B parametros totales, 1,24B activos, arquitectura mHC + MLA) entrenada con 134,2B tokens, y una suite de 3B-A0,5B MoE (2,95B-3,00B totales, 0,49B activos, Transformer Pre-RMSNorm con RoPE) con 15 variantes de enrutamiento entrenadas con 10B tokens de FineWeb-Edu cada una.

El modelo resuelve un problema de ingenieria practico: en modelos MoE, los picos de activacion en las fronteras softmax degradan de forma severa la cuantizacion post-entrenamiento (PTQ). Con HadaSmooth, el brazo 9B reduce el pico de activacion de 84,8 a 8,94-9,97 y la cuota Top-1 de la capa 24 de 0,2837 a 0,00137, lo que eleva una cuantizacion W8A8 estatica de 49,70% a 55,07% en Avg8 de 8 tareas. Es relevante ahora porque demuestra que una intervencion puramente de arquitectura/entrenamiento puede cerrar buena parte de la brecha de cuantizacion int8 sin sobrecoste de inferencia (la Hadamard se pliega offline en los pesos BF16).

No es un modelo de proposito general listo para producto: son checkpoints de investigacion con entrenamiento corto, solo ingles y dos de las variantes marcadas por el propio autor como diagnosticas y no aptas para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE. Suite 9B: mHC + MLA. Suite 3B: Transformer Pre-RMSNorm, 16 capas, 16 cabezas MHA, QK-RMSNorm, RoPE |
| Parametros totales | 9B: 8,02B. 3B-A0,5B: 2,95B-3,00B segun variante |
| Parametros activos | 9B: 1,24B. 3B-A0,5B: 0,49B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 estatica evaluada; cuantizacion post-entrenamiento (PTQ) con HadaSmooth incrustada en la LM-head y en el router; no se publican recetas GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, cargadores puros en PyTorch (`modeling_mhc_moe.py`, `modeling_3b_moe.py`); tamano del repo 136,9 GB (nota de la model card: ~131 GB) |

## Arquitectura y entrenamiento

La suite de 9B (3 brazos, ~48 GB) usa una arquitectura MoE con mHC y MLA, tokenizador `deepseek-ai/DeepSeek-V3`, optimizador Muon y 134,2B tokens de preentrenamiento (seed=1234). Sus brazos aislan dos cambios en la LM-head: la transformada HadaSmooth H1280 = H20 x H64 y la congelacion de la gamma de la RMSNorm final. Las variantes HadaSmooth almacenan los pesos sin transformar W y pliegan W_deploy <- (W_fp32 H_fp32)_bf16 offline, de modo que en inferencia no hay coste adicional por la Hadamard. El gradient descent se analiza en terminos de decoupling de gradientes de modo comun en la frontera softmax ("incoherent feedback") y se usan tambien tecnicas de router EMA (centrado del router mediante media movil exponencial de media cero).

La suite 3B-A0,5B (15 brazos bajo `3B-moe/`, ~83 GB) son Transformers Pre-RMSNorm de 16 capas con MHA de 16 cabezas, QK-RMSNorm y RoPE, tokenizador `huggyllama/llama-7b`, entrenados 10,0B tokens por brazo sobre FineWeb-Edu (seed=42) ademas de los datasets listados allenai/dolma3_mix-6T y allenai/olmo-mix. Cubre factorialmente cuatro regimenes de enrutamiento: No-Aux+EMA, 1-Shared+Top-7, Switch softmax+Aux y DeepSeek Sigmoid+ALF, combinados con HadaSmooth y router EMA. Dos checkpoints `sigmoid-alf-*-pinned` son pruebas de frontera de la Proposicion 2(iii) del paper: el pinning EMA de media cero empeora el router Sigmoid+ALF no invariante a desplazamientos (+0,016 nat de perdida) y no deben usarse en despliegue.

## Capacidades

- Generacion de texto autoregresiva en ingles con modelos MoE dispersos (2,95B-8,02B totales, 0,49B-1,24B activos).
- Inferencia pura en PyTorch con solo `torch` y `safetensors` (mas `transformers` y `huggingface_hub` para tokenizacion y descarga), sin dependencias de Megatron-LM ni Transformer Engine.
- Pliegue offline de la Hadamard (`fold_hadamard=True`) y del centrado EMA del router como bias fp32 pre-gating estatico (`fold_router_ema=True`), para inferencia sin coste extra.
- Enrutamiento MoE con regimenes comparables in situ: No-Aux, 1-Shared+Top-7, Switch softmax+Aux y Sigmoid+ALF.
- Cuantizacion int8 W8A8 estatica con HadaSmooth incrustada, evaluada en los brazos de 9B.
- No consta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion en cuantizacion PTQ de MoE: los brazos de 9B con y sin HadaSmooth (y con gamma congelada) permiten reproducir la comparativa BF16 frente a W8A8 estatica y frente a W8A8 con SQ, midiendo el efecto de HadaSmooth sobre loss de validacion y Avg8 con la misma semilla y presupuesto de tokens.
- Estudio de "massive activations" y gradientes de modo comun: los checkpoints son un banco de pruebas controlado para medir estadisticas de activacion (cuota Top-1 de la capa 24, pico absoluto de x) y comparar mecanismos de regularizacion en la frontera softmax.
- Ablaciones de diseno de router MoE: los 15 brazos de 3B-A0,5B permiten comparar No-Aux+EMA, 1-Shared+Top-7, Switch y Sigmoid+ALF con el mismo presupuesto (10B tokens, seed=42), incluyendo el termino de balanceo (Term A) y el porcentaje de expertos muertos.
- Baseline de referencia para nuevos metodos de ortogonalizacion o precondicionamiento: el uso de Muon y la transformada de Hadamard offline sirven como punto de partida reproducible para comparar optimizadores y proyecciones en modelos MoE pequenos y medianos.
- Reproducibilidad de resultados del paper arXiv:2612.31016: el codigo se publica en github.com/BellXP/IncoherentFeedback y los checkpoints permiten verificar las tablas 1 y 2 sin reentrenar.
- Demostracion tecnica de PTQ sin sobrecoste de runtime: los brazos 9B-hadasmooth pueden emplearse para validar pipelines de despliegue int8 en los que el pliegue de la Hadamard se hace en tiempo de exportacion de pesos, no en inferencia.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a `Avg8` zero-shot (media de `lambada_openai`, `arc_challenge`, `arc_easy`, `hellaswag`, `winogrande`, `piqa`, `boolq` y `openbookqa`) con `lm-evaluation-harness` y `limit=None`.

Tabla 1 - Suite 9B MoE (3 brazos, 134,2B tokens):

| Brazo | Val loss | Cuota Top-1 L24 | Pico abs(x) | BF16 Avg8 | W8A8 estatica Avg8 | W8A8 + SQ (0 overhead) |
|---|---:|---:|---:|---:|---:|---:|
| 9B-baseline | 2,0682 | 0,2837 | 84,8 | 61,58% ± 0,43% | 49,70% ± 0,43% | 59,83% ± 0,43% |
| 9B-hadasmooth | 2,0700 | 0,00526 | 9,97 | 61,28% ± 0,43% | 55,04% ± 0,44% | 60,45% ± 0,43% |
| 9B-hadasmooth-frozen-gamma | 2,0703 | 0,00137 | 8,94 | 61,89% ± 0,43% | 55,07% ± 0,44% | 60,56% ± 0,43% |

Tabla 2 - Suite 3B-A0,5B (4 brazos clave, 10,0B tokens por brazo):

| Subcarpeta | Regimen | Val@9536 | Expertos muertos | Term A | BF16 Avg8 |
|---|---|---:|---:|---:|---:|
| 3B-moe/noaux-router-ema | No-Aux + Router EMA | 2,2691 | 0,00% | 0,00033 | No evaluado |
| 3B-moe/switch-hadasmooth-router-ema | Switch + HadaSmooth + Router EMA | 2,2699 | 0,00% | 0,00039 | 47,22% ± 0,43% |
| 3B-moe/sigmoid-alf-hadasmooth | Sigmoid+ALF + HadaSmooth | 2,2595 | 0,00% | 0,28367 | 47,92% ± 0,43% |
| 3B-moe/sigmoid-alf-hadasmooth-router-ema-pinned | Solo diagnostico | 2,2753 | 0,00% | 0,00052 | 47,46% ± 0,43% |

No se publican resultados de MMLU, HumanEval, GSM8K ni de longitud contextual en la informacion disponible. Tampoco hay comparativa con modelos externos en los datos proporcionados.

## Requisitos de hardware

- Suite 9B (8,02B parametros totales): en BF16 los pesos ocupan aproximadamente 16 GB (mas estados de activacion y KV cache); la carga de un solo brazo desde el repo ocupa ~48 GB en disco para los tres. El repositorio completo ronda 131-137 GB, por lo que la descarga debe hacerse de forma selectiva con `subfolder` o `allow_patterns`.
- Suite 3B-A0,5B: un brazo individual ocupa ~5,5 GB en disco; el subconjunto `3B-moe/` completo ronda 83 GB. En BF16 los pesos son ~6 GB para 3B totales.
- Cabe en GPU de consumo: los brazos de 3B (0,49B activos) son viables en tarjetas con 8-12 GB de VRAM en BF16 y en 6-8 GB con cuantizacion int8; el 9B no cabe comodamente en tarjetas de 8-12 GB en BF16.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano de modelo y formato BF16, una A100 40/80GB, H100 o L40S son opciones razonables para el 9B; los brazos 3B pueden ejecutarse en RTX 3090/4090.
- Opciones de despliegue: los autores publican cargadores puros en PyTorch (`modeling_mhc_moe.py` y `modeling_3b_moe.py`) con `dtype=torch.bfloat16`, `device="cuda"`, `fold_hadamard=True` y `fold_router_ema=True`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HadaSmooth 9B (mHC + MLA MoE) | 8,02B / 1,24B | no disponible | BF16 Avg8 61,28%-61,89%; W8A8 55,04%-55,07% | Apache-2.0 | HF BellXP/HadaSmooth, repo de 136,9 GB con descarga selectiva |
| HadaSmooth 3B-A0,5B (Pre-RMSNorm MoE) | 2,95B-3,00B / 0,49B | no disponible | BF16 Avg8 47,22%-47,92% | Apache-2.0 | Subcarpetas `3B-moe/` del mismo repo |
| Modelos MoE de referencia (tamano similar) | no disponible | no disponible | no disponible | no disponible | no identificados en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (MoE de ~3B y ~8B con activos bajos, por ejemplo familias tipo Qwen/Mixtral reducido) no puede completarse con los datos disponibles: la model card no ofrece tablas comparativas frente a terceros, solo brazos internos.

## Limitaciones y advertencias

- Son checkpoints de investigacion con presupuesto de entrenamiento corto (134,2B tokens en 9B, 10B tokens por brazo en 3B), lo que limita su calidad frente a modelos de produccion del mismo tamano.
- Solo entrenados en ingles; no hay soporte multilingue documentado.
- Dos checkpoints (`3B-moe/sigmoid-alf-*-pinned`) estan marcados explicitamente como tests diagnostico de frontera y no deben desplegarse: el pinning EMA de media cero empeora la perdida (+0,016 nat) en routers Sigmoid+ALF no invariantes a desplazamientos.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta para produccion.
- La cuantizacion evaluada se limita a W8A8 estatica (con y sin SQ); no hay recipes publicadas de GGUF, AWQ, GPTQ ni de cuantizacion de KV cache.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de seguridad, sesgo o veracidad en la informacion disponible; dado el entrenamiento con FineWeb-Edu y mezclas web, cabe esperar sesgos tipicos de corpus web no auditados.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio, por lo que no deben asumirse en integraciones.
- El repositorio completo es muy grande (~131-137 GB) y tiene 0 descargas y 0 likes: no hay validacion de la comunidad ni estabilidad de API garantizada (depende de `trust_remote_code` y de cargadores externos).
- El nombrado de ficheros difiere entre la model card (BellXP/IncoherentFeedback) y el ID de Hugging Face (BellXP/HadaSmooth); hay que verificar las rutas antes de automatizar descargas.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/HadaSmooth
- Paper: https://arxiv.org/abs/2612.31016
- Codigo: https://github.com/BellXP/IncoherentFeedback
- Tokenizador 9B: https://huggingface.co/deepseek-ai/DeepSeek-V3
- Tokenizador 3B: https://huggingface.co/huggyllama/llama-7b
- Datasets: https://huggingface.co/datasets/allenai/dolma3_mix-6T · https://huggingface.co/datasets/allenai/olmo-mix · https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
