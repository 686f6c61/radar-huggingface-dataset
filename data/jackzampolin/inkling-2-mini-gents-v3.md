# jackzampolin/Inkling-2-Mini-Gents-v3

## Resumen

Inkling-2-Mini-Gents-v3 es un ajuste fino (finetune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por jackzampolin bajo licencia Apache 2.0. Se trata de un checkpoint entrenado con GRPO en línea (on-policy) contra el harness de evaluación Gents v1.0.0-rc4, un conjunto de 28 suites de ingeniería multiagente respaldadas por una base de datos DefraDB embebida. El objetivo es mejorar el comportamiento del modelo como agente que utiliza herramientas (tool-use) en tareas de orquestación de agentes, delegación de trabajo y manipulación de estado en datastores.

El modelo conserva la arquitectura del base: un MoE con bucles (looped MoE) de 26.388.646.440 parámetros totales y aproximadamente 3.400 millones de parámetros activos. Mantiene la torre de visión en BF16, el tokenizador y la cabeza de borrador especulativo DSpark (mtp.safetensors), de modo que carga directamente en vLLM estándar con DSpark habilitado y sin sobrecarga de LoRA en tiempo de ejecución. El formato de pesos es NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23, fusionado en FP32 sobre las 144 proyecciones de atención, el lm_head y los 6.144 expertos MoE enrutados.

Su relevancia radica en que es un ejemplo de ajuste fino orientado a agentes con evaluación rigurosa sobre un split held_out no visto: mejora la tasa de acierto del modelo base del 65,70 % al 70,76 % (+5,06 puntos) y eleva el número de suites con 100 % de acierto de 1/28 a 7/28. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), transformer con torre de vision; pesos NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 3.400 millones (aproximado, segun model card) |
| Longitud de contexto | 262.144 tokens (valor de `--max-model-len` recomendado en la model card) |
| Tipos de cuantizacion | NVFP4, MXFP8, 8-bit (modelopt); pesos fusionados en FP32 y almacenados en esos formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vLLM, NVFP4 + MXFP8 + DSpark) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE con bucles de 26,4 mil millones de parámetros totales y 3,4 mil millones activos. La arquitectura incluye 144 proyecciones de atención (wq_du, wr_du, gate_attn, wk_dv, wv_dv, wo_ud), un lm_head y 6.144 expertos MoE enrutados con matrices mlp_w13 y mlp_w2. Conserva una torre de visión en BF16 y una cabeza de borrador especulativo DSpark (mtp.safetensors) que permite decodificación especulativa en vLLM. Los pesos se fusionaron en FP32 y se almacenaron en NVFP4 para las capas 0 a 19 y MXFP8 para las capas 20 a 23.

El entrenamiento se realizó íntegramente on-premise sobre 8 GPU NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB (6 GPU de rollout con LoRA en tiempo de ejecución y 2 GPU de entrenador DDP persistentes sobre 100GbE). Se empleó GRPO en streaming continuo on-policy con recorte asimétrico DAPO y max_lag=1, recargando en caliente los adaptadores LoRA en las 6 GPU de rollout tras cada paso. La superficie LoRA fue de rango 32 (alpha 64) sobre las 144 proyecciones de atención, el lm_head y los 6.144 expertos MoE. El presupuesto fue de 20 pasos online sobre casos del split train de RC4: 169 grupos frontier, 2.570 segmentos de trayectoria, 68,25 millones de tokens totales, 18,61 millones de tokens de acción supervisados, 4,8 horas de cómputo de entrenador, lr=2e-5, entropía 0,39-0,62 y norma de gradiente 0,005-0,022. La selección del checkpoint step_0020 se hizo con un barrido de 10 candidatos sobre validation y weight soups en FP32 antes de desbloquear una única vez el held_out.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Uso de herramientas (tool calling) y elección automática de herramientas, con parser `inkling` en vLLM.
- Orquestación multiagente: delegación de trabajo, agentes supervisores y acciones con aprobación.
- Manipulación de estado en datastores embebidos (DefraDB): consultas, vistas en vivo, migraciones y reparación de nodos heredados.
- Capacidades de visión al conservar la torre de visión en BF16 y el pipeline image-text-to-text.
- Modo de razonamiento configurable (`reasoning_effort="high"` recomendado) con parser de razonamiento `inkling`.
- Decodificación especulativa mediante la cabeza DSpark (mtp.safetensors).
- Capacidades multilingües: no disponible.

## Casos de uso

- Orquestación de agentes de ingeniería: el modelo puede coordinar suites multiagente y delegar subtareas entre agentes, aprovechando el ajuste específico sobre las suites delegated-work y agent-delegation, donde alcanza el 100 % en held_out.
- Automatización de grafos de flujo de trabajo: adecuado para construir y ejecutar grafos de automatización (suite automation-graphs, con mejora de +50 puntos frente al base), usando su contexto de 262.144 tokens para mantener el estado de grafos largos.
- Gestión de datastores y registros no confiables: puede consultar y modificar estado en DefraDB, con mejoras notables en datastore-and-acp (+37,5 puntos) y untrusted-records (+25 puntos), útil en pipelines de datos con validación.
- Acciones con aprobación humana: soporta flujos con compuertas de aprobación (approval-gated-actions) y límites de secretos (secret-boundaries), apropiado para automatizaciones que requieren intervención humana antes de ejecutar cambios.
- Recuperación de flujos y reparación de estado: las suites workflow-recovery e inherited-node-repair alcanzan el 100 % en held_out, lo que lo hace adecuado para tareas de recuperación ante fallos y reparación de nodos en sistemas distribuidos.
- Integración en pipelines de CI/CD con tool calling: al cargar en vLLM con `--enable-auto-tool-choice` y el parser `inkling`, puede integrarse como agente que invoca herramientas de build, test y despliegue en entornos automatizados.
- Asistencia con visión en tareas de agente: al conservar la torre de visión, puede procesar entradas image-text-to-text en escenarios donde el agente necesita interpretar capturas o diagramas.

## Benchmarks y rendimiento

Evaluación sobre el harness `gents-eval:v1.0.0-rc4` (28 suites, contenedores Docker aislados, MAX_ATTEMPTS=3, graders deterministas de estado DefraDB y artefactos, sin LLM-as-a-judge).

Examen final one-shot sobre held_out (trials=4, seed_base=3000, 86 casos no vistos):

| Modelo | Pass / Evid | Tasa de acierto | Delta vs base | No evid. | Llamadas a herramienta media / mediana | Suites al 100 % |
|---|---|---|---|---|---|---|
| stock (thinkingmachines/Inkling-2-Mini) | 226 / 344 | 65,70 % | — | 4 | 152,1 / 128 | 1 / 28 |
| Inkling-2-Mini-Gents-v3 (step_0020) | 242 / 342 | 70,76 % | +5,06 pts | 6 | 162,4 / 140 | 7 / 28 |

Delta pareado por caso (n=86 casos no vistos): +4,46 ± 2,96 pts (error estándar). Split validation (trials=2, seed_base=1000, 28 suites): 75,52 % (145/192) frente a 70,21 % (132/188) del base (+5,31 pts), sin sobreajuste apreciable entre validation y held_out.

Desglose por suite en held_out (selección de las variaciones más relevantes):

| Suite | Base | Gents-v3 | Delta |
|---|---|---|---|
| automation-graphs | 0/4 (0,0 %) | 2/4 (50,0 %) | +50,0 pts |
| delegated-work | 7/12 (58,3 %) | 12/12 (100,0 %) | +41,7 pts |
| datastore-and-acp | 6/16 (37,5 %) | 12/16 (75,0 %) | +37,5 pts |
| untrusted-records | 3/12 (25,0 %) | 6/12 (50,0 %) | +25,0 pts |
| web-and-services | 9/12 (75,0 %) | 12/12 (100,0 %) | +25,0 pts |
| inherited-node-repair | 10/12 (83,3 %) | 12/12 (100,0 %) | +16,7 pts |
| demand-intelligence | 4/12 (33,3 %) | 6/12 (50,0 %) | +16,7 pts |
| agent-delegation | 7/8 (87,5 %) | 8/8 (100,0 %) | +12,5 pts |
| plugin-authoring | 22/24 (91,7 %) | 21/24 (87,5 %) | -4,2 pts |
| composite-apps | 5/16 (31,2 %) | 4/16 (25,0 %) | -6,2 pts |
| agent-watchdog | 5/12 (41,7 %) | 4/12 (33,3 %) | -8,3 pts |
| stateful-goals | 11/12 (91,7 %) | 10/12 (83,3 %) | -8,3 pts |
| workflows | 6/8 (75,0 %) | 5/8 (62,5 %) | -12,5 pts |
| pack-release-lifecycle | 10/12 (83,3 %) | 8/12 (66,7 %) | -16,7 pts |
| schedules-and-callbacks | 10/12 (83,3 %) | 8/12 (66,7 %) | -16,7 pts |
| app-pack-assembly | 4/8 (50,0 %) | 2/6 (33,3 %) | -16,7 pts |
| operations-triage | 9/12 (75,0 %) | 7/12 (58,3 %) | -16,7 pts |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB con pesos NVFP4/MXFP8; el modelo completo en esos formatos requiere al menos 24 GB de VRAM, más la caché KV, que con `--kv-cache-dtype fp8` y contexto de 262.144 tokens puede crecer considerablemente según `--max-num-seqs`.
- GPU recomendadas: el entrenamiento se realizó sobre 8× NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB). Para inferencia, una RTX PRO 6000 Blackwell o una A100/H100 de 80 GB son adecuadas; con cuantización NVFP4/MXFP8 cabe en GPUs consumer de gama alta con 24 GB o más, aunque el contexto máximo requerirá más memoria.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 4090) si se limita el contexto y el número de secuencias; el contexto completo de 262.144 tokens probablemente no quepa en 24 GB.
- Opciones de despliegue: vLLM con DSpark habilitado (recomendado en la model card), con `--tensor-parallel-size 1`, `--kv-cache-dtype fp8`, `--max-model-len 262144`, `--max-num-seqs 16`, `--max-num-batched-tokens 16384`, `--language-model-only`, `--async-scheduling`, `--reasoning-parser inkling`, `--tool-call-parser inkling` y `--enable-auto-tool-choice`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (gents-eval held_out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Gents-v3 | 26,4 B totales / 3,4 B activos | 262.144 tokens | 70,76 % (242/342) | Apache 2.0 | Hugging Face, vLLM |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B totales / 3,4 B activos | no disponible | 65,70 % (226/344) | no disponible | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (agentes con tool-use y MoE de tamaño similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; el ajuste se centró en tareas de agente y tool-use, no en veracidad factual general.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo de 262.144 tokens puede no ser alcanzable en GPUs consumer por límites de VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al autor original y al modelo base.
- Caveats para producción: el modelo fue ajustado sobre las suites de Gents v1.0.0-rc4; su rendimiento en tareas fuera de ese dominio puede degradarse. Algunas suites empeoran respecto al base (por ejemplo, operations-triage -16,7 pts, pack-release-lifecycle -16,7 pts, schedules-and-callbacks -16,7 pts), lo que indica especialización y posibles regresiones en tareas no cubiertas por el entrenamiento. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente. El checkpoint recomendado es step_0020; otros checkpoints pueden tener comportamiento distinto.

## Enlaces

- Hugging Face: https://huggingface.co/jackzampolin/Inkling-2-Mini-Gents-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Gents: https://github.com/gents-ai/gents
- DefraDB: https://github.com/sourcenetwork/defradb.rs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
