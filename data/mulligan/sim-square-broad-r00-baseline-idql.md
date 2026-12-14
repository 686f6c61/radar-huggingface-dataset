# mulligan/sim-square-broad-r00-baseline-idql

## Resumen

`mulligan/sim-square-broad-r00-baseline-idql` es un agente de control robótico basado en IDQL (Implicit Q-Learning con actor de difusión) publicado por el proyecto Mulligan. No es un modelo de lenguaje: es un checkpoint de política (policy) entrenado para la tarea de simulación `sim-square-broad`, con un actor de difusión y un crítico IQL escalar. Se distribuye como un repositorio de 1,4 GB con cinco semillas de entrenamiento (`seed-1` a `seed-5`), cada una con su checkpoint `policy.pt` y sus normalizadores `stats.json`.

El modelo resuelve el problema de aprender una política de control a partir de datos de teleoperación (`sim-square-broad-c00-teleop-baseline`) mediante offline RL: IDQL combina un crítico IQL para estimar valores Q fuera de la distribución de datos con un actor de difusión que modela la distribución de acciones. Es relevante como línea base reproducible (arm `baseline`, ronda R0) dentro de la campaña de evaluación de Mulligan, con resultados de éxito publicados sobre una rejilla de estados iniciales held-out.

La ficha se limita a los datos disponibles en la model card y en el repositorio de Hugging Face; no hay información sobre arquitectura interna detallada, número de parámetros ni requisitos de cómputo más allá del tamaño del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` para normalizadores |
| Tarea | `sim-square-broad` |
| Ronda / brazo | R0 / baseline |
| Celda de campaña | `square_broad_r0_baseline_uniform` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente es un IDQL (*Implicit Q-Learning with Diffusion policies*): un actor de difusión que genera acciones y un crítico IQL escalar que estima valores Q sin requerir acciones fuera de la distribución del dataset. El checkpoint se guarda como `policy.pt` (pickle de PyTorch) junto con `stats.json`, que contiene los normalizadores de observaciones y acciones. No se detallan en la información disponible el número de capas, dimensión de las representaciones, pasos de difusión ni hiperparámetros del crítico.

El entrenamiento se realizó sobre el dataset `mulligan/sim-square-broad-c00-teleop-baseline` (datos de teleoperación) hasta el paso 250001, con cinco semillas independientes y una configuración de ejecución por semilla (`release/run-configs/sim-square-broad-r00-baseline-idql__seed-N.json`). Las recetas de entrenamiento están en el repositorio de código de Mulligan y permiten reentrenar cada checkpoint. No se indica en la model card si hubo fases adicionales de ajuste, aumento de datos o selección de checkpoint.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`: genera acciones a partir de observaciones de estado (política *state-based*).
- Aprendizaje por refuerzo offline: la política se entrena únicamente con datos de teleoperación, sin interacción online durante el entrenamiento.
- Evaluación reproducible: cinco semillas con checkpoints separados permiten medir varianza entre ejecuciones.
- Integración con el ecosistema Mulligan: los checkpoints están referenciados por datasets de rollouts automáticos (`sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` y `sim-square-broad-c01-auto-iql-n32-policy-rollouts`).
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes conversacionales ni multilingüismo: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Línea base de referencia en experimentos de offline RL: el brazo `baseline` de la ronda R0 sirve para comparar variantes posteriores (por ejemplo, las celdas `c01-auto-bc` y `c01-auto-iql`) sobre la misma tarea y el mismo dataset de teleoperación.
- Evaluación de políticas en rejilla de estados iniciales held-out: los checkpoints se evalúan con 30000 rollouts por semilla y configuración (N=1 y N=32), lo que permite medir tasas de éxito con alta precisión estadística.
- Reproducción de resultados: las configuraciones de ejecución y las recetas del repositorio de Mulligan permiten reentrenar cada semilla y verificar los números publicados.
- Investigación en métodos de difusión para control: el actor de difusión con crítico IQL es un punto de partida para estudiar estabilidad de entrenamiento y sensibilidad a semillas en tareas de manipulación simulada.
- Generación de datos de rollouts para entrenamiento posterior: los checkpoints están referenciados por datasets de rollouts automáticos que alimentan campañas de aprendizaje por imitación o RL iterativo.
- Auditoría de reproducibilidad: los hashes SHA-256 de todos los ficheros están en `release.json`, lo que facilita verificar la integridad de los artefactos en pipelines de evaluación.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla held-out de estados iniciales (dataset `sim-square-broad-r00-r03-eval`, 30000 rollouts por fila):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 1 | 15028/30000 | 50,09 % |
| seed-1 | 32 | 14654/30000 | 48,85 % |
| seed-2 | 1 | 16092/30000 | 53,64 % |
| seed-2 | 32 | 15550/30000 | 51,83 % |
| seed-3 | 1 | 14688/30000 | 48,96 % |
| seed-3 | 32 | 14125/30000 | 47,08 % |
| seed-4 | 1 | 15457/30000 | 51,52 % |
| seed-4 | 32 | 14637/30000 | 48,79 % |
| seed-5 | 1 | 15073/30000 | 50,24 % |
| seed-5 | 32 | 14676/30000 | 48,92 % |

La tasa de éxito media ronda el 50 % en todos los casos, con una dispersión entre semillas de aproximadamente 4,7 puntos porcentuales (48,96 % a 53,64 % en N=1). No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB e incluye cinco semillas; el tamaño de un único `policy.pt` no se detalla, pero al ser una política de control de estado (no un modelo de lenguaje) es previsible que sea manejable en GPU de consumo, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` es un pickle de PyTorch, debe cargarse solo en entornos de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Dentro de la propia campaña de Mulligan existen variantes relacionadas que podrían servir de comparación cualitativa, pero no se incluyen sus métricas en esta ficha:

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sim-square-broad-r00-baseline-idql` (este) | IDQL (actor de difusión + crítico IQL) | `sim-square-broad` | MIT | Hugging Face |
| `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` | Dataset de rollouts (BC) | `sim-square-broad` | no disponible | Hugging Face |
| `sim-square-broad-c01-auto-iql-n32-policy-rollouts` | Dataset de rollouts (IQL) | `sim-square-broad` | no disponible | Hugging Face |

No se identifican modelos comparables externos con datos verificables en la información disponible.

## Limitaciones y advertencias

- Es una política de control específica para la tarea `sim-square-broad` en simulación; no es transferible sin reentrenamiento a otras tareas ni a un robot físico.
- La tasa de éxito es de aproximadamente el 50 %, insuficiente para despliegue en producción sin mejoras adicionales.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- No hay información sobre sesgos, distribución de estados de entrenamiento ni cobertura fuera de la distribución del dataset de teleoperación.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datasets asociados.
- No se detallan los hiperparámetros ni la arquitectura interna, lo que dificulta la reproducibilidad completa sin acceso al repositorio de código de Mulligan.
- Los resultados de evaluación corresponden a una rejilla held-out concreta; el rendimiento en otros entornos o configuraciones de simulación no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
