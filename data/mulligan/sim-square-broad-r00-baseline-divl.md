# mulligan/sim-square-broad-r00-baseline-divl

## Resumen

`sim-square-broad-r00-baseline-divl` es un agente robotico basado en estado (state-based) publicado por el usuario `mulligan` como parte del proyecto Mulligan, una iniciativa de evaluacion de politicas para tareas de robotica simulada. El modelo combina un actor de difusion congelado, heredado del checkpoint `sim-square-broad-r00-baseline-idql`, con un critico DIVL (Distributional Implicit Value Learning) entrenado especificamente para la tarea `sim-square-broad`.

No se trata de un modelo de lenguaje: es un artefacto de aprendizaje por refuerzo para control robotico en simulacion, almacenado como `policy.pt` y `stats.json` en cinco carpetas de semilla (seeds 1 a 5). El repositorio pesa 1,4 GB y la evaluacion publicada en la model card muestra tasas de exito de entre el 47 % y el 52 % sobre una rejilla de estados iniciales retenidos (N=32 por semilla, 30 000 rollouts por semilla).

Su relevancia actual es metodologica: forma parte de una campana de evaluacion reproducible (Policy Arena) donde cada checkpoint se puede reentrenar con recetas publicadas y comparar de forma controlada frente a otras variantes de la misma tarea y ronda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de RL state-based: actor de difusion congelado (heredado de `sim-square-broad-r00-baseline-idql`) + critico DIVL distributional |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `policy.pt`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json` y `release.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El agente es un modelo de control para la tarea `sim-square-broad` de un entorno simulado. La politica se compone de dos piezas: un actor de difusion congelado procedente del modelo `sim-square-broad-r00-baseline-idql` y un critico DIVL de naturaleza distributional, entrenado en esta ronda R0 (arm `baseline`, celda de campana `square_broad_r0_baseline_uniform`). El entrenamiento se realizo hasta el paso 250 001 y se publican cinco checkpoints independientes, uno por semilla (1 a 5).

Los datos de entrenamiento provienen del dataset `mulligan/sim-square-broad-c00-teleop-baseline`, de teleoperacion baseline. No se detalla en la informacion disponible el numero de transiciones, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se especifica el algoritmo de actualizacion del critico DIVL ni hiperparametros de entrenamiento; las configuraciones de ejecucion (`release/run-configs/...`) estan en el repositorio de codigo de Mulligan, no en la model card.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-broad` a partir de observaciones de estado.
- Politica estocastica basada en difusion (actor congelado) con evaluacion de valor distributional (critico DIVL).
- Evaluacion reproducible por semilla: cinco checkpoints independientes con resultados por rollout en el dataset de evaluacion enlazado.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: no es un modelo de lenguaje.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL: el checkpoint sirve como linea base (`baseline`) frente a otras variantes de la misma ronda R0 en la tarea `sim-square-broad`, usando la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval`.
- Reproduccion de experimentos: las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint a partir de las configuraciones `release/run-configs/sim-square-broad-r00-baseline-divl__seed-{1..5}.json`, lo que facilita auditar resultados.
- Analisis de varianza entre semillas: al publicar cinco semillas con resultados individuales (14710, 15486, 14104, 14571 y 14674 exitos sobre 30 000 rollouts cada una), el modelo permite estudiar la dispersion del rendimiento de la politica.
- Investigacion en criticos distributionales: el critico DIVL puede estudiarse de forma aislada manteniendo el actor congelado, lo que aisla el efecto del critico sobre el rendimiento final.
- Punto de partida para fine-tuning: al estar el actor congelado y separado del critico, es un candidato natural para experimentos que solo reentrenen el critico o sustituyan el actor por otra politica.
- Benchmarking de infraestructura de simulacion: los 30 000 rollouts por semilla permiten medir throughput y coste de evaluacion en el entorno simulado.
- Docencia y replicacion: por su licencia MIT y su estructura simple (`policy.pt` + `stats.json`), es util como ejemplo de agente state-based con actor de difusion y critico de valor.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card sobre la rejilla de estados iniciales retenidos (dataset `sim-square-broad-r00-r03-eval`, N=32 por semilla, 30 000 rollouts por semilla):

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 14710 / 30000 | 49,03 % |
| seed-2 | 32 | 15486 / 30000 | 51,62 % |
| seed-3 | 32 | 14104 / 30000 | 47,01 % |
| seed-4 | 32 | 14571 / 30000 | 48,57 % |
| seed-5 | 32 | 14674 / 30000 | 48,91 % |

La media aproximada entre semillas es del 49,03 %, con un rango de 47,01 % a 51,62 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,4 GB repartido en cinco checkpoints, por lo que cada checkpoint individual es del orden de cientos de MB.
- GPU recomendadas: no disponible; al ser un agente de simulacion con actor de difusion, se espera que pueda ejecutarse en GPU consumer, pero no se especifica modelo concreto.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; la model card advierte de cargarlo solo en entornos de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r00-baseline-divl` (este) | Agente RL state-based (actor difusion + critico DIVL) | no disponible | no disponible | ~49 % exito medio (5 semillas) | MIT | Hugging Face |
| `sim-square-broad-r00-baseline-idql` | Agente RL state-based (actor de difusion, origen del actor congelado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes de la campana `sim-square-broad` ronda R0 | Agentes RL state-based | no disponible | no disponible | no disponible | no disponible | Hugging Face (organizacion `mulligan`) |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento frente a alternativas fuera de la campana de Mulligan.

## Limitaciones y advertencias

- El modelo solo es valido para la tarea `sim-square-broad` en simulacion; no es transferible a otros dominios sin reentrenamiento.
- La tasa de exito media ronda el 49 %, lo que implica que aproximadamente la mitad de los rollouts fallan en la rejilla de evaluacion retenida.
- Existe variabilidad entre semillas de mas de 4 puntos porcentuales (47,01 % a 51,62 %), por lo que resultados de una sola semilla no son concluyentes.
- Los archivos `.pt` son pickles de PyTorch: la model card advierte explicitamente de cargarlos solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- No se documentan sesgos, pero al ser un agente de simulacion no se aplican consideraciones de sesgo linguistico; si pueden existir sesgos de distribucion de estados de entrenamiento derivados del dataset de teleoperacion.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales del entorno simulado subyacente.
- No se proporcionan hiperparametros ni detalles del algoritmo DIVL en la model card; para reproducir el entrenamiento hay que consultar el repositorio de codigo de Mulligan.
- No hay informacion sobre latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-divl
- Actor de origen (IDQL): https://huggingface.co/mulligan/sim-square-broad-r00-baseline-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
