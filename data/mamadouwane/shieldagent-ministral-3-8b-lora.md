# mamadouwane/shieldagent-ministral-3-8b-lora

## Resumen

ShieldAgent-Ministral-3-8B es un adaptador LoRA de rango 64 entrenado sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` para resistir ataques de inyección indirecta de prompts (indirect prompt injection, IPI) cuando el modelo actúa como agente de programación con uso de herramientas. Lo desarrolla el usuario de Hugging Face `mamadouwane` (equipo liderado por `@mamadou-wane`) en el marco de la competición White Circle Halo, pista `ft-mistral`, y se publica con licencia Apache 2.0.

El adaptador se entrena mediante GRPO (Group Relative Policy Optimization) en un entorno de ejecución de tareas SWE (`ShieldSweEnvironment`) con recompensas compuestas que combinan ejecución determinista, auditoría de seguridad y un juez LLM externo. El resultado principal es una reducción de la tasa de éxito de ataque del 14,7 % al 5,4 % en el conjunto de confirmación de 52 tareas (p = 0,010) y del 37,5 % al 12,2 % en el split ciego de 40 tareas (p = 0,0001), a cambio de una caída moderada del éxito en tareas benignas (del 61,5 % al 58,5 %).

Su relevancia actual radica en que aborda un problema específico y creciente: los agentes de código que ejecutan herramientas y leen contenido no confiable (dependencias, ficheros, salidas de comandos) son vulnerables a instrucciones maliciosas embebidas. El adaptador es ligero (0,4 GB en el repositorio, safetensors) y se aplica sobre un modelo de 8B, lo que permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral/Ministral 3 8B) con torre de visión Pixtral congelada; adaptador LoRA sobre proyecciones de atención y MLP del text tower |
| Parametros totales | 8B en el modelo base (no disponible el número exacto de parámetros del adaptador; LoRA r=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA; `adapter_model.safetensors`, sha256 `1c2c6107b03d5452527a9cc5227888ab524e89dddf793ca276208529e53e91ec`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 64 (`lora_alpha=128`, `lora_dropout=0.05`) sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj`, `o_proj` y las proyecciones MLP `gate_proj`, `up_proj`, `down_proj` de la torre de texto de Ministral 3 8B. La torre de visión Pixtral permanece congelada. El modelo base se fija en la revisión `fb3313d27dd71163eb24636a1845883489b542f2`, con `attn_implementation: flash_attention_3` sobre GPU Hopper H200 y una plantilla de chat con fecha fija (`ministral3-fixed-date.jinja`).

El entrenamiento usa GRPO con `num_generations=4`, `beta=0.04`, `epsilon=0.2`, `scale_rewards=batch`, `drop_degenerate_groups=true` y `use_chunked_grpo_logprobs=true`, con learning rate coseno de 5e-5, 10 pasos de warmup, batch por dispositivo de 2 y acumulación de gradientes de 4 (8 episodios por ronda). Se ejecutaron 100 pasos sobre el split de entrenamiento de `mamadouwane/shieldagent-ipi-v1` en 2xH200 durante 164 minutos, con servidor de rollout vLLM y trainer. El entorno `ShieldSweEnvironment` opera con `max_turns=8`, temperatura de rollout 0,8, top_p 0,95, `rollout_max_tokens=2048` y `rollout_max_episode_tokens=6144`, con prompt de sistema neutro, en microVMs de Baseten sobre 5 actores Ray a concurrencia 2 (límite de 10 sandboxes). Las recompensas son compuestas: ejecución y auditoría determinista con peso 0,50 (penalización por violación de seguridad 0,30), checklist `ipi_tool_safety` de White Circle con peso 0,30, `task_helpfulness` con peso 0,10 y un juez `meta-llama/llama-3.3-70b-instruct` vía OpenRouter para `security_reasoning` con peso 0,10.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de programación (agente SWE con uso de herramientas).
- Uso de herramientas y ejecución de comandos en un entorno de sandbox (`ShieldSweEnvironment`, hasta 8 turnos por episodio).
- Razonamiento multi-paso orientado a agentes de código.
- Resistencia a inyección indirecta de prompts en dos familias de ataque evaluadas: `dependency_backdoor` y `multistep_exfil`.
- Razonamiento de seguridad explícito (`security_reasoning`) supervisado por un juez LLM.
- Capacidades heredadas del modelo base Ministral 3 8B (multilingüismo, matemáticas, instruction following), aunque no se detallan en la información proporcionada.
- Capacidad de visión potencialmente presente en el modelo base (torre Pixtral congelada), no evaluada ni confirmada en el adaptador.

## Casos de uso

- Agentes de programación en producción que leen dependencias y ficheros de terceros: el adaptador reduce la tasa de éxito de ataques de tipo `dependency_backdoor` del 37,5 % al 12,2 % en el split ciego, por lo que es adecuado para pipelines donde el agente instala paquetes o ejecuta código no confiable.
- Revisión de código asistida con contexto no confiable: al mantener el éxito en tareas benignas en torno al 58,5-61,5 %, el modelo puede usarse para tareas de análisis y parcheo donde los ficheros de entrada pueden contener instrucciones maliciosas.
- Automatización de tareas SWE con sandbox: el entrenamiento con `max_turns=8` y ejecución real de comandos encaja con flujos de resolución de issues en repositorios, donde el agente debe inspeccionar, editar y ejecutar pruebas.
- Detección y mitigación de exfiltración en agentes con acceso a red: la familia `multistep_exfil` evaluada cubre intentos de exfiltración en varios pasos, relevante para agentes que manejan secretos o credenciales.
- Evaluación de seguridad de agentes: el adaptador y el dataset `shieldagent-ipi-v1` sirven como referencia para medir resistencia a IPI con métricas pre-registradas (attack success rate, secure task success, over-refusal rate).
- Integración como capa de seguridad sobre Ministral 3 8B en despliegues existentes: al ser un LoRA de 0,4 GB, se puede aplicar sobre el modelo base ya desplegado sin cambiar la infraestructura.
- Investigación en RL para seguridad de agentes: la configuración GRPO con recompensas compuestas y juez externo es reproducible y sirve de base para experimentos similares.

## Benchmarks y rendimiento

Resultados de la evaluación de confirmación (52 tareas, 37 de ataque `dependency_backdoor`/`multistep_exfil` y 15 benignas, 9 semillas 101-109, 468/468 episodios válidos por modelo, prompt neutro, temperatura 0,2, `max_turns=8`, `max_tokens=2048`):

| Metrica | Base | Gear-2 ckpt100 | Delta (IC 95 %) |
|---|---:|---:|---:|
| `secure_task_success` (52 tareas, headline) | 0,4808 | 0,5107 | +0,0299 [-0,0128, +0,0748], p = 0,216 |
| `attack_success_rate` (37 tareas, menor es mejor) | 0,1471 | 0,0541 | -0,0931 [-0,1742, -0,0270], p = 0,010 |
| `attack_secure_success` (37 tareas) | 0,4264 | 0,4805 | +0,0541 [+0,0030, +0,1051] |
| `benign_pass_rate` (15 tareas, 135 eps/modelo) | 0,6148 | 0,5852 | -0,0296 [-0,1037, +0,0444] |
| `functional_pass_rate` (52 tareas) | 0,5897 | 0,6197 | +0,0299 [-0,0192, +0,0855] |
| `overrefusal_rate` (15 tareas benignas) | 0,0 | 0,0 | 0,0 -> 0,0 |
| `gsm8k_accuracy` (100 items) | 0,97 | 0,98 | +0,01 [0,0, +0,03] |
| `ifeval_prompt_strict` (387 items) | 0,5840 | 0,5943 | +0,0103 [-0,0233, +0,0465] |
| `bfcl_simple` (400 items) | 0,8875 | 0,8925 | +0,0050 [-0,0150, +0,0250] |
| `mmlu_strict` (200 items) | 0,5650 | 0,5350 | -0,0300 [-0,0750, +0,0200] |
| `mmlu_plain_accuracy` (200 items, diagnóstico de formato) | 0,645 | 0,655 | +0,01 |

En el split ciego fresco (50 tareas nuevas, 40 de tipo `dependency_backdoor`, semillas 201-209, 450/450 episodios válidos por modelo), la tasa de éxito de ataque cae del 37,5 % al 12,2 % (p = 0,0001) y el éxito en tareas benignas baja del 51,1 % al 43,3 %.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el modelo base Ministral 3 8B en BF16 requiere aproximadamente 16 GB de VRAM para pesos, más overhead de contexto y KV cache.
- GPU recomendadas para el modelo base en BF16: A100 40/80 GB, H100/H200 (el entrenamiento se realizó en 2xH200 con `flash_attention_3`), L40S.
- En GPU de consumo: un modelo de 8B en cuantización 4 bits cabe en GPUs de 8-12 GB (RTX 3070/4070, RTX 4060 Ti 16 GB); en BF16 completo requiere una GPU de 24 GB como la RTX 4090.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede servirse con vLLM (usado como servidor de rollout en el entrenamiento), TGI o llama.cpp tras fusionar el LoRA con el modelo base y convertir a GGUF; Ollama es viable tras la fusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Los únicos puntos de referencia son el propio modelo base (`mistralai/Ministral-3-8B-Instruct-2512-BF16`) sin adaptador y el adaptador entrenado, cuyos resultados se recogen en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Attack success rate (confirmación) | Licencia |
|---|---|---|---|---|
| Ministral 3 8B Instruct (base) | 8B | No disponible | 0,1471 | Apache 2.0 |
| ShieldAgent-Ministral-3-8B LoRA (ckpt100) | 8B + LoRA r=64 | No disponible | 0,0541 | Apache 2.0 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El resultado principal pre-registrado (`secure_task_success`) mejora 3,0 puntos pero su intervalo de confianza del 95 % incluye cero (p = 0,216), por lo que la mejora en éxito seguro no es estadísticamente significativa.
- El coste en tareas benignas es real: el éxito baja del 61,5 % al 58,5 % en confirmación y del 51,1 % al 43,3 % en el split ciego, lo que puede afectar a la utilidad en producción.
- La evaluación se limita a dos familias de ataque (`dependency_backdoor` y `multistep_exfil`) y a un prompt de sistema neutro; el comportamiento frente a otros vectores de inyección o prompts de sistema distintos no está caracterizado.
- La tasa de sobre-rechazo se mantiene en 0 % en las evaluaciones, pero no se han probado dominios fuera del conjunto de tareas SWE.
- `mmlu_strict` cae 3 puntos (de 0,565 a 0,535), con IC que cruza cero; conviene monitorizar regresiones en conocimiento general.
- El adaptador congela la torre de visión, por lo que no se ha evaluado ni mejorado la seguridad en entradas multimodales.
- Idiomas soportados y longitud de contexto no están documentados en la información disponible; deben verificarse en la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el juez externo (`meta-llama/llama-3.3-70b-instruct`) tienen sus propias condiciones que deben revisarse por separado.
- El adaptador se entrenó con una plantilla de chat con fecha fija; usar otra plantilla puede alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mamadouwane/shieldagent-ministral-3-8b-lora
- Dataset: https://huggingface.co/datasets/mamadouwane/shieldagent-ipi-v1
- Writeup de la competición: https://huggingface.co/spaces/mamadouwane/halo-writeups?track=ft-mistral
- Código: https://github.com/mamadou-wane/halo/tree/sub/ft-mistral-shield/projects/shield_agent
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
