# mulligan/sim-square-narrow-r01-mulligan-idql

## Resumen

`mulligan/sim-square-narrow-r01-mulligan-idql` es un agente de control robótico basado en estados (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) para la tarea de simulación `sim-square-narrow`. Lo publica la organización `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882), un banco de experimentos para evaluar entrenamiento por imitación y refuerzo offline en robótica. El checkpoint se compone de un actor de difusión y un crítico escalar IQL almacenados en `policy.pt`, junto con normalizadores en `stats.json`.

El problema que aborda es el control de precisión en una tarea de inserción simulada con tolerancia estrecha, un escenario clásico para medir la robustez de políticas aprendidas a partir de demostraciones y datos de DAgger. Es relevante ahora porque forma parte de una campaña reproducible: se liberan cinco semillas (seed-1 a seed-5), los datasets de entrenamiento y las evaluaciones por rollout, algo poco habitual en robótica y útil para estudios de varianza entre semillas.

El repositorio ocupa 1,4 GB, tiene licencia MIT y el pipeline declarado es `robotics`. No es un modelo de lenguaje: no procesa texto ni imágenes, sino observaciones de estado y acciones continuas. A fecha de la ficha, el repo tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion + critico escalar IQL (state-based, sin encoder visual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica reactiva sobre estado actual, sin memoria de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`), mas `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El modelo es un agente IDQL (Offline RL con Q-learning implícito y actor de difusión). La política es un modelo de difusión que genera acciones continuas condicionadas en el estado, y el crítico es un valor escalar aprendido con IQL sobre datos offline. Se usan `stats.json` como normalizadores de observaciones y acciones, por lo que cualquier inferencia debe aplicar esas estadísticas antes de pasar los estados por la red.

El entrenamiento se realizó hasta el paso 150001 para cada una de las cinco semillas, dentro de la celda de campaña `square_narrow_r1_mulligan_with_cf_human_only` (ronda R1, brazo `mulligan`). Los datos proceden de tres datasets de la organización: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan` (DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). No se detalla en la model card la composición exacta del dataset, el número de transiciones ni si hubo fases adicionales de RL o de ajuste; el sufijo `with_cf_human_only` sugiere el uso de correcciones o datos humans-corrected, pero la información disponible no permite afirmar el alcance. No hay datos sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control de política: genera acciones continuas para la tarea de simulación `sim-square-narrow` a partir de observaciones de estado.
- Política multi-semilla: se publican cinco checkpoints (seed-1 a seed-5) para el mismo paso de entrenamiento, lo que permite evaluar varianza y ensembling.
- Entrenamiento offline: la política está diseñada para entrenarse con datos de demostración, DAgger y rollouts sin interacción online durante el aprendizaje.
- No soporta generation de texto, razonamiento simbólico, visión, audio ni tool calling: no es un modelo fundacional de lenguaje.
- No hay modo `thinking` ni etiquetas think involucradas.
- Evaluación estandarizada: al pertenecer a Mulligan, se puede comparar con el resto de armas de la campaña (por ejemplo, variantes `sobol` u otras del Policy Arena).

## Casos de uso

- Evaluación reproducible de IDQL en robótica: usar los cinco checkpoints para medir la varianza de éxito entre semillas y reportar intervalos, en lugar de un único número.
- Línea base en estudios de offline RL: como referencia contra otras armas del proyecto Mulligan (por ejemplo, políticas entrenadas con datos de teleoperación soboleados) sobre el mismo conjunto de estados iniciales.
- Investigación en DAgger: entrenar sobre los mismos tres datasets y comparar el efecto de distintos esquemas de recogida de correcciones.
- Análisis de política de difusión: inspeccionar el actor de difusión de IDQL en tareas de tolerancia estrecha para estudiar la multimodalidad de las acciones.
- Integración en simuladores: cargar `policy.pt` y `stats.json` en un bucle de simulación propio para reproducir los resultados del grid de evaluación.
- Prototipado de agentes en entornos `sim-square-*`: reutilizar la receta y los configs de entrenamiento como plantilla para otras tareas de inserción de la organización.
- Comparativa en Policy Arena: registrar los resultados de esta arma frente a otras campañas publicadas en el arena.

## Benchmarks y rendimiento

La model card solo reporta la evaluación held-out sobre un grid de estados iniciales (dataset `sim-square-narrow-r00-r03-eval`). Los resultados por semilla son:

| Semilla | Aciertos / Total | Tasa de éxito |
|---|---|---|
| seed-1 | 7552/8000 | 94,4 % |
| seed-2 | 7359/8000 | 91,99 % |
| seed-3 | 7437/8000 | 92,96 % |
| seed-4 | 7400/8000 | 92,5 % |
| seed-5 | 7604/8000 | 95,05 % |

La tasa media ronda el 93,4 % con una dispersión de unos 3 puntos porcentuales entre semillas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- El repo pesa 1,4 GB y contiene cinco checkpoints (`seed-1` a `seed-5`) más `stats.json`; cada checkpoint individual es proporcionalmente más pequeño.
- VRAM estimada para inferencia: no disponible de forma explícita. Al ser una política state-based de tamaño moderado, es esperable que quepa en cualquier GPU consumer moderna (RTX 3080/4090), aunque el número exacto de parámetros no se publica.
- GPU recomendadas: no disponible. Cualquier GPU con soporte PyTorch es suficiente para ejecutar una política state-based de este tamaño; no se requiere A100/H100 para inferencia.
- Opciones de despliegue: PyTorch puro (`policy.pt` + `stats.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.
- Latencia y throughput estimados: no disponible. La política de difusión añade pasos de denoising por acción, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Datos / campaña | Éxito reportado | Licencia |
|---|---|---|---|---|
| este modelo (IDQL, seed-1..5) | Actor de difusión + crítico IQL | 3 datasets Mulligan, paso 150001 | 91,99 % – 95,05 % | MIT |
| `sim-square-narrow` con datos sobol-policy-rollouts | no disponible (otras armas de la campaña) | misma tarea | no disponible en la información | MIT (proyecto Mulligan) |
| Otras tareas Mulligan (`sim-square-*`) | no disponible | datasets propios | no disponible en la información | MIT |

No hay model cards de modelos comparables incluidos en la información proporcionada. Para una comparación completa habría que consultar el Policy Arena y los repositorios de la organización `mulligan`.

## Limitaciones y advertencias

- Dominio muy estrecho: solo la tarea `sim-square-narrow` en simulación; no se ha validado en un robot físico ni en otras tareas.
- No es un modelo de lenguaje: no se le puede pedir texto, código, visión ni razonamiento simbólico.
- Los `.pt` son pickles de PyTorch; cargarlos ejecuta código de deserialización, por lo que solo deben cargarse en entornos de confianza.
- No se publica el número de parámetros, el tamaño de cada checkpoint ni detalles de la arquitectura de las redes (capas, anchuras, pasos de difusión).
- La varianza entre semillas es apreciable (hasta 3 puntos porcentuales), por lo que conviene reportar la media y la dispersión de las cinco semillas en lugar de un único resultado.
- No se detalla la composición de los datos de entrenamiento ni el número de transiciones, lo que dificulta auditar sesgos del dataset.
- La licencia MIT permite uso comercial, pero no hay garantía de rendimiento fuera del grid de evaluación publicado.
- El nombre del dataset de evaluación (`r00-r03-eval`) sugiere que pueden existir otros grids de evaluación en rondas posteriores; comprobar el Policy Arena antes de fijar una línea base.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de entrenamiento 1: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de entrenamiento 2: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de entrenamiento 3: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
