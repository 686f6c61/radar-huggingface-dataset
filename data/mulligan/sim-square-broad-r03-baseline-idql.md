# mulligan/sim-square-broad-r03-baseline-idql

## Resumen

`mulligan/sim-square-broad-r03-baseline-idql` es un agente de control robótico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) para la tarea de simulación `sim-square-broad`. Forma parte del proyecto Mulligan, un conjunto de referencia (benchmark) reproducible para aprendizaje por refuerzo offline y online en robótica, descrito en el artículo arXiv:2610.05882 y con código abierto en GitHub. El checkpoint se publica como parte de la ronda de modelos R3, en la rama (arm) `baseline`, dentro de la celda de campaña `square_broad_r3_baseline_uniform_no_cf_human_only`.

El modelo no es un modelo de lenguaje: es una política (policy) de robótica que mapea observaciones del estado del entorno a acciones de control. Se distribuye como un checkpoint de PyTorch (`policy.pt`) acompañado de ficheros `stats.json` con los normalizadores de observaciones y acciones, y se replica en cinco semillas (seed-1 a seed-5) para evaluar la varianza del entrenamiento. Su relevancia radica en que proporciona una línea base reproducible y verificable (con hashes SHA-256 en `release.json` y configuraciones de entrenamiento públicas) para comparar métodos de aprendizaje por refuerzo en tareas de manipulación simulada.

El repositorio ocupa 1,4 GB e incluye los cinco checkpoints, los normalizadores y los metadatos de procedencia. La licencia es MIT, lo que permite uso comercial y modificación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion actor) con crítico escalar IQL (Implicit Q-Learning); política state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del entorno) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` para normalizadores |

## Arquitectura y entrenamiento

La política sigue el esquema IDQL: un actor de difusión que genera acciones condicionadas por el estado, entrenado con un crítico escalar derivado de Implicit Q-Learning (IQL). El actor de difusión modela la distribución de acciones mediante un proceso de denoising iterativo, mientras que el crítico IQL evita la consulta de acciones fuera de la distribución del dataset (out-of-distribution), lo que es especialmente útil en aprendizaje por refuerzo offline. El modelo opera exclusivamente sobre observaciones de estado (state-based), sin entrada visual.

El entrenamiento se realizó hasta el paso 250001, con cinco semillas independientes (seed-1 a seed-5), cada una en su propia carpeta con su configuración de ejecución (`release/run-configs/sim-square-broad-r03-baseline-idql__seed-N.json`). Los datos de entrenamiento provienen de siete datasets del proyecto Mulligan: una demostración de teleoperación (`sim-square-broad-c00-teleop-baseline`) y seis conjuntos de rollouts de política y DAgger (`c01` a `c03`, tanto `baseline-policy-rollouts` como `dagger-baseline`). La celda de campaña `square_broad_r3_baseline_uniform_no_cf_human_only` indica un muestreo uniforme sin corrección de contrafactuales (no counterfactual) y con datos exclusivamente humanos. No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control robótico state-based para la tarea `sim-square-broad` en simulación.
- Generación de acciones mediante un actor de difusión condicionado por el estado del entorno.
- Aprendizaje por refuerzo offline con crítico IQL para evitar acciones fuera de distribución.
- Evaluación reproducible en una rejilla de estados iniciales retenidos (held-out initial-state grid).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode).

## Casos de uso

- Línea base para investigación en RL offline: el checkpoint sirve como referencia cuantitativa (tasa de éxito por semilla) para comparar nuevos algoritmos o variantes de IDQL en la tarea `sim-square-broad`, gracias a que las configuraciones de entrenamiento y los datos están publicados.
- Reproducción de experimentos: los ficheros `release.json` con hashes SHA-256 y las configuraciones de ejecución permiten reproducir exactamente cada semilla en el repositorio de código de Mulligan, lo que facilita la validación de resultados.
- Evaluación de robustez entre semillas: al incluir cinco semillas, el modelo permite medir la varianza del entrenamiento (tasas de éxito entre 21658/30000 y 24887/30000) y estudiar la estabilidad del algoritmo.
- Desarrollo de pipelines de DAgger: los datos de entrenamiento incluyen conjuntos DAgger (`c01` a `c03`), por lo que el checkpoint se puede usar como política inicial en bucles de agregación de datos para mejorar el rendimiento iterativamente.
- Comparación en Policy Arena: el modelo está registrado en la plataforma Policy Arena del proyecto Mulligan, donde se pueden consultar evaluaciones y compararlo con otras ramas y rondas del benchmark.
- Investigación en manipulación simulada: la tarea `sim-square-broad` sirve como entorno de prueba para estudiar cómo los métodos de RL offline generalizan a estados iniciales no vistos, usando la rejilla de evaluación retenida.

## Benchmarks y rendimiento

Los resultados de evaluación publicados en la model card corresponden a la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval`, con 30.000 rollouts por semilla:

| Semilla | Dataset de evaluación | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 30000 | 24887 | 82,96 % |
| seed-2 | sim-square-broad-r00-r03-eval | 30000 | 24082 | 80,27 % |
| seed-3 | sim-square-broad-r00-r03-eval | 30000 | 23481 | 78,27 % |
| seed-4 | sim-square-broad-r00-r03-eval | 30000 | 21658 | 72,19 % |
| seed-5 | sim-square-broad-r00-r03-eval | 30000 | 23580 | 78,60 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el repositorio completo ocupa 1,4 GB, pero el tamaño de un único checkpoint (`policy.pt`) no se detalla. Al ser una política state-based con actor de difusión, el consumo de memoria es previsiblemente bajo (del orden de cientos de MB a pocos GB), pero no se confirma.
- GPU recomendadas: no disponible. Al tratarse de una política pequeña de RL, es probable que funcione en GPU consumer, pero no hay datos publicados.
- Cabe en GPU consumer: no confirmado; no se documentan requisitos mínimos.
- Opciones de despliegue: carga directa como checkpoint de PyTorch (`policy.pt`) en un entorno de confianza, ya que los ficheros `.pt` son pickles de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio proyecto Mulligan define ramas (arms) y rondas (R3) que actúan como alternativas dentro del mismo benchmark, pero no se detallan sus especificaciones ni resultados en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-broad-r03-baseline-idql | no disponible | no aplica | 72,19 %–82,96 % de éxito (5 semillas) | MIT | Hugging Face |
| Alternativas del benchmark Mulligan (otras arms/rondas) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo de robótica entrenado con datos humanos de teleoperación, puede heredar sesgos de las demostraciones (por ejemplo, preferencias de trayectoria del operador).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el actor de difusión puede generar acciones fuera de la distribución de entrenamiento en estados no vistos, lo que puede provocar fallos de la tarea.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje ni tiene ventana de contexto textual. Opera sobre observaciones de estado del entorno simulado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el modelo está entrenado para la tarea simulada `sim-square-broad` y no se documenta su transferencia a robots físicos; la varianza entre semillas es notable (del 72,19 % al 82,96 %), por lo que en producción conviene seleccionar la semilla con mejor rendimiento o promediar políticas.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-baseline-idql
- Artículo arXiv: https://arxiv.org/abs/2610.05882
- Código (GitHub): https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-baseline
