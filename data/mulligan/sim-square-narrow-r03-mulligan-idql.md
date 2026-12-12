# mulligan/sim-square-narrow-r03-mulligan-idql

## Resumen

`sim-square-narrow-r03-mulligan-idql` es un agente de control robotico basado en aprendizaje por imitacion offline, publicado por el autor `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es una politica de actuacion (policy) entrenada para resolver la tarea de simulacion `sim-square-narrow`, presumiblemente una variante estrecha de una tarea de insercion o manipulacion cuadrada en un entorno simulado. El modelo combina un actor de difusion con un critico escalar IQL (Implicit Q-Learning), la formulacion conocida como IDQL (Implicit Diffusion Q-Learning).

El artefacto publicado contiene cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos detenidos en el paso de entrenamiento 150001. Cada checkpoint incluye `policy.pt` (pesos en formato PyTorch pickle) y `stats.json` (normalizadores de observaciones y acciones). El repositorio ocupa 1,4 GB, coherente con cinco copias de una red de difusion de tamano moderado para control continuo.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente IDQL entrenado con un pipeline de recogida de datos por fases (teleoperacion, DAgger y rollouts de politica), con evaluacion en rejilla de estados iniciales retenidos y resultados publicados por semilla. La licencia MIT facilita su reutilizacion y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte lo fija el entorno de control) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (agente de control robotico; sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json` con normalizadores |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones condicionada al estado, acoplado a un critico Q escalar entrenado con IQL. IQL evita consultar acciones fuera de la distribucion del dataset mediante regresion cuantilica sobre el valor, lo que permite extraer una politica mejor que la de comportamiento sin necesidad de interaccion online. En inferencia, el actor de difusion genera muestras de accion y el critico selecciona entre ellas (muestreo por critico), un patron habitual en IDQL.

El entrenamiento usa datos en varias fases: teleoperacion con SOBOL (`c00-teleop-sobol`), datos DAgger generados por el agente en rondas c01, c02 y c03, y rollouts de politica de las mismas rondas. La celda de campana es `square_narrow_r3_mulligan_with_cf_human_only`, lo que sugiere correcciones humanas en el bucle. Se entrenaron cinco semillas hasta el paso 150001. No se documentan en la informacion disponible el numero total de transiciones, la composicion exacta del dataset ni detalles de aumentacion.

## Capacidades

- Control continuo de un manipulador en simulacion para la tarea `sim-square-narrow`.
- Politica estado-accion (state-based): consume observaciones del estado del simulador, no imagenes.
- Extraccion de politica offline mejorada respecto a la de comportamiento gracias al critico IQL.
- Multiples semillas entrenadas, lo que permite analizar varianza entre ejecuciones.
- Evaluacion reproducible sobre una rejilla de estados iniciales retenidos.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de vision.

## Casos de uso

- Referencia de linea base en investigacion offline RL: usar los cinco checkpoints como baseline IDQL para comparar nuevos algoritmos en la misma tarea y rejilla de evaluacion.
- Reproduccion de experimentos: los run-configs del repositorio de codigo de Mulligan permiten reentrenar cada checkpoint y verificar la reproducibilidad de los resultados publicados.
- Estudio de varianza entre semillas: los cinco checkpoints con tasas de exito entre 94,5 % y 96,4 % permiten analizar la estabilidad del entrenamiento.
- Analisis de datos DAgger: los datasets de rollouts y DAgger vinculados permiten estudiar como la composicion del dataset afecta al rendimiento final.
- Punto de partida para ajuste fino: al ser un checkpoint MIT en PyTorch, puede inicializar politicas para tareas de insercion similares con menos datos.
- Docencia y divulgacion: ejemplo didactico completo de un pipeline de aprendizaje por imitacion con evaluacion cuantitativa y datos publicos.
- Despliegue en simulacion para pruebas de integracion: cargar `policy.pt` y `stats.json` en un bucle de control simulado para validar infraestructura de evaluacion.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (rejilla de estados iniciales retenidos, 8000 rollouts por semilla):

| Semilla | Exitos / total | Tasa de exito |
|---|---|---|
| seed-1 | 7563 / 8000 | 94,54 % |
| seed-2 | 7710 / 8000 | 96,38 % |
| seed-3 | 7668 / 8000 | 95,85 % |
| seed-4 | 7648 / 8000 | 95,60 % |
| seed-5 | 7684 / 8000 | 96,05 % |

No se han publicado comparaciones con otros algoritmos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB para cinco checkpoints, por lo que un solo checkpoint es del orden de cientos de MB y cabe en cualquier GPU consumer con al menos 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una RTX 3060 o superior; para entrenamiento se recomienda una GPU de datacenter (A100, H100) por el coste del actor de difusion.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, aplicando `stats.json` para normalizar); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El muestreo del actor de difusion anade coste por paso de control frente a politicas deterministas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia conceptual, la familia IDQL se situa frente a IQL puro (politica determinista, menor coste de inferencia) y frente a diffusion policy sin critico (imitacion pura, sin extraccion de politica). No se aportan cifras de estos metodos sobre `sim-square-narrow`.

## Limitaciones y advertencias

- Especifico de la tarea `sim-square-narrow`: no es transferible sin ajuste a otras tareas ni a un robot real.
- Politica basada en estado: no procesa observaciones visuales, lo que limita su uso en entornos con percepcion.
- Riesgo de sobreajuste a la distribucion de estados iniciales de la rejilla de evaluacion; el rendimiento fuera de ella no esta documentado.
- Sesgos conocidos: no disponibles; al entrenarse con datos de teleoperacion y DAgger, hereda las limitaciones de las demostraciones humanas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el actor de difusion puede generar acciones fuera de distribucion en estados no vistos.
- Los archivos `.pt` son pickles de PyTorch: cargarlos solo en entornos de confianza, como advierte el propio autor.
- Licencia MIT: permite uso comercial y modificacion, con la obligacion habitual de conservar el aviso de copyright.
- No hay resultados publicados fuera de la rejilla de evaluacion ni en hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
