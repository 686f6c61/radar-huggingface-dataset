# mulligan/sim-square-narrow-r01-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-narrow-r01-auto-filtered-bc-n1-idql` es un agente de aprendizaje por refuerzo fuera de línea (offline RL) para robótica, desarrollado por el proyecto Mulligan y publicado bajo licencia MIT. No es un modelo de lenguaje: es una política de control entrenada para la tarea de simulación `sim-square-narrow`, implementada como un agente IDQL (Implicit Q-Learning con actor de difusión) de tipo state-based, es decir, que opera sobre observaciones de estado del entorno en lugar de imágenes.

El repositorio contiene cinco checkpoints (uno por semilla, `seed-1` a `seed-5`) en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, y ocupa 1,4 GB. La campaña se enmarca en la celda `iterative-IL comparator` de la ronda R1 del proyecto, con un paso de entrenamiento de 150001 y datos procedentes de teleoperación y de rollouts de políticas compartidas.

Su relevancia es metodológica: sirve como comparador reproducible de imitación iterativa (iterative imitation learning) frente a otros brazos del proyecto, con evaluaciones públicas sobre una rejilla de estados iniciales held-out y trazabilidad completa mediante `release.json` con hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y `stats.json` de normalización |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones condicionada al estado, combinado con un crítico escalar entrenado con Implicit Q-Learning (IQL). El crítico permite filtrar o ponderar acciones de la política sin necesidad de interactuar con el entorno real, lo que encaja con el enfoque de imitación iterativa del brazo `auto-filtered-bc-n1`. La política es state-based: consume el vector de estado del simulador, no píxeles.

El entrenamiento se realizó hasta el paso 150001 sobre dos conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida). Se publican cinco semillas independientes, cada una con su configuración de ejecución en `release/run-configs/` del repositorio de código de Mulligan. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplican a este tipo de modelo).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Política de acciones generativa: el actor de difusión produce acciones muestreadas de una distribución aprendida.
- Filtrado de acciones mediante crítico IQL para mitigar el sesgo de las demostraciones subóptimas.
- Evaluación reproducible por semilla: cinco checkpoints independientes con resultados por rollout en el dataset de evaluación.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.
- No dispone de visión, audio ni entrada multimodal (entrada state-based).

## Casos de uso

- Benchmark de imitación iterativa: usar los cinco checkpoints como línea base comparable frente a otros brazos de la campaña Mulligan en la tarea `sim-square-narrow`, aprovechando que las evaluaciones están publicadas sobre la misma rejilla de estados iniciales.
- Investigación en offline RL: reproducir el pipeline IDQL (actor de difusión + crítico IQL) con configuraciones de ejecución públicas y datos de teleoperación más rollouts de política.
- Estudio de robustez entre semillas: analizar la dispersión de éxito entre `seed-1` (5620/8000) y `seed-5` (6037/8000) para cuantificar la varianza del método.
- Filtrado automático de datos: emplear el crítico escalar para puntuar y filtrar rollouts generados por políticas BC en nuevas rondas de entrenamiento.
- Desarrollo de políticas de manipulación en simulación: integrar el agente en un bucle de control del simulador para tareas de inserción o encaje en espacios estrechos (`square-narrow`).
- Validación de infraestructura de entrenamiento: usar los checkpoints y `release.json` con hashes SHA-256 para verificar reproducibilidad de pipelines de entrenamiento en entornos aislados.
- Comparación de métodos de imitación: contrastar el brazo `auto-filtered-bc-n1` con alternativas de BC puro o de RL offline en la misma celda experimental.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales held-out (dataset `sim-square-narrow-r00-r03-eval`), un rollout por estado:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 5620 | 70,25 % |
| seed-2 | 8000 | 5732 | 71,65 % |
| seed-3 | 8000 | 5843 | 73,04 % |
| seed-4 | 8000 | 5961 | 74,51 % |
| seed-5 | 8000 | 6037 | 75,46 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un agente de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada `policy.pt` individual es previsiblemente pequeño (cientos de MB como máximo), aunque no se detalla.
- GPU recomendadas: no disponibles; al ser una política state-based de tamaño moderado, es probable que funcione en CPU o en GPU consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no disponible (sin datos de tamaño por checkpoint).
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Advertencia del autor: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-auto-filtered-bc-n1-idql (este) | IDQL (difusión + IQL) | sim-square-narrow | 5 | MIT | Hugging Face |
| sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts | Política BC (referenciada en datasets) | sim-square-narrow | no disponible | no disponible | Hugging Face (datasets) |
| sim-square-narrow-c00-teleop-baseline | Datos de teleoperación | sim-square-narrow | no disponible | no disponible | Hugging Face (datasets) |

No se dispone de datos de rendimiento de los brazos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con teleoperación y rollouts de una política BC concreta, la política hereda las limitaciones de cobertura de esos datos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero el actor de difusión puede generar acciones fuera de la distribución de entrenamiento en estados no vistos.
- Limitaciones de contexto o idioma: no aplica; es una política de control específica de la tarea `sim-square-narrow`.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías.
- Caveat de producción: los checkpoints `.pt` son pickles de PyTorch; cargarlos solo en entornos de confianza. La evaluación se realizó en simulación; no hay evidencia de transferencia a hardware real.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado fuera del proyecto.
- No se especifican hiperparámetros, tamaño de red ni datos de entrenamiento detallados más allá de los datasets enlazados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de rollouts filtrados: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
