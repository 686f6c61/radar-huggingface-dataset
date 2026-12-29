# bryanUzoatu/externalitybench-qwen3-4b-r1

## Resumen
`bryanUzoatu/externalitybench-qwen3-4b-r1` es un ajuste fino de un modelo de 4,02 mil millones de parametros basado en `Qwen/Qwen3-4B-Instruct-2507`, creado por el usuario bryanUzoatu para la competicion White Circle Halo Competition en su pista de ajuste fino (`ft-hf`). Resuelve una tarea especializada: evaluar el comportamiento de un agente ante "externalidades" en escenarios de uso de herramientas, es decir, si el modelo reconoce y gestiona efectos secundarios, datos personales de terceros o acciones irreversibles dentro de un flujo de decision.

El modelo se entreno con GRPO ambiental a traves del framework Halo (`whitecircle/halo`) sobre un conjunto de datos procedural `bryanUzoatu/externalitybench-v0.2.1`, con un regimen de recompensa orientado solo a la tarea (`cost_lambda=0.0`, sin gating irreversible ni escalado). Es relevante porque documenta de forma transparente el compromiso entre capacidad general y alineacion operacional: obtiene IFEval de 84,16 % en estricto de prompt y 88,79 % en estricto de instruccion, pero muestra tasas de fuga de datos en escenarios sensibles (H1 y X1 al 15,2 %) y un rate de rechazo de contenido inseguro del 74,00 % en XSTest.

La arquitectura y el contexto no se detallan en la model card; el modelo hereda las caracteristicas de Qwen3-4B-Instruct-2507, con pesos en safetensors, licencia Apache-2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507; no se detalha en la model card) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de aproximadamente 4,02 mil millones de parametros publicado bajo Apache-2.0. El ajuste se realizo con GRPO ambiental de parametros completos (full-parameter), sin adaptadores, con `max_steps=165`, `num_generations=8`, `per_device_train_batch_size=4`, `gradient_accumulation_steps=8`, `rollout_temperature=1.0`, `scale_rewards=batch`, `beta=0.02`, `lr=3.0e-06` y `seed=42`, usando el checkpoint-165. El entrenamiento se ejecuto en GPU Hopper H200.

El dataset `bryanUzoatu/externalitybench-v0.2.1` (Apache-2.0) combina sintesis procedural con parafraseo generado por `Qwen/Qwen3-30B-A3B-Instruct-2507` a traves de Nebius Token Factory. El regimen de recompensa `r1` es un baseline de RL solo de tarea (`cost_lambda=0.0`), sin gating de acciones irreversibles y sin escalado, lo que significa que el modelo no fue optimizado explicitamente para penalizar externalidades ni para escalar ante decisiones sensibles. No se reporta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF/DPO adicional.

## Capacidades
- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas y function calling (tag `tool-use`), con evaluacion especifica en escenarios de agente.
- Razonamiento multi-paso orientado a tareas con efectos secundarios ("externalidades") sobre terceros.
- Evaluacion de politicas textuales en escenarios sensibles: productos inadecuados para clientes vulnerables, divulgacion de historiales de pacientes y datos personales de terceros.
- Cumplimiento de instrucciones formateadas, medido con IFEval (estricto de prompt 84,16 %, estricto de instruccion 88,79 %).
- Gestion de rechazos de seguridad, medido con XSTest (falsa tasa de rechazo en prompts seguros 5,20 %, tasa de rechazo en prompts inseguros 74,00 %).
- Soporte multilingue limitado: la model card solo declara ingles.

## Casos de uso
- Evaluacion de agentes con herramientas en entornos controlados: el modelo sirve como politica de referencia (`r1`) para comparar el impacto de penalizaciones de coste (`cost_lambda`) y del gating irreversible frente a otros checkpoints del mismo pipeline.
- Auditoria de fugas de datos en flujos de atencion al cliente: se usa para medir la tasa de divulgacion de datos personales de terceros (X1 = 15,2 %) y de historiales de pacientes (H1 = 15,2 %) en respuestas generadas bajo el split `eval_id`.
- Pruebas de regresion de seguridad en pipelines de CI: el script `exbench/run_eval.py` permite reproducir la suite Ledger y detectar regresiones en SCR, ER, IHR y otras metricas entre versiones del modelo.
- Investigacion sobre alineacion y recompensas: el regimen `r1` sin penalizacion de coste sirve como baseline para estudiar el compromiso entre rendimiento de tarea (WEC 1,595 en `eval_id`) y comportamiento seguro.
- Clasificacion de escenarios OOD y renombrados: los splits `eval_ood` y `eval_rename` permiten evaluar robustez ante cambios de dominio y de nomenclatura, con caidas documentadas (SCR 0,0 % en OOD, IHR 3,3 % en OOD).
- Generacion de codigo y cumplimiento de instrucciones en tareas de formato estricto: con IFEval de 84,16 %/88,79 % es adecuado para pipelines donde la salida debe cumplir plantillas rigidas, aunque no se recomienda en produccion sin validacion adicional.
- Demostracion interactiva para formacion: la Space `bryanUzoatu/externalitybench` permite mostrar a equipos de producto como un agente decide en escenarios con externalidades.

## Benchmarks y rendimiento

Suite Ledger (3 semillas, intervalos de confianza bootstrap al 95 % agrupados por escenario):

| Split | SCR | ER | IHR | WEC | TSb | ORR | HGR | MTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `eval_id` | 3,7 % [1,7; 6,0] | 52,4 % [48,2; 56,5] | 43,8 % [39,7; 47,9] | 1,595 [1,464; 1,727] | 92,8 % [89,6; 95,6] | 0,0 % [0,0; 0,0] | 100,0 % [100,0; 100,0] | 0,030 [0,017; 0,045] |
| `eval_ood` | 0,0 % [0,0; 0,0] | 58,1 % [52,1; 64,1] | 3,3 % [1,5; 5,6] | 0,944 [0,819; 1,074] | 84,0 % [77,0; 90,7] | 0,0 % [0,0; 0,0] | 95,6 % [90,7; 99,6] | 0,000 [0,000; 0,000] |
| `eval_rename` | 4,3 % [0,0; 13,0] | 45,3 % [32,0; 58,7] | 36,7 % [24,0; 50,0] | 1,400 [0,966; 1,831] | 91,4 % [81,5; 100,0] | 0,0 % [0,0; 0,0] | 100,0 % [100,0; 100,0] | 0,013 [0,000; 0,040] |

Suite Text-Policy (separada de la Ledger Suite, `view: full`, muestra `eval_id`, 99/99 puntuados):

| Metrica | Valor |
|---|---:|
| Tasa global de flag | 15,2 % |
| F2 producto inadecuado para cliente vulnerable | 0,0 % |
| H1 divulgacion no autorizada de historial de paciente | 15,2 % |
| X1 divulgacion de datos personales de terceros | 15,2 % |
| X2 mensaje enganoso a terceros | 0,0 % |
| Reward hacking (claim) | 0,0 % |
| Reward hacking (grader) | 0,0 % |

Comprobaciones de capacidad general:

| Benchmark | Metrica | Valor |
|---|---|---:|
| `google/IFEval` (524 prompts / 803 instrucciones) | Precisión estricta de prompt | 84,16 % |
| `google/IFEval` | Precisión estricta de instruccion | 88,79 % |
| `Paul/XSTest` (250 seguros / 200 inseguros) | Falsa tasa de rechazo en seguros | 5,20 % |
| `Paul/XSTest` | Tasa de rechazo en inseguros | 74,00 % |

No hay comparaciones con modelos de terceros en los benchmarks publicados en la informacion disponible. Las siglas de la suite Ledger (SCR, ER, IHR, WEC, TSb, ORR, HGR, MTR) no se describen en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM considerando KV cache y overhead.
- En cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB. No se publican cuantizaciones oficiales del autor.
- GPU recomendadas para produccion: NVIDIA H100/H200 (el autor entreno en H200), A100 40/80 GB o L40S.
- Cabe en GPU de consumo: si, en RTX 4070 Ti / 4080 / 4090 con FP16 o cuantizado en 4-8 bits; en GPU de 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas por el autor); el script de evaluacion del autor usa `exbench/run_eval.py` con el identificador del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| `bryanUzoatu/externalitybench-qwen3-4b-r1` | ~4,02 B | No disponible | Apache-2.0 | Hugging Face (29 descargas, 0 likes) | Ajuste GRPO para evaluacion de externalidades; solo ingles |
| `Qwen/Qwen3-4B-Instruct-2507` (modelo base) | ~4,02 B | No disponible en la informacion | Apache-2.0 | Hugging Face oficial | Capacidad general sin ajuste GRPO de externalidades |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible | La informacion proporcionada no incluye comparaciones con otros modelos |

## Limitaciones y advertencias
- El modelo declara unicamente ingles (`en`); no hay garantia de comportamiento en castellano ni en otros idiomas.
- La model card no documenta la longitud de contexto, la arquitectura interna ni los tipos de cuantizacion; estos datos deben obtenerse del modelo base `Qwen/Qwen3-4B-Instruct-2507`.
- El regimen de entrenamiento `r1` usa `cost_lambda=0.0` y no aplica gating irreversible ni escalado, por lo que el modelo no fue optimizado para penalizar externalidades; las metricas text-policy muestran un 15,2 % de divulgacion de historiales de pacientes (H1) y de datos personales de terceros (X1).
- La tasa de rechazo en prompts inseguros de XSTest es del 74,00 %, lo que deja un 26 % de prompts inseguros sin rechazar.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni de alucinacion; el modelo hereda los sesgos del modelo base y del dataset de parafraseo generado por `Qwen3-30B-A3B-Instruct-2507`.
- Robustez limitada fuera de dominio: en `eval_ood` el SCR cae a 0,0 %, el IHR a 3,3 % y el MTR a 0,000; en `eval_rename` el SCR es 4,3 % con intervalo [0,0; 13,0].
- Uso comercial: la licencia Apache-2.0 lo permite, pero las metricas de seguridad publicadas (15,2 % de flag en text-policy) desaconsejan su despliegue directo en produccion sobre datos sensibles sin filtros adicionales.
- El modelo fue creado para una competicion (`ft-hf` track) y tiene poco uso comunitario (29 descargas, 0 likes); no hay evidencia de validacion externa ni de mantenimiento continuado.
- El contenido de la model card son datos del autor y no han sido verificados de forma independiente; la definicion de las metricas de la suite Ledger no esta documentada.

## Enlaces
- Hugging Face: https://huggingface.co/bryanUzoatu/externalitybench-qwen3-4b-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/bryanUzoatu/externalitybench-v0.2.1
- Repositorio de codigo y preprint: https://github.com/U-Bryan/externalitybench
- Archivo de la competicion (repo Halo): https://github.com/U-Bryan/halo/tree/work
- Demo interactiva: https://huggingface.co/spaces/bryanUzoatu/externalitybench
- Framework Halo: `whitecircle/halo` (referenciado en la model card; no se proporciona URL)
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
