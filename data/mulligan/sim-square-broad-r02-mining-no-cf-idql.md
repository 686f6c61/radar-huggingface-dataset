# mulligan/sim-square-broad-r02-mining-no-cf-idql

## Resumen

`mulligan/sim-square-broad-r02-mining-no-cf-idql` es un agente de control robótico basado en estados (state-based) publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). Implementa IDQL (Implicit Q-Learning con actor de difusión): un actor de difusión condicionado por el estado y un crítico IQL escalar, entrenados sobre datos de demostración teleoperada y de despliegues DAgger en el entorno simulado `sim-square-broad`.

El modelo no es un modelo de lenguaje: es una política (policy) para robótica. Se distribuye como checkpoint PyTorch (`policy.pt`) junto con normalizadores (`stats.json`), en cinco carpetas correspondientes a cinco semillas (seed-1 a seed-5), todas entrenadas hasta el paso 250001 en la celda de campaña `square_broad_r2_mulligan_no_cf_human_only`, brazo `mulligan-no-cf` (sin corrección de facto, "no-cf").

Su relevancia radica en que permite reproducir y comparar políticas de control offline/offline-online (IDQL) en una tarea concreta de manipulación, con checkpoints versionados, hashes SHA-256 registrados en `release.json` y evaluación publicada en Policy Arena. El repositorio ocupa 1,4 GB y se publica con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico IQL escalar; politica basada en estados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

IDQL combina un crítico Q entrenado con Implicit Q-Learning (IQL, aprendizaje offline sin consultar acciones fuera del dataset) y un actor generativo de difusión que muestrea acciones condicionadas por el estado. La política se condiciona únicamente con el estado del entorno (state-based), no con observaciones visuales, y produce acciones continuas de control.

El entrenamiento se realizó sobre cinco datasets del mismo entorno: demostraciones teleoperadas (`sim-square-broad-c00-teleop-sobol`), datos DAgger (`sim-square-broad-c01-dagger-mulligan-no-cf`, `sim-square-broad-c02-dagger-mulligan-no-cf`) y rollouts de políticas (`sim-square-broad-c01-sobol-policy-rollouts`, `sim-square-broad-c02-mulligan-policy-rollouts`). El brazo `mulligan-no-cf` indica que no se aplica corrección de facto en la recogida de datos. Se publican cinco semillas con configuración de entrenamiento registrada en `release/run-configs/...` del repositorio de código, hasta el paso 250001. No se dispone de datos sobre número de tokens, tamaño del dataset ni uso de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Control robótico continuo en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Política offline (IDQL) entrenada con datos mixtos de teleoperación, DAgger y rollouts de política.
- Muestreo de acciones mediante actor de difusión, lo que permite representar distribuciones multimodales de acción.
- Estimación de valor mediante crítico Q escalar (IQL), útil para filtrar o ponderar acciones.
- Evaluación reproducible: cinco semillas independientes con checkpoints separados.
- Integración con el ecosistema Mulligan (scripts de entrenamiento y evaluación en el repositorio de código).
- No soporta tool calling, agentes multi-paso conversacionales, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de aprendizaje por refuerzo offline: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados de la celda `square_broad_r2_mulligan_no_cf_human_only` en el simulador y verificar la varianza entre semillas.
- Comparación de brazos de campaña en Policy Arena: usar este checkpoint (brazo `mulligan-no-cf`) como línea base frente a otros brazos con corrección de facto u otras variantes de recogida de datos.
- Estudio de IDQL frente a alternativas (IQL puro, TD3+BC, diffusion policy supervisada) en una tarea de manipulación concreta, aprovechando que se publican configuraciones y hashes de cada fichero.
- Generación de datos sintéticos de política: desplegar la política en el simulador para producir rollouts (análogos a `sim-square-broad-c02-mulligan-policy-rollouts`) que alimenten rondas posteriores de DAgger.
- Análisis de multimodalidad de acciones: inspeccionar las muestras del actor de difusión para estudiar cómo se resuelven ambigüedades en el estado inicial de la tarea.
- Validación de pipelines de entrenamiento: usar los checkpoints como referencia para comprobar que una reimplementación de IDQL converge a políticas de comportamiento similar tras 250001 pasos.
- Investigación sobre entrenamiento offline sin interacción: evaluar hasta qué punto el crítico IQL permite mejorar sobre la política de comportamiento sin recolectar datos nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas de éxito ni comparativas; únicamente remite a las evaluaciones de Policy Arena (https://arena.mulligan.page) y al dataset de evaluación `mulligan/sim-square-broad-r00-r03-eval`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB, pero ese tamaño incluye cinco semillas y no permite derivar la VRAM de una sola política.
- GPU recomendadas: no disponible. Al ser una política state-based con actor de difusión, es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible (sin mediciones publicadas).
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores `stats.json`; no se documentan servidores de inferencia (vLLM, TGI, llama.cpp u Ollama no aplican a este formato).
- Latencia y throughput estimados: no disponible.
- Nota de seguridad: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; los hashes SHA-256 están en `release.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-mining-no-cf-idql` | IDQL (actor de difusion + critico IQL), state-based | no disponible | no aplica | MIT | Hugging Face, 5 semillas |
| Otros brazos de la campana Mulligan (`square_broad_r2_*`) | IDQL u otras variantes con distinta recogida de datos | no disponible | no aplica | MIT (segun proyecto) | Hugging Face (organizacion `mulligan`) |
| Politicas de difusion supervisadas (p. ej. diffusion policy) | Actor de difusion sin critico | no disponible | no aplica | variable | no disponible en la informacion proporcionada |
| IQL sin actor generativo | Critico IQL + politica extractada | no disponible | no aplica | variable | no disponible en la informacion proporcionada |

No se dispone de cifras comparativas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una política específica para el entorno `sim-square-broad`; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Política state-based: no procesa imágenes ni otra modalidad sensorial; requiere acceso al vector de estado del simulador.
- Sin métricas de éxito publicadas en la model card; el rendimiento debe consultarse en Policy Arena o en el dataset de evaluación `sim-square-broad-r00-r03-eval`.
- Riesgo de sobreajuste al dataset de comportamiento (teleoperación y DAgger): el crítico IQL está limitado a la cobertura de acciones presente en los datos.
- Los ficheros `.pt` son pickles de PyTorch; cargarlos implica ejecución de código y solo deben usarse en entornos de confianza (la propia model card lo advierte).
- Licencia MIT: permite uso comercial y modificación, pero no hay garantía ni soporte del autor.
- Sin datos de sesgos, idiomas ni cuantización: no aplicables o no disponibles para este tipo de modelo.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mining-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
