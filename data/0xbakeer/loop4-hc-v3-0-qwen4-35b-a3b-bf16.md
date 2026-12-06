# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-BF16

## Resumen

Loop4-HC v3.0 es un adaptador de profundidad recurrente (recurrent-depth adapter) de tipo cero-LoRA para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE multimodal de 40 capas y 256 expertos enrutados. Lo desarrolla el usuario 0xBakeer y se distribuye como un bundle "llave en mano" que combina los pesos base intactos en BF16 con un sidecar de 17,41 millones de parametros (34,82 MB en BF16 / 69,64 MB en FP32) alojado en el directorio `loop4hc/`.

El problema que resuelve es el de aumentar la profundidad efectiva de razonamiento sin reentrenar ni modificar un solo peso del modelo base. En lugar de anadir capas o aplicar LoRA, el adaptador itera el nucleo central del modelo (capas L12 a L27) un numero configurable de veces (T=2 o T=3), manteniendo estados KV y de Gated DeltaNet independientes por pasada, y conecta las pasadas mediante puentes de atencion en profundidad sobre un flujo residual de 4 streams de dimension 8192.

Es relevante ahora porque demuestra una via de mejora de razonamiento "enchufable" que transfiere de forma zero-shot entre cuantizaciones del base (BF16, FP8, NVFP4) sin reentrenar, y porque reporta ganancias medibles en GPQA Diamond (+7,1 pp), BBH (+5,0 pp) y AIME 2024 (+3,3 pp) manteniendo el resto de suites practicamente intactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad recurrente (looped-transformer, recurrent-depth, Depth-AttnRes); base `qwen4_moe` de 40 capas, `hc_count = 4`, `hidden_size = 2048`, 256 expertos enrutados, PLE 3-gram en L2 |
| Parametros totales | 56.823.261.843 (pesos del bundle, safetensors); sidecar del adaptador: 17,41 M |
| Parametros activos | no disponible (el base es MoE de 35B-A3B, pero el desglose activo del bundle no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El sidecar se distribuye en BF16 y FP32 sin cuantizar; el base admite BF16, FP8 y NVFP4 segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); sidecar en safetensors BF16 y FP32 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos enrutados, expertos compartidos, atencion y capas Gated DeltaNet, y una tabla PLE de 3-gram en la capa L2. Sobre el se aplica Loop4-HC v3.0, un adaptador de 17,41 M de parametros que no modifica ningun peso del base: atencion, Gated DeltaNet, expertos compartidos, routers y los 256 expertos enrutados permanecen bit a bit intactos. La innovacion consiste en dividir el modelo en Prelude (L0-L11, incluida la consulta PLE), nucleo recurrente (L12-L27, 16 capas que se ejecutan T veces con estados KV y Gated DeltaNet independientes por pasada) y Coda (L28-L39, ejecutada una sola vez por token).

Las pasadas se conectan mediante dos mecanismos sobre un flujo residual de 4 streams de dimension 8192: `DepthAttnResWorkspaceEntry` (rank 128, query_dim 64), que aplica atencion softmax en profundidad por stream sobre `[anchor, s_hat_0, ..., s_hat_{p-1}]` mas un puente residual entre streams con RMS ajustado antes de cada pasada p >= 1; y `DepthAttnResCrossPassMixer` en las cuatro salidas QSA (L15, L19, L23, L27), que aplica atencion en profundidad sobre los taps de pasadas previas con gating convexo acotado para evitar explosion de norma. Los 76 tensores del puente operan internamente en FP32 sobre el flujo residual BF16.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset. La model card menciona una "Stage 3 greedy evaluation" y dos modos de inferencia (`Uniform T=3` y `Prompt-Split T=3` con `LoopCD 0.15`), pero no describe el proceso de entrenamiento del adaptador (si hubo RLHF, DPO u otra fase).

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad latente incrementada mediante recurrencia del nucleo (T=2 o T=3).
- Razonamiento matematico y logico: mejoras reportadas en AIME 2024, GPQA Diamond, BBH State & Logic y ZebraLogic.
- Generacion y correccion de codigo: evaluado en HumanEval+, HumanEvalFix y LiveCodeBench Hard 33.
- Vision y entrada imagen-texto: el `pipeline_tag` es `image-text-to-text` y la arquitectura declarada es `Qwen4MoeForConditionalGeneration`.
- Tool calling / function calling: evaluado en `bfcl_tool_calling` con 92,50% en modo Uniform T=3.
- Planificacion agentica multi-paso: evaluado en `agentic_state_planner` con 96,25% y hasta 100,00% con Prompt-Split T=3 + CD.
- Cumplimiento de instrucciones: evaluado en IFEval.
- Dos modos de inferencia: `Uniform T=3` (recurrencia plena en prompt y generacion) y `Prompt-Split T=3` (T_prompt=1, T_gen=3, preservando caches KV/GDN estandar del prompt).
- Compatibilidad con runtimes loop-aware: `vllm-loop4hc`, SGLang y ExLlamaV3 segun la model card.

## Casos de uso

- Razonamiento cientifico de alta dificultad: el modo `Uniform T=3` aporta +7,1 pp en GPQA Diamond No-Think, por lo que resulta adecuado para asistentes de investigacion que responden preguntas de nivel doctorado sin cadena de pensamiento explicita.
- Planificacion agentica multi-paso: con `Prompt-Split T=3 + CD` alcanza 100,00% en `agentic_state_planner`, lo que lo hace util para orquestadores de agentes que necesitan mantener estado y planificar acciones sobre herramientas.
- Tool calling en produccion: 92,50% en `bfcl_tool_calling` con 160 tokens de media, adecuado para integrar en pipelines que invocan APIs externas con esquemas JSON.
- Razonamiento matematico con presupuesto de tokens ajustado: en MATH-500 @ 512 y @ 1024 tokens el modo `PS T=3 + CD` mejora al stock (+2,0 pp en ambos), por lo que sirve para entornos con limites estrictos de generacion.
- Correccion automatica de codigo: 98,17% en `humanevalfix_think` con ~530 tokens, util para pipelines de CI/CD que reparan parches fallidos antes de fusionar.
- Resolucion de problemas de logica y restricciones (ZebraLogic @ 512: 58,0% vs 54,0% stock): adecuado para sistemas de validacion de configuraciones y rompecabezas de restricciones.
- Despliegue sobre base cuantizado: al no requerir re-cuantizar el sidecar, permite servir el adaptador sobre `Qwen4-35B-A3B-FP8` en una sola H200 manteniendo las ganancias de razonamiento.
- Evaluacion comparativa de tecnicas de profundidad recurrente: util como referencia reproducible para investigadores que estudian looped transformers y Depth-AttnRes.

## Benchmarks y rendimiento

Suite greedy BF16 multi-benchmark (temp=0.0, 1.192 problemas):

| Benchmark (N, ajuste) | Stock T=1 | Uniform T=3 | PS T=3 + CD 0.15 |
|---|---:|---:|---:|
| AIME 2024 (30, max=6144) | 76,7% | 80,0% (+3,3 pp) | 76,7% (+0,0 pp) |
| GPQA Diamond (198, No-Think) | 43,9% | 51,0% (+7,1 pp) | 47,5% (+3,5 pp) |
| MATH-500 No-Think (200, L3-5) | 46,5% | 47,0% (+0,5 pp) | 47,0% (+0,5 pp) |
| MATH-500 @ 512 Tok (100, L4-5) | 63,0% | 60,0% (-3,0 pp) | 65,0% (+2,0 pp) |
| MATH-500 @ 1024 Tok (100, L4-5) | 64,0% | 59,0% (-5,0 pp) | 66,0% (+2,0 pp) |
| BBH State & Logic (200, No-Think) | 63,5% | 68,5% (+5,0 pp) | 65,0% (+1,5 pp) |
| ZebraLogic @ 512 (100) | 54,0% | 58,0% (+4,0 pp) | 57,0% (+3,0 pp) |
| HumanEval+ (164, No-Think) | 83,5% | 80,5% (-3,1 pp) | 82,9% (-0,6 pp) |
| IFEval (200, No-Think) | 58,5% | 54,0% (-4,5 pp) | 58,0% (-0,5 pp) |
| Macro 8 benchmarks | 61,20% | 62,38% (+1,18 pp) | 62,39% (+1,19 pp) |

Suite vLLM de 8 suites (681 problemas) sobre `Qwen/Qwen4-35B-A3B-FP8`, 1x H200, `vllm/vllm-openai:qwen4`, `--think-cap 32768`:

| Suite (n, protocolo) | Stock T=1 | Uniform T=3 | Unif T=3 + CD | Prompt-Split T=3 | PS T=3 + CD |
|---|---:|---:|---:|---:|---:|
| `bfcl_tool_calling` (120, det) | 91,67% (156t) | 92,50% (160t) | 91,67% (153t) | 92,50% (160t) | 91,67% (153t) |
| `agentic_state_planner` (80) | 96,25% (2229t) | 96,25% (2147t) | 100,00% (2369t) | 98,75% (2638t) | 97,50% (2474t) |
| `humanevalfix_think` (164) | 98,17% (530t) | 98,17% (527t) | 97,56% (551t) | no disponible | no disponible |

El resto de suites de esta segunda tabla no se incluye en la informacion proporcionada. La model card cita ademas 42,42% en `LCB Hard 33` deterministico para `Prompt-Split T=3`.

## Requisitos de hardware

- El bundle completo ocupa 113,8 GB en el repositorio (pesos base BF16 mas sidecar), por lo que la inferencia en BF16 requiere del orden de 114 GB de VRAM o de memoria agregada entre GPU y CPU.
- La model card documenta la evaluacion en 1x H200 con la imagen `vllm/vllm-openai:qwen4` y `--think-cap 32768`, sirviendo el base en FP8.
- El sidecar pesa 34,82 MB en BF16 o 69,64 MB en FP32 y debe mantenerse sin cuantizar; no anade requisitos de VRAM significativos.
- Opciones de despliegue documentadas: `vllm-loop4hc` (con `LOOP4HC_NUM_PASSES`, `LOOP4HC_PROMPT_SPLIT`, `--engram-config '{"cpu_offload": true}'`), SGLang y ExLlamaV3 como runtimes loop-aware.
- El flag `--engram-config '{"cpu_offload": true}'` sugiere que el bundle puede descargar parte del estado a CPU, aunque no se detalla el impacto en latencia.
- No cabe en GPU de consumo como una RTX 4090 en BF16; se requeriria cuantizacion del base (FP8 o NVFP4) y, aun asi, el conjunto de 56,8B parametros excede la VRAM de 24 GB de una RTX 4090.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 (Qwen4-35B-A3B) | 56,8B totales, sidecar 17,41 M | no disponible | GPQA Diamond 51,0%, BBH 68,5%, macro 8-bench 62,39% | apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (stock T=1) | 56,8B totales | no disponible | GPQA Diamond 43,9%, BBH 63,5%, macro 61,20% | no disponible en la informacion | Hugging Face (Qwen) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar contra el modelo base stock del propio autor. No se dispone de datos de otros adaptadores de profundidad recurrente ni de modelos MoE comparables para establecer una comparativa externa.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados reportados.
- Los benchmarks proceden del propio autor del adaptador; no se han replicado de forma externa.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni evaluaciones de seguridad.
- El modo `Uniform T=3` degrada ligeramente HumanEval+ (-3,1 pp) e IFEval (-4,5 pp) respecto al stock, por lo que no es optimo para todas las tareas.
- El modo `Uniform T=3` tambien empeora MATH-500 con presupuesto corto de tokens (-3,0 pp a 512 tokens, -5,0 pp a 1024 tokens); para esos casos el autor recomienda `Prompt-Split T=3 + CD`.
- El adaptador requiere runtimes loop-aware especificos (`vllm-loop4hc`, SGLang, ExLlamaV3); no funciona con un servidor vLLM estandar sin el override de arquitectura `Loop4HCQwen4MoeForCausalLM`.
- El sidecar no debe cuantizarse ni fusionarse con el base; hacerlo invalida la transferencia zero-shot documentada.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni composicion del dataset de entrenamiento.
- La licencia apache-2.0 se declara sobre el bundle, pero la licencia del modelo base Qwen4-35B-A3B no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El flag `--trust-remote-code` es necesario para cargar el modelo, lo que implica ejecutar codigo del autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version cuantizada del base usada en benchmarks: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo predecesor del adaptador: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio `vllm-loop4hc`: referenciado en la model card como paquete local (`pip install --no-deps ./vllm-loop4hc`), sin URL publica en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
