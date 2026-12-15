# mulligan/sim-square-narrow-r02-mining-no-cf-divl

## Resumen

`sim-square-narrow-r02-mining-no-cf-divl` es un agente robótico basado en estado (state-based) publicado por el usuario `mulligan` dentro del proyecto Mulligan, un marco de investigación que aloja políticas de control entrenadas en entornos simulados junto con sus datasets y evaluaciones. El modelo resuelve la tarea `sim-square-narrow` y pertenece a la ronda de modelos R2, en la variante `mulligan-no-cf`, correspondiente a la celda de campaña `square_narrow_r2_mulligan_no_cf_human_only`.

Técnicamente no es un modelo de lenguaje: es un agente de aprendizaje por refuerzo que combina un actor de difusión congelado (heredado del modelo `sim-square-narrow-r02-mulligan-no-cf-idql`) con un crítico distribucional DIVL. Se distribuye en cinco semillas (`seed-1` a `seed-5`), cada una con su checkpoint `policy.pt` y su fichero `stats.json`, y el repositorio ocupa 1,4 GB. Su relevancia radica en que expone checkpoints reproducibles, configuraciones de entrenamiento y resultados de evaluación sobre una rejilla de estados iniciales retenidos, lo que permite comparar políticas de control robótico de forma cuantitativa dentro del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de RL con actor de difusión congelado y crítico distribucional DIVL |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (agente basado en estado, no en texto) |
| Tipos de cuantización | No disponible (pesos PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` con SHA-256 |

## Arquitectura y entrenamiento

El agente sigue un esquema de aprendizaje por refuerzo fuera de línea y con datos de interacción: el actor es una política de difusión congelada que proviene del modelo `sim-square-narrow-r02-mulligan-no-cf-idql`, y sobre él se entrena un crítico distribucional DIVL (Distributional Implicit Value Learning) que estima la distribución de retornos. La variante `no-cf` indica que no se emplea *counterfactual* en el proceso de entrenamiento. El entrenamiento se realizó hasta el paso 150001, con cinco semillas independientes (1 a 5), cada una con su propia configuración de ejecución (`release/run-configs/sim-square-narrow-r02-mulligan-no-cf-divl__seed-N.json`), que permite reproducir el entrenamiento desde el repositorio de código de Mulligan.

Los datos de entrenamiento provienen de cinco datasets públicos del proyecto: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan-no-cf` y `sim-square-narrow-c02-dagger-mulligan-no-cf` (datos DAgger), y `sim-square-narrow-c01-sobol-policy-rollouts` y `sim-square-narrow-c02-mulligan-policy-rollouts` (rollouts de política). No se documentan en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo fases de RLHF o DPO, que no aplican a este tipo de agente.

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-narrow` (entorno simulado de tipo square narrow).
- Política de difusión congelada para generación de acciones; el crítico DIVL se usa para evaluación de valor y selección de acciones.
- Aprendizaje por refuerzo fuera de línea con datos de teleoperación, DAgger y rollouts de política.
- Reproducibilidad mediante cinco semillas con checkpoints y configuraciones de ejecución independientes.
- Evaluación estandarizada sobre una rejilla de estados iniciales retenidos (dataset `sim-square-narrow-r00-r03-eval`).
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por refuerzo fuera de línea: el agente sirve como referencia reproducible para comparar críticos distribucionales (DIVL) frente a otras variantes (por ejemplo, IDQL) sobre la misma tarea y el mismo actor congelado, usando las cinco semillas para medir varianza.
- Evaluación de políticas robóticas en simulación: la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval` permite medir tasas de éxito de forma homogénea y comparar checkpoints entre rondas (R0, R2, R3).
- Reproducción de experimentos: las configuraciones `release/run-configs/...__seed-N.json` y el `release.json` con SHA-256 de cada fichero permiten reconstruir el entrenamiento y verificar la integridad de los artefactos.
- Estudio de métodos DAgger en robótica: los datasets `c01-dagger-mulligan-no-cf` y `c02-dagger-mulligan-no-cf` documentan la agregación iterativa de datos, útiles para analizar cómo evoluciona la política entre rondas.
- Línea base para comparativas de agentes: al ser un agente basado en estado con licencia MIT, puede integrarse en pipelines de evaluación propios (por ejemplo, en Policy Arena) como referencia cuantitativa.
- Análisis de sensibilidad a semillas: los resultados por semilla (7664/8000, 7445/8000, 7541/8000, 7557/8000 y 7577/8000 sobre 32 episodios) permiten estudiar la variabilidad del entrenamiento y detectar semillas atípicas.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval` (N = 32 por semilla, 8000 rollouts por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 7664/8000 | 95,80 % |
| seed-2 | 32 | 7445/8000 | 93,06 % |
| seed-3 | 32 | 7541/8000 | 94,26 % |
| seed-4 | 32 | 7557/8000 | 94,46 % |
| seed-5 | 32 | 7577/8000 | 94,71 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB en total (cinco semillas con `policy.pt` y `stats.json`), por lo que cada checkpoint individual es de tamaño reducido.
- GPU recomendadas: no disponible; al ser un agente de control con pesos ligeros, es probable que pueda ejecutarse en CPU o en GPU consumer, pero no se documenta.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del repositorio (1,4 GB) sugiere que sí, pero no se confirma.
- Opciones de despliegue: carga directa de ficheros `.pt` con PyTorch en un entorno de confianza; no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r02-mining-no-cf-divl` (este) | Agente RL, actor de difusión + crítico DIVL | sim-square-narrow | 5 | MIT | Hugging Face |
| `sim-square-narrow-r02-mulligan-no-cf-idql` | Agente RL, actor de difusión + crítico IDQL (modelo padre) | sim-square-narrow | No disponible | MIT (según proyecto) | Hugging Face |
| Otras variantes de la campaña `square_narrow_r2_mulligan_no_cf_human_only` | Agentes RL de la misma campaña | sim-square-narrow | No disponible | MIT (según proyecto) | Hugging Face (organización `mulligan`) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `sim-square-narrow` en simulación; no es transferible a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no soporta generación de texto, código, visión, tool calling ni conversación multilingüe.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en un entorno de confianza, tal como advierte la model card.
- Los resultados de evaluación provienen de una rejilla de estados iniciales retenidos en simulación; el rendimiento en un robot físico no está documentado.
- La variante `no-cf` no emplea *counterfactual*, lo que puede limitar la calidad del crítico en regiones fuera de la distribución de los datos.
- La licencia MIT permite uso comercial, pero no se documentan condiciones adicionales ni garantías sobre el comportamiento en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma porque no aplican a este tipo de agente; no obstante, la información disponible es escasa y no se detallan posibles modos de fallo del controlador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mining-no-cf-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
