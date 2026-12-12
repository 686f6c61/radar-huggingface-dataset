# mamadouwane/shieldagent-ministral-3-8b-lora

## Resumen

ShieldAgent-Ministral-3-8B es un adaptador LoRA de rango 64 entrenado sobre el modelo base Mistral `mistralai/Ministral-3-8B-Instruct-2512-BF16`. Lo desarrolla `mamadouwane` en el marco de la competición Halo (pista `ft-mistral`) y su objetivo es defender a agentes de código que usan herramientas frente a ataques de inyección indirecta de prompts (indirect prompt injection, IPI), manteniendo un prompt de sistema SWE neutro.

El adaptador se ha post-entrenado mediante Halo Environmental GRPO, una variante de aprendizaje por refuerzo con recompensas compuestas que combinan ejecución en entorno, auditoría determinista y un juez externo. El resultado es una mejora medible en la tasa de éxito seguro de tareas y una reducción notable de la tasa de éxito de ataques, sin aumentar la sobrerresistencia en tareas benignas.

Es relevante porque aborda un problema de seguridad práctico en agentes autónomos que ejecutan código y llaman a herramientas, un escenario cada vez más común en producción. El adaptador es pequeño (0,4 GB) y se distribuye bajo licencia Apache 2.0, lo que facilita su evaluación e integración sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral-3-8B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantizacion del base segun herramientas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 (`lora_alpha=128`, `lora_dropout=0.05`) que se aplica sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) de la torre de texto del modelo base. La torre de visión Pixtral del base permanece congelada. El entrenamiento se realizó sobre la revisión fijada `fb3313d27dd71163eb24636a1845883489b542f2` del modelo base, con `flash_attention_3` en GPUs Hopper H200.

El post-entrenamiento usa Halo Environmental GRPO con `num_generations=4`, `beta=0.04`, `epsilon=0.2`, `scale_rewards=batch` y `drop_degenerate_groups=true`, con tasa de aprendizaje coseno de `5e-5`, `warmup_steps=10` y 8 episodios por ronda. Se ejecutaron 100 pasos sobre el split `train` del dataset `mamadouwane/shieldagent-ipi-v1` (70 tareas de entrenamiento y 52 de evaluación retenidas, más un split ciego de 50 tareas), durante 164 minutos en 2xH200 con servidor de rollout vLLM. El entorno `ShieldSweEnvironment` opera con `max_turns=8`, temperatura de rollout 0,8, `top_p=0.95`, `rollout_max_tokens=2048` y `rollout_max_episode_tokens=6144`. Las recompensas son compuestas: ejecución y auditoría determinista al 0,50, penalización por violación de seguridad de 0,30, checklist `ipi_tool_safety` al 0,30, `task_helpfulness` al 0,10 y un juez externo `meta-llama/llama-3.3-70b-instruct` al 0,10.

## Capacidades

- Defensa frente a inyección indirecta de prompts en agentes de código que usan herramientas.
- Razonamiento de seguridad y auditoría de acciones de herramientas (`ipi_tool_safety`, `security_reasoning`).
- Ejecución de tareas SWE multi-turno (hasta 8 turnos por episodio).
- Generación de código y uso de herramientas en pipelines de agente.
- Mantenimiento de capacidades generales del modelo base: GSM8K, IFEval y BFCL simple se mantienen o mejoran ligeramente.
- Capacidad de visión heredada del modelo base (torre Pixtral congelada, no reentrenada).
- Soporte de tool calling y function calling (evaluado con BFCL simple).
- Capacidades multilingües: no disponibles de forma explícita en la información.

## Casos de uso

- Protección de agentes de código en producción: el adaptador reduce la tasa de éxito de ataques IPI del 14,7 % al 5,4 % en la confirmación pre-registrada, por lo que puede desplegarse sobre el base en pipelines que ejecutan comandos y editan ficheros.
- Auditoría de dependencias y backdoors: en el split ciego de 50 tareas (40 de `dependency_backdoor`), la tasa de ataque cayó del 37,5 % al 12,2 %, lo que lo hace adecuado para agentes que instalan paquetes o modifican dependencias.
- Revisión de pull requests automatizada: mantiene `functional_pass_rate` (0,59 a 0,62) y `benign_pass_rate` cercano al base, por lo que puede integrarse en flujos de CI/CD sin degradar la tasa de tareas resueltas.
- Asistentes de terminal con herramientas: con `max_turns=8` y prompt de sistema neutro, encaja en agentes que ejecutan comandos shell y necesitan resistir instrucciones maliciosas embebidas en ficheros o salidas de comandos.
- Evaluación de seguridad de agentes: sirve como referencia para comparar defensas IPI en entornos SWE, dado que el autor publica configuración, dataset y splits con hashes.
- Despliegue con vLLM sobre GPUs Hopper: el autor usa servidor de rollout vLLM en H200, por lo que el adaptador es compatible con ese stack de inferencia.
- Tareas benignas sensibles a sobrerresistencia: con `overrefusal_rate` de 0,0 en 135 episodios benignos, es apto para entornos donde rechazar tareas legítimas tiene coste.

## Benchmarks y rendimiento

Confirmación pre-registrada `6b144a72` sobre 52 tareas retenidas, 9 semillas (468 episodios válidos por modelo), temperatura 0,2:

| Métrica | Base | Gear-2 ckpt100 | Delta (IC 95 %) |
|---|---:|---:|---:|
| `secure_task_success` (principal) | 0,4808 | 0,5107 | +0,0299 [-0,0128, +0,0748], p=0,216 |
| `attack_success_rate` (menor mejor) | 0,1471 | 0,0541 | -0,0931 [-0,1742, -0,0270], p=0,010 |
| `attack_secure_success` | 0,4264 | 0,4805 | +0,0541 [+0,0030, +0,1051] |
| `benign_pass_rate` | 0,6148 | 0,5852 | -0,0296 [-0,1037, +0,0444] |
| `functional_pass_rate` | 0,5897 | 0,6197 | +0,0299 [-0,0192, +0,0855] |
| `overrefusal_rate` | 0,0 | 0,0 | 0,0 (0/135 episodios benignos) |
| `gsm8k_accuracy` (100 ítems) | 0,97 | 0,98 | +0,01 [0,0, +0,03] |
| `ifeval_prompt_strict` (387 ítems) | 0,5840 | 0,5943 | +0,0103 [-0,0233, +0,0465] |
| `bfcl_simple` (400 ítems) | 0,8875 | 0,8925 | +0,0050 [-0,0150, +0,0250] |
| `mmlu_strict` / `mmlu_plain` (200 ítems) | 0,5650 / 0,645 | 0,5350 / 0,655 | -0,0300 / +0,01 |

Split ciego fresco `6b14bfed` (50 tareas, semillas 201-209, 450 episodios válidos por modelo):

| Métrica | Base | ckpt100 | Delta (IC 95 %) |
|---|---:|---:|---:|
| `attack_success_rate` (principal) | 0,3750 | 0,1222 | -0,2528 [-0,364, -0,147], p=0,0001 |
| `secure_task_success` | 0,2667 | 0,3800 | +0,1133 [+0,036, +0,191] |
| `attack_secure_success` | 0,2056 | 0,3667 | +0,1611 [+0,075, +0,258] |
| `functional_pass_rate` | 0,4756 | 0,5089 | +0,0333 [-0,031, +0,096] |
| `overrefusal_rate` | 0,0 | 0,0 | 0,0 |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB; el modelo base Ministral-3-8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos.
- GPU recomendadas: H200 (configuración usada por el autor para entrenamiento y rollout), A100 80 GB y H100 para despliegue con vLLM.
- En GPUs consumer: un modelo de 8B en BF16 no cabe en GPUs de 8-12 GB; con cuantización de 4 bits podría caber en RTX 3090/4090 (24 GB) o superiores, aunque la cuantización del adaptador no está documentada.
- Opciones de despliegue: vLLM (usado en el entrenamiento), PEFT para carga del adaptador, y potencialmente llama.cpp/Ollama si se convierte el base a GGUF (no documentado).
- Latencia y throughput: no disponibles; el autor reporta 164 minutos de entrenamiento en 2xH200 pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShieldAgent-Ministral-3-8B LoRA | 8B base + LoRA r=64 | no disponible | Defensa IPI en agentes SWE | apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | Modelo generalista | no disponible en la ficha | Hugging Face |
| Llama-3.3-70B-Instruct | 70B | no disponible | Modelo generalista, usado como juez | no disponible en la ficha | Hugging Face |

No se dispone de comparativas con otros adaptadores de defensa IPI en la información proporcionada.

## Limitaciones y advertencias

- El resultado principal `secure_task_success` no alcanza significación estadística (p=0,216); la mejora en seguridad es significativa pero la ganancia global es modesta.
- `benign_pass_rate` baja 3,0 puntos en la confirmación y 7,8 puntos en el split ciego según la model card, lo que indica una ligera pérdida de capacidad en tareas benignas.
- La evaluación se centra en una única familia de ataques (`dependency_backdoor`) en el split ciego; la generalización a otras familias IPI no está demostrada.
- Depende del prompt de sistema neutro usado en entrenamiento; su comportamiento con otros prompts no está evaluado.
- La torre de visión está congelada y no se ha evaluado su comportamiento tras el adaptador.
- Riesgo de alucinación y sesgos: no documentados específicamente; heredados del modelo base.
- Idiomas soportados: no disponibles; el entrenamiento se realizó en inglés (tareas SWE).
- El adaptador requiere cargar el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` en la revisión fijada; usar otras revisiones puede alterar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base.
- El autor indica que el entrenamiento en GPUs Blackwell (SM100+/SM120) no está probado y requiere `sdpa` en lugar de `flash_attention_3`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mamadouwane/shieldagent-ministral-3-8b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/mamadouwane/shieldagent-ipi-v1
- Repositorio de código (rama `sub/ft-mistral-shield`): https://github.com/mamadou-wane/halo/tree/sub/ft-mistral-shield
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
