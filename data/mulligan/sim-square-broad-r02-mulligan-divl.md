# mulligan/sim-square-broad-r02-mulligan-divl

## Resumen

`sim-square-broad-r02-mulligan-divl` es un agente de control robotico basado en estado (state-based) publicado por el proyecto Mulligan dentro de su campana de evaluacion `sim-square-broad`. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo compuesta por un actor de difusion congelado, heredado del checkpoint `sim-square-broad-r02-mulligan-idql`, y un critico DIVL (distributional implicit Q-learning en su variante distribuida) entrenado en esta ronda R2. El artefacto distribuido incluye `policy.pt` y `stats.json` para cada una de las cinco semillas (1 a 5), con el paso de entrenamiento 250001.

El problema que resuelve es el control de un manipulador en la tarea simulada `sim-square-broad`, una variante de tarea de alcance/colocacion en un entorno cuadrado amplio. La relevancia practica esta en que forma parte de una infraestructura de evaluacion comparativa (Policy Arena) con datos de teleoperacion, DAgger y rollouts de politica, lo que permite reproducir el entrenamiento y comparar brazos de la campana con criterios homogeneos.

El modelo se publica bajo licencia MIT, con un repositorio de 1,4 GB que contiene los pesos por semilla. Los resultados de evaluacion sobre una rejilla de estados iniciales retenidos muestran tasas de exito muy altas, en torno al 82 % de media (24.696 a 24.840 exitos sobre 30.000 rollouts por semilla), lo que lo situa como un candidato solido para experimentos de imitacion y refuerzo en robotica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente actor-critico: actor de difusion congelado + critico DIVL distribuido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de secuencia de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La politica combina un actor de difusion congelado, procedente del modelo `sim-square-broad-r02-mulligan-idql`, con un critico DIVL que modela la distribucion del retorno en lugar de un valor escalar. El entrenamiento se organiza por semillas independientes (1 a 5), cada una con su propio fichero de configuracion en `release/run-configs/sim-square-broad-r02-mulligan-divl__seed-N.json` y su propio checkpoint en la carpeta `seed-N`. El paso de entrenamiento registrado es 250001, lo que sugiere un entrenamiento prolongado con evaluaciones intermedias.

Los datos de entrenamiento combinan teleoperacion (dataset `sim-square-broad-c00-teleop-sobol`), agregacion de datos tipo DAgger en dos iteraciones (`c01-dagger-mulligan` y `c02-dagger-mulligan`) y rollouts de politica (`c01-sobol-policy-rollouts` y `c02-mulligan-policy-rollouts`). Esta mezcla de datos humanos y datos generados por el propio agente es la innovacion metodologica principal: el critico DIVL se entrena sobre distribuciones de retorno derivadas de rollouts, mientras el actor permanece fijo, lo que estabiliza el aprendizaje y permite comparar el efecto del critico sin reentrenar la politica base. El SHA-256 de cada fichero queda registrado en `release.json` para verificacion de procedencia.

## Capacidades

- Control robotico state-based en el entorno simulado `sim-square-broad`: genera acciones a partir del estado del entorno.
- Politica de difusion para generacion de acciones multimodales, adecuada para tareas con multiples soluciones validas.
- Critico DIVL que estima la distribucion del retorno, util para seleccion y evaluacion de acciones.
- Entrenamiento reproducible por semilla con configuraciones versionadas.
- Integracion con el ecosistema Mulligan de datasets y evaluacion (Policy Arena).
- No soporta tool calling, function calling, agentes multi-paso linguisticos ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el par actor congelado y critico DIVL permite aislar el efecto del critico sobre una politica fija, comparando semillas con el mismo paso de entrenamiento.
- Reproduccion de experimentos de robotica simulada: los run-configs publicados y el `release.json` con hashes permiten reconstruir cada checkpoint y verificar que los resultados coinciden.
- Benchmarking de metodos de imitacion: los datasets de teleoperacion y DAgger asociados sirven como linea base para comparar nuevas tecnicas de agregacion de datos.
- Estudio de agregacion tipo DAgger: las dos iteraciones (`c01` y `c02`) documentan como mejora la politica al incorporar correcciones humanas, lo que permite analizar la curva de rendimiento.
- Evaluacion estandarizada en Policy Arena: el modelo puede registrarse como brazo de la campana y compararse contra otras variantes de la misma tarea con la misma rejilla de estados iniciales.
- Docencia y formacion en RL robotico: el tamano manejable del repositorio (1,4 GB) y la separacion clara entre actor, critico y datos facilitan su uso en cursos practicos.
- Analisis de robustez entre semillas: las cinco semillas con tasas de exito entre 24.527 y 24.840 sobre 30.000 permiten estudiar la varianza del metodo.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales retenidos, 30.000 rollouts por semilla:

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30.000 | 24.696 | 82,32 % |
| seed-2 | 30.000 | 24.840 | 82,80 % |
| seed-3 | 30.000 | 24.789 | 82,63 % |
| seed-4 | 30.000 | 24.527 | 81,76 % |
| seed-5 | 30.000 | 24.692 | 82,31 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para PyTorch; una RTX 4090 o superior es holgada para inferencia de una politica de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas, dado el tamano del artefacto.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La evaluacion reporta 30.000 rollouts por semilla, pero no se publican tiempos por rollout.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| sim-square-broad-r02-mulligan-divl | Actor de difusion + critico DIVL | no disponible | no aplica | 81,76-82,80 % exito | MIT |
| sim-square-broad-r02-mulligan-idql | Actor de difusion (IDQL) | no disponible | no aplica | no disponible en esta ficha | MIT (presumible) |
| Otros brazos de la campana sim-square-broad | Politicas RL variadas | no disponible | no aplica | no disponible | no disponible |

La comparacion detallada con alternativas de la misma categoria requiere consultar Policy Arena, donde se publican las evaluaciones de los distintos brazos de la campana. No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con modelos externos al proyecto.

## Limitaciones y advertencias

- Modelo especifico de una tarea simulada (`sim-square-broad`); no generaliza a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta idiomas ni tool calling.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- No se documentan sesgos, pero al entrenarse con teleoperacion humana puede heredar sesgos de las trayectorias de los operadores.
- Riesgo de sobreajuste a la distribucion de estados iniciales de la rejilla de evaluacion; el rendimiento fuera de ella no esta caracterizado.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de teleoperacion subyacentes debe verificarse en los datasets enlazados.
- No se publican tiempos de inferencia ni requisitos de hardware explicitos, lo que complica la planificacion de despliegue en produccion.
- El actor esta congelado respecto al modelo IDQL padre; mejoras en el actor requieren reentrenar la politica base, no solo el critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-divl
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Actor padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
