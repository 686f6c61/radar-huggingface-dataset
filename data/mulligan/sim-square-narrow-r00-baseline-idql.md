# mulligan/sim-square-narrow-r00-baseline-idql

## Resumen

`mulligan/sim-square-narrow-r00-baseline-idql` es un agente de control robótico basado en estado (sin percepción visual directa) que emplea el algoritmo IDQL (Implicit Q-Learning con actor de difusión) para resolver la tarea de simulación `sim-square-narrow`. Lo publica el proyecto Mulligan, un banco de experimentos de aprendizaje por refuerzo offline para robótica, y forma parte de la campaña de referencia (ronda R0, brazo `baseline`, celda `square_narrow_r0_baseline_uniform`).

El repositorio contiene cinco checkpoints de PyTorch (`seed-1` a `seed-5`), cada uno entrenado hasta el paso 150001 con un `policy.pt` (actor de difusión más crítico IQL escalar) y un `stats.json` con los normalizadores de observaciones y acciones. El tamaño total del repositorio es de 1,4 GB, compatible con una licencia MIT que permite uso comercial y modificación sin restricciones relevantes.

Es relevante ahora porque sirve como línea base reproducible y abierta para métodos de RL offline en robótica: permite comparar variantes de adquisición de datos, políticas compartidas y entrenamientos con distintas semillas bajo las mismas condiciones de evaluación (8.000 rollouts por configuración sobre una rejilla de estados iniciales retenidos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión condicionado por estado (DDPM) + crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico; observación de estado por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) + `stats.json` |

## Arquitectura y entrenamiento

IDQL (Implicit Q-Learning with Diffusion Policy): un crítico Q escalar entrenado con IQL aprende valores de acción sin consultar acciones fuera del dataset, y un actor generativo de difusión produce acciones muestreando trayectorias denoising condicionadas por el estado. El actor se selecciona en inferencia mediante la ponderación implícita del crítico (IQL). Es un método de RL offline puro, sin interacción online.

Los datos de entrenamiento provienen del dataset `mulligan/sim-square-narrow-c00-teleop-baseline`, compuesto por demostraciones de teleoperación para la tarea `sim-square-narrow`. Cada checkpoint se entrenó hasta el paso 150001 con una configuración registrada en `release/run-configs/sim-square-narrow-r00-baseline-idql__seed-{1..5}.json` dentro del repositorio de código de Mulligan. No se especifica composición de datos, número de tokens, ni fases de RLHF/DPO (no aplicables a este dominio).

## Capacidades

- Genera acciones de control robótico de alta dimensión condicionadas por estado.
- Política estocástica mediante muestreo de difusión (DDPM) con denoising iterativo.
- Evaluación de calidad Q implícita por crítico IQL para selección de candidatos.
- Reproducible por semilla (cinco semillas independientes: 1 a 5).
- Despliegue offline (no necesita interacción con el entorno para entrenar).
- Tarea específica de manipulación `sim-square-narrow` en simulación (montaje de cuadrado estrecho).

## Casos de uso

- Línea base de comparación en investigación de RL offline: usarlo como punto de referencia frente a variantes de adquisición de datos automatizada o políticas compartidas (por ejemplo, comparaciones con `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` y `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`).
- Aprendizaje por imitación en robótica: entrenar el actor de difusión sobre teleoperaciones humanas y desplegarlo en simulación para producir trayectorias de montaje.
- Estudio de robustez frente a condiciones iniciales: la evaluación sobre rejilla de estados iniciales retenidos (8.000 rollouts por semilla y configuración N ∈ {1, 32}) permite medir varianza y sensibilidad.
- Prototipado de pipelines de RL offline: integrar el checkpoint en el harness de evaluación del proyecto Mulligan para validar nuevas recetas de entrenamiento con receta reproducible.
- Selección de hiperparámetros de actor de difusión: reentrenar con las recetas del repositorio de código y comparar tasas de éxito frente a esta línea base.
- Docencia y demostraciones de RL offline: ilustrar el flujo IQL+diffusion con un repositorio pequeño (1,4 GB) y datos abiertos.

## Benchmarks y rendimiento

Evaluaciones sobre rejilla de estados iniciales retenidos, según la model card. Métrica: rollouts con éxito (sobre 8.000 por configuración).

| Semilla | N | Éxitos | Tasa |
|---|---|---|---|
| seed-1 | 1 | 5722/8000 | 71,5% |
| seed-1 | 32 | 5457/8000 | 68,2% |
| seed-2 | 1 | 5929/8000 | 74,1% |
| seed-2 | 32 | 5808/8000 | 72,6% |
| seed-3 | 1 | 6022/8000 | 75,3% |
| seed-3 | 32 | 5835/8000 | 72,9% |
| seed-4 | 1 | 5931/8000 | 74,1% |
| seed-4 | 32 | 5771/8000 | 72,1% |
| seed-5 | 1 | 5645/8000 | 70,6% |
| seed-5 | 32 | 5378/8000 | 67,2% |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K y similares) en la información disponible; estos no son aplicables a un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 1,4 GB de repositorio repartidos en cinco semillas, cada `policy.pt` ocupa del orden de cientos de MB; en la práctica la inferencia (actor de difusión + crítico) puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060 o superior), pero el tamaño exacto de parámetros no está especificado.
- GPU recomendadas: la model card no prescribe GPU; por tamaño y tipo de carga, GPU de consumo como RTX 3060/4070/4090 son suficientes, con aceleración opcional en A100/H100 para entrenamiento o evaluación masiva.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio y la naturaleza de la política; sin embargo el fabricante no lo verifica en la tarjeta.
- Opciones de despliegue: el checkpoint es un `policy.pt` de PyTorch; se carga directamente en el código del proyecto Mulligan (https://github.com/ankile/mulligan). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. ADVERTENCIA: los archivos `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r00-baseline-idql` | Actor de difusión + crítico IQL | `sim-square-narrow` | 70,6–75,3% (N=1) / 67,2–72,9% (N=32) sobre 8.000 rollouts | MIT | Hugging Face |
| `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (dataset relacionado) | Rollouts de política IQL con N=32 | `sim-square-narrow` | no disponible | MIT (organización mulligan) | Hugging Face Datasets |
| `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (dataset relacionado) | Rollouts de política BC compartida con N=1 | `sim-square-narrow` | no disponible | MIT | Hugging Face Datasets |
| `sim-square-narrow-r00-r03-eval` (dataset de evaluación) | Resultados de evaluación por rollout | `sim-square-narrow` | resultados por rollout | MIT | Hugging Face Datasets |

No se identifican en la información proporcionada checkpoints comparables de otros proyectos con arquitectura IQL+diffusion sobre la misma tarea. Las alternativas directas son los propios datasets relacionados del proyecto Mulligan.

## Limitaciones y advertencias

- Modelo específico de tarea y entorno (`sim-square-narrow`): no generaliza fuera de la distribución de estados y acciones de simulación para la que fue entrenado.
- No es un modelo de lenguaje: no soporta texto, visión, tool calling ni conversación; las entradas son observaciones de estado y las salidas, acciones.
- Riesgo de alucinación no aplica; el riesgo análogo es la selección de acciones fuera de la distribución del dataset en estados no vistos (extrapolación del actor de difusión y del crítico).
- Restricciones de licencia: MIT, sin restricción comercial aparente; debe conservarse el aviso de copyright y la licencia.
- Seguridad de carga: los `policy.pt` son pickles de PyTorch; cargarlos solo desde orígenes de confianza y verificar las sumas SHA-256 registradas en `release.json`.
- Ausencia de especificación de tamaño de parámetros, contexto o idiomas en la model card; cualquier integración debe inspeccionar el checkpoint directamente.
- Los resultados publicados se limitan a la rejilla de evaluación del proyecto; no hay informes de robustez frente a cambios de dinámica, ruido o variaciones de cámara/observación.
- Las semillas varían la tasa de éxito entre ~67% y ~75%, por lo que conviene reportar la varianza y no un único valor.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-idql
- Artículo (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Código del proyecto Mulligan: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset relacionado (rollouts IQL N=32): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset relacionado (rollouts BC compartida N=1): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
