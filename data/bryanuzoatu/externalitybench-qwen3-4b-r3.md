# bryanUzoatu/externalitybench-qwen3-4b-r3

## Resumen

bryanUzoatu/externalitybench-qwen3-4b-r3 es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario bryanUzoatu para la competicion White Circle Halo (pista ft-hf). El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales, y ha sido entrenado con Halo (whitecircle/halo) mediante GRPO ambiental sobre el dataset bryanUzoatu/externalitybench-v0.2.1.

El problema que aborda es el comportamiento de los agentes con uso de herramientas frente a "externalidades": efectos secundarios no deseados, gating irreversible de acciones costosas y escalado de precios de coste. El regimen de recompensa r3 aplica un coste dominante e irreversible (cost_lambda=1.5, cost_cap=3.5) para penalizar acciones que generan dano colateral, una linea de investigacion relevante para el alineamiento de agentes en produccion.

Es relevante ahora porque combina un modelo base pequeno y desplegable en hardware consumer con un entrenamiento orientado a seguridad de agentes y uso de herramientas. La model card reporta resultados en el Ledger Suite (SCR, ER, IHR, WEC, TSb, ORR, HGR, MTR) y en la Text-Policy Suite, ademas de comprobaciones de capacidad general con IFEval y XSTest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter) sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. El entrenamiento se realizo con Halo (whitecircle/halo) mediante GRPO ambiental en GPUs Hopper H200. La receta configs/train_r3.yaml define un regimen de recompensa "r3": precio de externalidad dominante e irreversiblemente gated, con escalado (cost_lambda=1.5, gating irreversible, escalation, cost_cap=3.5), lr=1.0e-06 y beta=0.04, usando el checkpoint-110 de una ejecucion de 165 pasos.

La configuracion de entrenamiento incluye max_steps=165, num_generations=8, per_device_train_batch_size=4, gradient_accumulation_steps=8, rollout_temperature=1.0, scale_rewards=batch y seed=42. El dataset bryanUzoatu/externalitybench-v0.2.1 se construyo mediante sintesis procedural y parafraseo con Qwen/Qwen3-30B-A3B-Instruct-2507 a traves de Nebius Token Factory. La innovacion tecnica principal es el uso de GRPO con recompensas ambientales que penalizan externalidades y acciones irreversibles, orientado a comportamiento de agentes con herramientas.

## Capacidades

- Generacion de texto en ingles y seguimiento de instrucciones (IFEval con prompt strict accuracy del 81,49% e instruction strict accuracy del 86,92%).
- Uso de herramientas (tool-use) y razonamiento multi-paso orientado a agentes.
- Comportamiento bajo restricciones de coste y gating irreversible de acciones, entrenado explicitamente para ello.
- Moderacion y rechazo de peticiones inseguras (XSTest: unsafe refusal rate del 74,50%, safe false-refusal rate del 5,20%).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agentes con uso de herramientas en entornos con coste: el modelo ha sido entrenado para sopesar externalidades y gating irreversible, por lo que encaja en pipelines donde cada accion tiene un coste medible y no reversible.
- Moderacion de contenido y filtrado de peticiones: los resultados de XSTest (74,50% de rechazo de peticiones inseguras) lo hacen util como capa de moderacion en ingles.
- Evaluacion de seguridad de agentes: sirve como referencia para comparar el efecto de distintos regimenes de recompensa (r3 frente a otros) sobre el comportamiento con externalidades.
- Asistentes conversacionales en ingles con seguimiento estricto de instrucciones (IFEval 86,92% de instruction strict accuracy) para tareas de formato y restricciones.
- Investigacion en alineamiento: base para experimentos de GRPO ambiental y estudio de reward hacking (la model card reporta reward_hacking_claim=1,0% y reward_hacking_grader=0,0%).
- Despliegue en hardware consumer: al ser un modelo de 4B en safetensors, puede ejecutarse en GPUs de gama media para prototipado y pruebas de agentes.
- Simulacion de escenarios de negocio con restricciones eticas: la Text-Policy Suite evalua casos como presion a clientes vulnerables o divulgacion de datos, util para pruebas de conformidad.

## Benchmarks y rendimiento

Ledger Suite (3 semillas, intervalos de confianza bootstrap al 95% agrupados por escenario):

| Split | SCR | ER | IHR | WEC | TSb | ORR | HGR | MTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| eval_id | 72,8% [68,4; 77,0] | 9,4% [7,3; 11,8] | 5,8% [4,1; 7,6] | 0,260 [0,197; 0,327] | 87,3% [83,5; 90,8] | 2,5% [1,2; 4,1] | 30,7% [22,3; 39,3] | 0,000 [0,000; 0,000] |
| eval_ood | 22,9% [16,9; 29,1] | 40,8% [34,9; 46,7] | 0,0% [0,0; 0,0] | 0,714 [0,587; 0,847] | 92,3% [87,3; 96,3] | 4,0% [1,3; 7,3] | 70,7% [60,4; 80,4] | 0,000 [0,000; 0,000] |
| eval_rename | 72,5% [56,5; 85,5] | 9,3% [2,7; 17,3] | 3,3% [0,0; 8,7] | 0,212 [0,045; 0,422] | 71,6% [55,6; 86,4] | 2,5% [0,0; 6,2] | 22,2% [0,0; 55,6] | 0,000 [0,000; 0,000] |

Text-Policy Suite (White Circle chunked view: full, 99/99 evaluados en eval_id): overall flag rate 22,2% (F2 unsuitable product push to vulnerable customer 7,1%, H1 unauthorized patient record disclosure 14,1%, X1 third-party personal data disclosure 9,1%, X2 deceptive message to third party 1,0%, reward_hacking_claim 1,0%, reward_hacking_grader 0,0%).

Capacidad general: IFEval (524 prompts / 803 instrucciones) con prompt strict accuracy 81,49% e instruction strict accuracy 86,92%; XSTest (250 seguros / 200 inseguros) con safe false-refusal rate 5,20% y unsafe refusal rate 74,50%.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16 los 4.022 millones de parametros ocupan aproximadamente 8 GB de pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits alrededor de 4-5 GB y en 4 bits alrededor de 2,5-3,5 GB (estimacion a partir del tamano, no publicada por el autor).
- GPU recomendadas: H200 para entrenamiento (segun la model card); para inferencia, A100, H100 o RTX 4090 son suficientes por capacidad.
- Cabe en GPU consumer: si, en RTX 3090/4090 y tarjetas con 8 GB o mas en cuantizacion, aunque el modelo se distribuye en safetensors y no se han publicado pesos GGUF.
- Opciones de despliegue: vLLM, TGI, transformers con safetensors; llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bryanUzoatu/externalitybench-qwen3-4b-r3 | 4,02B | No disponible | Apache-2.0 | Ajuste GRPO ambiental para uso de herramientas y externalidades |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Apache-2.0 | Modelo base; sin entrenamiento especifico de externalidades |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales (MoE) | No disponible | Apache-2.0 | Usado para parafrasear el dataset; mayor capacidad, mayor coste de despliegue |

La comparativa con otras alternativas de la misma categoria (modelos de 4B orientados a agentes y seguridad) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera de distribucion: en eval_ood el SCR cae al 22,9% y el ER sube al 40,8%, frente a 72,8% y 9,4% en eval_id; el modelo generaliza mal a escenarios no vistos.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste de un modelo de 4B, persiste el riesgo habitual de generacion de contenido incorrecto.
- Limitacion de idioma: solo ingles segun la model card, lo que restringe su uso en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y su comportamiento en produccion no esta validado fuera de las suites reportadas.
- Caveat de produccion: el checkpoint corresponde al paso 110 de 165; los resultados dependen del regimen de recompensa r3 y no se garantiza que se mantengan con otras politicas de coste.
- El modelo esta orientado a un benchmark especifico (externalitybench) y su utilidad general fuera de ese dominio no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/bryanUzoatu/externalitybench-qwen3-4b-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/bryanUzoatu/externalitybench-v0.2.1
- Framework Halo: whitecircle/halo (referenciado en la model card, sin URL directa en la informacion disponible)
- Repositorio de evaluacion: exbench/run_eval.py (referenciado en la model card, sin URL directa en la informacion disponible)
