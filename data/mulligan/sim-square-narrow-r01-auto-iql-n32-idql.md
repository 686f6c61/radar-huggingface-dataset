# mulligan/sim-square-narrow-r01-auto-iql-n32-idql

## Resumen

`mulligan/sim-square-narrow-r01-auto-iql-n32-idql` es un agente de control robótico basado en IDQL (Implicit Q-Learning con actor de difusión) entrenado para la tarea de simulación `sim-square-narrow`. Lo publica la organización Mulligan dentro de su campaña de experimentos de aprendizaje por refuerzo offline, y forma parte de la ronda R1 del brazo `auto-iql-n32`. No es un modelo de lenguaje: es un checkpoint de política (policy) que mapea observaciones de estado a acciones, con un crítico escalar IQL y un actor de difusión.

El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001, junto con ficheros `stats.json` de normalización. El tamaño total del repo es de 1,4 GB. La relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea concreta de manipulación simulada, con evaluaciones publicadas sobre una rejilla de estados iniciales held-out.

La licencia es MIT y el pipeline declarado en Hugging Face es `robotics`. No hay información sobre idiomas ni sobre arquitectura de lenguaje, ya que el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de política estado-acción, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores `stats.json`; SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que genera acciones y un crítico escalar entrenado con Implicit Q-Learning para evitar consultar acciones fuera del conjunto de datos. El checkpoint se distribuye como `policy.pt` (pickle de PyTorch) acompañado de `stats.json` con los normalizadores de observaciones y acciones. No se detallan en la información disponible el número de capas, dimensiones ocultas ni pasos de difusión del actor.

El entrenamiento se realizó durante 150001 pasos sobre dos datasets: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts de una política IQL previa). Se publican cinco semillas (1 a 5), cada una en su propia carpeta, con configuraciones de ejecución referenciadas en `release/run-configs/`. No se indica el número total de transiciones ni la composición exacta de los datasets en la información proporcionada.

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-narrow`: produce acciones a partir de observaciones de estado.
- Política de difusión con crítico IQL para selección de acciones fuera de distribución.
- Reproducibilidad multi-semilla: cinco checkpoints independientes entrenados con la misma receta.
- Evaluación sobre rejilla de estados iniciales held-out con resultados por rollout publicados en dataset aparte.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de algoritmos de RL offline: el checkpoint sirve como referencia reproducible para comparar IDQL frente a otras políticas en la tarea `sim-square-narrow`, usando la rejilla de evaluación held-out publicada.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas permiten reentrenar cada semilla y verificar los resultados reportados.
- Estudio de varianza entre semillas: los cinco checkpoints permiten analizar la dispersión de éxito (entre 5501/8000 y 6135/8000) bajo la misma receta.
- Generación de datos de política: los rollouts de esta política pueden alimentar datasets posteriores, como indica la referencia desde `sim-square-narrow-c02-auto-iql-n32-policy-rollouts`.
- Investigación en manipulación simulada: análisis de fallos por estado inicial usando los resultados por rollout del dataset de evaluación.
- Línea base para métodos de selección de acciones: el crítico IQL y el actor de difusión permiten estudiar el efecto del filtrado de acciones en tareas estrechas (`narrow`).

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales held-out (dataset `sim-square-narrow-r00-r03-eval`, N=32 por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6086/8000 | 76,1 % |
| seed-2 | 32 | 5794/8000 | 72,4 % |
| seed-3 | 32 | 5501/8000 | 68,8 % |
| seed-4 | 32 | 6097/8000 | 76,2 % |
| seed-5 | 32 | 6135/8000 | 76,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 1,4 GB en total para cinco checkpoints, por lo que cada checkpoint individual es previsiblemente pequeño, pero no se detalla el tamaño por fichero.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes IDQL para `sim-square-narrow` u otras tareas de Mulligan). El propio ecosistema Mulligan publica otras rondas y brazos (por ejemplo, `auto-iql-n32` en rondas R0/R3 y datasets `c00`, `c01`, `c02`), pero no se aportan sus métricas para comparar.

## Limitaciones y advertencias

- Es un modelo de política específico para la tarea `sim-square-narrow`; no generaliza a otras tareas ni a otros entornos sin reentrenamiento.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, según advierte la propia model card.
- La varianza entre semillas es apreciable (68,8 % a 76,7 % de éxito), lo que debe tenerse en cuenta al seleccionar un checkpoint.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El número de descargas y likes es 0 en el momento de la consulta; se trata de un artefacto de investigación sin adopción demostrada.
- No se dispone de detalles de arquitectura (capas, dimensiones, pasos de difusión) ni de requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-idql
- Organización Mulligan: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento (rollouts IQL): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset referenciado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts

Nota: los resultados de búsqueda web devueltos corresponden a términos homónimos sin relación con el modelo (Mulligan en juegos, golf, terapia manual y televisión), por lo que no se incluyen como enlaces relevantes.
