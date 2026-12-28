# mulligan/sim-square-broad-r00-baseline-divl

## Resumen

`sim-square-broad-r00-baseline-divl` es un checkpoint de política para robótica de la suite Mulligan, desarrollada por el autor `mulligan` y asociada al artículo arXiv:2610.05882. Concretamente, es un agente basado en estado (state-based) que combina un actor de difusión congelado, heredado del modelo `sim-square-broad-r00-baseline-idql`, con un crítico distribuicional DIVL entrenado en la ronda R0 de la campaña `square_broad_r0_baseline_uniform`. El problema que aborda es el control de una tarea de manipulación simulada denominada `sim-square-broad`, en la que el agente debe actuar a partir de observaciones de estado para maximizar la tasa de éxito en una rejilla de estados iniciales reservados para evaluación.

El modelo se publica en cinco carpetas, una por semilla (seed-1 a seed-5), entrenadas hasta el paso 250001 sobre el dataset `sim-square-broad-c00-teleop-baseline`. Su relevancia radica en que forma parte de una infraestructura reproducible de evaluación de políticas robóticas: cada checkpoint viene acompañado de su configuración de entrenamiento, de hashes SHA-256 en `release.json` y de resultados de evaluación desglosados por rollout en el dataset `sim-square-broad-r00-r03-eval`. No es un modelo de lenguaje, sino un componente de aprendizaje por refuerzo (offline/off-policy) para robótica, con licencia MIT.

El repositorio pesa 1,4 GB y no registra descargas ni "likes" en el momento de la consulta. No se dispone de información sobre arquitectura exacta del actor más allá de que es un actor de difusión congelado, ni sobre el número de parámetros, longitud de contexto o idiomas soportados, ya que el modelo no procesa texto ni lenguaje natural.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado (heredado de `sim-square-broad-r00-baseline-idql`) y crítico distribuicional DIVL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (no aplica: agente basado en estado, no en secuencias de texto) |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`, `stats.json`) |
| Tarea | `sim-square-broad` |
| Ronda de modelo | R0 |
| Brazo (arm) | baseline |
| Celda de campaña | `square_broad_r0_baseline_uniform` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente de control basado en estado. Su actor es un actor de difusión congelado procedente del checkpoint `sim-square-broad-r00-baseline-idql`, y se le añade un crítico distribuicional DIVL entrenado en esta ronda (R0) bajo el brazo "baseline" de la campaña `square_broad_r0_baseline_uniform`. No se detalla en la información disponible el número de capas, dimensión de las representaciones, tipo de difusión (DDPM, flow matching u otra) ni la arquitectura del crítico DIVL. Tampoco se especifica si el entrenamiento emplea RLHF, DPO o algún método de optimización de política concreto; DIVL sugiere aprendizaje por refuerzo offline con un crítico distribuicional, pero el detalle algorítmico no está disponible.

El entrenamiento se realizó durante 250001 pasos sobre el dataset `sim-square-broad-c00-teleop-baseline`, que contiene datos de teleoperación en simulación para la tarea `sim-square-broad`. Se publican cinco ejecuciones independientes (seed-1 a seed-5) con sus configuraciones de entrenamiento en el repositorio de código de Mulligan (`release/run-configs/...`). Cada checkpoint incluye `policy.pt` y `stats.json`, y el repositorio registra el SHA-256 de cada fichero en `release.json`. La evaluación se realizó sobre una rejilla de estados iniciales reservados ("held-out initial-state grid") con 32 estados iniciales por semilla y 30000 rollouts por semilla.

## Capacidades

- Control de políticas para la tarea de manipulación simulada `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones mediante un actor de difusión congelado, con un crítico distribuicional DIVL para estimación de valor.
- Evaluación reproducible por semilla: cinco checkpoints independientes con configuraciones de entrenamiento documentadas.
- Integración con la infraestructura Mulligan: datasets de teleoperación, datasets de evaluación por rollout y "Policy Arena" para comparar políticas.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking mode, visión, audio) ni funciones de llamada a herramientas.

## Casos de uso

- Evaluación comparativa de políticas en robótica simulada: servir como línea base "baseline" de la ronda R0 para la tarea `sim-square-broad`, permitiendo comparar políticas DIVL frente a otras variantes (por ejemplo, IDQL) en la misma rejilla de estados iniciales.
- Reproducción de experimentos de aprendizaje por refuerzo offline: las configuraciones de entrenamiento y los hashes SHA-256 permiten reproducir cada checkpoint y verificar la integridad de los pesos en un entorno de investigación.
- Análisis de varianza entre semillas: al publicarse cinco semillas con resultados de evaluación desglosados (por ejemplo, 14710/30000 éxitos en seed-1 frente a 15486/30000 en seed-2), el modelo permite estudiar la estabilidad del entrenamiento y la sensibilidad a la inicialización.
- Estudio de críticos distribuicionales: el crítico DIVL puede analizarse de forma aislada manteniendo el actor congelado, lo que facilita investigar el efecto del crítico sobre el rendimiento sin confundirlo con cambios en el actor.
- Integración en pipelines de simulación para benchmarking: el checkpoint puede cargarse en el entorno de simulación de Mulligan y evaluarse automáticamente sobre la rejilla de estados iniciales reservados, generando métricas de éxito por rollout.
- Desarrollo de métodos de selección de política: los resultados por semilla y por rollout del dataset `sim-square-broad-r00-r03-eval` permiten entrenar o validar métodos de selección de checkpoints y estimación de incertidumbre.
- Docencia e investigación en robótica con RL offline: el modelo ilustra un flujo completo de teleoperación, entrenamiento con actor de difusión y crítico distribuicional, y evaluación reproducible con licencia MIT.

## Benchmarks y rendimiento

Los únicos resultados de evaluación disponibles son las tasas de éxito sobre la rejilla de estados iniciales reservados de `sim-square-broad-r00-r03-eval` (32 estados iniciales por semilla, 30000 rollouts por semilla):

| Semilla | Dataset de evaluación | N (estados iniciales) | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 14710/30000 | 49,03 % |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 15486/30000 | 51,62 % |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 14104/30000 | 47,01 % |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 14571/30000 | 48,57 % |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 14674/30000 | 48,91 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje. No se proporcionan comparaciones numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 1,4 GB e incluye cinco checkpoints (`policy.pt` y `stats.json` por semilla); cada checkpoint individual es presumiblemente mucho menor que el total, pero no se detalla el tamaño por fichero.
- GPU recomendadas: no disponible. Al ser un agente basado en estado con actor de difusión, es probable que pueda ejecutarse en GPU de gama media o incluso en CPU, pero no se documenta.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; por el tamaño del repositorio (1,4 GB para cinco semillas) es plausible que cada checkpoint quepa en GPU de consumo, pero no se confirma.
- Opciones de despliegue: carga mediante PyTorch (los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r00-baseline-divl (este modelo) | Agente RL offline con actor de difusión congelado y crítico DIVL | no disponible | no aplica | 47,01 %–51,62 % de éxito en la rejilla de evaluación reservada (5 semillas) | MIT | Hugging Face (mulligan) |
| sim-square-broad-r00-baseline-idql | Agente RL offline con actor de difusión (origen del actor congelado) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Hugging Face (mulligan) |
| Otras variantes de la campaña `square_broad_r0` | Agentes RL offline en la misma tarea | no disponible | no aplica | no disponible | no disponible | Hugging Face (mulligan) |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, políticas de imitación o modelos de lenguaje) en la información proporcionada. La comparación más directa es con `sim-square-broad-r00-baseline-idql`, del que procede el actor congelado, pero no se documentan sus métricas de rendimiento en la información disponible.

## Limitaciones y advertencias

- El modelo es específico de la tarea `sim-square-broad` y de la campaña `square_broad_r0_baseline_uniform`; no es transferible sin reentrenamiento a otras tareas de manipulación.
- Es un agente basado en estado: no procesa imágenes, texto ni lenguaje natural, por lo que no sirve para tareas de percepción visual o interacción lingüística.
- Los pesos están en formato PyTorch pickle (`.pt`), lo que implica riesgo de ejecución de código arbitrario al cargarlos; la model card advierte explícitamente de cargarlos solo en entornos de confianza.
- Las tasas de éxito rondan el 47–52 %, lo que indica que aproximadamente la mitad de los rollouts fallan; no es un modelo de alta fiabilidad para despliegue en producción sin validación adicional.
- Existe variabilidad entre semillas (del 47,01 % al 51,62 %), lo que sugiere sensibilidad a la inicialización y la necesidad de evaluar múltiples semillas antes de extraer conclusiones.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido habitual, al no ser un modelo generativo de lenguaje; sin embargo, no se dispone de análisis de sesgos en la información proporcionada.
- La licencia MIT permite uso comercial, pero el modelo se distribuye como parte de una campaña de investigación y no se documentan garantías de rendimiento en entornos reales.
- No se documentan limitaciones de contexto o idioma porque no aplican; no obstante, la ausencia de información sobre la arquitectura exacta y el número de parámetros limita la reproducibilidad fuera del repositorio de código de Mulligan.
- El modelo depende del código y las recetas del repositorio `ankile/mulligan` para cargarse y evaluarse correctamente; no se proporciona un formato de despliegue estándar (por ejemplo, ONNX o TorchScript).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-divl
- Artículo arXiv: https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Página del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Checkpoint del actor congelado (IDQL): https://huggingface.co/mulligan/sim-square-broad-r00-baseline-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Configuraciones de entrenamiento (en el repositorio de código): `release/run-configs/sim-square-broad-r00-baseline-divl__seed-1.json` a `seed-5.json`
