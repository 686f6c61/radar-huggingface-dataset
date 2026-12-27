# mulligan/sim-square-broad-r01-baseline-divl

## Resumen

`sim-square-broad-r01-baseline-divl` es un agente de control para robótica basado en estado (state-based), publicado por el proyecto Mulligan, que combina un actor difusor congelado con un crítico distribucional entrenado con DIVL (Distributional Inverse/Value Learning, según la nomenclatura del proyecto). No es un modelo de lenguaje: es una política de control que actúa sobre observaciones del entorno en la tarea de simulación `sim-square-broad`, con cinco semillas independientes entrenadas hasta el paso 250.001.

El modelo forma parte de la campaña experimental `square_broad_r1_baseline_uniform_no_cf_human_only`, dentro de una ronda R1 de comparación de algoritmos sobre el benchmark de manipulación sim-way. Su actor congelado proviene del chequeo `sim-square-broad-r01-baseline-idql`, y el crítico DIVL se entrenó sobre datos de teleoperación, rollouts de política base y un conjunto de DAgger.

Su relevancia es metodológica: sirve como línea base reproducible (con configuraciones de ejecución versionadas y SHA-256 de cada fichero) para evaluar y comparar algoritmos de aprendizaje por refuerzo fuera de línea e imitación en tareas robóticas, con resultados de evaluación abiertos en Policy Arena y datasets vinculados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor difusor congelado y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (controles PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (política robótica; idiomas no disponibles) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`) junto con `stats.json`; tama de repo 1,4 GB |

## Arquitectura y entrenamiento

El agente se estructura en dos componentes: un actor difusor congelado, heredado del modelo `sim-square-broad-r01-baseline-idql`, y un crítico distribucional entrenado mediante DIVL. La política es state-based, por lo que consume el estado del entorno en lugar de imágenes o texto. Cada semilla (1 a 5) tiene su propia configuración de ejecución versionada en `release/run-configs/…json` y se entrenó hasta el paso 250.001.

Los datos de entrenamiento proceden de tres conjuntos: `sim-square-broad-c00-teleop-baseline` (teleoperación base), `sim-square-broad-c01-baseline-policy-rollouts` (rollouts de la política base) y `sim-square-broad-c01-dagger-baseline` (recopilación DAgger). La celda de campaña `square_broad_r1_baseline_uniform_no_cf_human_only` indica un basada en muestreo uniforme sin intervención humana en tiempo de entrenamiento (sin «cf» y solo datos humanos en la recolección inicial). No se especifica el número total de tokens transiciones ni la composición porcentual de cada dataset en la información disponible.

## Capacidades

- Control de política en el entorno simulado `sim-square-broad` (tarea robótica de manipulación simulada).
- Planificación implícita a múltiples pasos mediante el actor difusor y el crítico de valor distribucional.
- Uso en bucle de decisión Markoviano sobre observaciones de estado, con una acción por paso.
- Múltiples semillas para estimar varianza y reproducibilidad del entrenamiento.
- Evaluación abierta y trazable frente a un grid de estados iniciales retenidos.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes conversacionales.

## Casos de uso

- **Línea base para comparar algoritmos de RL/imitación**: su configuración de celda fija (`baseline_uniform_no_cf_human_only`) permite aislar mejoras de un nuevo método DIVL, IDQL u otro crítico frente a este agente en el mismo grid de evaluación.
- **Investigación en off-policy RL con datos offline**: el crítico DIVL aprende a partir de teleoperación y rollouts de la política base, lo que lo hace adecuado para estudiar aprendizaje por refuerzo fuera de línea en robótica sin interacción adicional en el entorno.
- **Estudios de reproducibilidad y variabilidad entre semillas**: los cinco checkpoints (seed-1 a seed-5) permiten calcular intervalos de confianza de éxito y detectar sensibilidad al inicializador en la campaña `square_broad_r1`.
- **Validación de pipelines DAgger**: el uso de datos de DAgger como parte del entrenamiento hace de este modelo un caso práctico para comprobar la calidad del recolector DAgger propio antes de lanzar una campaña completa.
- **Búsqueda de hiperparámetros en entorno de simulación**: la tarea `sim-square-broad` y su grid de 32 estados iniciales por semilla ofrecen una señal de evaluación rápida y determinista para ajustar tasas de aprendizaje y temperatura del crítico.
- **Desarrollo y depuración de infraestructura de entrenamiento de políticas**: al ser control validados en PyTorch y con hash SHA-256 en `release.json`, se pueden usar como referencia para verificar que un pipeline propio reproduce exactamente el mismo resultado.

## Benchmarks y rendimiento

Resultados de éxito sobre el dataset de evaluación `sim-square-broad-r00-r03-eval` (grid de estados iniciales retenidos, N=32 por semilla, 30.000 ensayos reportados por semilla):

| Semilla | N | Éxitos / Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 19005 / 30000 | 63,35 % |
| seed-2 | 32 | 19144 / 30000 | 63,81 % |
| seed-3 | 32 | 19085 / 30000 | 63,62 % |
| seed-4 | 32 | 18687 / 30000 | 62,29 % |
| seed-5 | 32 | 18916 / 30000 | 63,05 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, porque la naturaleza del modelo es de política robótica y no de modelo de lenguaje.

## Requisitos de hardware

- Los pesos suman un repo de 1,4 GB en PyTorch (`.pt`), con cinco checkpoints y ficheros auxiliares, lo que sugiere un uso de memoria modesto para inferencia de una política state-based; no se publica el número exacto de parámetros.
- La inferencia de un actor difusor congelado suele requerir GPU para alcanzar frecuencias de control útiles; se recomienda GPU con al menos 8─16 GB de VRAM para servir varios entornos en paralelo, aunque no se documentan requisitos oficiales.
- Cabe en GPUs de consumo (RTX 3060/4070/4090) para inferencia individual; para entrenamiento del crítico y paralelización de rollouts, es preferible A100/H100 o similares.
- Opciones de despliegue: carga directa en PyTorch (los `.pt` son pickles, deben cargarse solo en entornos de confianza). No hay exportaciones ONNX, GGUF ni integración documentada con vLLM/Ollama/TGI, que no son aplicables a modelos de política.
- Latencia y throughput no disponibles; depende del entorno de simulación y del número de pasos difusores del actor.
- Evaluación se realizó sobre 30.000 rollouts por semilla, lo que sugiere que la inferencia de bucle cerrado es suficientemente rápida para barridos amplios en simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Tarea | Contexto | Rendimiento (éxito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `sim-square-broad-r01-baseline-divl` (este) | Actor difusor congelado + crítico DIVL | no disponible | `sim-square-broad` | no aplica | ≈62─64 % | MIT | HF + código Mulligan |
| `sim-square-broad-r01-baseline-idql` | Actor difusor (origen del actor congelado) | no disponible | `sim-square-broad` | no aplica | no disponible en esta ficha | MIT (proyecto Mulligan) | HF |
| Otros modelos de la campaña `square_broad_r1` | Políticas state-based de rondas R1 | no disponible | `sim-square-broad` | no aplica | no disponible | MIT | HF (organización `mulligan`) |
| Políticas generales de manipulación (p. ej., actuadores de difusión tipo Diffusion Policy) | Políticas de imitación | no disponible | Tareas de manipulación variadas | no aplica | no comparable directamente | Variable | Variable |

La comparación cuantitativa con alternativas fuera del proyecto Mulligan no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos no disponibles: el modelo no ha sido auditado para sesgos de comportamiento en entornos no simulados.
- El entrenamiento se limita a la tarea `sim-square-broad` en simulación; no hay evidencia de transferencia a robots reales.
- Riesgo de sobreajuste a la distribución de estados iniciales del grid de evaluación (32 por semilla); no se reportan métricas fuera de esa distribución.
- No es un modelo de lenguaje: no admite entrada/salida de texto, tool calling ni uso multilingüe.
- Los ficheros `.pt` son pickles de PyTorch y su carga debe restringirse a entornos de confianza; los SHA-256 están en `release.json`.
- La licencia MIT permite uso comercial sin restricciones, pero los datos asociados pueden tener sus propias condiciones que no se detallan en la información proporcionada.
- La celda `no_cf_human_only` implica que el agente no fue entrenado con intervención humana en tiempo de entrenamiento, por lo que puede degradarse en regímenes de distribución desplazada.
- El número de parámetros, la arquitectura exacta del actor difusor y la configuración del crítico no se detallan en la model card; deben consultarse en las configuraciones del repositorio de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-idql
- Repositorio de código: https://github.com/ankile/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Web del proyecto: https://mulligan.page
- Evaluaciones en Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
