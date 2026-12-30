# mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql

## Resumen

`sim-square-narrow-r01-auto-plain-il-n1-idql` es un agente de aprendizaje por imitación (IL) para robótica basado en IDQL (Implicit Q-Learning con actor de difusión), publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de control entrenada para la tarea simulada `sim-square-narrow`, que se distribuye como checkpoint de PyTorch (`policy.pt`) junto con normalizadores (`stats.json`).

El modelo combina un actor de difusión con un crítico IQL escalar, una formulación habitual para políticas multimodales en manipulación robótica. El repositorio ocupa 1,4 GB e incluye cinco semillas de entrenamiento (carpetas `seed-1` a `seed-5`), cada una con su configuración de ejecución y su evaluación sobre una rejilla de estados iniciales no vista durante el entrenamiento.

Su relevancia es acotada al ecosistema Mulligan: sirve como comparador dentro de la célula `iterative-IL comparator` del experimento `sim-square-narrow`, con métricas de éxito publicadas por semilla (entre el 66,5 % y el 71,3 % sobre 8000 episodios de evaluación). Para desarrolladores e investigadores, resulta útil como referencia reproducible de un agente IDQL state-based en una tarea de simulación concreta, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, state-based); tipo de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; observaciones de estado, dimensión no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores `stats.json`; tamaños de fichero no detallados |

Datos adicionales del repositorio: tarea `sim-square-narrow`, ronda de modelo R1, brazo `auto-plain-il-n1`, paso de entrenamiento 150001, cinco semillas (1 a 5) y tamaño total de 1,4 GB.

## Arquitectura y entrenamiento

El agente es un IDQL state-based: un actor parametrizado como modelo de difusión que genera acciones a partir de observaciones de estado, entrenado frente a un crítico IQL escalar que estima valores Q sin requerir datos de refuerzo online. La model card no detalla el número de capas, dimensiones internas ni pasos de difusión del actor, por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó a partir de dos conjuntos de datos del proyecto: `sim-square-narrow-c00-teleop-baseline` (teleoperación base) y `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política compartida entrenada por comportamiento clonado). El checkpoint corresponde al paso 150001 y se replica en cinco semillas independientes, cada una con su configuración en el repositorio de código (`release/run-configs/...__seed-N.json`). El modelo está además referenciado por los metadatos de los datasets `sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts` y `sim-square-narrow-r00-r03-eval`. No se indica uso de RLHF, DPO ni técnicas de decodificación especulativa; no aplican en un modelo de política robótica.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, tomando observaciones de estado y devolviendo acciones.
- Aprendizaje por imitación y por refuerzo offline mediante el esquema IDQL (actor de difusión más crítico escalar IQL).
- Política multimodal por construcción: el actor de difusión modela distribuciones de acción no unimodales en datos de demostración.
- Evaluación reproducible: cinco semillas con resultados por episodio sobre una rejilla de estados iniciales de validación.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modalidades de texto, visión o audio.

## Casos de uso

- Comparador en estudios de IL iterativa: dentro del proyecto Mulligan, el modelo actúa como brazo `auto-plain-il-n1` frente a otros métodos de la misma tarea, con métricas de éxito ya calculadas sobre 8000 episodios por semilla (5322 a 5703 éxitos) para relativizar resultados de nuevos métodos.
- Reproducción de实验: cargar `policy.pt` y `stats.json` de cualquiera de las cinco semillas y reevaluar sobre la rejilla de estados iniciales del dataset `sim-square-narrow-r00-r03-eval` para verificar los números publicados.
- Línea base de manipulación en simulación: usar el agente como referencia de rendimiento (≈66,5 %–71,3 % de éxito) al entrenar políticas de manipulación para una tarea de inserción o colocación en entorno simulado `sim-square-narrow`.
- Investigación en offline RL: emplear el par actor de difusión/crítico IQL como punto de partida para experimentar con variantes de muestreo de acciones o de estimación de valor, ya que el código de recetas permite reentrenar cada checkpoint.
- Docencia y formación en robótica: disponer de un ejemplo completo y abierto (licencia MIT) de un agente IDQL state-based con configuraciones, normalizadores y evaluaciones por semilla.
- Integración en pipelines experimentales de simulación: los checkpoints y estadísticas son ficheros autocontenidos que se pueden versionar y cargar desde scripts de evaluación propios sin dependencias de servicio.

## Benchmarks y rendimiento

Los únicos datos de rendimiento son las evaluaciones de éxito sobre la rejilla de estados iniciales no vistos del dataset `sim-square-narrow-r00-r03-eval` (8000 episodios por semilla):

| Semilla | Aciertos / episodios | Tasa de éxito |
|---|---|---|
| seed-1 | 5322 / 8000 | 66,5 % |
| seed-2 | 5403 / 8000 | 67,5 % |
| seed-3 | 5703 / 8000 | 71,3 % |
| seed-4 | 5397 / 8000 | 67,5 % |
| seed-5 | 5431 / 8000 | 67,9 % |

No se han publicado otros resultados de benchmarks (tipo MMLU, HumanEval o GSM8K) en la información disponible, y no proceden para este modelo. No hay tablas comparativas internas con otros brazos del proyecto en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio ocupa 1,4 GB en total, lo que incluye cinco semillas. El tamaño de un único `policy.pt` no se detalla.
- GPU recomendadas: no disponibles. Al tratarse de una política state-based, la inferencia y el entrenamiento son de escala mucho menor que los de un LLM; no obstante, el hardware no está especificado.
- GPU consumer: no disponible. Por el tamaño del repositorio, es razonable esperar que quepa en GPUs de gama media, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: carga directa de checkpoints PyTorch (`.pt` y `stats.json`) con el código del repositorio `ankile/mulligan`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles. El rendimiento se reporta en tasa de éxito de episodios simulados, no en latencia de inferencia.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la información proporcionada. Como referencia estructural se puede mencionar la categoría IDQL/IL offline, pero no se dispone de parámetros, contexto ni métricas de alternativas concretas.

| Modelo | Arquitectura | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-auto-plain-il-n1-idql | IDQL (actor de difusión + crítico IQL escalar) | sim-square-narrow | 66,5 %–71,3 % éxito (8000 episodios/semilla) | MIT | Hugging Face, 1,4 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de política robótica específico de una sola tarea (`sim-square-narrow`) en simulación; no generaliza a otros entornos sin reentrenamiento.
- Los `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal y como advierte el propio autor.
- Existe dispersión entre semillas (del 66,5 % al 71,3 % de éxito), por lo que conviene reportar resultados agregados o por semilla y no un único valor.
- La model card no documenta número de parámetros, arquitectura interna, composición exacta del dataset ni soporte de idiomas: estos datos figuran como no disponibles.
- No se especifican condiciones de seguridad para despliegue en robot real; el modelo ha sido entrenado y evaluado en simulación.
- No hay información sobre sesgos ni riesgo de alucinación en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de sobreajuste a los estados iniciales y a la distribución de la tarea.
- Licencia MIT: permite uso comercial y modificación, con la obligación habitual de mantener el aviso de copyright y la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql
- Paper: https://arxiv.org/abs/2610.05882 (arXiv:2610.05882)
- Código: https://github.com/ankile/mulligan
- Organización de datasets: https://huggingface.co/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Página del proyecto: https://mulligan.page
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts de la política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
