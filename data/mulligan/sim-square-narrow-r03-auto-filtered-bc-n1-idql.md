# mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql` es un agente de IA para robótica basado en estado (state-based), desarrollado por el autor `mulligan` en el marco del proyecto Mulligan (arXiv:2610.05882). Implementa un agente IDQL (Implicit Q-Learning con política de difusión) para la tarea simulada `sim-square-narrow`, dentro de la ronda de modelos R3 y el brazo experimental `auto-filtered-bc-n1`, catalogado como celda de campaña `iterative-IL comparator`.

El modelo resuelve el problema de aprender políticas de control robótico a partir de demostraciones y rollouts filtrados automáticamente, combinando un actor de difusión con un crítico escalar IQL. Se publica en cinco carpetas de semilla (seed-1 a seed-5) con checkpoints en formato PyTorch (`policy.pt`) y normalizadores (`stats.json`), lo que permite evaluar la estabilidad del entrenamiento entre semillas.

Su relevancia radica en que forma parte de un benchmark reproducible de aprendizaje por imitación iterativo en robótica simulado, con evaluaciones abiertas sobre una rejilla de estados iniciales held-out (8000 rollouts por semilla) y datasets de entrenamiento y evaluación enlazados en la organización `mulligan` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL), basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores (`stats.json`) |

## Arquitectura y entrenamiento

La arquitectura es un agente IDQL (Implicit Q-Learning con actor de difusión), un método de aprendizaje por imitación offline para robótica. El componente actor es un modelo de difusión que genera acciones condicionadas al estado, mientras que el crítico es un escalar IQL que estima el valor de las acciones, lo que permite filtrar o ponderar datos de calidad sin necesidad de interacción online con el entorno.

El entrenamiento se realizó durante 150001 pasos sobre cuatro datasets de la organización `mulligan`: `sim-square-narrow-c00-teleop-baseline`, `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`, `sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts` y `sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts`. Los datos combinan teleoperación base con rollouts de políticas BC (behavior cloning) filtrados automáticamente. Se entrenaron cinco semillas independientes (seed-1 a seed-5) con configuraciones recogidas en `release/run-configs/`. Los archivos `.pt` son pickles de PyTorch y el repo registra el SHA-256 de cada archivo en `release.json`.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-narrow`.
- Generación de acciones mediante política de difusión condicionada al estado.
- Aprendizaje por imitación offline con filtrado automático de datos de baja calidad vía crítico IQL.
- Evaluación reproducible en rejilla de estados iniciales held-out con métrica de éxito por rollout.
- Disponibilidad de cinco semillas entrenadas para análisis estadístico de robustez.

## Casos de uso

- Investigación en aprendizaje por imitación iterativo: usar los cinco checkpoints para medir la varianza entre semillas en la misma tarea y comparar métodos alternativos (por ejemplo, BC puro frente a IDQL) dentro del benchmark Mulligan.
- Evaluación reproducible de políticas robóticas: cargar `policy.pt` y `stats.json` en el entorno de simulación de Mulligan para reproducir los resultados de la rejilla held-out (8000 rollouts por semilla).
- Desarrollo de pipelines de filtrado de datos: emplear los datasets `c00` a `c03` para entrenar y validar estrategias de filtrado automático con crítico escalar IQL.
- Ablación de componentes arquitectónicos: comparar el brazo `auto-filtered-bc-n1` con otros brazos y rondas del proyecto Mulligan para aislar el efecto del filtrado y del crítico IQL.
- Transferencia a tareas robóticas similares: usar la política como inicialización o referencia en tareas de manipulación simulada con geometría semejante (`square-narrow`).
- Análisis de solapamiento entre datos de teleoperación y rollouts filtrados: cruzar los datasets de entrenamiento con los resultados de evaluación para estudiar la relación entre composición del dataset y tasa de éxito.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales held-out (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 5882 | 73,53 % |
| seed-2 | 8000 | 5687 | 71,09 % |
| seed-3 | 8000 | 5743 | 71,79 % |
| seed-4 | 8000 | 5699 | 71,24 % |
| seed-5 | 8000 | 5891 | 73,64 % |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 1,4 GB y contiene cinco carpetas de semilla con checkpoint y normalizadores, pero no se desglosa el tamaño individual de cada `policy.pt`.
- GPU recomendadas: no disponible; al tratarse de un agente de control basado en estado (no un modelo de lenguaje de gran tamaño), es probable que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` en PyTorch dentro del entorno de simulación del proyecto Mulligan; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica al ser un agente de control, no un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha publicado informacion sobre modelos comparables en la informacion disponible. El propio proyecto Mulligan define una celda de campana `iterative-IL comparator` que sugiere la existencia de brazos comparables (por ejemplo, variantes BC sin filtrado o con otros presupuestos de datos), pero no se aportan sus resultados en esta ficha.

## Limitaciones y advertencias

- Modelo específico para la tarea simulada `sim-square-narrow`; no es un modelo de propósito general ni de lenguaje.
- No se dispone de datos sobre sesgos, robustez fuera de la distribución de simulación o comportamiento en entornos reales.
- Riesgo de sobreajuste a los datasets de entrenamiento: la evaluación se realiza sobre estados iniciales held-out del mismo simulador, no en hardware físico.
- Los archivos `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, tal y como advierte el autor.
- Licencia MIT: permite uso comercial con atribución, pero el modelo no incluye garantías de rendimiento ni soporte.
- La varianza entre semillas es apreciable (71,09 % a 73,64 % de éxito), por lo que conviene reportar resultados agregados de las cinco semillas en lugar de una sola.
- No se documentan requisitos de hardware ni instrucciones de despliegue en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset c00 (teleop baseline): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset c01 (shared policy rollouts): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset c02 (filtered policy rollouts): https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset c03 (filtered policy rollouts): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts
