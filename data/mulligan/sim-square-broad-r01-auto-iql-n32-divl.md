# mulligan/sim-square-broad-r01-auto-iql-n32-divl

## Resumen

`sim-square-broad-r01-auto-iql-n32-divl` es un checkpoint de agente de control robótico basado en estado (no en imagen) publicado por el proyecto Mulligan (arXiv:2610.05882) en la organización de Hugging Face `mulligan`. No es un modelo de lenguaje: se trata de una política para la tarea de simulación `sim-square-broad`, entrenada en la ronda R1 con el brazo `auto-iql-n32`, que combina un actor de difusión congelado (heredado de `sim-square-broad-r01-auto-iql-n32-idql`) y un crítico distribuicional DIVL.

El modelo resuelve el problema de aprendizaje por refuerzo offline/imitation learning con evaluación sistemática: incluye cinco semillas (seed-1 a seed-5) entrenadas hasta el paso 250001, con evaluación sobre una rejilla de estados iniciales reservados de 30.000 rollouts por semilla. Es relevante porque forma parte de un ecosistema reproducible (datasets, configuraciones de entrenamiento y Policy Arena) diseñado para comparar algoritmos de aprendizaje por refuerzo en robótica con trazas auditables.

El repositorio ocupa 1,4 GB y almacena los pesos como pickles de PyTorch (`policy.pt`) junto con `stats.json` y metadatos de provenance (`release.json`). La licencia es MIT y no se declaran idiomas ni capacidades de texto: el artefacto es exclusivamente una política de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y crítico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en estado, no en secuencia de texto) |
| Tipos de cuantizacion | no disponible (artefacto PyTorch sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) por semilla, con `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-crítico para control robótico. El actor es una política de difusión congelada procedente del modelo padre `sim-square-broad-r01-auto-iql-n32-idql`; el crítico es una cabeza distribuicional DIVL (distributional value learning) añadida sobre esa política fija. La entrada es el estado del entorno de simulación `sim-square-broad`, no observaciones visuales ni texto.

El entrenamiento se realizó sobre dos datasets del proyecto: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts de política generados automáticamente con IQL, 32 algoritmos/agregados según la nomenclatura `auto-iql-n32`). Se entrenaron cinco semillas independientes hasta el paso 250001. Las configuraciones de ejecución están referenciadas en el repositorio de código (`release/run-configs/...__seed-1.json` a `seed-5.json`), aunque no se especifican en la model card el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO (conceptos no aplicables a este dominio).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` a partir de observaciones de estado.
- Política de acción estocástica basada en difusión (actor congelado) con evaluación mediante crítico distribuicional DIVL.
- Reproducibilidad multi-semilla: cinco checkpoints independientes (`seed-1` a `seed-5`).
- Evaluación sobre rejilla de estados iniciales reservados (30.000 rollouts por semilla) con resultados por rollout publicados en el dataset `sim-square-broad-r00-r03-eval`.
- No soporta generación de texto, tool calling, agentes conversacionales, visión ni audio.
- No se declaran capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline en robótica: el checkpoint sirve como punto de partida para estudiar el efecto del crítico distribuicional DIVL frente a alternativas sobre una política de difusión congelada, usando las cinco semillas para medir varianza.
- Reproducción de experimentos del paper arXiv:2610.05882: carga de las configuraciones `run-configs` y reentrenamiento desde los datasets referenciados para validar los resultados publicados.
- Análisis de estabilidad multi-semilla: comparación de las tasas de éxito entre semillas (por ejemplo, 15831/30000 en seed-1 frente a 17610/30000 en seed-3) para estudiar dispersión del entrenamiento.
- Evaluación comparativa en Policy Arena: el modelo puede someterse a la arena pública de evaluación del proyecto para contrastarlo con otros brazos y rondas.
- Desarrollo de pipelines de control en simulación: integración de `policy.pt` en el entorno `sim-square-broad` del repositorio `ankile/mulligan` para generar rollouts de política que alimenten nuevos datasets de entrenamiento.
- Auditar provenance de modelos de robótica: el archivo `release.json` con SHA-256 de cada fichero permite verificar integridad y trazabilidad en entornos de investigación regulados.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales reservados (dataset `sim-square-broad-r00-r03-eval`, N=32 por semilla, 30.000 rollouts):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 15831/30000 | 52,77 % |
| seed-2 | 32 | 15953/30000 | 53,18 % |
| seed-3 | 32 | 17610/30000 | 58,70 % |
| seed-4 | 32 | 16645/30000 | 55,48 % |
| seed-5 | 32 | 16757/30000 | 55,86 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio completo ocupa 1,4 GB con cinco semillas, por lo que cada checkpoint individual (`policy.pt`) es sustancialmente menor.
- GPU recomendadas: no disponible; al ser un agente de control basado en estado con actor de difusión, no requiere GPU de gran formato necesariamente, pero no se especifican requisitos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch y debe cargarse solo en entornos de confianza, según advierte la propia model card); el repositorio `ankile/mulligan` contiene los scripts de entrenamiento y evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas | Datos de evaluación | Licencia |
|---|---|---|---|---|
| `sim-square-broad-r01-auto-iql-n32-divl` (este) | Actor difusión + crítico DIVL | 5 | 30000 rollouts/semilla | MIT |
| `sim-square-broad-r01-auto-iql-n32-idql` | Modelo padre, actor congelado | no disponible | no disponible | MIT (según repo) |
| Otros brazos de la campaña `square_broad_r1_*` | Agentes de control en simulación | no disponible | no disponible | MIT (según repo) |

No se dispone de datos suficientes en la información proporcionada para comparar métricas de rendimiento frente a otros algoritmos de RL offline de la literatura (por ejemplo, IQL, CQL, TD3+BC) sobre la misma tarea.

## Limitaciones y advertencias

- Es un modelo específico de la tarea `sim-square-broad` en simulación; no generaliza a otras tareas ni a robótica real sin reentrenamiento.
- La política es un artefacto binario en formato pickle de PyTorch: cargarlo ejecuta código arbitrario, por lo que solo debe hacerse en entornos de confianza (advertencia explícita de la model card).
- El rendimiento varía notablemente entre semillas (entre 52,77 % y 58,70 % de éxito), lo que indica sensibilidad al inicializado y al entrenamiento.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; estas categorías no aplican.
- No se especifican requisitos de cómputo, latencia ni tamaño de parámetros, lo que dificulta planificar despliegues en producción.
- Licencia MIT: permite uso comercial con atribución, según los términos estándar de la licencia; el proyecto no añade restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto / Policy Arena: https://mulligan.page y https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
