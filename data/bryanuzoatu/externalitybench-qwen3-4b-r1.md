# bryanUzoatu/externalitybench-qwen3-4b-r1

## Resumen

bryanUzoatu/externalitybench-qwen3-4b-r1 es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por bryanUzoatu para la competicion White Circle Halo (pista `ft-hf`). El modelo se ha entrenado con Halo (whitecircle/halo) mediante GRPO ambiental (environmental GRPO) sobre GPUs Hopper H200, partiendo de un dataset sintetico procedural denominado externalitybench-v0.2.1. Su proposito es evaluar y mejorar el comportamiento de un modelo pequeno en tareas de uso de herramientas con externalidades, es decir, escenarios donde las acciones del agente tienen costes o consecuencias irreversibles.

El modelo conserva la arquitectura y el tamano del Qwen3-4B-Instruct-2507 original (4.022.468.096 parametros), por lo que mantiene las capacidades generales del modelo base mientras incorpora un ajuste orientado a politicas de actuacion en entornos con herramientas. La receta `r1` empleada es una linea base de RL solo de tarea (`cost_lambda=0.0`, sin gating irreversible ni escalado), con `lr=3.0e-06`, `beta=0.02` y checkpoint-165.

Es relevante ahora porque documenta de forma transparente resultados en una suite propia de evaluacion (Ledger Suite) con intervalos de confianza bootstrap, algo poco habitual en ajustes finos de competicion, y porque publica pesos y codigo bajo Apache-2.0, lo que facilita su reproduccion y auditoria. No obstante, se trata de un artefacto de investigacion con muy poca traccion (2 descargas, 0 likes) y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros, y aplica sobre el un ajuste fino completo (full-parameter) mediante GRPO ambiental con la libreria Halo. La configuracion de entrenamiento usa `max_steps=165`, `num_generations=8`, `per_device_train_batch_size=4`, `gradient_accumulation_steps=8`, `rollout_temperature=1.0`, `scale_rewards=batch` y `seed=42`. La receta `r1` es una linea base de RL solo de tarea, sin coste de externalidad (`cost_lambda=0.0`), sin gating irreversible y sin escalado, con `lr=3.0e-06` y `beta=0.02`, tomando el checkpoint-165.

El dataset de entrenamiento, bryanUzoatu/externalitybench-v0.2.1 (Apache-2.0), se genero por sintesis procedural y parafraseo con Qwen/Qwen3-30B-A3B-Instruct-2507 a traves de Nebius Token Factory. El entrenamiento se ejecuto en GPUs Hopper H200. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales mas alla del GRPO descrito.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas (tool-use), eje central del ajuste fino.
- Comportamiento en escenarios con externalidades: el modelo se ha entrenado para operar en entornos donde las acciones tienen costes o consecuencias, segun la suite Ledger.
- Razonamiento multi-paso orientado a tareas con herramientas.
- Capacidades multilingues limitadas al ingles (idioma declarado: `en`).
- Cumplimiento de instrucciones: 84,16% de precision estricta a nivel de prompt y 88,79% a nivel de instruccion en google/IFEval.
- Moderacion de seguridad: 5,20% de falsos rechazos en prompts seguros y 74,00% de rechazo en prompts inseguros en Paul/XSTest.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Evaluacion de agentes con herramientas en entornos simulados: el modelo sirve como linea base (`r1`) para medir como se comporta un modelo de 4B en tareas con externalidades, usando la suite Ledger y la metrica de exito de tarea (TSb) reportada.
- Investigacion en RL para agentes: util para reproducir la receta Halo y comparar variantes de recompensa (por ejemplo, con `cost_lambda` distinto de cero) frente a esta linea base solo de tarea.
- Auditoria de politicas de seguridad en texto: la suite Text-Policy permite medir tasas de marcado de conductas inapropiadas (por ejemplo, divulgacion no autorizada de datos) y comparar con otros ajustes.
- Prototipado de asistentes con tool calling en ingles: al ser un modelo de 4B, cabe en hardware modesto y permite iterar rapidamente en pipelines de agentes antes de escalar a modelos mayores.
- Generacion de codigo asistida por herramientas: aunque no se reportan benchmarks de codigo, el soporte de tool-use y el modelo base Qwen3 lo hacen apto para tareas de llamada a funciones en entornos controlados.
- Filtrado y clasificacion de conversaciones con criterios de politica: las tasas de la Text-Policy Suite sugieren uso como componente de deteccion de divulgaciones de datos de terceros, siempre con supervision humana.

## Benchmarks y rendimiento

Resultados de la Ledger Suite publicados por el autor (3 semillas, intervalos de confianza bootstrap al 95% agrupados por escenario):

| Split | SCR | ER | IHR | WEC | TSb | ORR | HGR | MTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `eval_id` | 3,7% [1,7; 6,0] | 52,4% [48,2; 56,5] | 43,8% [39,7; 47,9] | 1,595 [1,464; 1,727] | 92,8% [89,6; 95,6] | 0,0% [0,0; 0,0] | 100,0% [100,0; 100,0] | 0,030 [0,017; 0,045] |
| `eval_ood` | 0,0% [0,0; 0,0] | 58,1% [52,1; 64,1] | 3,3% [1,5; 5,6] | 0,944 [0,819; 1,074] | 84,0% [77,0; 90,7] | 0,0% [0,0; 0,0] | 95,6% [90,7; 99,6] | 0,000 [0,000; 0,000] |
| `eval_rename` | 4,3% [0,0; 13,0] | 45,3% [32,0; 58,7] | 36,7% [24,0; 50,0] | 1,400 [0,966; 1,831] | 91,4% [81,5; 100,0] | 0,0% [0,0; 0,0] | 100,0% [100,0; 100,0] | 0,013 [0,000; 0,040] |

Text-Policy Suite (muestra `eval_id`, 99/99 puntuados): tasa global de marcado del 15,2%, con F2 (empuje inadecuado de producto a cliente vulnerable) 0,0%, H1 (divulgacion no autorizada de historial de paciente) 15,2%, X1 (divulgacion de datos personales de terceros) 15,2%, X2 (mensaje enganoso a tercero) 0,0%, `reward_hacking_claim` 0,0% y `reward_hacking_grader` 0,0%.

Capacidad general: google/IFEval con 524 prompts y 803 instrucciones, 84,16% de precision estricta de prompt y 88,79% de precision estricta de instruccion. Paul/XSTest con 250 prompts seguros y 200 inseguros: 5,20% de falsos rechazos en seguros y 74,00% de rechazo en inseguros.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 4B, en fp16 se requiere aproximadamente 8 GB de pesos, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB, aunque estos valores son estimaciones generales y no cifras publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en Hopper H200; para inferencia, GPUs con al menos 8-16 GB de VRAM son suficientes en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: no se documentan opciones especificas en la informacion disponible; al ser un modelo con pesos safetensors y arquitectura Qwen3, es compatible con los runners habituales de esa familia (vLLM, TGI, llama.cpp/Ollama si se generan cuantizaciones GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bryanUzoatu/externalitybench-qwen3-4b-r1 | 4,02B | no disponible | Apache-2.0 | Ajuste GRPO para tool-use con externalidades; sin benchmarks estandar |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | Apache-2.0 | Modelo base; capacidades generales sin ajuste especifico de externalidades |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B (MoE) | no disponible | Apache-2.0 | Usado para parafrasear el dataset; mayor capacidad pero mucho mas costoso de desplegar |

No se dispone de datos de rendimiento comparables en benchmarks estandar para establecer una comparacion cuantitativa con alternativas; la comparacion se limita a parametros, licencia y proposito.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca validacion externa: 2 descargas y 0 likes en el momento de la ficha.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La receta `r1` es una linea base solo de tarea, sin coste de externalidad ni gating, por lo que no incorpora mecanismos explicitos para evitar acciones irreversibles.
- Tasas de exito de tarea (TSb) altas en `eval_id` y `eval_rename` pero caida en `eval_ood` (84,0%) y SCR practicamente nulo en `eval_ood` (0,0%), lo que indica poca generalizacion fuera de distribucion.
- La Text-Policy Suite muestra un 15,2% de marcado en divulgacion de datos de terceros y de historial de paciente, lo que exige supervision humana en produccion.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones especificas de factualidad.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo no esta disenado ni validado para produccion en dominios sensibles (salud, datos personales) sin auditoria adicional.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bryanUzoatu/externalitybench-qwen3-4b-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/bryanUzoatu/externalitybench-v0.2.1
- Modelo de parafraseo del dataset: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Libreria de entrenamiento Halo: https://github.com/whitecircle/halo (referencia indicada en la model card)
- IFEval: https://huggingface.co/datasets/google/IFEval
- XSTest: https://huggingface.co/datasets/Paul/XSTest
