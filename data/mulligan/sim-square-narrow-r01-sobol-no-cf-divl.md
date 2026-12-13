# mulligan/sim-square-narrow-r01-sobol-no-cf-divl

## Resumen

sim-square-narrow-r01-sobol-no-cf-divl es un agente de control robotico basado en estado (state-based) publicado por el autor mulligan dentro del proyecto Mulligan, una infraestructura de entrenamiento y evaluacion de politicas para tareas de manipulacion simuladas. El modelo resuelve la tarea sim-square-narrow, un escenario de simulacion en el que un manipulador debe insertar o colocar un objeto en una ranura estrecha. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo que combina un actor de difusion congelado con un critico DIVL (distributional implicit value learning) entrenado sobre ese actor fijo.

Tecnicamente, el artefacto publicado contiene los pesos del critico (`policy.pt`) y sus estadisticas de normalizacion (`stats.json`) para cinco semillas independientes (seed-1 a seed-5), todas entrenadas hasta el paso 150001. El actor congelado procede del checkpoint hermano sim-square-narrow-r01-sobol-no-cf-idql, de modo que este release representa una variante de investigacion centrada en la sustituicion del critico, no en el aprendizaje del actuador.

Su relevancia es acotada pero clara para quien investiga RL en robotica: permite reproducir y comparar recetas de critico sobre una misma politica, con evaluaciones publicadas sobre una rejilla de estados iniciales no vistos y con resultados por rollout disponibles en un dataset enlazado. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de la variante idql) mas critico DIVL (distributional implicit value learning) para un agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en punto flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (pickles) y `stats.json`; metadatos de integridad en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control para un entorno simulado de robotica. La politica se compone de dos piezas: un actor de difusion congelado, importado del checkpoint sim-square-narrow-r01-sobol-no-cf-idql, y un critico DIVL entrenado en esta release. DIVL es un enfoque de aprendizaje de valor distribucional implicito, que modela la distribucion del retorno en lugar de solo su media, lo que en RL offline ayuda a mitigar el sesgo de sobreestimacion en acciones fuera de distribucion. El agente es state-based: consume el estado del simulador, no imagenes.

El entrenamiento utiliza tres conjuntos de datos: teleoperacion (sim-square-narrow-c00-teleop-sobol), datos de agregacion DAgger sin contrapartida de critico (sim-square-narrow-c01-dagger-sobol-no-cf) y rollouts de politica (sim-square-narrow-c01-sobol-policy-rollouts). Se publican cinco semillas con configuraciones de ejecucion independientes, cada una entrenada hasta el paso 150001, lo que permite estimar la varianza entre semillas. El autor indica que las recetas de reentrenamiento viven en el repositorio de codigo de Mulligan y que las configuraciones exactas estan en `release/run-configs/`. No se especifican en la model card el numero de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Control robotico en simulacion para la tarea sim-square-narrow: genera acciones a partir del estado del entorno para completar la tarea de insercion en ranura estrecha.
- Politica state-based: no procesa vision ni lenguaje, solo observaciones de estado del simulador.
- Evaluacion reproducible: cinco semillas con checkpoints y configuraciones de ejecucion publicadas.
- Integracion en pipelines de evaluacion de Mulligan: resultados por rollout enlazados en el dataset sim-square-narrow-r00-r03-eval.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues ni modo de razonamiento explicito.
- No dispone de variantes cuantizadas ni de formatos alternativos de pesos.

## Casos de uso

- Reproduccion de experimentos de RL offline: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados de exito publicados y verificar la estabilidad entre semillas.
- Comparacion de criticos sobre un actor fijo: al mantener el actor congelado, este release permite aislar el efecto del critico DIVL frente a otras recetas (por ejemplo, la variante idql) sobre la misma politica.
- Investigacion en aprendizaje de valor distribucional: usar los pesos como referencia para estudiar como DIVL modela la distribucion del retorno en tareas de manipulacion con contacto.
- Benchmark interno de agentes de robotica: emplear la rejilla de estados iniciales no vistos y las tasas de exito por semilla como linea base para nuevos agentes en sim-square-narrow.
- Docencia y divulgacion de RL aplicado: el par actor congelado mas critico entrenado es un ejemplo didactico de separacion entre politica y evaluador de valor.
- Validacion de infraestructura de entrenamiento: los cinco seeds y las configuraciones publicadas sirven para probar pipelines de entrenamiento y evaluacion antes de escalar a otras tareas.

## Benchmarks y rendimiento

Los unicos datos publicados son las tasas de exito sobre una rejilla de estados iniciales no vistos, con 8000 rollouts por semilla (32 estados iniciales por semilla segun la tabla de la model card):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 7072 | 88,40 % |
| seed-2 | 8000 | 7183 | 89,79 % |
| seed-3 | 8000 | 7266 | 90,83 % |
| seed-4 | 8000 | 7100 | 88,75 % |
| seed-5 | 8000 | 7215 | 90,19 % |

La media aritmetica de las cinco semillas es aproximadamente 89,59 %, con una dispersion de unos 2,4 puntos porcentuales entre la mejor y la peor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 1,4 GB, por lo que un solo checkpoint con su critico deberia caber holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por el tamano del artefacto, cualquier GPU con al menos unos pocos GB de memoria libre deberia ser suficiente para cargar un checkpoint individual.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del repositorio, aunque no hay confirmacion oficial.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r01-sobol-no-cf-divl | Agente RL state-based, actor de difusion congelado + critico DIVL | no disponible | no aplica | ~89,6 % de exito medio en 5 semillas | MIT | Hugging Face |
| sim-square-narrow-r01-sobol-no-cf-idql | Agente RL state-based, variante idql (origen del actor congelado) | no disponible | no aplica | no disponible en esta ficha | MIT (segun el ecosistema Mulligan) | Hugging Face |
| Otros agentes de la campana square_narrow_r1 | Agentes RL de la misma campana (distintas celdas) | no disponible | no aplica | no disponible | MIT (segun el ecosistema Mulligan) | Hugging Face |

La comparativa se limita al ecosistema Mulligan porque no se dispone de datos de modelos externos equivalentes en la informacion proporcionada. Para una comparacion mas amplia, el autor remite a Policy Arena.

## Limitaciones y advertencias

- Modelo especifico de una sola tarea (sim-square-narrow) y de un unico simulador; no es transferible directamente a robotica real sin trabajo adicional.
- Agente state-based: no procesa vision, lenguaje ni audio, por lo que no sirve para tareas multimodales.
- Los pesos son pickles de PyTorch (`.pt`); deben cargarse solo en entornos de confianza, tal como advierte el propio autor.
- El actor esta congelado y procede de otro checkpoint; los resultados reflejan la calidad de ese actor tanto como la del critico DIVL.
- La evaluacion se realiza sobre una rejilla de estados iniciales simulada; el rendimiento en el mundo real o en distribuciones de estado distintas no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de acciones fuera de distribucion en estados no vistos.
- Sesgos conocidos: no documentados por el autor.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias explicitas del autor sobre idoneidad para produccion.
- Sin datos publicados de latencia, throughput ni requisitos de hardware; el despliegue en produccion requeriria una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-divl
- Checkpoint del actor de origen (idql): https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-idql
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
