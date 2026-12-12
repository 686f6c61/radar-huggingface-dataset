# mulligan/sim-square-narrow-r02-mulligan-idql

## Resumen

`sim-square-narrow-r02-mulligan-idql` es un agente de control robotico basado en aprendizaje por refuerzo offline (offline RL) desarrollado por el equipo de Mulligan en el marco de su plataforma de evaluacion de politicas. El modelo resuelve la tarea `sim-square-narrow`, un entorno de simulacion de manipulacion robotica (previsiblemente insercion o encaje de una pieza cuadrada en una ranura estrecha), y se distribuye como un conjunto de cinco checkpoints PyTorch, uno por semilla, entrenados hasta el paso 150001.

Tecnicamente no es un modelo de lenguaje, sino una politica (policy) de tipo IDQL: un actor de difusion combinado con un critico escalar IQL (Implicit Q-Learning). El actor genera acciones mediante un proceso de difusion condicionado al estado, mientras que el critico estima el valor de las acciones para filtrar o ponderar las muestras. Se trata de un modelo *state-based*: consume el estado del entorno (observaciones estructuradas, no imagenes) y produce acciones de control.

Su relevancia es metodologica y de reproducibilidad: forma parte de una campana comparativa (ronda R2, brazo "mulligan") con cinco semillas independientes y evaluacion sobre una rejilla de estados iniciales retenidos, lo que permite medir varianza entre semillas y comparar recetas de entrenamiento (teleoperacion, DAgger y rollouts de politica). Los resultados publicados muestran tasas de exito entre el 94,6 % y el 96,1 % en 8000 rollouts de evaluacion por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica estado-accion, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y normalizadores JSON (`stats.json`) |
| Tarea | `sim-square-narrow` (manipulacion robotica en simulacion) |
| Ronda / brazo | R2 / mulligan |
| Celda de campana | `square_narrow_r2_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo implementa IDQL (Implicit Diffusion Q-Learning), una combinacion de dos componentes. El actor es una politica de difusion que modela la distribucion de acciones mediante un proceso de denoising iterativo condicionado al estado; esto permite representar distribuciones multimodales de acciones, algo relevante en tareas de manipulacion con multiples estrategias validas. El critico es un critico escalar entrenado con IQL (Implicit Q-Learning), que evita consultar acciones fuera de la distribucion del dataset y proporciona una estimacion de valor usada para seleccionar o ponderar las muestras generadas por el actor. El checkpoint distribuido es `policy.pt`, acompanado de `stats.json` con los normalizadores de observaciones y acciones.

El entrenamiento parte de cinco datasets: teleoperacion con SOBOL (`c00-teleop-sobol`), dos rondas de DAgger generadas por el propio agente (`c01-dagger-mulligan`, `c02-dagger-mulligan`) y rollouts de politica (`c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts`). La celda de campana indica el uso de "cf human only", es decir, datos humanos de correccion filtrados. Se entrenan cinco semillas independientes hasta el paso 150001, con configuraciones de ejecucion referenciadas en el repositorio de codigo de Mulligan (`release/run-configs/...`), que permiten reproducir cada checkpoint. No se documentan en la informacion disponible el numero de tokens ni la composicion exacta del dataset.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-narrow`: genera acciones a partir del estado del entorno.
- Modelado de distribuciones multimodales de acciones gracias al actor de difusion.
- Mejora sobre datos offline: la combinacion con DAgger y rollouts de politica permite refinar la politica mas alla de la teleoperacion inicial.
- Evaluacion reproducible: cinco semillas con resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval`.
- Inferencia state-based, sin necesidad de vision por computador ni procesamiento de lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Benchmark de offline RL en robotica**: usar los cinco checkpoints como referencia (baseline) para comparar nuevos algoritmos o recetas de datos en la misma tarea y rejilla de evaluacion, aprovechando que los resultados por rollout estan publicados.
- **Estudio de varianza entre semillas**: analizar la dispersion de tasas de exito (94,6 %–96,1 %) para estimar la robustez del algoritmo frente a la inicializacion, algo critico antes de trasladar una receta a un entorno real.
- **Investigacion en IDQL e IQL**: el checkpoint permite inspeccionar el comportamiento del actor de difusion y del critico escalar, o servir de inicializacion para experimentos de fine-tuning con nuevos datos.
- **Generacion de datos sinteticos de politica**: ejecutar el agente en el simulador para producir rollouts etiquetados que alimenten posteriores rondas de DAgger, replicando el pipeline c01/c02 documentado.
- **Validacion de pipelines de simulacion**: integrar el checkpoint en un entorno de evaluacion automatizada (rejilla de estados iniciales, 8000 rollouts) para verificar la infraestructura antes de entrenar modelos propios.
- **Docencia y divulgacion**: ilustrar un caso completo de offline RL con actor de difusion, incluidos normalizadores, configuraciones de ejecucion y evaluacion estadistica por semilla.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 7666 | 95,83 % |
| seed-2 | 8000 | 7687 | 96,09 % |
| seed-3 | 8000 | 7585 | 94,81 % |
| seed-4 | 8000 | 7653 | 95,66 % |
| seed-5 | 8000 | 7566 | 94,58 % |

No se han publicado resultados comparativos frente a otros algoritmos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es considerablemente menor.
- GPU recomendadas: no disponible; al ser una politica state-based de difusion, es probable que quepa en GPU consumer, pero no se confirma en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r02-mulligan-idql | IDQL (difusion + IQL) | sim-square-narrow | no aplica | MIT | Hugging Face |
| Otros brazos de la campana Mulligan R2 | no disponible | sim-square-narrow | no aplica | no disponible | no disponible |
| Alternativas externas de offline RL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`) y de un unico simulador; no es generalizable a otros entornos sin reentrenamiento.
- Modelo state-based: no procesa imagenes ni texto; requiere un pipeline que produzca observaciones en el mismo formato y normalizacion que `stats.json`.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Riesgo de sobreajuste al simulador y a la rejilla de evaluacion; el rendimiento en un robot real no esta documentado.
- No se documentan sesgos, pero al derivar de teleoperacion humana y DAgger puede heredar sesgos de las trayectorias humanas.
- No hay informacion sobre cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.
- La licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion fuera de simulacion exige pruebas propias antes de cualquier aplicacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-mulligan-idql
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
