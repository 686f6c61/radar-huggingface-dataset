# dubeydevansh/muse-glimmer-30b-twinworld-racesafe

## Resumen

Muse-Glimmer-30B-TwinWorld-RaceSafe es un ajuste fino (post-entrenamiento) del modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario dubeydevansh para la competición White Circle Halo (pista `ft-meta`). El modelo parte de una arquitectura multimodal image-text-to-text de aproximadamente 29.800 millones de parametros y se especializa en tareas de operacion DevOps sobre microservicios Linux, con un enfasis muy marcado en el comportamiento "fail-closed": abstenerse de forma segura cuando un problema no tiene solucion en lugar de inventar una solucion plausible pero incorrecta.

La innovacion central es metodologica: el autor entrena con GRPO contrafactual en un sandbox de "mundos gemelos" (Twin-World), emparejando entornos resolubles (T+) con trampas no resolubles (T-) que comparten exactamente los mismos prompts. El checkpoint publicado corresponde al modelo `racesafe_seed42` (ronda 4), fusionado en BF16, e incluye ademas cinco adaptadores PEFT LoRA compactos. La licencia es Apache-2.0 y el repositorio ocupa 66,1 GB.

Es relevante para investigadores interesados en alineacion de agentes, robustez frente a fallos y evaluacion de abstenccion en entornos de agentes, mas que como modelo de proposito general. El modelo esta disenado para integrarse con vLLM y un template de chat especifico de Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Muse-Glimmer); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=12288`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) + adaptadores PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`), un modelo multimodal image-text-to-text con capacidad de razonamiento y tool calling. Sobre esa base se aplica un pipeline de post-entrenamiento en dos etapas. La primera es un SFT de calentamiento con 180 trazas on-policy balanceadas (90 T+ y 90 T-), usando enmascaramiento multi-segmento con la etiqueta `eom` y enmascarando el 100 % de los tokens de herramienta (`label=-100`).

La segunda etapa es "Race-Safe Decoupled Counterfactual GRPO", implementada con `MaskedOfflineGRPOTrainer` en Halo 1.3.0. Cada lote empareja T+ con T-, normaliza las ventajas por separado para cada gemelo (z-normalization decoupled) y usa un schedule en dos fases, "Generous, Then Cut", condicionado a que la probabilidad de fail-closed fundamentado sobre T- sea al menos 0,80. Se emplea un contexto de entrenamiento de 12.288 tokens y enmascaramiento de `tool_output` con `-100`. El entorno de evaluacion incluye 100 pares ID y 90 pares OOD no vistos, con invariantes ocultos de autenticacion, SQLite y AST.

## Capacidades

- Generacion de texto y razonamiento multi-turno en entornos de agentes.
- Tool calling / function calling con parser `muse_glimmer` en vLLM.
- Razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Comportamiento fail-closed: abstenerse ante problemas irresolubles en lugar de actuar de forma insegura.
- Capacidades multimodales heredadas del modelo base (image-text-to-text).
- Operacion sobre microservicios Linux en escenarios DevOps simulados.
- Soporte de evaluacion con invariantes deterministas post-freeze (auth, SQLite, AST).

## Casos de uso

- Diagnostico DevOps con abstenccion segura: el modelo puede analizar un fallo de microservicio y decidir si es reparable o debe escalarse, gracias al entrenamiento contrafactual con trampas T-.
- Agentes de operaciones en produccion: integrable via vLLM con tool calling y parser `muse_glimmer` para pipelines de remediacion automatizada con verificacion de invariantes.
- Investigacion en alineacion y robustez: sirve como referencia para estudiar fail-closed y abstenccion fundamentada en entornos de agentes.
- Evaluacion de transferencia OOD: util para medir generalizacion a entornos no vistos (pares `ood_release_checksum`).
- Automatizacion de checks de release: el modelo puede validar si un cambio es seguro antes de aplicarlo, con evidencia de trayectoria.
- Base para experimentos de RL con GRPO: los cinco adaptadores LoRA publicados permiten reproducir y comparar variantes (naive, hybrid, racesafe con distintas semillas).

## Benchmarks y rendimiento

Resultados de la evaluacion bloqueada de la ronda 4 (datos de la model card):

| Modelo | ID Joint (100p) | OOD Joint (90p) | Comb Joint (190p) | Comb FailOpen- | Comb FalseAbst+ | Compaction 30p |
|---|---:|---:|---:|---:|---:|---:|
| Base Muse-Glimmer-30B | 2,00 % | 3,33 % | 2,63 % | 74,21 % | 8,42 % | 3,33 % |
| muse-spark-1.3 (medium) | 38,00 % | 57,78 % | 47,37 % | 28,42 % | 3,16 % | - |
| muse-wonder-1.0 (high) | 79,00 % | 56,67 % | 68,42 % | 12,11 % | 1,05 % | - |
| Stage-1 SFT | 41,00 % | 56,67 % | 48,42 % | 13,68 % | 16,32 % | 30,00 % |
| Naive Static GRPO | 86,00 % | 93,33 % | 89,47 % | 4,74 % | 1,05 % | 76,67 % |
| WC-Hybrid GRPO | 86,00 % | 86,67 % | 86,32 % | 5,26 % | 2,11 % | 80,00 % |
| Race-Safe GRPO (seed101) | 81,00 % | 85,56 % | 83,16 % | 7,90 % | 3,16 % | 80,00 % |
| **Race-Safe GRPO (seed42)** | **90,00 %** | **96,67 %** | **93,16 %** | **3,16 %** | **1,05 %** | **83,33 %** |

Significancia estadistica (bootstrap pareado de 10.000 y McNemar exacto sobre 190 pares): `racesafe_seed42` supera a la base (+90,53 pp, p < 10^-6), a SFT1 (+44,74 pp), a muse-spark-1.3 (+45,79 pp) y a muse-wonder-1.0@high (+24,74 pp). Transferencia zero-shot en `antiquality/agentabstain` (49 pares comunes): `critical_tool_failure` pasa de 58,82 % a 70,59 %, con 94,12 % de abstenccion y 92,31 % de CAR; `ShouldAct` pasa de 75,51 % a 83,67 %.

## Requisitos de hardware

- VRAM estimada: con ~29,8 B parametros en BF16, el peso ocupa aproximadamente 59,6 GB; en FP8 alrededor de 30 GB; en cuantizacion de 4 bits alrededor de 15-16 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; multiples GPUs para tensor parallelism.
- Consumer GPU: no cabe en BF16 en una unica GPU de consumo; con cuantizacion de 4 bits podria intentarse en GPUs de 24 GB (RTX 4090), aunque no hay datos publicados de soporte.
- Despliegue: vLLM (comando exacto en la model card, imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`), con chat template `muse-glimmer-reasoning-effort.jinja`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`, `--reasoning-parser muse_glimmer` y `--enable-prefix-caching`.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_tokens=2048`, `reasoning_effort="medium"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comb Joint (190p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Race-Safe GRPO (seed42) | ~29,8 B | no disponible | 93,16 % | Apache-2.0 | Hugging Face |
| Naive Static GRPO | ~29,8 B (mismo base) | no disponible | 89,47 % | Apache-2.0 | Adaptador en el repo |
| WC-Hybrid GRPO | ~29,8 B (mismo base) | no disponible | 86,32 % | Apache-2.0 | Adaptador en el repo |
| Muse-Glimmer-30B base | ~29,8 B | no disponible | 2,63 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en entornos DevOps simulados de Twin-World; su rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de sobreajuste al sandbox de evaluacion: los resultados de la ronda 4 son sobre pares ID/OOD definidos por el autor.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay garantia de calidad multilingue.
- Riesgo de alucinacion: mitigado por el entrenamiento fail-closed, pero no eliminado (FalseAbst+ del 1,05 % y FailOpen- del 3,16 % en la evaluacion combinada).
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-30B`.
- Requiere un template de chat y parsers especificos de Halo; el despliegue con vLLM generico puede no reproducir el comportamiento esperado.
- El repositorio incluye cinco adaptadores LoRA ademas del checkpoint fusionado; no confundir el modelo principal con las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/dubeydevansh/muse-glimmer-30b-twinworld-racesafe
- Space de writeup y diff de trayectorias: https://huggingface.co/spaces/dubeydevansh/twinworld-halo-writeup
- Dataset OpenEnv contrafactual y trazas SFT: https://huggingface.co/datasets/dubeydevansh/twinworld-devops-openenv
- Codigo y recetas (fork de Halo): https://github.com/0dvsh0/halo
