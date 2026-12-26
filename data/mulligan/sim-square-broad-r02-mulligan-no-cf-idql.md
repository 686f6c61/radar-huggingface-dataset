# mulligan/sim-square-broad-r02-mulligan-no-cf-idql

## Resumen

`mulligan/sim-square-broad-r02-mulligan-no-cf-idql` es un agente de robotica basado en estado publicado por el proyecto Mulligan (arXiv:2610.05882), orientado a la tarea de simulacion `sim-square-broad`. No es un modelo de lenguaje: es una politica de control (IDQL, Implicit Q-Learning con actor de difusion) que aprende a resolver una tarea de manipulacion a partir de datos de teleoperacion, DAgger y rollouts de politicas previas.

El checkpoint combina un actor de difusion (que modela la distribucion de acciones) con un critico escalar de tipo IQL (`policy.pt`, pickle de PyTorch) y normalizadores en `stats.json`. Se publica en formato de pesos PyTorch, con 1,4 GB de tamaño total en el repositorio y una estructura por semilla (seed-1 a seed-5), entrenada hasta el paso 250001. La variante `mulligan-no-cf` corresponde a la celda `square_broad_r2_mulligan_no_cf_human_only` de la campana experimental R2.

Su relevancia radica en el contexto de evaluacion: forma parte de un ecosistema reproducible de agentes para simulacion (con datasets, configuraciones de entrenamiento y evaluaciones en Policy Arena), lo que permite comparar recetas de aprendizaje por refuerzo offline y DAgger con semillas controladas. La licencia MIT facilita su reutilizacion en investigacion y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (politica de robotica, entrada basada en estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de robotica basado en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El modelo implementa IDQL (Implicit Q-Learning con actor de difusion): el actor es un modelo generativo de difusion que produce acciones a partir del estado del entorno, mientras que el critico escalar de IQL estima valores sin requerir aprendizaje online. Esta combinacion es tipica de RL offline, donde se debe evitar la extrapolacion excesiva sobre acciones fuera de la distribucion de los datos.

El entrenamiento se realizo sobre cinco datasets del propio proyecto: teleoperacion inicial (`sim-square-broad-c00-teleop-sobol`), datos DAgger sin contrafactuales (`c01` y `c02`), y rollouts de politica SOBOL y de la politica Mulligan (`c01-sobol-policy-rollouts` y `c02-mulligan-policy-rollouts`). El repositorio incluye cinco semillas independientes (1 a 5), cada una en su carpeta, y las configuraciones de ejecucion estan referenciadas como `release/run-configs/sim-square-broad-r02-mulligan-no-cf-idql__seed-{1..5}.json` en el repositorio de codigo de Mulligan. El paso de entrenamiento reportado es 250001.

## Capacidades

- Generacion de acciones de control a partir del estado del entorno para la tarea de manipulacion `sim-square-broad`.
- Aprendizaje por refuerzo offline combinado con datos DAgger (aprendizaje por imitacion iterativo).
- Politica estocastica: el actor de difusion modela la distribucion multimodal de acciones.
- Evaluacion reproducible por semilla (cinco semillas publicadas) para medir varianza entre ejecuciones.
- Integracion con el ecosistema Mulligan: configuraciones de receta, datasets y evaluacion en Policy Arena.
- No soporta tool calling, agentes de texto ni generacion de lenguaje natural (no es un LLM).

## Casos de uso

- Investigacion en RL offline: usar el checkpoint como referencia reproducible (IDQL) en comparaciones de algoritmos de aprendizaje por imitacion y refuerzo offline sobre la tarea `sim-square-broad`.
- Reproduccion de experimentos academicos: las recetas del repositorio de Mulligan permiten reentrenar cada semilla y contrastar con los checkpoints publicados.
- Estudio de varianza entre semillas: los cinco checkpoints (seed-1 a seed-5) permiten analizar sensibilidad del algoritmo a la inicializacion y al muestreo de datos.
- Linea base para DAgger iterativo: sirve como politica de partida para generar nuevos rollouts y seguir iterando el bucle de DAgger en simulacion.
- Analisis de distribucion de acciones: al ser un actor de difusion, se puede estudiar la multimodalidad de las acciones generadas frente a politicas deterministas.
- Validacion de infraestructura de entrenamiento en robotica: util para comprobar que un entorno de simulacion y un pipeline de RL offline reproducen los resultados esperados antes de transferir recetas a otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo referencia evaluaciones externas en Policy Arena (`arena.mulligan.page`) y en el dataset `sim-square-broad-r00-r03-eval`, pero no se incluyen metricas numericas en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB en total (incluye los cinco checkpoints y archivos auxiliares), por lo que un solo checkpoint es sustancialmente menor, pero no se especifica por semilla.
- GPU recomendadas: no disponible. Al ser una politica de robotica con entrada basada en estado y actor de difusion, el coste de inferencia es bajo en comparacion con modelos generativos de lenguaje, pero no se documentan requisitos.
- Compatibilidad con GPU de consumo: probable, dado el tamaño del repositorio, aunque no con datos oficiales.
- Opciones de despliegue: PyTorch (carga de `policy.pt` en entorno confiable, ya que es un pickle de PyTorch); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.
- Nota de seguridad: la model card advierte de que los archivos `.pt` son pickles de PyTorch y solo deben cargarse en entornos de confianza; los hashes SHA-256 de cada archivo estan en `release.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-mulligan-no-cf-idql` | IDQL (difusion + IQL), robotica | no disponible | no aplica | MIT | Hugging Face |
| Otras variantes de la campana Mulligan `sim-square-broad` | Agentes de robotica (IDQL y otras recetas) | no disponible | no aplica | MIT (segun el proyecto) | Organizacion `mulligan` en Hugging Face |
| Alternativas comparables externas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de parametros que permitan una comparativa numerica con otros agentes de robotica. Las variantes de la misma campana (distintos armados y rondas) son las alternativas mas directas, pero sus metricas no aparecen en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento simbolico ni conversacion.
- Entrenado especificamente para la tarea `sim-square-broad` en simulacion; no se aportan evidencias de transferencia a robots reales ni a otras tareas.
- Los archivos `.pt` son pickles de PyTorch: riesgo de ejecucion de codigo arbitrario si se cargan de fuentes no confiables. Verificar los hashes SHA-256 de `release.json`.
- El rendimiento depende de la semilla: se publican cinco semillas, lo que indica variabilidad entre ejecuciones; no se reportan intervalos de confianza ni metricas.
- No se especifican sesgos, limites de generalizacion ni regimen de datos mas alla de los cinco datasets referenciados.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar la atribucion y revisar los terminos del proyecto Mulligan y de los datasets asociados.
- La informacion tecnica disponible es escasa (sin numero de parametros, sin arquitectura de red detallada, sin datos de latencia), lo que limita una evaluacion exhaustiva sin consultar el codigo y las configuraciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset rollouts SOBOL c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset rollouts Mulligan c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
