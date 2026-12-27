# mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl

## Resumen

`mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl` es un agente basado en estado para la tarea robótica simulada `sim-square-narrow`, publicado por el proyecto Mulligan (arXiv:2610.05882, repositorio `ankile/mulligan`). No es un modelo de lenguaje: es una política de control entrenada mediante aprendizaje por refuerzo offline con un actor de difusión congelado heredado del checkpoint `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql` y un crítico DIVL (distributional implicit Q-learning / distribución de valores) entrenado en esta ronda.

El checkpoint corresponde a la ronda R3, brazo `mulligan-no-c03-rollouts`, dentro de la celda de campaña `square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts`. Incluye cinco semillas (seed-1 a seed-5), cada una en su propia carpeta, con ficheros `policy.pt` y `stats.json` en un repositorio de 1,4 GB. El paso de entrenamiento registrado es 150001.

Su relevancia es metodológica: forma parte de una matriz experimental que compara variantes de entrenamiento (DAgger, rollouts de política, corrección humana, críticos distribucionales) sobre la misma tarea y actor congelado, con evaluaciones públicas en Policy Arena y datasets de evaluación asociados. Las métricas de éxito en la rejilla de estados iniciales reservada se sitúan entre el 95,65 % y el 98,01 % según la semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y critico DIVL (aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible (checkpoints en `policy.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json` por semilla |

## Arquitectura y entrenamiento

El modelo combina un actor de difusión congelado, procedente del checkpoint `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql`, con un crítico DIVL entrenado en esta ronda. El agente consume observaciones de estado del entorno simulado `sim-square-narrow` y produce acciones de control; no hay componente de visión ni de lenguaje en la información disponible. La innovación destacable es el uso de un crítico distribucional (DIVL) sobre un actor congelado, en lugar de actualizar conjuntamente actor y crítico.

El entrenamiento utiliza seis datasets del proyecto Mulligan: `sim-square-narrow-c00-teleop-sobol` (teleoperación con planificación Sobol), `sim-square-narrow-c01-dagger-mulligan`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan`, `sim-square-narrow-c02-mulligan-policy-rollouts` y `sim-square-narrow-c03-dagger-mulligan`. El brazo `no-c03-rollouts` excluye explícitamente los rollouts de la celda c03. Se publican cinco semillas (1 a 5), entrenadas hasta el paso 150001, con configuraciones de ejecución en `release/run-configs/` del repositorio de código. No se dispone del número de tokens ni de la composición detallada de los datasets.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Política determinista o estocástica según el muestreo del actor de difusión (no se detalla en la información disponible).
- Evaluación reproducible por semilla sobre una rejilla de estados iniciales reservada (N=32 por semilla, 8000 rollouts por semilla).
- Integración con el ecosistema Mulligan: configuraciones de ejecución, recetas de reentrenamiento y registro de hashes SHA-256 en `release.json`.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modalidades de visión o audio.

## Casos de uso

- Benchmarking de algoritmos de RL offline: el checkpoint sirve como referencia fija del brazo `no-c03-rollouts` para comparar críticos DIVL frente a IDQL u otras variantes sobre el mismo actor congelado.
- Reproducción de experimentos: las cinco semillas permiten estimar la varianza del método y validar resultados del artículo arXiv:2610.05882 con las recetas del repositorio.
- Estudio de la contribución de los datos DAgger: al excluir los rollouts de c03, permite aislar el efecto de esa fuente de datos en el rendimiento final.
- Evaluación comparativa en Policy Arena: los checkpoints se pueden someter a la rejilla de evaluación pública para contrastar con otros brazos de la campaña.
- Investigación en control con actores de difusión: útil para analizar cómo un crítico distribucional mejora la selección de acciones sin reentrenar el actor.
- Desarrollo de tuberías de evaluación robótica: los datasets de evaluación asociados (`sim-square-narrow-r00-r03-eval`) permiten montar pipelines de métricas de éxito por rollout y semilla.
- Línea base para transferencia o ajuste fino en tareas de manipulación similares en simulación.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`, N=32 por semilla, 8000 rollouts por semilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7724/8000 | 96,55 % |
| seed-2 | 32 | 7680/8000 | 96,00 % |
| seed-3 | 32 | 7652/8000 | 95,65 % |
| seed-4 | 32 | 7841/8000 | 98,01 % |
| seed-5 | 32 | 7699/8000 | 96,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible. El agente opera sobre observaciones de estado de un simulador, por lo que el cuello de botella habitual es la simulación física, no la inferencia de la red.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifica el tamaño por checkpoint ni los requisitos del simulador.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La evaluación reporta 8000 rollouts por semilla, pero sin tiempos asociados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r03-mulligan-repair-no-r3roll-divl` (este) | Agente RL offline, actor de difusion + critico DIVL | no disponible | no aplica | 95,65-98,01 % de exito en eval R00-R03 | MIT | Hugging Face |
| `sim-square-narrow-r03-mulligan-no-c03-rollouts-idql` | Agente RL offline con critico IDQL (origen del actor congelado) | no disponible | no aplica | no disponible en esta ficha | MIT (presumible, mismo proyecto) | Hugging Face |
| Otros brazos R3 de la campana Mulligan | Variantes de datos y criticos sobre el mismo actor | no disponible | no aplica | no disponible en esta ficha | MIT (presumible) | Hugging Face / Policy Arena |

La comparación se limita a los brazos del propio proyecto Mulligan; no se dispone de información sobre modelos comparables externos para la tarea `sim-square-narrow`.

## Limitaciones y advertencias

- Especialización estrecha: el agente solo está entrenado para la tarea `sim-square-narrow` en simulación; no generaliza a otras tareas ni a entornos reales sin validación adicional.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, matemáticas, visión, tool calling ni multilingüismo.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- El brazo excluye los rollouts de c03 (`no-c03-rollouts`), lo que condiciona su rendimiento frente a otras variantes de la campaña.
- El actor está congelado y procede de otro checkpoint (`...-no-c03-rollouts-idql`); cambios en el crítico no modifican la política base más allá de la selección de acciones.
- No se documentan sesgos, tasas de alucinación ni límites de contexto porque no aplican a este tipo de modelo.
- Licencia MIT: permite uso comercial y modificación con atribución y aviso de licencia; no obstante, la idoneidad para producción robótica real no está evaluada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación sin validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-divl
- Articulo: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Checkpoint del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-c03-rollouts-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
