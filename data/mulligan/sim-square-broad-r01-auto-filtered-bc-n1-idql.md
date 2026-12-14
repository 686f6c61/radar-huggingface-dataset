# mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql

## Resumen

El modelo `sim-square-broad-r01-auto-filtered-bc-n1-idql` es un agente de control robótico entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) sobre la tarea simulada `sim-square-broad`. Lo publica el autor `mulligan` como parte del proyecto Mulligan, un banco de evaluaciones de políticas de aprendizaje por imitación y refuerzo en entornos simulados. No es un modelo de lenguaje: es un checkpoint de política (policy) que mapea estados del entorno a acciones motoras.

El artefacto principal es `policy.pt`, un checkpoint de PyTorch que combina un actor generativo de difusión con un crítico escalar IQL, acompañado de `stats.json` con los normalizadores de observaciones y acciones. Se publican cinco semillas (seed-1 a seed-5) del mismo experimento, todas en el paso de entrenamiento 250001, lo que permite medir la varianza entre inicializaciones.

Su relevancia es metodológica: forma parte de una campaña de comparación de recetas de aprendizaje por imitación iterativo (la celda `iterative-IL comparator`), y se apoya en conjuntos de datos de teleoperación y de rollouts de políticas previas. El repositorio ocupa 1,4 GB y se distribuye con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL; agente IDQL para control robótico |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre estados del entorno) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json` con normalizadores |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R1 |
| Brazo experimental | `auto-filtered-bc-n1` |
| Semillas publicadas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones condicionada al estado, y un crítico Q entrenado con Implicit Q-Learning (IQL), que evita consultar acciones fuera del dataset mediante expectile regression. La política final selecciona acciones muestreadas del actor y filtradas por el crítico. Es un enfoque offline-to-online de aprendizaje por imitación reforzado, habitual en control robótico continuo.

El entrenamiento usa dos conjuntos de datos: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida). La receta `auto-filtered-bc-n1` sugiere un filtrado automático de los rollouts antes de incorporarlos al entrenamiento. No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo etapas adicionales de ajuste. Las configuraciones de ejecución (`release/run-configs/...__seed-N.json`) viven en el repositorio de código de Mulligan y permiten reproducir cada checkpoint.

## Capacidades

- Control robótico continuo en el entorno simulado `sim-square-broad`: genera acciones motoras a partir de observaciones de estado.
- Aprendizaje por imitación iterativo: la política se entrena con datos de teleoperación más rollouts de políticas previas filtrados automáticamente.
- Estimación de valor fuera de política mediante crítico IQL, que permite filtrar acciones del actor de difusión.
- Evaluación multi-semilla: cinco checkpoints independientes para analizar estabilidad del entrenamiento.
- No soporta tool calling, function calling, agentes basados en lenguaje, visión, audio ni capacidades multilingües; no es un modelo generativo de texto.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación offline: usar el checkpoint como referencia de la receta `auto-filtered-bc-n1` para comparar frente a otras variantes de la misma campaña en la tarea `sim-square-broad`.
- Reproducción de experimentos: cargar `policy.pt` y `stats.json` con las configuraciones de ejecución del repositorio de Mulligan para replicar los resultados del paso 250001 en cada semilla.
- Análisis de varianza entre semillas: comparar las cinco semillas publicadas para estudiar la sensibilidad del entrenamiento IDQL a la inicialización.
- Evaluación comparativa en Policy Arena: someter la política a la rejilla de estados iniciales reservada y contrastar la tasa de éxito con otros agentes del mismo entorno.
- Estudio de filtrado de datos: analizar el efecto del filtrado automático de rollouts BC sobre la calidad de la política resultante, usando los datasets `c01` y `c02` como trazabilidad.
- Base para ajuste con refuerzo offline adicional: partir del crítico y el actor publicados para experimentar con nuevas recompensas o datasets en el mismo simulador.
- Docencia en robótica y RL: ejemplo reproducible de pipeline IDQL completo con datos, checkpoints y evaluaciones públicas.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`), 30000 rollouts por semilla:

| Semilla | Éxitos / rollouts | Tasa de éxito |
|---|---|---|
| seed-1 | 15117 / 30000 | 50,39 % |
| seed-2 | 14557 / 30000 | 48,52 % |
| seed-3 | 15120 / 30000 | 50,40 % |
| seed-4 | 14392 / 30000 | 47,97 % |
| seed-5 | 14622 / 30000 | 48,74 % |

Media aproximada: 49,2 % de éxito, con una dispersión de unos 2,4 puntos porcentuales entre semillas. No se han publicado en la información disponible resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del actor de difusión no se detalla, pero el repositorio completo (cinco semillas) ocupa 1,4 GB, por lo que un único checkpoint es previsiblemente ligero y cabe en GPU de consumo.
- GPU recomendadas: no especificadas; para inferencia de política en simulación basta una GPU de gama media o incluso CPU, aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del artefacto, aunque no se documenta.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores de `stats.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de éxito | Licencia |
|---|---|---|---|---|---|
| Este modelo (IDQL, auto-filtered-bc-n1) | Actor de difusión + crítico IQL | sim-square-broad | 5 | ~49,2 % media | MIT |
| Otras variantes de la campaña Mulligan R1 | no disponible | sim-square-broad | no disponible | no disponible | MIT (previsible) |
| Políticas BC baseline (`c00`/`c01`) | Behaviour cloning | sim-square-broad | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados numéricos de las alternativas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo específico de una única tarea simulada (`sim-square-broad`); no generaliza a otros entornos ni a robótica real sin validación adicional.
- Tasa de éxito en torno al 49 %, con una variabilidad entre semillas de hasta 2,4 puntos; el rendimiento no es alto y debe considerarse un resultado de investigación, no de producción.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Riesgo de sobreajuste a la distribución de estados de la rejilla de evaluación reservada; el rendimiento fuera de ella no está documentado.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, como advierte el propio autor; verificar los SHA-256 de `release.json`.
- Licencia MIT permite uso comercial, pero no se ofrecen garantías de idoneidad ni soporte.
- No se documentan sesgos, pero al derivarse de teleoperación humana puede heredar sesgos de las demostraciones originales.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts filtrados: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
