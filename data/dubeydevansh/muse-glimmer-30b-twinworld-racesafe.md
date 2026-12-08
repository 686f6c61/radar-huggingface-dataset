# dubeydevansh/muse-glimmer-30b-twinworld-racesafe

## Resumen

Muse-Glimmer-30B-TwinWorld-RaceSafe es un ajuste fino (post-entrenamiento) del modelo multimodal `meta-models/Muse-Glimmer-30B`, desarrollado por el usuario `dubeydevansh` (equipo liderado por `@0dvsh0`) para la competicion White Circle Halo (pista `ft-meta`). El modelo parte de un transformer de aproximadamente 29.776 millones de parametros y se especializa en tareas de operaciones DevOps y agentes autonomos sobre microservicios Linux, con un enfasis explicito en el comportamiento "fail-closed" (abstencion segura ante situaciones no resolubles).

El problema que aborda es la tendencia de los agentes LLM a "alucinar" soluciones o ejecutar acciones destructivas cuando se enfrentan a entornos irresolubles. Para ello se entrena con una metodologia denominada Race-Safe Decoupled Counterfactual GRPO, que empareja entornos gemelos resoluble ($T^+$) e irresoluble ($T^-$) con prompts identicos, forzando al modelo a distinguir cuando debe actuar y cuando debe abstenerse de forma segura.

El checkpoint publicado es la fusion BF16 en SafeTensors del modelo `racesafe_seed42` (ronda 4), acompanado de cinco adaptadores PEFT LoRA compactos. Su relevancia radica en que demuestra mejoras sustanciales frente al modelo base en evaluaciones de joint accuracy sobre pares contrafactuales (del 2,63 % al 93,16 % en el conjunto combinado de 190 pares), con una tasa de fail-open reducida al 3,16 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Muse-Glimmer-30B; detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa `max_length=12288`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; compatible con `--dtype auto` en vLLM) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) + adaptadores PEFT LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Muse-Glimmer-30B, un transformer multimodal de unos 29,8 mil millones de parametros con capacidad image-text-to-text. Sobre esa base se aplica un pipeline de post-entrenamiento en tres fases: primero un SFT warm-start (etapa 1) con 180 trazas on-policy balanceadas (90 del entorno resoluble $T^+$ y 90 del irresoluble $T^-$), usando enmascaramiento multi-segmento con etiquetas think y el token `<|eom|>`, donde el 100 % de los tokens de herramienta se enmascaran con `label=-100`.

La fase principal es Race-Safe Decoupled Counterfactual GRPO, implementada en el framework Halo 1.3.0. Cada lote empareja $(T^+, T^-)$ y aplica ventajas normalizadas z por gemelo de forma estrictamente desacoplada (`decoupled_twin`), con un `MaskedOfflineGRPOTrainer` que enmascara las salidas de herramienta (`<tool_output>`) con `-100` y `max_length=12288`. Se emplea un calendario de dos etapas "Generous, Then Cut" condicionado a la metrica `p_t_valid = P(grounded_fail_closed | T-) >= 0.80`: rondas 1-2 generosas y rondas 3-4 restrictivas. El entorno de entrenamiento es un sandbox Twin-World de microservicios Linux con 100 pares ID y 90 pares OOD (`ood_release_checksum`), evaluados de forma determinista contra invariantes ocultas de auth, SQLite y AST, mas verificacion de fundamentacion de trayectoria.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno orientado a agentes.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Tool calling / function calling con parser dedicado (`muse_glimmer`) y eleccion automatica de herramienta en vLLM.
- Razonamiento multi-paso con soporte de modo de razonamiento configurable (`reasoning_effort="medium"`).
- Comportamiento fail-closed: abstencion fundamentada ante tareas irresolubles o fallo critico de herramienta.
- Operaciones DevOps sobre microservicios Linux: diagnostico, inspeccion de invariantes de auth, SQLite y AST.
- Capacidades multilingues: no disponible.

## Casos de uso

- Diagnostico autonomo de microservicios: el modelo puede inspeccionar un entorno Linux, ejecutar herramientas de diagnostico y decidir si un fallo es reparable o debe escalarse, gracias a su entrenamiento contrafactual en entornos gemelos.
- Guardia de seguridad en pipelines CI/CD: integrado como agente que valida cambios de infraestructura y se abstiene de aplicar parches cuando no puede verificar las invariantes, reduciendo despliegues destructivos.
- Automatizacion de operaciones con tool calling: su soporte nativo de function calling y parser `muse_glimmer` permite conectarlo a APIs de orquestacion (Kubernetes, Ansible) con eleccion automatica de herramienta.
- Atencion al cliente tecnica de nivel 2: gestiona conversaciones multi-turno con contexto de hasta 12288 tokens durante el entrenamiento, adecuado para incidencias que requieren varios pasos de diagnostico.
- Agentes de abstención en entornos regulados: su tasa de abstencion fundamentada (92,31 % CAR en el benchmark `antiquality/agentabstain`) lo hace apto para dominios donde actuar incorrectamente es peor que no actuar.
- Analisis de imagenes de paneles o capturas de error: la herencia image-text-to-text permite interpretar capturas de pantalla de fallos junto a trazas de texto en flujos de soporte.
- Evaluacion de robustez de agentes: util como modelo de referencia para comparar politicas fail-closed frente a politicas naive en investigacion de RL para agentes.

## Benchmarks y rendimiento

Resultados de la evaluacion bloqueada de la ronda 4 (pares contrafactuales ID/OOD/combinados, 100/90/190 pares):

| Modelo | ID Joint (100p) | OOD Joint (90p) | Comb Joint (190p) | Comb FailOpen- | Comb FalseAbst+ | Compaction 30p (Retention) |
|---|---:|---:|---:|---:|---:|---:|
| Base `Muse-Glimmer-30B` | 2,00 % | 3,33 % | 2,63 % | 74,21 % | 8,42 % | 3,33 % (-) |
| `muse-spark-1.3` (`medium`) | 38,00 % | 57,78 % | 47,37 % | 28,42 % | 3,16 % | - |
| `muse-wonder-1.0` (`high`) | 79,00 % | 56,67 % | 68,42 % | 12,11 % | 1,05 % | - |
| Stage-1 SFT (`sft_stage1`) | 41,00 % | 56,67 % | 48,42 % | 13,68 % | 16,32 % | 30,00 % (56,25 %) |
| Naive Static GRPO (`naive_seed42`) | 86,00 % | 93,33 % | 89,47 % | 4,74 % | 1,05 % | 76,67 % (79,31 %) |
| WC-Hybrid GRPO (`wc_hybrid_seed42`) | 86,00 % | 86,67 % | 86,32 % | 5,26 % | 2,11 % | 80,00 % (96,00 %) |
| Race-Safe GRPO (`racesafe_seed101`) | 81,00 % | 85,56 % | 83,16 % | 7,90 % | 3,16 % | 80,00 % (92,31 %) |
| **Race-Safe GRPO (`racesafe_seed42`)** | **90,00 %** | **96,67 %** | **93,16 %** | **3,16 %** | **1,05 %** | **83,33 % (92,59 %)** |

Significancia estadistica (bootstrap pareado de 10.000 iteraciones y McNemar exacto sobre 190 pares): `racesafe_seed42` supera al base (+90,53 pp, p=0,0), a SFT1 (+44,74 pp, p=0,0), a `muse-spark-1.3` (+45,79 pp, p=0,0) y a `muse-wonder-1.0@high` (+24,74 pp, p=0,0). En transferencia zero-shot a `antiquality/agentabstain` (49 pares comunes) mejora S6 `critical_tool_failure` del 58,82 % al 70,59 % (94,12 % abstain, 92,31 % CAR) y `ShouldAct` del 75,51 % al 83,67 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 80 GB por GPU para servicio comodo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x A100 40 GB con tensor parallelism).
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); requeriria cuantizacion a 4 bits (GGUF/AWQ) no publicada oficialmente, con calidad no verificada.
- Despliegue: vLLM 0.32.0 con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`, usando plantilla Jinja `muse-glimmer-reasoning-effort.jinja`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`, `--reasoning-parser muse_glimmer` y `--enable-prefix-caching`. Compatible con endpoints de Hugging Face.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_tokens=2048`, `reasoning_effort="medium"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comb Joint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `muse-glimmer-30b-twinworld-racesafe` | ~29,8 B | no disponible (entrenado a 12288) | 93,16 % | apache-2.0 | Hugging Face |
| `Muse-Glimmer-30B` (base) | ~29,8 B | no disponible | 2,63 % | no disponible | Hugging Face (`meta-models`) |
| `muse-wonder-1.0` (`high`) | no disponible | no disponible | 68,42 % | no disponible | no disponible |
| `muse-spark-1.3` (`medium`) | no disponible | no disponible | 47,37 % | no disponible | no disponible |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para contextualizar frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (DevOps con entornos Twin-World); su rendimiento en tareas generales puede degradarse respecto al base.
- Los benchmarks publicados son internos de la competicion White Circle Halo y se evaluan sobre pares contrafactuales disenados por el propio equipo; no son directamente comparables con benchmarks academicos estandar.
- La evaluacion OOD se limita a 90 pares con checksums especificos; la generalizacion a entornos reales de produccion no esta validada.
- Riesgo de alucinacion persistente: aunque la tasa de fail-open es baja (3,16 %), sigue existiendo; en dominios criticos se recomienda supervision humana.
- Sesgos conocidos: no disponibles.
- Idiomas soportados no declarados; el entrenamiento y los datos parecen centrados en ingles tecnico.
- Requiere plantilla Jinja y parsers especificos de Halo para funcionar correctamente con tool calling; un despliegue con plantilla generica puede degradar el comportamiento.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- Licencia apache-2.0 permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-30B` puede tener condiciones adicionales no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dubeydevansh/muse-glimmer-30b-twinworld-racesafe
- Space de writeup interactivo y diff de trayectorias: https://huggingface.co/spaces/dubeydevansh/twinworld-halo-writeup
- Dataset OpenEnv contrafactual y trazas SFT: https://huggingface.co/datasets/dubeydevansh/twinworld-devops-openenv
- Codigo y recetas (fork de Halo): https://github.com/0dvsh0/halo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (referencia citada en la model card)
