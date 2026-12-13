# mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-narrow-r01-auto-iql-success-bc-n32-divl` es un agente de control robotico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan, un banco de evaluacion de politicas de robotica. El modelo resuelve la tarea de simulacion `sim-square-narrow`, un entorno de manipulacion en el que un agente debe ejecutar una politica de control a partir de observaciones del estado del simulador. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo con un actor de difusion congelado y un critico distribucional DIVL.

El checkpoint pertenece a la ronda R1 y al brazo `auto-iql-success-bc-n32`, con cinco semillas de entrenamiento (seed-1 a seed-5), cada una en su propia carpeta, y un paso de entrenamiento de 150001. El actor congelado proviene del modelo hermano `sim-square-narrow-r01-auto-iql-success-bc-n32-idql`, de modo que este repositorio aporta fundamentalmente el critico DIVL entrenado sobre ese actor fijo.

Su relevancia es acotada pero clara para quien investiga en RL aplicado a robotica: ofrece una politica reproducible con configuraciones de ejecucion publicadas, evaluaciones sobre una rejilla de estados iniciales retenida y resultados por rollout en un dataset enlazado. El repositorio ocupa 1,4 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado del modelo `-idql`) mas critico distribucional DIVL; agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del simulador) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (agente de robotica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; hashes SHA-256 en `release.json` |

## Arquitectura y entrenamiento

La arquitectura combina un actor de difusion congelado, tomado del checkpoint `sim-square-narrow-r01-auto-iql-success-bc-n32-idql`, con un critico distribucional DIVL entrenado en esta ronda. El agente es state-based: consume observaciones del estado del simulador en lugar de imagenes, lo que reduce el coste computacional y elimina la necesidad de un codificador visual. El critico DIVL modela la distribucion del retorno, en la linea de los metodos de aprendizaje por refuerzo offline con estimacion distribucional de valor.

El entrenamiento se realizo sobre dos datasets: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperacion) y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts de politica generados automaticamente con IQL). El brazo `auto-iql-success-bc-n32` sugiere un pipeline de imitacion con filtrado por exito y comportamiento clonado sobre trayectorias exitosas, seguido del ajuste del critico. Se publican cinco semillas independientes con sus configuraciones de ejecucion en el repositorio de codigo de Mulligan, lo que permite reproducir cada checkpoint. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni detalles de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Ejecucion de una politica de difusion preentrenada con un critico distribucional para seleccion o evaluacion de acciones.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones de ejecucion publicadas.
- Evaluacion estandarizada sobre una rejilla de estados iniciales retenida, con resultados por rollout en dataset enlazado.
- Integracion en pipelines de evaluacion de politicas del ecosistema Mulligan y Policy Arena.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion comparativa de metodos de RL offline: el checkpoint sirve como referencia del brazo `auto-iql-success-bc-n32` frente a otros brazos de la campana, usando la misma rejilla de estados iniciales y los mismos criterios de exito.
- Reproduccion de experimentos: las cinco semillas y sus configuraciones permiten replicar el entrenamiento y medir la varianza entre semillas en la tasa de exito.
- Estudio de criticos distribucionales: al mantener el actor congelado, el repositorio aísla el efecto del critico DIVL, lo que facilita analisis controlados de estimacion de valor.
- Generacion de datos de rollout: la politica puede desplegarse en el simulador para producir trayectorias adicionales que alimenten datasets de entrenamiento posteriores.
- Base para ajuste fino o destilacion: al ser una politica state-based de tamano moderado (repo de 1,4 GB), es viable adaptarla a variantes de la tarea o a entornos con observaciones similares.
- Docencia y prototipado en robotica: un agente con licencia MIT y evaluaciones publicadas resulta adecuado para cursos o pruebas de concepto de aprendizaje por imitacion y RL offline.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales retenida (dataset `sim-square-narrow-r00-r03-eval`), con N=32 por semilla y 8000 rollouts por semilla:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 5999/8000 | 74,99 % |
| seed-2 | 32 | 5779/8000 | 72,24 % |
| seed-3 | 32 | 5644/8000 | 70,55 % |
| seed-4 | 32 | 5946/8000 | 74,33 % |
| seed-5 | 32 | 5792/8000 | 72,40 % |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que un unico checkpoint es sustancialmente menor y cabe en GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar un checkpoint individual; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: carga directa de los ficheros `.pt` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Critico | Semillas | Licencia |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-auto-iql-success-bc-n32-divl` (este) | sim-square-narrow | Difusion congelado | DIVL distribucional | 5 | MIT |
| `sim-square-narrow-r01-auto-iql-success-bc-n32-idql` | sim-square-narrow | Difusion congelado | IQL (origen del actor) | no disponible | MIT |

No se dispone de informacion sobre otros modelos comparables de la misma campana con datos de rendimiento en la informacion proporcionada. La comparacion directa con el modelo `-idql` resulta natural porque comparten actor, pero no se han publicado en esta ficha las tasas de exito del `-idql` para contrastar.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `sim-square-narrow`; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Es un agente state-based: no procesa imagenes ni texto, por lo que no sirve para tareas de vision o lenguaje.
- La tasa de exito oscila entre el 70,55 % y el 74,99 % segun la semilla, lo que implica un porcentaje relevante de fallos en produccion.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No se documentan sesgos especificos, pero al entrenarse con demostraciones de teleoperacion y rollouts de politica puede heredar las limitaciones de cobertura de esos datasets.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de acciones erroneas o fuera de distribucion ante estados iniciales no vistos.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias de rendimiento ni soporte.
- No se dispone de informacion sobre latencia, throughput ni requisitos exactos de memoria por checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-divl
- Modelo origen del actor (`-idql`): https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
