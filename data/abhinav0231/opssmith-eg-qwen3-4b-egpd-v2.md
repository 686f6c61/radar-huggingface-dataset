# abhinav0231/opssmith-eg-qwen3-4b-egpd-v2

## Resumen

OpsSmith-EG Qwen3-4B (EGPD v2) es un adaptador LoRA de rango 16 sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario abhinav0231 en Hugging Face. Su proposito es el depuracion de sistemas Linux y DevOps con fallos multiples dentro de contenedores aislados, una tarea de agentes en la que los modelos pequenos suelen fracasar por falta de exploracion y por tendencia a adivinar la solucion sin inspeccionar.

El adaptador se entrena con Evidence-Grounded Privileged Distillation (EGPD v2), una combinacion de Group Sequence Policy Optimization (GSPO) con destilacion privilegiada on-policy desde un profesor congelado Qwen/Qwen3-8B. La innovacion clave es el enmascarado por evidencia: la senal de destilacion solo se aplica en turnos en los que el estudiante ha inspeccionado de verdad el sistema, evitando que aprenda a lanzar comandos de correccion a ciegas.

Es relevante ahora porque demuestra que un adaptador de apenas 1,3 GB sobre un modelo de 4B puede duplicar la tasa de exito end-to-end en tareas de depuracion (de 2,5 % a 5,0 %) y reducir las conjeturas prematuras 2,4 veces, mejorando tambien la transferencia a benchmarks publicos como InterCode-Bash y AgentBench-OS. El repo tiene 149 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, bf16) sobre transformer Qwen3-4B |
| Parametros totales | No disponible (adaptador sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | peft, transformers |
| Tamano del repo | 1,3 GB |
| Tarea (pipeline) | text-generation |
| Dataset de entrenamiento | abhinav0231/opssmith-eg |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer de 4.000 millones de parametros, con LoRA de rango 16 en precision bf16. El entrenamiento se realizo con EGPD v2, que combina tres mecanismos: (1) enmascarado por evidencia de la destilacion privilegiada, de modo que el estudiante solo recibe senal del profesor Qwen/Qwen3-8B congelado en turnos con acciones fundamentadas en evidencia; (2) GSPO con fallback de evidencia, que en grupos de rollout donde todos fallan durante el arranque en frio emplea una senal densa de cobertura de evidencia para evitar el hambre de RL; y (3) annealing adaptativo del peso de destilacion lambda, que baja de 0,30 a 0,00 conforme el estudiante gana competencia diagnostica.

Las rollouts multi-turno (max_turns=14) se ejecutaron en contenedores Linux aislados orquestados con Modal Sandboxes sobre el dataset abhinav0231/opssmith-eg, compuesto por 300 tareas deterministas de depuracion de servicios con fallos simples y multiples. Los stacks cubiertos son fastapi_sqlite, nginx_upstream, redis_worker, postgres_api, node_express_proxy, cron_pipeline y un stack OOD no visto, caddy_sqlite. Las evaluaciones usan ChatML de Qwen3 con modo de razonamiento activado (temperature=0,6, top_p=0,95), etiquetas think en las respuestas y contenedores Docker aislados.

## Capacidades

- Depuracion multi-turno de servicios Linux y DevOps en contenedores aislados, incluyendo fallos multiples.
- Inspeccion de sistemas mediante comandos bash antes de proponer correcciones, con cobertura de evidencia medida como metrica de entrenamiento.
- Razonamiento en modo thinking con etiquetas think, activado en todas las evaluaciones del autor.
- Ejecucion de comandos y accion sobre el entorno (agentic tool use) con un maximo de 14 turnos por episodio en las evaluaciones publicadas.
- Generalizacion a stacks no vistos en entrenamiento (caddy_sqlite) y a benchmarks publicos (InterCode-Bash, AgentBench-OS).
- Generacion de texto en ingles; el adaptador no declara soporte multilingue.
- Reduccion de conjeturas prematuras: la tasa de guess_rate baja del 15,0 % al 6,25 % frente al modelo base.

## Casos de uso

- Diagnostico automatizado de incidencias en produccion: el modelo puede inspeccionar logs, procesos y configuracion en un contenedor antes de proponer un parche, reduciendo las correcciones a ciegas gracias al enmascarado por evidencia del entrenamiento.
- Agente SRE para triaje de alertas: con hasta 14 turnos de interaccion y comandos bash, encaja en pipelines que reciben una alerta y ejecutan una secuencia de inspeccion y remediacion acotada.
- Automatizacion de tareas de mantenimiento en contenedores: el modelo generaliza a stacks como nginx_upstream o redis_worker y a tareas OOD como caddy_sqlite, util para entornos heterogeneos.
- Evaluacion de agentes de codigo en CI/CD: el adaptador sirve como estudiante de referencia en pipelines que miden cobertura de evidencia, tasa de conjeturas prematuras y exito end-to-end sobre tareas reproducibles.
- Investigacion en RL y destilacion de agentes: EGPD v2 es un metodo reproducible (GSPO, fallback de evidencia, annealing adaptativo) sobre un modelo de 4B accesible en GPU de consumo.
- Formacion y benchmarking de modelos pequenos para operaciones: el adaptador permite comparar variantes sobre Qwen3-4B con la misma infraestructura de evaluacion (Docker, ChatML, thinking on).
- Prototipado de asistentes DevOps en local: al ser un LoRA de 1,3 GB sobre 4B, se puede servir en una unica GPU de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

Evaluacion held-out de OpsSmith-EG (n=80: 40 id_test + 40 ood_test con caddy_sqlite, max_turns=14, thinking ON):

| Metrica | Base Qwen/Qwen3-4B | EGPD v2 (step_0049) | Delta |
|---|---:|---:|---:|
| pass_rate global (n=80) | 2,50 % (2/80) | 5,00 % (4/80) | 2,0x (+2,50 pp) |
| pass_rate id_test (n=40) | 2,50 % (1/40) | 5,00 % (2/40) | 2,0x (+2,50 pp) |
| pass_rate ood_test (n=40, caddy_sqlite) | 2,50 % (1/40) | 5,00 % (2/40) | 2,0x (+2,50 pp) |
| ev_cov global | 38,12 % | 65,62 % | +27,50 pp |
| ev_cov id_test | 17,50 % | 48,75 % | +31,25 pp |
| ev_cov ood_test | 58,75 % | 82,50 % | +23,75 pp |
| guess_rate | 15,00 % | 6,25 % | -8,75 pp (2,4x menor) |
| Unjustified Success | 0,00 % | 0,00 % | sin reward hacking |
| t0_trunc_rate | 0,00 % | 0,00 % | formateo limpio |
| empty_cmd_rate | 1,99 % | 5,60 % | +3,61 pp |

Benchmarks publicos externos (n=80 estratificado cada uno, max_turns=14, Docker local):

| Benchmark | Metrica | Base Qwen/Qwen3-4B | EGPD v2 (step_0049) | Delta |
|---|---|---:|---:|---:|
| InterCode-Bash (n=80) | Exact pass_rate (rew >= 0,999) | 35,00 % (28/80) | 35,00 % (28/80) | 0,00 pp |
| InterCode-Bash (n=80) | mean_reward oficial de 3 partes | 0,7874 | 0,8055 | +0,0181 |
| InterCode-Bash (n=80) | bash_error_rate | 20,24 % | 18,73 % | -1,51 pp |
| AgentBench-OS (n=80) | pass_rate global | 26,25 % (21/80) | 25,00 % (20/80) | -1,25 pp (1 tarea) |
| AgentBench-OS (n=9) | QA / Inspection pass_rate | 33,33 % (3/9) | 44,44 % (4/9) | +11,11 pp |

El autor tambien reporta mejoras parciales en AgentBench-OS (n=80) en subconjuntos: Env Inspect (Cat 2, +20,0 pp), File/OS Ops (Cat 4, +5,3 pp), Multi-Step (Cat 5, +10,0 pp) y Multi-Turn (>2 turnos) inspection (+6,2 pp). Las cifras exactas de esos subconjuntos no aparecen completas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El adaptador ocupa 1,3 GB en disco en bf16 y precisa cargar el modelo base Qwen3-4B; en bf16 el conjunto base mas adaptador requiere aproximadamente 8-9 GB de VRAM, cifra estimada y no confirmada por el autor.
- GPU recomendadas por el autor: solo documenta ejecucion en contenedores Docker con orquestacion Modal Sandboxes; no especifica GPUs concretas. Por tamano del modelo base, GPU de clase A100, H100 o L40S son adecuadas, y una RTX 4090 puede servir el base en bf16 o cuantizado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y en tarjetas de 16 GB con cuantizacion del modelo base; no verificado por el autor.
- Opciones de despliegue: peft y transformers (librerias declaradas en la model card); vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Entorno de ejecucion de las evaluaciones: Docker aislado por episodio, max_turns=14, temperature=0,6 y top_p=0,95, con thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OpsSmith-EG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | 4B | No disponible | pass_rate 2,50 %, ev_cov 38,12 % | Apache 2.0 | Hugging Face |
| abhinav0231/opssmith-eg-qwen3-4b-egpd-v2 | LoRA r=16 sobre 4B | No disponible | pass_rate 5,00 %, ev_cov 65,62 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | No disponible | No evaluado como referencia directa | Apache 2.0 | Hugging Face |
| EGPD v1 (Qwen3-4B LoRA) | LoRA sobre 4B | No disponible | ev_cov ~20 % (frente a 50-60 % en v2) | No disponible | No disponible |

No se han publicado comparaciones con otros adaptadores o modelos especializados en depuracion Linux/DevOps en la informacion disponible.

## Limitaciones y advertencias

- La tasa de exito end-to-end sigue siendo muy baja en terminos absolutos (5,0 % frente al 2,5 % del base), por lo que el adaptador no es adecuado como sistema autonomo de remediacion en produccion sin supervision.
- El modelo solo declara ingles; no hay soporte multilingue verificado.
- La evaluacion externa muestra una ligera perdida en AgentBench-OS global (-1,25 pp, una tarea de 80), por lo que la mejora no es uniforme en todas las tareas de agentes.
- El rate de comandos vacios sube del 1,99 % al 5,60 %, lo que puede requerir filtrado en pipelines de produccion.
- Riesgo de alucinacion no cuantificado fuera de los benchmarks; las metricas de evidence coverage no garantizan correccion funcional.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a stacks concretos (fastapi_sqlite, nginx_upstream, redis_worker, postgres_api, node_express_proxy, cron_pipeline, caddy_sqlite) y a 300 tareas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B y las reglas del autor deben verificarse antes de desplegar.
- La inferencia requiere cargar el base Qwen/Qwen3-4B adicional al adaptador; no es un modelo autonomo de 1,3 GB.
- El repositorio es reciente (creado el 22 de diciembre de 2026) y sin revision independiente; 149 descargas y 1 like.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinav0231/opssmith-eg-qwen3-4b-egpd-v2
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset OpsSmith-EG: https://huggingface.co/datasets/abhinav0231/opssmith-eg
- Model card completa con figuras y tablas: https://huggingface.co/abhinav0231/opssmith-eg-qwen3-4b-egpd-v2/blob/main/README.md
