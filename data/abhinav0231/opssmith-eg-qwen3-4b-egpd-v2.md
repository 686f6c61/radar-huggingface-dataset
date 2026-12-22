# abhinav0231/opssmith-eg-qwen3-4b-egpd-v2

## Resumen

OpsSmith-EG (EGPD v2, checkpoint `step_0049`) es un adaptador LoRA de rango 16 en bf16 sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario abhinav0231. Su proposito es el depurado de sistemas Linux y DevOps con fallos multiples dentro de contenedores aislados, mediante trayectorias multi-turno de hasta 14 pasos en las que el modelo inspecciona el entorno antes de proponer una correccion.

El entrenamiento emplea una tecnica propia denominada Evidence-Grounded Privileged Distillation (EGPD v2), que combina Group Sequence Policy Optimization (GSPO) con destilacion privilegiada on-policy desde un profesor congelado Qwen/Qwen3-8B. La innovacion clave es el filtrado por evidencia: la senal del profesor se enmascara en turnos con conjeturas prematuras o truncados, y en grupos de rollout donde todos fallan se usa una senal densa de cobertura de evidencia para evitar el cold-start y el reward hacking.

El interes practico del modelo reside en que demuestra una mejora medible en disciplina diagnostica y cobertura de evidencia (de 38,12 % a 65,62 % global) con un coste de entrenamiento minimo: 50 pasos, 1.600 trayectorias y una unica GPU A100-80GB. Es, sin embargo, un piloto experimental con tasas de exito absolutas muy bajas (5 % en su benchmark propio), por lo que su valor es mas de investigacion que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, bf16) sobre transformer Qwen/Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_seq_len=16384`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 en precision bf16 acoplado a Qwen/Qwen3-4B, un transformer decoder-only. El entrenamiento se realizo con GSPO (Group Sequence Policy Optimization) combinado con destilacion privilegiada on-policy desde un Qwen/Qwen3-8B congelado. El mecanismo EGPD aplica tres componentes: filtrado por evidencia que enmascara la destilacion en turnos con conjeturas prematuras o invalidos; un GSPO con fallback de evidencia que, cuando todos los rollouts de un grupo fallan durante el arranque en frio, emplea una senal densa de cobertura de evidencia; y un annealing adaptativo del peso de destilacion lambda que decrece a medida que el estudiante adquiere competencia diagnostica, cediendo el control al RL.

El entrenamiento se ejecuto durante 50 pasos, con 4 tareas por paso y 8 rollouts por tarea, totalizando 1.600 trayectorias. Los rollouts multi-turno (`max_turns=14`) se ejecutaron en contenedores Linux reales y aislados orquestados con Modal Sandboxes sobre el conjunto OpsSmith-EG, compuesto por 300 tareas deterministas de depuracion de servicios con fallos simples y multiples (Nginx, FastAPI/Postgres, Redis, systemd/cron, y un stack OOD no visto `caddy_sqlite`). El optimizador fue AdamW con `lr=1.5e-5`, 4 pasos de warmup, decaimiento coseno, DAPO Clip-Higher (0.28) y SDAR negative advantage scaling (0.35). Toda la infraestructura corrio sobre una unica GPU A100-80GB mas los sandboxes CPU de Modal.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modo de pensamiento activado (etiquetas think).
- Depuracion de sistemas Linux y DevOps: inspeccion de servicios, ficheros de configuracion, logs y procesos dentro de contenedores.
- Ejecucion de comandos bash y manejo de errores de shell en entornos aislados.
- Razonamiento multi-paso con presupuesto de hasta 14 turnos y 16.384 tokens de contexto.
- Inspeccion de entorno y respuesta a preguntas tecnicas sobre el estado del sistema (subset QA de AgentBench-OS).
- Capacidad limitada de tool calling/function calling: no se documenta soporte explicito mas alla de la ejecucion de comandos en el sandbox.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Depuracion automatizada de servicios en contenedores: el modelo inspecciona logs, configuraciones y estado de procesos en hasta 14 turnos antes de proponer una correccion, lo que lo hace adecuado para pipelines de diagnostico donde se requiere evidencia antes de actuar.
- Agentes de operaciones en entornos aislados: su entrenamiento con Modal Sandboxes y Docker lo orienta a tareas de SRE donde los comandos deben ejecutarse en un sandbox controlado y no en el host.
- Evaluacion de tecnicas de RL con destilacion privilegiada: el checkpoint sirve como referencia reproducible de EGPD v2 para investigadores que comparan GSPO, OPSD y baselines de RL binario.
- Analisis de fallos multiples en stacks web: cubre Nginx, FastAPI/Postgres, Redis y systemd/cron, por lo que puede usarse en laboratorios de formacion o simulacros de incidentes.
- Generacion de scripts de diagnostico bash: el modelo produce comandos de inspeccion con una tasa de error de bash del 18,73 % en InterCode-Bash, util como asistente de sugerencias en revision humana.
- Transferencia a stacks no vistos: su rendimiento en el stack OOD `caddy_sqlite` (5 % de pass rate, 82,5 % de cobertura de evidencia) lo hace apto para experimentos de generalizacion, no para despliegue directo.
- Punto de partida para fine-tuning posterior: al ser un adaptador LoRA ligero (1,3 GB de repo), puede combinarse con el base Qwen3-4B y continuar el entrenamiento con mas pasos o profesores mayores.

## Benchmarks y rendimiento

Evaluacion en OpsSmith-EG held-out (n=80: 40 id_test + 40 ood_test), modo thinking activado, temperatura 0,6, top_p 0,95, max_turns=14:

| Metrica | Base Qwen3-4B | EGPD v2 (step_0049) | Delta |
|---|---:|---:|---:|
| Overall pass_rate (n=80) | 2,50 % (2/80) | 5,00 % (4/80) | +2,50 pp (2,0x) |
| id_test pass_rate (n=40) | 2,50 % (1/40) | 5,00 % (2/40) | +2,50 pp |
| ood_test pass_rate (n=40, caddy_sqlite) | 2,50 % (1/40) | 5,00 % (2/40) | +2,50 pp |
| Overall Evidence Coverage | 38,12 % | 65,62 % | +27,50 pp |
| id_test ev_cov | 17,50 % | 48,75 % | +31,25 pp |
| ood_test ev_cov | 58,75 % | 82,50 % | +23,75 pp |
| Premature Guess Rate | 15,00 % | 6,25 % | -8,75 pp |
| Unjustified Success | 0,00 % | 0,00 % | 0,00 pp |
| t0_trunc_rate / empty_cmd_rate | 0,00 % / 1,99 % | 0,00 % / 5,60 % | — |

Benchmarks publicos externos (n=80 estratificado cada uno, max_turns=14, Docker local):

| Benchmark | Metrica | Base Qwen3-4B | EGPD v2 (step_0049) | Delta |
|---|---|---:|---:|---:|
| InterCode-Bash | Exact pass_rate (rew >= 0,999) | 35,00 % (28/80) | 35,00 % (28/80) | 0,00 pp |
| InterCode-Bash | Official 3-Part mean_reward | 0,7874 | 0,8055 | +0,0181 |
| InterCode-Bash | bash_error_rate | 20,24 % | 18,73 % | -1,51 pp |
| AgentBench-OS | Overall pass_rate | 26,25 % (21/80) | 25,00 % (20/80) | -1,25 pp (1 tarea) |
| AgentBench-OS | QA / Inspection pass_rate (n=9) | 33,33 % (3/9) | 44,44 % (4/9) | +11,11 pp |
| AgentBench-OS | Multi-turn Inspection (>2 turnos) | 25,0 % (20/80) | 31,2 % (25/80) | +6,2 pp |

## Requisitos de hardware

- El adaptador LoRA ocupa 1,3 GB en disco en safetensors bf16; el modelo base Qwen3-4B requiere aproximadamente 8 GB en bf16 y alrededor de 2,5-3 GB en cuantizacion 4 bits.
- GPU recomendada para inferencia en bf16: A100-40GB/80GB, H100 o una RTX 4090 de 24 GB. Cabe en GPUs de consumo como RTX 3090/4090/4080 en bf16 o cuantizado.
- Entrenamiento documentado: una unica A100-80GB mas sandboxes CPU de Modal para los rollouts.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules`, y Transformers + PEFT (`PeftModel.from_pretrained` sobre Qwen/Qwen3-4B). No se documentan despliegues con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate OpsSmith-EG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | ~4.000 M | 16.384 (configurado) | 2,50 % | Apache 2.0 | Hugging Face |
| EGPD v2 (este adaptador) | LoRA r=16 sobre 4B | 16.384 | 5,00 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | ~8.000 M | No disponible | No evaluado | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores LoRA especializados en depuracion DevOps. La comparativa se limita al base y al profesor empleados en el entrenamiento.

## Limitaciones y advertencias

- Es un piloto de 50 pasos y 1.600 trayectorias; la tasa de exito absoluta en su propio benchmark es del 5 %, insuficiente para uso autonomo en produccion.
- El autor reconoce que el pass rate end-to-end esta limitado por computo; se planean runs mas largos, profesores de 14B-32B y ablaciones GSPO/OPSD.
- Sesgos conocidos: no documentados, pero el entrenamiento se limita a tareas Linux/DevOps en ingles, por lo que el conocimiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion: el modelo puede proponer conjeturas prematuras (6,25 % de tasa) sin inspeccionar evidencia suficiente; el entrenamiento reduce pero no elimina este comportamiento.
- La tasa de comandos vacios aumento de 1,99 % a 5,60 % tras el entrenamiento.
- Dependencia estricta del modelo base Qwen/Qwen3-4B y de PEFT 0.22.0 para cargar el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (PEFT, Transformers) tienen sus propias condiciones.
- Solo ingles; no se documenta soporte multilingue.
- El checkpoint recomendado es `checkpoints/step_0049`, tambien presente en la raiz del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinav0231/opssmith-eg-qwen3-4b-egpd-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Profesor: https://huggingface.co/Qwen/Qwen3-8B
- Modal Sandboxes: https://modal.com/docs/guide/sandbox
