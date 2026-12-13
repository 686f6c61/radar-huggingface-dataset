# mulligan/sim-square-narrow-r00-baseline-divl

## Resumen

sim-square-narrow-r00-baseline-divl es un agente de control para robótica basado en estado, publicado por el proyecto Mulligan dentro de su campaña de evaluación `sim-square-narrow`. No es un modelo de lenguaje: es un checkpoint de política entrenado mediante aprendizaje por refuerzo para resolver una tarea de manipulación simulada denominada `sim-square-narrow`. El artefacto combina un actor de difusión congelado, heredado del modelo `sim-square-narrow-r00-baseline-idql`, y un crítico DIVL (Distributional Implicit Value Learning) entrenado específicamente en esta variante.

El modelo se distribuye como cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos ellos en el paso de entrenamiento 150001. Cada carpeta contiene un `policy.pt` (pickle de PyTorch) y un `stats.json` con estadísticas de normalización. El repositorio ocupa 1,4 GB y se publica con licencia MIT.

Su relevancia es la de un baseline reproducible dentro de una arena de evaluación comparativa de políticas robóticas: permite contrastar variantes de crítico y de configuración sobre un mismo actor congelado, con resultados de éxito medidos sobre una rejilla de estados iniciales retenidos. Es material de investigación y benchmarking, no un modelo listo para despliegue general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (congelado) más crítico DIVL distribuido; agente basado en estado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` y `release.json` con hashes SHA-256 |

Especificaciones adicionales del artefacto:

| Parámetro | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R0 |
| Brazo (arm) | baseline |
| Celda de campaña | `square_narrow_r0_baseline_uniform` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Dataset de entrenamiento | `mulligan/sim-square-narrow-c00-teleop-baseline` |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La política sigue un esquema actor-crítico. El actor es un modelo de difusión que se mantiene congelado y procede del checkpoint `sim-square-narrow-r00-baseline-idql`; el crítico es un DIVL de naturaleza distribuida, entrenado en esta variante. El agente consume observaciones de estado (no imágenes ni texto), lo que lo sitúa en la familia de políticas estado-acción típicas de simulación robótica.

El entrenamiento se realizó sobre el dataset de teleoperación `sim-square-narrow-c00-teleop-baseline`, con configuraciones de ejecución por semilla referenciadas en el repositorio de código de Mulligan (`release/run-configs/...__seed-N.json`). Cada checkpoint se detuvo en el paso 150001. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste adicionales más allá de la receta de entrenamiento por refuerzo con crítico DIVL.

La innovación técnica destacable es el uso de un crítico distribuido DIVL sobre un actor de difusión congelado, lo que aísla el efecto del crítico en el rendimiento final y facilita comparaciones controladas entre brazos de la campaña. La proveniencia es verificable: `release.json` registra el SHA-256 de cada fichero y las recetas del repositorio de código permiten reentrenar cada checkpoint.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-narrow`.
- Generación de acciones mediante un actor de difusión congelado.
- Estimación de valor distribuida mediante crítico DIVL.
- Reproducibilidad por semilla: cinco checkpoints independientes (seed-1 a seed-5).
- Evaluación sobre rejilla de estados iniciales retenidos, con resultados por rollout publicados en el dataset de evaluación.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto.
- No dispone de capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Baseline de referencia en investigación de RL robótico: sirve como punto de comparación fijo para medir el efecto de cambios en el crítico o en la configuración de entrenamiento sobre un mismo actor congelado.
- Reproducción de experimentos: las recetas del repositorio de código y los hashes de `release.json` permiten reentrenar y verificar cada checkpoint, útil para auditorías de resultados publicados.
- Estudio de estabilidad entre semillas: los cinco checkpoints permiten analizar la varianza de rendimiento atribuible a la inicialización, con tasas de éxito que oscilan entre 5455/8000 y 5860/8000.
- Evaluación comparativa en Policy Arena: el modelo puede someterse a la misma rejilla de estados iniciales retenidos que otros brazos de la campaña para obtener rankings homogéneos.
- Desarrollo de pipelines de evaluación en simulación: integrable en scripts que carguen `policy.pt` y `stats.json` para ejecutar rollouts y registrar resultados por episodio.
- Docencia y divulgación de actor-crítico con actores de difusión: ejemplo concreto y reproducible de separación entre actor congelado y crítico entrenado.
- Verificación de proveniencia de artefactos: caso práctico de uso de `release.json` con SHA-256 para validar la integridad de checkpoints en un entorno de confianza.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card sobre la rejilla de estados iniciales retenidos (dataset `sim-square-narrow-r00-r03-eval`, N=32 por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 5509/8000 | 68,86 % |
| seed-2 | 32 | 5727/8000 | 71,59 % |
| seed-3 | 32 | 5860/8000 | 73,25 % |
| seed-4 | 32 | 5768/8000 | 72,10 % |
| seed-5 | 32 | 5455/8000 | 68,19 % |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas con otros brazos de la campaña.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de una política de difusión de tamaño moderado es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Semillas | Paso de entrenamiento | Licencia |
|---|---|---|---|---|---|
| sim-square-narrow-r00-baseline-divl | sim-square-narrow | Actor de difusión congelado + crítico DIVL | 5 | 150001 | MIT |
| sim-square-narrow-r00-baseline-idql | sim-square-narrow | Actor de difusión (origen del actor congelado) | no disponible | no disponible | MIT |
| Otros brazos de la campaña R0 | sim-square-narrow | no disponible | no disponible | no disponible | MIT |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- Ámbito restringido: solo resuelve la tarea simulada `sim-square-narrow`; no es un modelo general ni transferible sin reentrenamiento.
- Sin capacidades de lenguaje, visión ni audio: no debe evaluarse con métricas de LLM.
- Sesgos: no documentados; al entrenarse sobre teleoperación, puede heredar sesgos de la política humana que generó el dataset.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede producir acciones no válidas fuera de la distribución de estados de entrenamiento.
- Dependencia de un actor congelado: el rendimiento está acotado por el actor heredado de `sim-square-narrow-r00-baseline-idql`; el crítico solo modula la selección de acciones.
- Varianza entre semillas: las tasas de éxito varían entre el 68,19 % y el 73,25 %, lo que exige reportar intervalos y no un único valor.
- Seguridad de carga: los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni soporte; la idoneidad para producción real no está demostrada.
- Idiomas: no aplica; no hay soporte lingüístico declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-divl
- Actor de origen: https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
