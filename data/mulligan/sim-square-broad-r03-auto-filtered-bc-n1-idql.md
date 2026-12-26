# mulligan/sim-square-broad-r03-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-broad-r03-auto-filtered-bc-n1-idql` es un agente de control robótico de tipo IDQL (Implicit Q-Learning con extracción estilo Diffusion Policy) entrenado para la tarea simulada `sim-square-broad` dentro del proyecto Mulligan (arXiv:2610.05882). A diferencia de un LLM, es una política de decisión de estado (state-based): un actor de difusión que genera acciones y un crítico escalar IQL que las evalúa. El autor es `mulligan` y el modelo se distribuye bajo licencia MIT.

La ficha corresponde a la ronda R3 del brazo experimental `auto-filtered-bc-n1` (comparador de imitation learning iterativo), con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001. Cada checkpoint se compone de un `policy.pt` (PyTorch) y un `stats.json` con normalizadores, y el repo pesa 1,4 GB en total.

Su relevancia actual radica en que el proyecto Mulligan publica evaluaciones abiertas en el Policy Arena y los rollouts de cada seed: las tasas de éxito observadas sobre una rejilla de estados iniciales held-out se sitúan entre el 51,5 % (seed-4) y el 54,2 % (seed-1), lo que permite comparar recetas iterativas de aprendizaje por imitación y filtrado automático de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente IDQL: actor de difusion + critico escalar IQL (state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de estado; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robotica, no linguistiko) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) + normalizadores (`stats.json`) |
| Tarea | sim-square-broad |
| Ronda | R3 |
| Brazo / celula | auto-filtered-bc-n1 / iterative-IL comparator |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL sobre observaciones de estado: un actor de difusión que modela la distribucion de acciones condicionada al estado y un critico escalar IQL entrenado con Q-learning implícito para puntuar acciones y filtrar las de baja calidad. El checkpoint se guarda como `policy.pt` junto con `stats.json`, que contiene los normalizadores de entradas y salidas necesarios para reproducir la política.

El entrenamiento sigue la receta del brazo `auto-filtered-bc-n1` (behavior cloning iterativo con filtrado automático de rollouts) y consume cuatro datasets del proyecto: `sim-square-broad-c00-teleop-baseline`, `c01-auto-bc-n1-shared-policy-rollouts`, `c02-auto-filtered-bc-n1-policy-rollouts` y `c03-auto-filtered-bc-n1-policy-rollouts`. Se entrenan cinco semillas hasta el paso 250001 y las configuraciones exactas de cada run están publicadas en el repositorio de código (`release/run-configs/...`). No se detallan en la información disponible el numero de tokens, la composición exacta del dataset, la arquitectura interna de la red de difusión ni si se empleó RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones mediante un actor de difusión condicionado por el estado.
- Evaluación de acciones mediante un critico escalar IQL (puntuación de calidad).
- Ejecución de una política determinista por semilla (cinco checkpoints disponibles).
- Compatibilidad con el formato de checkpoints del código de Mulligan (`policy.pt` + `stats.json`).
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento simbólico, código, matemáticas, visión ni tool calling.
- Sin capacidades multilingües relevantes.

## Casos de uso

- **Investigación en aprendizaje por imitación iterativo**: usar los cinco checkpoints como baselines del brazo `auto-filtered-bc-n1` para comparar recetas de filtrado automático de rollouts frente a otros brazos en el mismo entorno `sim-square-broad`.
- **Reproducción de resultados del Policy Arena**: cargar `policy.pt` y `stats.json` de cada seed y ejecutar la evaluación sobre la rejilla held-out de `sim-square-broad-r00-r03-eval` para verificar las tasas de éxito publicadas.
- **Punto de partida para fine-tuning**: emplear el checkpoint como inicialización en un pipeline de aprendizaje offline sobre nuevos rollouts del mismo dominio, aprovechando la componente de crítico IQL para filtrar trayectorias.
- **Validación de tuberías de despliegue robótico en simulación**: integrar la política en un bucle de control simulado para medir latencia de inferencia y robustez antes de transferir a hardware.
- **Estudios de sensibilidad a semilla**: comparar los cinco seeds (del 51,5 % al 54,2 % de éxito) para cuantificar la varianza del entrenamiento y fijar presupuestos de cómputo.
- **Docencia y divulgación en robótica de aprendizaje**: utilizar el repo y sus configuraciones publicadas como ejemplo reproducible de cómo construir un agente IDQL con datos auto-etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son evaluaciones específicas de la tarea sobre la rejilla held-out `sim-square-broad-r00-r03-eval`:

| Seed | N | Exitos / Total | Tasa de exito |
|---|---|---|---|
| seed-1 | 1 | 16091/30000 | 53,64 % |
| seed-2 | 1 | 15815/30000 | 52,72 % |
| seed-3 | 1 | 15500/30000 | 51,67 % |
| seed-4 | 1 | 15453/30000 | 51,51 % |
| seed-5 | 1 | 16253/30000 | 54,18 % |

## Requisitos de hardware

- No se especifican requisitos oficiales en la información disponible; el tamaño del repo (1,4 GB) corresponde a cinco checkpoints de un modelo pequeño de robótica y es compatible con GPU consumer.
- VRAM estimada: no disponible; el tamaño real de `policy.pt` por semilla y la latencia no están publicados.
- GPU recomendadas: no disponible; para investigación offline y evaluación en simulación es suficiente una GPU consumer modesta o ejecución en CPU.
- Opciones de despliegue: el único formato publicado es PyTorch (`policy.pt`), por lo que se debe cargar con el código del repositorio Mulligan; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de modelos comparables publicados en la información disponible.

| Modelo | Tipo | Contexto | Licencia | Resultado `sim-square-broad` |
|---|---|---|---|---|
| sim-square-broad-r03-auto-filtered-bc-n1-idql | Agente IDQL (actor difusión + crítico IQL) | no aplica | MIT | 51,5 % – 54,2 % |
| Otros brazos de la campaña Mulligan | no disponible en la información | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es específico del entorno simulado `sim-square-broad`; no tiene capacidades de lenguaje, visión ni de generalización documentada a otras tareas.
- Los `.pt` son pickles de PyTorch: cargarlos únicamente en entornos de confianza, tal como advierte la propia model card.
- Los resultados de éxito (51–54 %) son moderados; no se garantiza desempeño similar fuera de la rejilla held-out empleada en la evaluación.
- La licencia MIT permite uso comercial, pero no se documentan datos de entrenamiento reales ni procedencia de las trayectorias de teleoperación.
- No se publican detalles de arquitectura interna, número de parámetros ni requisitos de cómputo, lo que dificulta la reproducibilidad completa.
- Sin resultados de benchmarks estándar que permitan comparar frente a otras familias de políticas robóticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-filtered-bc-n1-idql
- Blog del proyecto: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-filtered-bc-n1-policy-rollouts
