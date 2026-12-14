# mulligan/sim-square-narrow-r00-sobol-idql

## Resumen

`sim-square-narrow-r00-sobol-idql` es un agente de control robotico basado en estado (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan, un banco de evaluaciones de politicas de aprendizaje por refuerzo. No es un modelo de lenguaje: es un checkpoint de politica entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusion) para la tarea de manipulacion simulada `sim-square-narrow`, presumiblemente una variante estrecha de una tarea de encaje de pieza cuadrada en un entorno de simulacion robotica.

El artefacto contiene cinco semillas independientes (seed-1 a seed-5), cada una con su propio checkpoint `policy.pt` en formato PyTorch y un fichero `stats.json` con los normalizadores de observaciones y acciones. El entrenamiento se realizo sobre el dataset de teleoperacion `mulligan/sim-square-narrow-c00-teleop-sobol` y se detuvo en el paso 150001. El repositorio ocupa 1,4 GB.

Su relevancia es acotada: sirve como referencia reproducible de una celda concreta del campana de evaluacion de Mulligan (celda `square_narrow_r0_sobol`, ronda R0, brazo sobol) y como punto de comparacion frente a otras politicas de la misma tarea. La licencia MIT facilita su reutilizacion, pero su utilidad fuera del entorno simulado original es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico IQL escalar (aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) mas `stats.json` con normalizadores |

## Arquitectura y entrenamiento

La politica sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones condicionada al estado, entrenado contra un critico Q escalar derivado de IQL (Implicit Q-Learning). IQL evita consultar acciones fuera de la distribucion del dataset mediante expectile regression sobre el valor, lo que permite entrenamiento offline puro sin interaccion con el entorno. El actor de difusion aporta expresividad multimodal, util cuando la distribucion de acciones de la teleoperacion presenta multiples modos.

El entrenamiento usa exclusivamente el dataset `sim-square-narrow-c00-teleop-sobol`, compuesto por demostraciones de teleoperacion con planificacion Sobol (brazo `sobol`). Se ejecutaron cinco semillas independientes con configuraciones registradas en `release/run-configs/` del repositorio de codigo de Mulligan, y el checkpoint publicado corresponde al paso 150001. No se dispone de informacion sobre numero de transiciones del dataset, composicion exacta, hiperparametros de difusion ni uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Control robotico state-based para la tarea `sim-square-narrow`: genera acciones a partir de observaciones de estado, sin percepcion visual.
- Aprendizaje por refuerzo offline: no requiere interaccion con el entorno durante el entrenamiento.
- Generacion de acciones multimodal gracias al actor de difusion, capaz de representar distribuciones de accion no unimodales.
- Reproducibilidad por semilla: cinco checkpoints independientes permiten analizar varianza entre semillas.
- Normalizacion de observaciones y acciones incluida en `stats.json`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento: no es un modelo de lenguaje.
- No dispone de vision, audio ni ninguna modalidad distinta del estado vectorial.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL offline: usar los cinco checkpoints como referencia IDQL en la tarea `sim-square-narrow` y contrastar con otros agentes de la misma campana (por ejemplo, variantes SAC, TD3+BC o IQL puro) para medir la contribucion del actor de difusion.
- Reproduccion de resultados academicos: cargar `policy.pt` y `stats.json` en el codigo de Mulligan para regenerar las tasas de exito reportadas y verificar la estabilidad entre semillas.
- Estudio de varianza entre semillas: las cinco ejecuciones permiten analizar la dispersion de la politica entrenada con la misma receta, algo util para decidir cuantas semillas reportar en publicaciones.
- Punto de partida para fine-tuning offline: reentrenar o ajustar la politica sobre un dataset ampliado de teleoperacion de la misma tarea, manteniendo la arquitectura IDQL como inicializacion.
- Analisis de robustez ante condiciones iniciales: la rejilla de estados iniciales retenida de la evaluacion permite estudiar en que regiones del espacio de estados falla la politica.
- Docencia en RL offline: ejemplo compacto (1,4 GB) de pipeline completo dataset de teleoperacion, entrenamiento IDQL, evaluacion en rejilla y publicacion de checkpoints, adecuado para cursos practicos.
- Referencia para seleccion de hiperparametros: comparar la receta `sobol` con otras recetas de la campana para aislar el efecto de la estrategia de exploracion en la recoleccion de datos.

## Benchmarks y rendimiento

Resultados de la rejilla de estados iniciales retenida, segun la model card (8000 rollouts por semilla):

| Semilla | Exitos / total | Tasa de exito |
|---|---|---|
| seed-1 | 6243 / 8000 | 78,04 % |
| seed-2 | 6627 / 8000 | 82,84 % |
| seed-3 | 6570 / 8000 | 82,13 % |
| seed-4 | 6623 / 8000 | 82,79 % |
| seed-5 | 6537 / 8000 | 81,71 % |

La media aproximada entre semillas es del 81,5 %, con un rango de 78,0 % a 82,8 %. No se han publicado comparaciones con otros algoritmos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 1,4 GB, por lo que un solo checkpoint y sus normalizadores caben holgadamente en cualquier GPU consumer moderna (8 GB o menos).
- GPU recomendadas: no se especifican; al tratarse de inferencia de una politica de difusion de baja dimensionalidad, una GPU consumer (RTX 3060, RTX 4090) es mas que suficiente. Tambien puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU consumer: si, practicamente en cualquiera con al menos 4-8 GB de VRAM.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, en entorno de confianza por ser pickle); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. La inferencia del actor de difusion implica varios pasos de denoising por accion, lo que anade coste frente a politicas deterministas, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de otros agentes de la misma tarea en la informacion proporcionada. La model card referencia la campana de Mulligan y el dataset de evaluacion `sim-square-narrow-r00-r03-eval`, pero no incluye resultados de politicas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r00-sobol-idql | no disponible | no aplica | 78,0-82,8 % exito | MIT | Hugging Face |
| Alternativas de la misma campana | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especificidad de tarea: la politica esta entrenada unicamente para `sim-square-narrow`; no generaliza a otras tareas ni a variantes del entorno sin reentrenamiento.
- Dependencia del simulador: las observaciones y acciones esperadas corresponden al entorno de simulacion original; el despliegue en un robot real requeriria calibracion y posiblemente fine-tuning.
- Sin percepcion visual: al ser state-based, no procesa imagenes; cualquier tarea que requiera vision queda fuera de su alcance.
- Riesgo de sobreajuste al dataset de teleoperacion: el rendimiento fuera de la distribucion de estados iniciales de la evaluacion puede degradarse notablemente.
- Varianza entre semillas: la tasa de exito oscila entre 78,0 % y 82,8 %, lo que implica que una unica semilla no es representativa del rendimiento esperado.
- Seguridad de carga: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece ninguna garantia sobre el comportamiento del agente en entornos fisicos.
- Sin datos de sesgos, alucinacion o limitaciones idiomaticas: no aplican a un modelo de este tipo, pero tampoco se documentan evaluaciones de robustez ante perturbaciones del entorno.
- Trazabilidad limitada: la receta de entrenamiento reside en el repositorio de codigo de Mulligan, no en el repositorio de Hugging Face; sin acceso a ese codigo no es posible reproducir el entrenamiento de forma completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
