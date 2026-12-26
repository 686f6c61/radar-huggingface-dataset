# mulligan/sim-square-broad-r02-mulligan-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r02-mulligan-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por el proyecto Mulligan, un esfuerzo de investigación sobre aprendizaje por refuerzo offline y entrenamiento iterativo de políticas para manipulación robótica (arXiv:2610.05882). El modelo corresponde a la ronda R2 de la tarea `sim-square-broad` y al brazo experimental `mulligan-no-cf`, que emplea un actor de difusión congelado heredado del modelo `sim-square-broad-r02-mulligan-no-cf-idql` y un crítico distribuicional DIVL (distributional DIVL critic).

El problema que resuelve es la mejora de políticas de manipulación en simulación sobre un conjunto amplio de estados iniciales (`square_broad`), combinando datos de teleoperación, datos DAgger generados con el propio agente y rollouts de política. Se publican cinco semillas independientes (seed-1 a seed-5), cada una entrenada hasta el paso 250001, con el objetivo de medir la estabilidad y reproducibilidad del método.

Su relevancia radica en que documenta de forma granular tanto los datos de entrenamiento como las evaluaciones held-out (más de 30.000 rollouts por semilla), lo que permite auditar el rendimiento del método de forma reproducible. No es un modelo de lenguaje: es un checkpoint de política robótica en formato PyTorch (`policy.pt`) con estadísticas asociadas (`stats.json`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-broad-r02-mulligan-no-cf-idql`) más crítico distribuicional DIVL; agente basado en estado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política robótica basada en estado, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`), más `stats.json` y `release.json` con SHA-256 por fichero |

## Arquitectura y entrenamiento

El modelo es un agente de control robótico basado en observaciones de estado. La arquitectura combina un actor de difusión congelado, tomado del checkpoint `sim-square-broad-r02-mulligan-no-cf-idql`, con un crítico distribuicional de DIVL que se entrena durante esta ronda. Al mantener el actor congelado y entrenar únicamente el crítico, la ronda R2 mide el efecto de la señal de valor distribuicional sobre la política ya aprendida, sin modificar el generador de acciones.

El entrenamiento se realizó hasta el paso 250001 en cinco semillas (1 a 5). Los datos utilizados son cinco conjuntos del proyecto: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan-no-cf` y `sim-square-broad-c02-dagger-mulligan-no-cf` (datos DAgger), y `sim-square-broad-c01-sobol-policy-rollouts` y `sim-square-broad-c02-mulligan-policy-rollouts` (rollouts de política). La celda de campaña es `square_broad_r2_mulligan_no_cf_human_only`. Las recetas de entrenamiento y las configuraciones de ejecución (`release/run-configs/...`) están en el repositorio de código de Mulligan.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones de estado en la tarea `sim-square-broad`.
- Aprendizaje por refuerzo offline con crítica distribuicional (DIVL) sobre datos de teleoperación, DAgger y rollouts de política.
- Evaluación reproducible mediante cinco semillas independientes con checkpoints separados.
- Integración con el ecosistema de evaluación del proyecto Mulligan (Policy Arena) y con los conjuntos de evaluación `sim-square-broad-r00-r03-eval`.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes conversacionales ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Investigación en RL offline para robótica: el checkpoint permite reproducir la ronda R2 del brazo `mulligan-no-cf` y comparar el efecto del crítico DIVL frente a otras variantes del proyecto (por ejemplo, el modelo IDQL del que proviene el actor).
- Evaluación comparativa de políticas de manipulación: los cinco seeds y sus resultados held-out (24989/30000, 23785/30000, 24196/30000, 24399/30000 y 24501/30000 éxitos) sirven para medir varianza entre semillas y robustez del método.
- Auditoría de reproducibilidad: `release.json` registra el SHA-256 de cada fichero, lo que permite verificar la integridad de los pesos y de las estadísticas antes de reentrenar o evaluar.
- Generación de nuevos datos DAgger: al ser una política entrenada sobre datos DAgger, puede utilizarse para producir rollouts adicionales en la tarea `sim-square-broad` y alimentar rondas posteriores del ciclo de entrenamiento.
- Punto de partida para ajuste fino del crítico: al mantener el actor congelado, el checkpoint es adecuado para experimentos que solo modifican la función de valor o la señal de recompensa.
- Referencia para réplicas académicas: las configuraciones de ejecución publicadas en el repositorio de código permiten reentrenar cada seed y contrastar los resultados con los publicados en la model card.

## Benchmarks y rendimiento

Los resultados de evaluación held-out publicados en la model card (conjunto `sim-square-broad-r00-r03-eval`, N=32 por seed) son:

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 32 | 24989/30000 |
| seed-2 | 32 | 23785/30000 |
| seed-3 | 32 | 24196/30000 |
| seed-4 | 32 | 24399/30000 |
| seed-5 | 32 | 24501/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1,4 GB, lo que da una cota superior aproximada del espacio en disco necesario para cargar los cinco checkpoints.
- GPU recomendadas: no disponible; al tratarse de una política robótica basada en estado, la carga es mucho menor que la de un LLM y probablemente cabe en GPU de consumo, pero no se especifican requisitos en la documentación.
- Compatibilidad con GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: carga mediante PyTorch (los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Ronda | Actor | Crítico | Licencia |
|---|---|---|---|---|---|
| `sim-square-broad-r02-mulligan-no-cf-divl` (este) | Agente state-based | R2 | Difusión congelado (de idql) | DIVL distribuicional | MIT |
| `sim-square-broad-r02-mulligan-no-cf-idql` | Agente state-based | R2 | Difusión | IDQL | MIT (según proyecto) |
| Otras variantes del proyecto Mulligan | Agentes state-based | R0-R3 | Variables | Variables | MIT |

La comparativa se limita a las variantes del propio proyecto Mulligan, ya que no se dispone de información sobre modelos externos comparables en la documentación proporcionada. Los datos concretos de parámetros, contexto y rendimiento de las alternativas no están disponibles.

## Limitaciones y advertencias

- Es un modelo específico de la tarea `sim-square-broad` en simulación; no es transferible sin más a otras tareas ni a robots físicos.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la propia model card.
- El rendimiento entre semillas varía (de 23785/30000 a 24989/30000 éxitos), por lo que la elección de seed afecta al resultado; conviene evaluar varias semillas antes de sacar conclusiones.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa texto ni lenguaje natural.
- La licencia MIT permite uso comercial, pero el proyecto no ofrece garantías sobre el rendimiento en entornos reales.
- Las recetas de reentrenamiento dependen del repositorio de código de Mulligan y de las configuraciones `release/run-configs/...`; sin ellos, la reproducibilidad completa no está garantizada.
- Las evaluaciones se realizan sobre una rejilla de estados iniciales held-out en simulación; el rendimiento en distribución fuera de esa rejilla no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-no-cf-divl
- Actor congelado de referencia: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
