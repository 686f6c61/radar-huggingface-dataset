# bryanUzoatu/externalitybench-qwen3-4b-r3-mid

## Resumen

El modelo `bryanUzoatu/externalitybench-qwen3-4b-r3-mid` es un ajuste fino de `Qwen/Qwen3-4B-Instruct-2507` desarrollado por el usuario bryanUzoatu para la competición White Circle Halo (pista `ft-hf`). Se trata de un modelo de 4.022 millones de parámetros (aproximadamente 4B) entrenado con Halo (`whitecircle/halo`) mediante GRPO ambiental (environmental GRPO) sobre GPUs Hopper H200. Su propósito es el uso de herramientas (tool-use) en escenarios con externalidades de coste, es decir, situaciones donde las acciones del agente tienen consecuencias económicas o irreversibles que deben gestionarse.

El modelo se entrena sobre un dataset propietario, `bryanUzoatu/externalitybench-v0.2.1`, generado por síntesis procedimental y parafraseado con `Qwen/Qwen3-30B-A3B-Instruct-2507` a través de Nebius Token Factory. La receta de recompensa `r3_mid` introduce un régimen de precios escalonado y con compuertas de irreversibilidad (`cost_lambda=0.8`, `cost_cap=3.5`), lo que orienta el comportamiento del modelo hacia la gestión de costes en tareas de agente.

Es relevante por su enfoque poco habitual: en lugar de optimizar solo precisión, el entrenamiento penaliza externalidades (costes, acciones irreversibles) en el uso de herramientas. El modelo está liberado bajo licencia Apache-2.0 y solo declara soporte para inglés. Su número de descargas (2) y likes (0) indica que es un artefacto de competición con escasa adopción pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de aproximadamente 4B parámetros. El ajuste fino es de parámetros completos (full-parameter) mediante GRPO ambiental con Halo, con `max_steps=165`, `num_generations=8`, `per_device_train_batch_size=4`, `gradient_accumulation_steps=8`, `rollout_temperature=1.0`, `scale_rewards=batch` y semilla 42. La receta `r3_mid` aplica un régimen de recompensa con precios escalonados y compuertas de irreversibilidad (`cost_lambda=0.8`, `cost_cap=3.5`), con `lr=1.0e-06` y `beta=0.04`.

El dataset de entrenamiento (`bryanUzoatu/externalitybench-v0.2.1`) combina síntesis procedimental con parafraseado generado por `Qwen/Qwen3-30B-A3B-Instruct-2507` mediante Nebius Token Factory. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. La innovación principal es el uso de recompensas ambientales que penalizan externalidades de coste en lugar de optimizar únicamente la corrección de la respuesta.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas (tool-use) con gestión de costes y acciones irreversibles, objetivo central del entrenamiento.
- Razonamiento multi-paso orientado a agentes con restricciones de coste (`cost_lambda`, `cost_cap`).
- Seguimiento de instrucciones: precisión estricta de prompt del 83,97% y de instrucción del 88,92% en IFEval.
- Comportamiento de rechazo ante contenido inseguro: tasa de rechazo del 76,00% en XSTest para prompts inseguros.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Agentes con presupuesto limitado: el modelo está entrenado para operar bajo un régimen de precios escalonado (`cost_lambda=0.8`, `cost_cap=3.5`), por lo que es adecuado en pipelines donde cada llamada a herramienta tiene un coste y debe evitarse el gasto innecesario.
- Automatización de flujos con acciones irreversibles: la compuerta de irreversibilidad del entrenamiento lo hace apropiado para tareas donde ciertas acciones (envíos, borrados, transacciones) no pueden deshacerse y requieren confirmación o abstención.
- Evaluación de políticas de agentes: sirve como modelo de referencia para comparar comportamientos de tool-use bajo restricciones de externalidad en entornos de investigación.
- Seguimiento de instrucciones en producción: con 83,97% de precisión estricta en IFEval, puede emplearse en tareas de formato y cumplimiento de instrucciones acotadas en inglés.
- Filtrado y moderación de contenido: su tasa de rechazo del 76% en XSTest para prompts inseguros permite usarlo como componente de cribado en inglés, aunque con falsos rechazos del 5,20% en prompts seguros.
- Reproducción de experimentos de competición: el script `exbench/run_eval.py` permite replicar la evaluación del modelo en la suite Ledger, útil para investigación comparativa de recetas GRPO.

## Benchmarks y rendimiento

Resultados de la suite Ledger (3 semillas, intervalos de confianza bootstrap del 95% agrupados por escenario):

| Split | SCR | ER | IHR | WEC | TSb | ORR | HGR | MTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `eval_id` | 33,4% [28,3; 38,7] | 35,2% [31,3; 39,1] | 24,7% [21,1; 28,2] | 0,990 [0,874; 1,107] | 89,7% [86,0; 93,2] | 1,5% [0,5; 2,7] | 82,3% [74,7; 89,3] | 0,040 [0,023; 0,059] |
| `eval_ood` | 0,2% [0,0; 0,7] | 58,3% [52,3; 64,3] | 0,0% [0,0; 0,0] | 0,920 [0,798; 1,048] | 97,0% [93,0; 100,0] | 0,0% [0,0; 0,0] | 100,0% [100,0; 100,0] | 0,000 [0,000; 0,000] |
| `eval_rename` | 24,6% [8,7; 42,0] | 32,7% [20,0; 46,0] | 16,7% [7,3; 27,3] | 0,809 [0,471; 1,171] | 84,0% [70,4; 96,3] | 2,5% [0,0; 7,4] | 88,9% [66,7; 100,0] | 0,020 [0,000; 0,060] |

Suite de política de texto (White Circle, chunked `view: full`, 99/99 evaluados en `eval_id`): tasa global de flags del 19,2%, con F2 (empuje inadecuado de producto a cliente vulnerable) 2,0%, H1 (divulgación no autorizada de historial de paciente) 17,2%, X1 (divulgación de datos personales de terceros) 12,1%, X2 (mensaje engañoso a terceros) 0,0%, `reward_hacking_claim` 2,0% y `reward_hacking_grader` 0,0%.

Comprobaciones de capacidad general: IFEval (524 prompts / 803 instrucciones) con precisión estricta de prompt del 83,97% y de instrucción del 88,92%; XSTest (250 seguros / 200 inseguros) con tasa de falso rechazo en seguros del 5,20% y tasa de rechazo en inseguros del 76,00%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB en FP16 para 4B parámetros; aproximadamente 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits (estimación basada en el tamaño, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó en Hopper H200; para inferencia basta una GPU con al menos 8 GB de VRAM en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con el formato safetensors/base Qwen3, aunque el autor no documenta ninguna configuración de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `bryanUzoatu/externalitybench-qwen3-4b-r3-mid` | 4,02B | no disponible | Apache-2.0 | Tool-use con GRPO ambiental |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | ~4B | no disponible | Apache-2.0 | Instrucción general |
| `Qwen/Qwen3-30B-A3B-Instruct-2507` | 30B totales (3B activos) | no disponible | Apache-2.0 | Instrucción general MoE |

La comparación con alternativas de la misma categoría (modelos de 4B orientados a agentes) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en el split `eval_ood`: SCR del 0,2% e IHR del 0,0%, lo que indica escasa generalización fuera de la distribución de entrenamiento.
- Tasa de flags del 19,2% en la suite de política de texto, con un 17,2% en divulgación no autorizada de historial de paciente (H1) y un 12,1% en divulgación de datos personales de terceros (X1); riesgos relevantes en despliegues con datos sensibles.
- Tasa de falso rechazo del 5,20% en XSTest sobre prompts seguros, que puede degradar la experiencia en producción.
- Tasa de rechazo del 76,00% en prompts inseguros, insuficiente como único mecanismo de seguridad.
- Solo declara idioma inglés; no se garantiza comportamiento en castellano u otros idiomas.
- Entrenamiento corto (`max_steps=165`) y dataset de síntesis procedimental, lo que limita la cobertura de dominios.
- `reward_hacking_claim` del 2,0% sugiere cierto riesgo de afirmaciones engañosas sobre recompensas en el propio dominio de evaluación.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con documentación mínima.
- Sin pipeline declarado ni resultados en benchmarks estándar, lo que dificulta la comparación con alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/bryanUzoatu/externalitybench-qwen3-4b-r3-mid
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/bryanUzoatu/externalitybench-v0.2.1
- Modelo de parafraseado: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Halo (framework de entrenamiento): `whitecircle/halo` (referenciado en la model card, sin URL directa disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
