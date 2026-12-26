# mulligan/sim-square-broad-r02-sobol-no-cf-idql

## Resumen

`sim-square-broad-r02-sobol-no-cf-idql` es un agente de aprendizaje por refuerzo offline para robotica basado en estados, publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). Implementa IDQL (Implicit Diffusion Q-Learning): un actor de difusion combinado con un critico escalar IQL, orientado a la tarea de simulacion `sim-square-broad` en su ronda de modelo R2 y brazo experimental `sobol-no-cf` (muestreo Sobol sin correccion por filtro, celula `square_broad_r2_sobol_no_cf_human_only`).

No es un modelo de lenguaje: es una politica de control encapsulada en un checkpoint PyTorch (`policy.pt`) acompanado de normalizadores (`stats.json`). El repositorio pesa 1,4 GB e incluye cinco semillas de entrenamiento (seed-1 a seed-5) en la iteracion 250001, lo que permite medir varianza entre ejecuciones. Su relevancia radica en que documenta de forma reproducible un protocolo completo de entrenamiento offline con datos de teleoperacion, DAgger y rollouts de politica, con evaluacion registrada en Policy Arena y trazabilidad SHA-256 de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL), politica basada en estados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores JSON (`stats.json`) |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico escalar entrenado con IQL (Implicit Q-Learning) que sirve para seleccionar entre las muestras generadas por el actor. La entrada es el estado del entorno de simulacion (`sim-square-broad`) y la salida es la accion de control; no se emplea informacion visual ni texto. El checkpoint publicado corresponde al paso de entrenamiento 250001 y se replica para las semillas 1 a 5.

Los datos de entrenamiento proceden de cinco conjuntos del organismo `mulligan`: `sim-square-broad-c00-teleop-sobol` (teleoperacion), `sim-square-broad-c01-dagger-sobol-no-cf` y `sim-square-broad-c02-dagger-sobol-no-cf` (agregacion de datos tipo DAgger sin correccion por filtro), `sim-square-broad-c01-sobol-policy-rollouts` y `sim-square-broad-c02-mulligan-policy-rollouts` (rollouts de politica). El brazo `sobol-no-cf` indica uso de muestreo cuasi-aleatorio Sobol sin el componente de correccion por filtro; la celula se etiqueta como `human_only`. Las configuraciones exactas de cada semilla estan en `release/run-configs/*.json` del repositorio de codigo, y cada fichero lleva su SHA-256 registrado en `release.json`. No se dispone de datos sobre volumen total de transiciones, composicion porcentual del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Generacion de acciones de control continuo a partir de estados en el entorno de simulacion `sim-square-broad`.
- Aprendizaje por refuerzo offline a partir de datos mixtos de teleoperacion, DAgger y rollouts de politica.
- Seleccion de acciones mediante critico IQL sobre muestras del actor de difusion.
- Multiples semillas entrenadas (1 a 5) para analisis de varianza y reproducibilidad.
- Evaluacion publicada y trazable en Policy Arena.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling: es una politica de robotica, no un modelo de lenguaje.

## Casos de uso

- Control de manipulacion en simulacion: cargar `policy.pt` y `stats.json` en el entorno `sim-square-broad` para ejecutar la politica entrenada y comparar su rendimiento frente a las cinco semillas disponibles.
- Investigacion en RL offline: usar el checkpoint como referencia reproducible en experimentos con IDQL, IQL o metodos de difusion para politicas, ya que se publican configuraciones y hashes de cada ejecucion.
- Analisis de varianza entre semillas: evaluar las diferencias de rendimiento entre seed-1 y seed-5 para estimar la sensibilidad del algoritmo a la inicializacion.
- Estudio de agregacion de datos DAgger: comparar el efecto de los conjuntos `dagger-sobol-no-cf` frente a teleoperacion pura midiendo el rendimiento en Policy Arena.
- Generacion de datos sinteticos de politica: emplear el agente para producir rollouts que alimenten iteraciones posteriores del ciclo de entrenamiento (como los datasets `mulligan-policy-rollouts`).
- Base para transferencia a robot real: servir como punto de partida para ajuste fino o destilado hacia un entorno fisico equivalente, siempre que la tarea y el espacio de estados coincidan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Policy Arena (https://arena.mulligan.page) y al dataset de evaluacion `mulligan/sim-square-broad-r00-r03-eval`, pero no incluye cifras de exito ni metricas numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB, pero ese tamano incluye los cinco checkpoints y los normalizadores; el consumo en inferencia depende del tamano real de la red, que no se detalla.
- GPU recomendadas: no disponible. Al tratarse de una politica de difusion de tamano moderado, es probable que cualquier GPU consumer reciente sea suficiente, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; el tamano del repositorio (1,4 GB) sugiere que si, sin datos oficiales.
- Opciones de despliegue: PyTorch en entorno de confianza (los `.pt` son pickles; cargarlos solo en entornos confiables). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-sobol-no-cf-idql` | IDQL, actor de difusion + critico IQL | no disponible | no aplica | MIT | Hugging Face (mulligan) |
| Otros brazos de la misma campana Mulligan (p. ej. variantes `sobol` con correccion por filtro) | IDQL / RL offline | no disponible | no aplica | MIT | Hugging Face (mulligan) |
| Agentes IQL o CQL clasicos para `sim-square-broad` | RL offline con critico escalar | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-broad`) y de un unico entorno de simulacion; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no procesa texto, imagenes ni audio.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza para evitar ejecucion de codigo arbitrario.
- Los normalizadores `stats.json` deben emparejarse con el checkpoint correspondiente; usar estadisticas de otra semilla o ejecucion puede degradar el rendimiento.
- El brazo `sobol-no-cf` prescinde de la correccion por filtro; conviene comparar con las variantes con correccion antes de adoptarlo en produccion.
- No hay metricas de rendimiento publicadas en la informacion disponible, por lo que no se puede afirmar su superioridad frente a otras politicas.
- Licencia MIT: permite uso comercial y modificacion, con obligacion de incluir el aviso de copyright y la licencia.
- Los resultados proceden de simulacion; la transferencia a robot real requiere validacion adicional no documentada aqui.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-broad-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset `sim-square-broad-c01-dagger-sobol-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-no-cf
- Dataset `sim-square-broad-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset `sim-square-broad-c02-dagger-sobol-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-no-cf
- Dataset `sim-square-broad-c02-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset de evaluacion `sim-square-broad-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
