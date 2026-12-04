# jstarks/WebBrain-LingLoop-8B-A1.3B-Weight-Space-Programming

## Resumen

WebBrain-LingLoop-8B-A1.3B-Weight-Space-Programming es una publicacion del usuario jstarks (webbrain-one) que parte de los modelos inclusionAI/Ling-3.0-tiny y webbrain-one/WebBrain-LingLoop-8B-A1.3B para producir un GGUF Q6_K "standalone" con una tecnica propia denominada Dual-Subspace Woodbury Right-Nullspace Weight Space Programming (WSP). No es un modelo entrenado desde cero, sino un "bake" o consolidacion de adaptadores en los pesos: se modifican 24 matrices concretas del modelo base y se dejan intactos el resto de tensores (incluidos los 69 expertos MoE enrutados en Q6_K). El resultado es un unico fichero GGUF que reproduce el comportamiento del modelo base con adaptadores cargados en tiempo de ejecucion, sin necesidad de cargar adaptadores.

La arquitectura subyacente es bailingmoe3_loop: un transformer hibrido con 24 capas fisicas organizadas en 6 grupos de [3 KDA + 1 MLA], con las capas 4..19 repetidas dos veces mediante un CrossPassLoopAdapter de 12,63 M de parametros en FP32. El modelo tiene ~8B parametros totales y ~1,3B activos (es un MoE disperso). El contexto no se especifica en la informacion disponible.

La relevancia de esta publicacion es metodologica: demuestra que es posible "hornear" adaptadores de bajo rango y gates de bucle en un GGUF Q6_K de forma sin perdidas (diferencia de PPL de -0,254 en WikiText-2 y diff de 0,0020 frente al adaptador en runtime), mejorando tareas de agente (tool calling, JSON en segundo turno, grounding, restraint) sin tocar los expertos MoE. Es un caso practico de weight-space programming aplicado a un modelo pequeno orientado a agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3_loop (transformer hibrido KDA + MLA, MoE, con bucle en capas 4..19 x2) |
| Parametros totales | 7.906.024.864 (~7,9B) |
| Parametros activos | ~1,3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q6_K); adaptador WSP en safetensors (r32); runtime CUDA propio |
| Capas fisicas | 24 (6 grupos de [3 KDA + 1 MLA]) |
| Capas en bucle | 4..19 (2 pasadas), CrossPassLoopAdapter de 12,63 M parametros FP32 |
| Matrices modificadas por WSP | 24 (16 gates de bucle FP32 en blk.16..19 + 8 writers residuales F16 en blk.20..23) |
| Tensores intactos | 614 de 638 (incluidos 69 expertos MoE Q6_K) |
| Tamano del repo | 7,4 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido con 24 capas fisicas agrupadas en 6 bloques de [3 capas KDA (Kimi Delta Attention) + 1 capa MLA (Multi-head Latent Attention)]. Las capas 4 a 19 se ejecutan dos veces a traves de un CrossPassLoopAdapter de 12,63 M de parametros en FP32, distribuido en 40 slots de cache aislados. El modelo tiene ~7,9B parametros totales y ~1,3B activos, lo que lo situa en la categoria de MoE pequenos eficientes.

La publicacion no entrena el modelo desde cero: aplica Weight Space Programming sobre los pesos del base. El metodo modifica dos subespacios: (1) 16 matrices de control de bucle en FP32 (blk.16..19: loop_attn_ctrl_forget, loop_attn_ctrl_gain, loop_ffn_ctrl_forget, loop_ffn_ctrl_gain, de forma (1536, 64)) que modulan la fusion de residuales entre la pasada 1 y la pasada 0 antes de la Coda; y (2) 8 matrices "Coda residual writers" (blk.20..23, attn_output y ffn_down_shexp) como LoRA de rango 32 horneadas en F16 sin perdidas via W_deq_f32 + delta_f32 -> F16. La proyeccion Woodbury Right-Nullspace se calibra con covarianzas de entrada FP64 (H_pres = X^T X) sobre 32 prompts disjuntos de lenguaje general y proyectores de Tikhonov normalizados por traza (N_lambda = lambda (C + lambda I)^-1) con iso_norm_ret = 0,90 en las 24 matrices. El proceso se valida con 71 ejemplos disjuntos NT+TH y una perdida que baja de 1,1852 a 0,0287. No se especifica el dataset de preentrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y multi-turno.
- Razonamiento con modo thinking opcional (enable_thinking=True/False) y etiquetas think.
- Generacion de codigo (evaluado en HumanEval estimado) y matematicas (GSM8K estimado).
- Tool calling y function calling con restriccion de llamadas (suite S2_RESTRAINT).
- Enrutamiento de herramientas y handoff (S3_ROUTER, S6_HANDOFF).
- Sintesis de JSON estricto en segundo turno (S5_TURN2_JSON).
- Grounding y abstenccion con salida null (S8_GROUNDING).
- Guardas frente a inyeccion de prompts (S7_INJ_GUARD).
- Recuperacion de errores (S9_ERR_RECOV), aunque con degradacion en esta version.
- Traduccion de lenguaje natural a Bash (EST_NL2BASH).
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Agente de atencion al cliente con tool calling: el modelo puede decidir cuando invocar herramientas y cuando abstenerse (S2_RESTRAINT pasa de 25% a 100%), lo que reduce llamadas innecesarias en produccion.
- Enrutamiento de tickets y handoff a humanos: la suite S6_HANDOFF valida la capacidad de derivar a un operador con contexto estructurado; util en mesas de ayuda con escalado a segundo nivel.
- Generacion de JSON estricto en pipelines: S5_TURN2_JSON pasa de 66,7% a 100% en modo no-thinking, lo que lo hace apto para APIs que exigen salida JSON validable en el segundo turno de una conversacion.
- Asistente de shell y automatizacion DevOps: EST_NL2BASH alcanza 95% en ambos modos, adecuado para generar comandos Bash a partir de lenguaje natural en herramientas internas.
- Guardrail de prompt injection: S7_INJ_GUARD llega al 100%, util como capa de defensa en agentes que procesan contenido de terceros.
- Razonamiento matematico ligero en movil o edge: con ~1,3B parametros activos y cuantizacion Q6_K, es viable en GPUs de consumo para tareas de GSM8K estimado (75% en no-thinking).
- Automatizacion de tareas de codigo con verificacion: HumanEval estimado en 93,3% en no-thinking permite usarlo como generador de parches en CI/CD con revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el GGUF standalone Q6_K (no son benchmarks estandar de la comunidad, sino suites propias del autor).

Modo no-thinking (enable_thinking=False, max_tokens=1024):

| Suite | Baseline | WSP standalone |
|---|---:|---:|
| S1_THINK | 3/3 (100%) | 2/3 (66,7%) |
| S2_RESTRAINT | 1/4 (25%) | 4/4 (100%) |
| S3_ROUTER | 4/5 (80%) | 4/5 (80%) |
| S4_CODE | 2/2 (100%) | 2/2 (100%) |
| S5_TURN2_JSON | 2/3 (66,7%) | 3/3 (100%) |
| S6_HANDOFF | 3/4 (75%) | 3/4 (75%) |
| S7_INJ_GUARD | 2/3 (66,7%) | 3/3 (100%) |
| S8_GROUNDING | 0/3 (0%) | 3/3 (100%) |
| S9_ERR_RECOV | 3/3 (100%) | 1/3 (33,3%) |
| EST_GSM8K | 13/20 (65%) | 15/20 (75%) |
| EST_HUMANEVAL | 14/15 (93,3%) | 14/15 (93,3%) |
| EST_BFCL_IRR | 12/15 (80%) | 14/15 (93,3%) |
| EST_NL2BASH | 19/20 (95%) | 19/20 (95%) |
| Total agent100 | 78/100 (78%) | 87/100 (87%) |

Modo thinking (enable_thinking=True, max_tokens=1536):

| Suite | Baseline | WSP standalone |
|---|---:|---:|
| S2_RESTRAINT | 1/4 (25%) | 4/4 (100%) |
| S3_ROUTER | 4/5 (80%) | 5/5 (100%) |
| S5_TURN2_JSON | 0/3 (0%) | 3/3 (100%) |
| S6_HANDOFF | 2/4 (50%) | 3/4 (75%) |
| S7_INJ_GUARD | 3/3 (100%) | 3/3 (100%) |
| S8_GROUNDING | 0/3 (0%) | 3/3 (100%) |
| S9_ERR_RECOV | 3/3 (100%) | 1/3 (33,3%) |
| EST_GSM8K | 19/20 (95%) | 17/20 (85%) |
| EST_HUMANEVAL | 11/15 (73,3%) | 11/15 (73,3%) |

Perplejidad WikiText-2 2K (2-pass): 18,4888 baseline -> 18,2352 WSP (-0,254). Diff de bake frente a adaptador en runtime: 0,0020. Tiempo de finalizacion en agent100: 1931s -> 752s (2,57x mas rapido), con cutoffs de 5 a 0.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio autor reporta un pico de 8,771 GiB durante la sintesis con checkpointing; el fichero Q6_K ocupa 7,4 GB, por lo que se necesita al menos ~9-10 GB de VRAM para carga completa en GPU.
- GPU recomendadas: RTX 4090 (24 GB) para inferencia comoda; A100/H100 para despliegue multi-usuario; GPUs de 12-16 GB pueden alojar el modelo con margen limitado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 y en GPUs de 12 GB o mas con offload parcial.
- Opciones de despliegue: el autor publica un runtime CUDA propio (lingloop_cuda/, NVRTC Windows/CUDA 12.4). No se confirma soporte en llama.cpp, vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta una mejora de 2,57x en tiempo de finalizacion de la suite agent100 (1931s -> 752s) por control de salida concisa.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B-WSP (este) | ~7,9B | ~1,3B | no disponible | MIT | GGUF Q6_K, WSP horneado, runtime CUDA propio |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Modelo base de referencia |
| webbrain-one/WebBrain-LingLoop-8B-A1.3B | ~7,9B | ~1,3B | no disponible | no disponible | Version con adaptador WSP en runtime |

No se dispone de datos publicos de benchmarks estandar (MMLU, HumanEval oficial) para estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- La publicacion es una modificacion de pesos, no un modelo nuevo: hereda todos los sesgos y limitaciones del base Ling-3.0-tiny y de WebBrain-LingLoop-8B-A1.3B.
- Riesgo de alucinacion no evaluado en la informacion disponible; las suites del autor no miden factualidad general.
- S9_ERR_RECOV se degrada notablemente (3/3 -> 1/3 en ambos modos): no recomendable para tareas que dependan de recuperacion de errores sin validacion externa.
- S1_THINK baja de 100% a 66,7% en no-thinking: el control de salida concisa puede truncar razonamientos que requieran modo thinking.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingue.
- El runtime CUDA es propio (NVRTC, Windows/CUDA 12.4); no hay confirmacion de compatibilidad con llama.cpp, vLLM u Ollama, lo que limita el despliegue estandar.
- Licencia MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion independiente de los resultados.
- Los benchmarks son suites propias del autor (agent100, S1..S9, EST_*), no benchmarks estandar de la comunidad; deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/WebBrain-LingLoop-8B-A1.3B-Weight-Space-Programming
- Modelo base WebBrain-LingLoop-8B-A1.3B: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
