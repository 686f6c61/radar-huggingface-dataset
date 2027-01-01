# mulligan/sim-square-broad-r02-mulligan-divl

## Resumen

`sim-square-broad-r02-mulligan-divl` es un agente de control robótico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan, un marco de investigación sobre aprendizaje por refuerzo offline y online para manipulación robótica. No es un modelo de lenguaje: es una política neuronal entrenada para la tarea de simulación `sim-square-broad`, con un actor de difusión congelado y un crítico distribucional DIVL (Distributional Implicit Value Learning), empaquetados en `policy.pt` y `stats.json`.

El checkpoint corresponde a la ronda R2 de la campaña `square_broad_r2_mulligan_with_cf_human_only`, entrenada hasta el paso 250001 y liberada con cinco semillas independientes (`seed-1` a `seed-5`). Se apoya en datos de teleoperación SoBol, rollouts de política y datasets DAgger generados por el propio proyecto, y complementa a modelos hermanos como `sim-square-broad-r02-mulligan-idql`, del que proviene el actor congelado.

Es relevante porque ejemplifica una práctica creciente en robótica open source: publicar políticas entrenadas junto con sus configuraciones de ejecución, datasets de evaluación y resultados por rollout, de forma que la comunidad pueda reproducir el entrenamiento y comparar métodos de aprendizaje por refuerzo sobre entornos simulados. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (procedente de `sim-square-broad-r02-mulligan-idql`) mas critico distribucional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (agente de control continuo basado en observaciones de estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`, `stats.json`), un directorio por semilla |

## Arquitectura y entrenamiento

El modelo sigue un esquema actor-crítico para aprendizaje por refuerzo en control robótico. El actor es una política de difusión congelada heredada del checkpoint `sim-square-broad-r02-mulligan-idql`; sobre ella se entrena un crítico DIVL de naturaleza distribucional, que estima la distribución de retornos en lugar de un valor escalar. El agente es state-based, es decir, opera sobre observaciones de estado del simulador y no sobre píxeles de cámara. Los ficheros liberados (`policy.pt` y `stats.json`) contienen los pesos y las estadísticas de normalización necesarias para ejecutar la política.

El entrenamiento se realizó hasta el paso 250001 en la celda de campaña `square_broad_r2_mulligan_with_cf_human_only`, con cinco semillas (1 a 5). Los datos proceden de cinco datasets del proyecto: teleoperación SoBol (`sim-square-broad-c00-teleop-sobol`), datasets DAgger generados con Mulligan (`sim-square-broad-c01-dagger-mulligan` y `sim-square-broad-c02-dagger-mulligan`) y rollouts de política SoBol y Mulligan (`sim-square-broad-c01-sobol-policy-rollouts` y `sim-square-broad-c02-mulligan-policy-rollouts`). Las configuraciones de ejecución de cada semilla están en `release/run-configs/` dentro del repositorio de código, y los hashes SHA-256 de todos los ficheros se registran en `release.json`.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` (agente state-based).
- Política de acción continua generada mediante difusión.
- Crítico distribucional DIVL para estimación de retornos.
- Ejecución determinista por semilla: se liberan cinco checkpoints independientes.
- Sin capacidades de lenguaje natural, visión ni tool calling en la información disponible.
- Evaluación reproducible sobre una rejilla de estados iniciales held-out.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: usar el checkpoint como línea base DIVL en la tarea `sim-square-broad` y comparar contra el modelo hermano IDQL.
- Reproducción de entrenamientos: aplicar las configuraciones de `release/run-configs/` con los recetarios del repositorio de Mulligan para regenerar cada semilla.
- Evaluación de robustez entre semillas: ejecutar los cinco checkpoints sobre la rejilla held-out (`sim-square-broad-r00-r03-eval`) y medir la varianza de éxito entre semillas.
- Generación de nuevos datos de entrenamiento: emplear la política como generador de rollouts y alimentar la siguiente ronda de DAgger.
- Análisis de métodos DAgger en manipulación simulada: comparar el modelo Mulligan con políticas entrenadas solo sobre datos de teleoperación SoBol.
- Docencia y divulgación en robótica: estudiar un pipeline completo actor-crítico con datasets, configuraciones y evaluación publicados.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla held-out `sim-square-broad-r00-r03-eval` (32 estados iniciales por semilla, 30000 rolled episodes por semilla según los totales reportados):

| Semilla | N | Éxitos | Total intentos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | 32 | 24696 | 30000 | 82,32 % |
| seed-2 | 32 | 24840 | 30000 | 82,80 % |
| seed-3 | 32 | 24789 | 30000 | 82,63 % |
| seed-4 | 32 | 24527 | 30000 | 81,76 % |
| seed-5 | 32 | 24692 | 30000 | 82,31 % |

No se han publicado otros benchmarks (MMLU, HumanEval, etc.) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB, lo que sugiere requisitos moderados para inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí dado el tamaño del repositorio, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: no se documentan servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama; debe cargarse como política PyTorch con `policy.pt` y `stats.json`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r02-mulligan-divl` | Agente DIVL, actor de difusión congelado | No aplica | 81,76–82,80 % de éxito en la rejilla held-out | MIT | Hugging Face |
| `sim-square-broad-r02-mulligan-idql` | Agente IDQL, actor de difusión base | No aplica | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos de otros agentes externos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de control robótico simulado; no es un modelo de lenguaje ni puede responder preguntas generales.
- Límite de dominio: entrenado exclusivamente para la tarea `sim-square-broad` en simulación; no documenta transferencia a robot real.
- Los `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza.
- Al ser state-based, no procesa imágenes ni texto.
- El actor está congelado; el aprendizaje DIVL no actualiza la política de difusión subyacente.
- Licencia MIT: permite uso comercial, pero no documenta sesgos ni límites formales de uso.
- Riesgo de comportamiento inseguro o inestable fuera del simulador; no hay evidencia de validación hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-divl
- Project page: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Arena de evaluaciones: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperación SoBol: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger Mulligan (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset DAgger Mulligan (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset rollouts SoBol (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset rollouts Mulligan (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Modelo hermano IDQL: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-idql
