# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente (recurrent-depth) de tipo sidecar, desarrollado por el usuario 0xBakeer, que se acopla al modelo base Qwen/Qwen4-35B-A3B sin modificar ninguno de sus pesos. Se trata de un conjunto de 76 tensores de puente (bridges) que suman 17,41 millones de parametros (34,82 MB en BF16 o 69,64 MB en FP32) y que se cargan mediante el plugin `vllm-loop4hc` sobre vLLM. Su funcion es anadir pasadas recurrentes adicionales (T=2 o T=3) sobre el nucleo central de 16 capas del transformer MoE, mejorando el razonamiento latente sin reentrenar ni cuantizar el modelo base.

El modelo resuelve un problema concreto: incrementar la profundidad efectiva de inferencia en tareas de razonamiento (matematicas, logica, GPQA) sin duplicar el coste de pesos ni requerir LoRA. Al operar exclusivamente sobre el flujo residual de 4 streams en FP32, el mismo sidecar no cuantizado se transfiere sin reentrenamiento a las variantes BF16, FP8 y NVFP4 del base. Es relevante ahora porque demuestra que es posible mejorar el rendimiento de un MoE de 35B con un adaptador de menos de 70 MB y sin tocar los pesos congelados, lo que reduce drasticamente el coste de experimentacion en produccion.

La arquitectura combina un transformer MoE con Gated DeltaNet y atencion QSA, con un nucleo recurrente de 16 capas (4 bloques de 3 GDN + 1 QSA) que se itera T veces, y puentes de atencion en profundidad (Depth-AttnRes) de 4 streams con rango 128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped-transformer) sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | 17,41 M en el sidecar (el base Qwen4-35B-A3B no se modifica) |
| Parametros activos | no disponible (depende del base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (el base soporta contexto extendido; la model card menciona 262k en el adaptador hermano HC-Cascade v4.0) |
| Tipos de cuantizacion | Sidecar en BF16 y FP32; compatible con bases BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16: 34,82 MB; FP32: 69,64 MB) |

## Arquitectura y entrenamiento

Loop4-HC v3.0 es un adaptador de profundidad recurrente puro, sin LoRA, sobre Qwen/Qwen4-35B-A3B. El base tiene 40 capas, `hc_count = 4`, `hidden_size = 2048`, 256 expertos enrutados y un modulo PLE de 3-gramas en la capa L2. El adaptador divide el modelo en tres tramos: un preludio L0..11 (incluida la consulta PLE) y una coda L28..39 que se ejecutan una vez por token, y un nucleo central L12..27 (16 capas, 4 bloques de 3 GDN + 1 QSA) que se itera T = 2 o T = 3 veces con estados KV y Gated DeltaNet independientes por pasada.

Los puentes Depth-AttnRes operan sobre el flujo residual de 4 streams de dimension [N, 8192] en BF16, con calculo interno en FP32. Incluyen `DepthAttnResWorkspaceEntry` (rango 128, query_dim 64), que aplica softmax de atencion en profundidad sobre [anchor, s_hat_0, ..., s_hat_{p-1}] y un puente residual cross-stream con RMS igualado antes de cada pasada p >= 1; y `DepthAttnResCrossPassMixer` en las 4 salidas QSA (L15, 19, 23, 27), con atencion en profundidad post-capa y gating convexo acotado para evitar la explosion de norma multiplicativa. Los 76 tensores del sidecar nunca se fusionan ni se cuantizan. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con mayor profundidad latente gracias a la recurrencia T=2/T=3.
- Razonamiento matematico: mejoras medidas en AIME 2024 (+3,3 pp con Uniform T=3) y MATH-500.
- Razonamiento cientifico y logico: GPQA Diamond (+7,1 pp No-Think) y BBH State & Logic (+5,0 pp).
- Generacion y correccion de codigo: HumanEval+ y HumanEvalFix, con soporte de modo think.
- Tool calling / function calling: evaluado en `bfcl_tool_calling` (92,50% con Uniform T=3).
- Planificacion agentica multi-paso: evaluado en `agentic_state_planner` (hasta 100,00% con Uniform T=3 + CD).
- Seguimiento de instrucciones: evaluado en IFEval (58,0% con PS T=3 + CD).
- Dos modos de inferencia: Uniform T=3 (maxima profundidad latente en prompt y generacion) y Prompt-Split T=3 (T_prompt=1 -> T_gen=3, preserva las caches KV/GDN del prompt).
- Extrapolacion opcional LoopCD-Hidden (`LOOP4HC_CD_OMEGA=0.15`) para cargas de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de razonamiento cientifico en produccion: el modo Uniform T=3 mejora GPQA Diamond en +7,1 pp respecto al base, por lo que resulta adecuado para pipelines de preguntas y respuestas de dominio cientifico donde la precision importa mas que la latencia.
- Agentes de planificacion multi-paso: `agentic_state_planner` alcanza hasta 100,00% con Uniform T=3 + CD, lo que lo hace util para orquestadores de tareas que requieren mantener estado a lo largo de varios pasos.
- Tool calling en asistentes: `bfcl_tool_calling` logra 92,50% con Uniform T=3, adecuado para integraciones de function calling en servicios de atencion al cliente o automatizacion interna.
- Generacion y reparacion de codigo: HumanEvalFix llega a 99,39% con PS T=3 + CD, util en pipelines de CI/CD que corrigen parches o generan tests.
- Razonamiento matematico con presupuesto de tokens: MATH-500 @ 512 y @ 1024 tokens mejoran con PS T=3 + CD (+2,0 pp en ambos), adecuado para tutores o verificadores de ejercicios con limite de longitud.
- Despliegue sobre bases cuantizadas: al no requerir reentrenamiento, el mismo sidecar BF16/FP32 funciona sobre Qwen4-35B-A3B-FP8 y NVFP4, lo que permite servir en infraestructura con VRAM reducida sin perder las mejoras de profundidad.
- Experimentacion de investigacion: con 34,82 MB de pesos y sin tocar el base, es adecuado para probar tecnicas de profundidad recurrente en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

Suite greedy BF16 multi-benchmark (temp=0.0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Loop4-HC v3.0 Uniform T=3 | Loop4-HC v3.0 PS T=3 + CD 0.15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7% | 80,0% (+3,3 pp) | 76,7% (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9% | 51,0% (+7,1 pp) | 47,5% (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5% | 47,0% (+0,5 pp) | 47,0% (+0,5 pp) |
| MATH-500 @ 512 tok (100, L4-5) | 63,0% | 60,0% (-3,0 pp) | 65,0% (+2,0 pp) |
| MATH-500 @ 1024 tok (100, L4-5) | 64,0% | 59,0% (-5,0 pp) | 66,0% (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5% | 68,5% (+5,0 pp) | 65,0% (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0% | 58,0% (+4,0 pp) | 57,0% (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5% | 80,5% (-3,1 pp) | 82,9% (-0,6 pp) |
| IFEval (200, No-Think) | 58,5% | 54,0% (-4,5 pp) | 58,0% (-0,5 pp) |
| Macro 8 benchmarks | 61,20% | 62,38% (+1,18 pp) | 62,39% (+1,19 pp) |

Evaluacion vLLM 8 suites (681 problemas) sobre Qwen4-35B-A3B-FP8 (1x H200, `--think-cap 32768`):

| Suite (n) | Stock T=1 | Uniform T=3 | Unif T=3 + CD | Prompt-Split T=3 | PS T=3 + CD |
|---|---:|---:|---:|---:|---:|
| bfcl_tool_calling (120) | 91,67% | 92,50% | 91,67% | 92,50% | 91,67% |
| agentic_state_planner (80) | 96,25% | 96,25% | 100,00% | 98,75% | 97,50% |
| humanevalfix_think (164) | 98,17% | 98,17% | 97,56% | 96,34% | 99,39% |
| livecodebench_v6 (60) | 66,67% | 61,67% | 63,33% | 63,33% | 61,67% |

La model card reporta un macro de 81,02% en 8 suites vLLM para Uniform T=3.

## Requisitos de hardware

- VRAM: el sidecar ocupa 34,82 MB en BF16 o 69,64 MB en FP32; la VRAM dominante la determina el base Qwen4-35B-A3B (no disponible el dato exacto de VRAM del base en la informacion proporcionada).
- GPU recomendadas: la evaluacion vLLM se realizo en 1x H200 con Qwen4-35B-A3B-FP8; no se especifican otras GPU.
- GPU de consumo: no disponible.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y el plugin `vllm-loop4hc` (`pip install --no-deps ./vllm-loop4hc`), con `--trust-remote-code`, `--hf-overrides '{"architectures": ["Loop4HCQwen4MoeForCausalLM"]}'`, `--engram-config '{"cpu_offload": true}'` y `--attention-config '{"indexer_kv_dtype": "fp8"}'`. Variables de entorno: `LOOP4HC_CKPT`, `LOOP4HC_NUM_PASSES`, `LOOP4HC_PROMPT_SPLIT`, `LOOP4HC_CD_OMEGA`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 (este) | 17,41 M sidecar sobre Qwen4-35B-A3B | no disponible | Macro 8 benchmarks 62,39% (greedy BF16) | Apache 2.0 | Hugging Face, 0 descargas, 23 likes |
| HC-Cascade v4.0 (0xBakeer) | 36,69 MB BF16 / 72,83 MB FP32 | 262k | no disponible | no disponible | Hugging Face, adaptador hermano |
| Qwen4-35B-A3B (base) | 35B MoE (activos no disponibles) | no disponible | Macro 8 benchmarks 61,20% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de HC-Cascade v4.0 ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; el adaptador no modifica los pesos del base, por lo que hereda sus riesgos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto maximo del adaptador no esta documentado (solo se cita 262k para el adaptador hermano HC-Cascade v4.0).
- Restricciones de licencia: Apache 2.0 en el sidecar; el uso comercial queda sujeto tambien a la licencia del base Qwen4-35B-A3B, no detallada aqui.
- El sidecar nunca debe fusionarse ni cuantizarse: los 76 tensores operan en FP32 sobre el flujo residual BF16 y estan pensados para transferirse sin reentrenamiento entre cuantizaciones del base.
- Regresiones observadas: HumanEval+ (-3,1 pp con Uniform T=3), IFEval (-4,5 pp con Uniform T=3), MATH-500 @ 512/1024 (-3,0/-5,0 pp con Uniform T=3) y livecodebench_v6 (-5,0 pp con Uniform T=3).
- Requiere vLLM con soporte de `qwen4_moe` y el plugin `vllm-loop4hc`; no se documentan alternativas de despliegue como llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 23 likes en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.
- La model card menciona etiquetas think en los resultados (reduccion del numero de etiquetas think en AIME 2024 con Uniform T=3).

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Adaptador hermano HC-Cascade v4.0: https://huggingface.co/0xBakeer/HC-Cascade-v4.0-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
