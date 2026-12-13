# mulligan/sim-square-broad-r02-auto-iql-n32-idql

## Resumen

sim-square-broad-r02-auto-iql-n32-idql es un agente de control robotico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) para la tarea de simulacion `sim-square-broad`. Lo publica el proyecto Mulligan, una plataforma de evaluacion de politicas de aprendizaje por refuerzo, dentro de su campana de experimentos `square_broad_r2_auto_iql_n32`. No es un modelo de lenguaje: es una politica de control que mapea observaciones del entorno a acciones motoras.

Tecnicamente combina un actor de difusion (que modela la distribucion de acciones) con un critico IQL escalar (que estima el valor de las acciones para filtrar las muestras del actor). El repositorio contiene cinco checkpoints, uno por semilla (semillas 1 a 5), todos en el paso de entrenamiento 250001, empaquetados como un fichero `policy.pt` de PyTorch junto con `stats.json` para la normalizacion de observaciones y acciones.

Su relevancia es acotada pero clara para quien investiga RL offline y robotica: ofrece una politica reproducible con evaluacion publica sobre una rejilla de estados iniciales retenidos, con resultados por rollout accesibles en un dataset aparte. No hay pesos preentrenados de proposito general ni capacidades lingueisticas; su utilidad esta en la comparacion de algoritmos y en la replicacion de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico IQL escalar (agente state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: politica de control por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y `stats.json` con normalizadores |
| Tarea | `sim-square-broad` (entorno de simulacion) |
| Ronda del modelo | R2 |
| Brazo experimental | auto-iql-n32 |
| Celda de campana | `square_broad_r2_auto_iql_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion produce candidatos de accion a partir del estado observado y un critico escalar entrenado con Implicit Q-Learning puntua esos candidatos; la accion ejecutada es la mejor valorada segun el critico. Este diseno permite aprender de datos offline heterogeneos (teleoperacion y rollouts de politicas previas) sin requerir interaccion online durante el entrenamiento, y evita el sesgo de sobreestimacion tipico de los metodos de Q-learning puros mediante el objetivo implicito de IQL.

Los datos de entrenamiento proceden de tres conjuntos: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion) y dos tandas de rollouts de politica (`c01` y `c02`, generadas por el agente auto-iql-n32). El modelo se entrena hasta el paso 250001 y se publican cinco semillas independientes, lo que permite medir la varianza entre ejecuciones. No se detalla en la informacion disponible el numero de transiciones, la composicion exacta del dataset ni si hubo etapas adicionales de ajuste; las configuraciones de ejecucion completas residen en el repositorio de codigo de Mulligan, cuyas recetas permiten reentrenar cada checkpoint.

## Capacidades

- Control robotico state-based en la tarea de simulacion `sim-square-broad`: genera acciones a partir de observaciones del entorno.
- Aprendizaje offline por refuerzo: la politica se entrena sin interaccion con el entorno durante el entrenamiento.
- Actor de difusion para modelar distribuciones multimodales de acciones, con seleccion final mediante critico IQL.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuracion de ejecucion publicada.
- Evaluacion publica por rollout: resultados desagregados en el dataset `sim-square-broad-r00-r03-eval`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en RL offline: usar el checkpoint como linea base reproducible de IDQL frente a otros algoritmos (IQL, CQL, TD3+BC) sobre la misma tarea y rejilla de evaluacion.
- Replicacion de experimentos: las recetas del repositorio de Mulligan permiten reentrenar cada semilla y verificar los resultados publicados.
- Analisis de varianza entre semillas: los cinco checkpoints con el mismo paso de entrenamiento permiten estudiar la estabilidad del algoritmo sin cambiar hiperparametros.
- Generacion de datos sinteticos de politica: desplegar el agente en el simulador para producir nuevos rollouts etiquetados, como los datasets `c01` y `c02` ya publicados.
- Estudio de seleccion de acciones con critico: comparar el comportamiento del actor de difusion con y sin filtrado del critico IQL para analizar el efecto del reranking.
- Docencia y divulgacion: ejemplo compacto de un pipeline completo de RL offline con datos de teleoperacion, entrenamiento, evaluacion y publicacion de artefactos.
- Integracion en pipelines de evaluacion automatizada: cargar `policy.pt` y `stats.json` en un bucle de simulacion para medir tasas de exito sobre estados iniciales retenidos.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales retenidos (`sim-square-broad-r00-r03-eval`), con 32 estados iniciales por semilla y 30000 rollouts totales por semilla:

| Semilla | N (estados iniciales) | Exitos / rollouts | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 16735 / 30000 | 55,78 % |
| seed-2 | 32 | 16670 / 30000 | 55,57 % |
| seed-3 | 32 | 16813 / 30000 | 56,04 % |
| seed-4 | 32 | 18778 / 30000 | 62,59 % |
| seed-5 | 32 | 17369 / 30000 | 57,90 % |

La tasa media entre semillas es del 57,58 %, con un rango de 55,57 % a 62,59 %. No se han publicado en la informacion disponible resultados comparativos con otros algoritmos sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 1,4 GB e incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser una politica de control de baja dimensionalidad, no requiere GPU de datacenter; una GPU consumer es suficiente en la practica.
- Cabida en GPU consumer: previsiblemente si, dado el tamano reducido de los pesos, aunque no hay mediciones publicadas.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) junto con `stats.json` en un bucle de simulacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia implica muestreo del actor de difusion, cuyo coste depende del numero de pasos de difusion configurado, dato no publicado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros algoritmos (IQL puro, CQL, TD3+BC, SAC offline) sobre la misma tarea y rejilla de evaluacion, por lo que no es posible establecer una comparativa numerica fiable. Como referencia cualitativa:

| Modelo | Algoritmo | Tarea | Semillas publicadas | Licencia |
|---|---|---|---|---|
| sim-square-broad-r02-auto-iql-n32-idql | IDQL (actor de difusion + critico IQL) | sim-square-broad | 5 | MIT |
| Otros brazos de la campana Mulligan | no disponible | sim-square-broad | no disponible | no disponible |
| Algoritmos IQL/CQL de referencia | IQL / CQL | tareas D4RL | no disponible | no disponible |

## Limitaciones y advertencias

- Especificidad de tarea: la politica esta entrenada exclusivamente para `sim-square-broad`; no generaliza a otros entornos ni a robotica real sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Varianza entre semillas apreciable: la tasa de exito oscila entre el 55,57 % y el 62,59 %, lo que implica que el rendimiento depende de la semilla elegida.
- Rendimiento moderado: en torno al 58 % de exito medio, insuficiente para despliegues que exijan alta fiabilidad.
- Riesgo de sobreajuste al dataset offline: al ser RL offline, la calidad depende de la cobertura de los datos de teleoperacion y rollouts; estados fuera de distribucion pueden degradar el comportamiento.
- Sesgos del dataset de teleoperacion: las demostraciones humanas pueden introducir sesgos de estilo de control que la politica reproduce.
- Advertencia de seguridad al cargar pesos: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor registra el SHA-256 de cada fichero en `release.json`.
- Licencia MIT: permite uso comercial y modificacion, pero no hay garantias ni soporte del autor.
- Ausencia de datos de hardware y latencia: dificulta la planificacion de despliegues en produccion sin mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-idql
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
