# mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql

## Resumen

`mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario `mulligan` como parte del proyecto Mulligan. No es un modelo de lenguaje: es una política de control entrenada para la tarea de simulación `sim-square-broad`, implementada como un agente IDQL (actor de difusión con crítico IQL escalar). El repositorio contiene cinco checkpoints de PyTorch (uno por semilla, semillas 1 a 5) junto con ficheros `stats.json` de normalización, con un tamaño total de 1,4 GB.

El modelo se entrenó durante 250 001 pasos sobre dos conjuntos de datos: una línea base de teleoperación (`sim-square-broad-c00-teleop-baseline`) y rollouts de una política IQL automática (`sim-square-broad-c01-auto-iql-n32-policy-rollouts`). La evaluación se realizó sobre una rejilla de estados iniciales retenidos, con 30 000 rollouts por semilla y tasas de éxito entre el 50,86 % y el 54,00 %.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un método de RL offline (IDQL con filtrado por éxito y comportamiento clonado) en una tarea de manipulación simulada, con resultados por semilla y datos de evaluación enlazados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (agente IDQL, estado como entrada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; política de control por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) más `stats.json` de normalización |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que genera acciones y un crítico Q escalar entrenado con IQL (Implicit Q-Learning) para filtrar o ponderar las acciones generadas. La entrada es el estado del entorno (modelo *state-based*, sin observaciones visuales) y la salida es la acción de control. El nombre del brazo, `auto-iql-success-bc-n32`, indica que el entrenamiento combina rollouts de una política IQL automática con filtrado por éxito y clonación de comportamiento, con n=32 (probablemente número de muestras o rollouts por estado en la fase de generación de datos; el detalle exacto no está documentado en la información disponible).

El entrenamiento se ejecutó hasta el paso 250 001 para cada una de las cinco semillas (1 a 5), con configuraciones de ejecución referenciadas en `release/run-configs/` dentro del repositorio de código de Mulligan. Los datos de entrenamiento provienen de dos datasets: la línea base de teleoperación y los rollouts de la política IQL automática. El repositorio incluye un `release.json` con hashes SHA-256 de todos los ficheros para verificación de procedencia.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` (manipulación tipo *square* en entorno amplio).
- Política de control estado-acción: consume el estado del entorno y emite acciones.
- Generación de acciones mediante muestreo de difusión, con filtrado por el crítico IQL.
- Cinco checkpoints independientes (semillas 1 a 5) que permiten evaluar varianza entre semillas.
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo *thinking*, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Evaluación comparativa de métodos de RL offline: usar los cinco checkpoints como referencia reproducible de IDQL en `sim-square-broad` frente a otros brazos del proyecto Mulligan (por ejemplo, la línea base de teleoperación o la política IQL automática), gracias a las métricas por semilla publicadas.
- Investigación en filtrado por éxito y clonación de comportamiento: el brazo `success-bc` permite estudiar cómo el filtrado por éxito de rollouts afecta a la tasa de éxito final, comparando con el dataset de rollouts de la política IQL automática.
- Análisis de varianza entre semillas: con cinco semillas y 30 000 rollouts de evaluación cada una, es adecuado para cuantificar la estabilidad del entrenamiento y calcular intervalos de confianza sobre la tasa de éxito.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas permiten reentrenar cada checkpoint desde cero, útil para validar pipelines de RL offline en entornos simulados.
- Punto de partida para *fine-tuning* o destilación: los checkpoints `policy.pt` y los normalizadores `stats.json` pueden servir como inicialización para nuevas rondas de entrenamiento en la misma tarea.
- Integración en bancos de pruebas de robótica simulada: al ser una política estado-acción con licencia MIT, puede cargarse en un entorno de simulación propio para medir el rendimiento de la tarea `sim-square-broad` con estados iniciales propios.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos (`sim-square-broad-r00-r03-eval`), 30 000 rollouts por semilla:

| Semilla | N (estados iniciales) | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 15 261 / 30 000 | 50,87 % |
| seed-2 | 32 | 15 455 / 30 000 | 51,52 % |
| seed-3 | 32 | 16 198 / 30 000 | 54,00 % |
| seed-4 | 32 | 15 423 / 30 000 | 51,41 % |
| seed-5 | 32 | 15 869 / 30 000 | 52,90 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo no es de lenguaje. Tampoco se proporcionan métricas de comparación frente a otros brazos del proyecto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1,4 GB para cinco checkpoints más normalizadores, lo que sugiere checkpoints pequeños (del orden de cientos de MB cada uno), pero no se especifica el consumo en memoria.
- GPU recomendadas: no disponible; al ser una política estado-acción de pequeño tamaño, es probable que funcione en GPU de gama media o incluso en CPU, pero no hay datos publicados.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) en un entorno de simulación; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql` | IDQL (actor de difusión + crítico IQL) | `sim-square-broad` | no disponible | no aplica | MIT | Hugging Face |
| `sim-square-broad-c00-teleop-baseline` (dataset) | Línea base de teleoperación | `sim-square-broad` | no disponible | no aplica | no disponible | Hugging Face (dataset) |
| Política IQL automática (`c01-auto-iql-n32-policy-rollouts`) | IQL | `sim-square-broad` | no disponible | no aplica | no disponible | Hugging Face (dataset de rollouts) |

No se dispone de datos comparativos de rendimiento entre estos brazos en la información proporcionada; únicamente se conocen las tasas de éxito del modelo descrito.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único entorno simulado; no es transferible sin reentrenamiento a otras tareas.
- Política estado-acción: no procesa imágenes ni texto; no sirve para aplicaciones de visión o lenguaje.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, según advierte la propia model card.
- Tasa de éxito moderada (en torno al 51-54 %), con varianza entre semillas de aproximadamente 3 puntos porcentuales; no es un agente de alto rendimiento para producción robótica real.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni soporte.
- No se especifican sesgos, límites de contexto ni restricciones idiomáticas porque el modelo no tiene esas dimensiones; cualquier uso fuera de la simulación de referencia requiere validación propia.
- El proyecto no publica detalles de arquitectura (número de capas, dimensión, parámetros) ni del proceso de entrenamiento (hiperparámetros, composición exacta del dataset) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de entrenamiento (rollouts IQL): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de rollouts de la política con filtrado por éxito: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
