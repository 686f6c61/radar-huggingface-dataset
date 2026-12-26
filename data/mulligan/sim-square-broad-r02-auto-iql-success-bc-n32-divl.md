# mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl` es un agente de control robótico basado en estado, desarrollado por el proyecto Mulligan (arXiv:2610.05882), que resuelve la tarea simulada `sim-square-broad` dentro de su campaña de entrenamiento. El agente combina un actor de difusión congelado heredado del modelo padre `sim-square-broad-r02-auto-iql-success-bc-n32-idql` con un crítico distribuicional DIVL, siguiendo una receta de tipo IQL (Implicit Q-Learning) con filtrado por éxito y un presupuesto de 32 rollouts automáticos.

El repositorio publica cinco checkpoints independientes (uno por semilla: 1 a 5), todos en el paso de entrenamiento 250001, con un tamaño total de 1,4 GB. Su relevancia radica en que forma parte de una batería comparativa reproducible de agentes de imitación y refuerzo offline para robótica: los resultados se evalúan sobre una rejilla de estados iniciales retenida y se publican junto a los datasets de rollouts, permitiendo auditar el rendimiento por semilla y comparar configuraciones del mismo task.

No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido de un LLM. La información disponible no especifica el número de parámetros del actor ni el tipo de políticas de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente actor-crítico para control robótico: actor de difusión congelado (heredado del modelo padre) más crítico distribuicional DIVL, entrenado con una receta tipo IQL con BC filtrado por éxito |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo basado en estado, no en texto; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`, ficheros `policy.pt` y `stats.json`); pesos en `seed-1` a `seed-5` |

## Arquitectura y entrenamiento

El agente se construye sobre el actor de difusión congelado del modelo `sim-square-broad-r02-auto-iql-success-bc-n32-idql` y añade un crítico distribuicional DIVL que estima la distribución de retornos. La formulación sigue la familia IQL: se reetiquetan las transiciones para suavizar el sesgo de fuera de distribución y se pesa la imitación por comportamiento (BC) con las muestras consideradas exitosas, en este caso con un presupuesto `n32` de policy rollouts por iteración.

Los datos de entrenamiento provienen de tres datasets publicados en la organización `mulligan`: `sim-square-broad-c00-teleop-baseline` (teleoperación base), `sim-square-broad-c01-auto-iql-n32-policy-rollouts` y `sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts`. El modelo se entrenó con cinco semillas (1, 2, 3, 4 y 5) hasta el paso 250001, generando un checkpoint por semilla. No se han publicado en la información disponible datos sobre número total de tokens (no aplica), volumen exacto de transiciones, uso de RLHF/DPO ni innovaciones algorítmicas adicionales más allá del crítico DIVL y el filtrado de éxito.

## Capacidades

- Control robótico de precisión en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Ejecución de políticas de manipulación entrenadas con refuerzo offline (IQL) y comportamiento filtrado por éxito.
- Estimación de retornos mediante crítico DIVL para evaluar acciones candidatas del actor.
- Cinco variantes independientes por semilla que permiten analizar varianza del entrenamiento.
- Reproducibilidad completa: configuración de runs y recetas disponibles en el repositorio de código de Mulligan.
- No soporta tool calling, agentes textuales, generación de código, visión ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento ni capacidades multilingues o multimodales.

## Casos de uso

- Evaluación comparativa de métodos de refuerzo offline: el modelo puede servir como brazo `auto-iql-success-bc-n32` en estudios sobre tareas robóticas simuladas, comparando su tasa de éxito frente a otros brazos con la misma semilla y número de rollouts.
- Benchmarking de políticas de manipulación en `sim-square-broad`: con cinco checkpoints por semilla se puede medir varianza y robustez de la política sobre la rejilla de estados iniciales retenida.
- Transferencia al entorno real mediante destilación o ajuste posterior: la política basada en estado actúa como base para entrenar estrategias que se despliegan en bancos de laboratorio cuando se combina con un estimador de estado.
- Generación de datos sintéticos de rollouts: usar el agente para producir transiciones etiquetadas que alimentan el entrenamiento de nuevos modelos en la campaña de Mulligan.
- Investigación en críticos distribuicionales: el crítico DIVL puede aislarse para estudiar la calibración de estimaciones de retorno en entornos con recompensas escasas.
- Plataforma de evaluación reproducible en CI: integrar la evaluación sobre la rejilla `sim-square-broad-r00-r03-eval` en un pipeline de CI para detectar regresiones al cambiar recetas de entrenamiento.

## Benchmarks y rendimiento

La model card publica resultados de evaluación sobre la rejilla de estados iniciales retenida `sim-square-broad-r00-r03-eval`, con 30.000 episodios por semilla y 32 rollouts por estado inicial:

| Dataset | Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 15804/30000 | 52,68 % |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 15953/30000 | 53,18 % |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 15611/30000 | 52,04 % |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 16060/30000 | 53,53 % |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 15123/30000 | 50,41 % |

El rango de tasas de éxito del brazo se sitúa entre el 50,41 % y el 53,53 %, con una media aproximada del 52,37 %. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras métricas estándar de modelos de lenguaje, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 1,4 GB, lo que sugiere huellas de memoria del orden de gigabytes, pero no se especifica.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no se puede confirmar, aunque por el tamaño del repositorio (1,4 GB) es plausible que el agente se ejecute en GPU de consumo y probablemente en CPU, sin datos concretos que lo confirmen.
- Opciones de despliegue: no se indican servidores específicos; los ficheros `policy.pt` y `stats.json` son pickles de PyTorch que requieren cargarse en un entorno de confianza con el código de Mulligan.
- Latencia y throughput estimados: no disponibles.
- Nota: los `.pt` son pickles; solo deben cargarse desde fuentes fiables, y el repositorio incluye `release.json` con SHA-256 de cada fichero.

## Comparativa con modelos similares

| Modelo | Tarea | Rondas | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl | sim-square-broad | R2 | no disponible | no aplica | MIT | Hugging Face |
| mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql | sim-square-broad | R2 | no disponible | no aplica | no disponible en la información | Hugging Face (modelo padre del actor) |
| Otros brazos de la campaña Mulligan (IQL, BC, DIVL) | sim-square-broad | R0-R3 | no disponible | no aplica | MIT | Hugging Face (organización `mulligan`) |

La información disponible no permite una comparación cuantitativa con modelos de terceros. El único punto de referencia directo es el modelo padre, del que este agente hereda el actor congelado y al que añade un crítico DIVL.

## Limitaciones y advertencias

- El modelo es específico de una única tarea (`sim-square-broad`) y un único dominio de simulación; no es generalizable sin reentrenamiento.
- No es un modelo de lenguaje: no se le pueden aplicar expectativas de generación de texto, razonamiento simbólico ni soporte multilingue.
- La información publicada no indica sesgos, pero sí una varianza de éxito del 3 % entre semillas, relevante para producción.
- Riesgo de alucinación no aplica; el riesgo principal es degradación de la política fuera de la distribución de estados de entrenamiento.
- Licencia MIT: permitida la reutilización comercial conforme al texto de la licencia, pero las dependencias y el código de Mulligan deben respetar sus propias licencias.
- Los pesos `.pt` son pickles de PyTorch; carga solo en entornos de confianza y verificación mediante SHA-256 (`release.json`).
- El entrenamiento y la evaluación dependen de la rejilla de estados iniciales `sim-square-broad-r00-r03-eval`; cambios en el simulador o en esa rejilla invalidan la comparación.
- No hay información sobre latencia, requisitos de GPU ni cuantización, lo que dificulta planificar despliegues en entornos de producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql
- Repositorio de código: https://github.com/ankile/mulligan
- Artículo: https://arxiv.org/abs/2610.05882
- Página del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Datasets de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline, https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
