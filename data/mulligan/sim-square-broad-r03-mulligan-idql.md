# mulligan/sim-square-broad-r03-mulligan-idql

## Resumen

sim-square-broad-r03-mulligan-idql es un agente de control robotico basado en el algoritmo IDQL (Implicit Diffusion Q-Learning), publicado por el proyecto Mulligan. No se trata de un modelo de lenguaje, sino de una politica de aprendizaje por refuerzo offline para una tarea de manipulacion simulada denominada sim-square-broad. El checkpoint combina un actor de difusion con un critico escalar IQL, y se distribuye en formato PyTorch junto con ficheros de normalizacion de estadisticas.

El modelo se enmarca en la ronda R3 de la campana de experimentos Mulligan, con cinco semillas de entrenamiento independientes (seed-1 a seed-5) entrenadas hasta el paso 250001. Su relevancia radica en que forma parte de una infraestructura de evaluacion comparativa (Policy Arena) que publica resultados por rollout, lo que permite reproducir y auditar el rendimiento de politicas de RL offline en entornos simulados.

La ficha se elabora a partir exclusivamente de la model card y los metadatos disponibles en Hugging Face. No hay informacion publicada sobre arquitectura interna detallada, numero de parametros ni composicion exacta del dataset, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (politica de RL offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado de entrada depende de la tarea sim-square-broad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt` por semilla) y `stats.json` con normalizadores |
| Tarea | sim-square-broad |
| Ronda del modelo | R3 |
| Celda de campana | `square_broad_r3_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1.4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico escalar entrenado con Implicit Q-Learning para estimar el valor de las acciones sin requerir consultas al entorno. La seleccion de accion se realiza muestreando candidatas del actor de difusion y eligiendo la de mayor valor segun el critico. La model card no detalla la profundidad de la red, el numero de pasos de difusion ni las dimensiones del espacio de estados y acciones.

El entrenamiento combina datos de teleoperacion (c00-teleop-sobol), datos de intervencion humana tipo DAgger en tres iteraciones (c01, c02 y c03) y rollouts de politicas previas (c01-sobol-policy-rollouts, c02 y c03-mulligan-policy-rollouts). La celda de campana indica el uso de "cf human only", es decir, correcciones humanas unicamente. No se especifica el numero total de transiciones, la composicion proporcional del dataset ni si se aplicaron tecnicas adicionales de regularizacion o aumento de datos. Cada semilla dispone de un fichero de configuracion de ejecucion en el repositorio de codigo de Mulligan que permite reentrenar el checkpoint.

## Capacidades

- Control robotico en simulacion para la tarea sim-square-broad: genera acciones a partir del estado observado.
- Aprendizaje por refuerzo offline: no requiere interaccion con el entorno durante el entrenamiento.
- Mejora iterativa mediante DAgger: incorpora correcciones humanas en tres rondas sucesivas.
- Seleccion de acciones guiada por critico: el actor de difusion propone y el critico IQL filtra.
- Reproducibilidad por semilla: cinco checkpoints independientes con resultados de evaluacion publicados por rollout.
- Normalizacion de observaciones y acciones incluida en `stats.json`.
- No soporta tool calling, agentes multi-paso linguisticos, vision general ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL offline: el checkpoint sirve como referencia del brazo "mulligan" en la ronda R3 para comparar contra otras politicas en Policy Arena, usando el dataset de evaluacion con 30000 rollouts por semilla.
- Reproduccion de experimentos: los ficheros de configuracion de ejecucion permiten reentrenar cada semilla y verificar los resultados publicados, util para auditoria cientifica.
- Estudio de estabilidad entre semillas: las cinco semillas con tasas de exito entre 25368/30000 y 26727/30000 permiten analizar la varianza del algoritmo IDQL en esta tarea.
- Generacion de datos sinteticos de politica: los rollouts del agente pueden emplearse como datos de entrenamiento para iteraciones posteriores de DAgger, tal como se hizo en las campanas c02 y c03.
- Prototipado de pipelines de robotica simulada: integracion del checkpoint en entornos de simulacion compatibles con la tarea sim-square-broad para pruebas de control antes de transferir a hardware.
- Investigacion sobre difusion aplicada a control: el par actor de difusion y critico IQL es un caso de estudio concreto para analizar el coste de muestreo y la calidad de las acciones generadas.
- Docencia en aprendizaje por refuerzo: ejemplo reproducible de RL offline con datos heterogeneos (teleoperacion, DAgger y rollouts) y licencia permisiva.

## Benchmarks y rendimiento

Evaluacion en rejilla de estados iniciales retenidos (dataset sim-square-broad-r00-r03-eval), con 30000 rollouts por semilla:

| Semilla | Exitos / Total | Tasa de exito |
|---|---|---|
| seed-1 | 25547/30000 | 85,16 % |
| seed-2 | 25555/30000 | 85,18 % |
| seed-3 | 26727/30000 | 89,09 % |
| seed-4 | 25849/30000 | 86,16 % |
| seed-5 | 25368/30000 | 84,56 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es linguistico. No hay comparativas con otros algoritmos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1.4 GB, pero el tamano de un unico checkpoint no se especifica; al ser una red de politica para una tarea simulada, es previsible que quepa en GPU de consumo, aunque no hay dato confirmado.
- GPU recomendadas: no disponible. Para entrenamiento con 250001 pasos y muestreo de difusion se recomienda una GPU dedicada, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, sin confirmacion oficial.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores de `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste dependera del numero de pasos de difusion y del hardware, parametros no publicados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de la misma tarea ni resultados comparativos con algoritmos alternativos (por ejemplo, IQL puro, CQL o TD3+BC) en la campana Mulligan.

## Limitaciones y advertencias

- Especifico de una unica tarea simulada (sim-square-broad); no es transferible directamente a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Los `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- Tasa de exito no perfecta (entre el 84,56 % y el 89,09 % segun semilla): existe un porcentaje relevante de fallos en la rejilla de evaluacion.
- Varianza entre semillas de hasta 4,5 puntos porcentuales, lo que exige reportar intervalos y no un unico resultado.
- No se documentan sesgos del dataset ni cobertura de estados; el rendimiento fuera de la distribucion de estados iniciales evaluada es desconocido.
- Licencia MIT, permisiva para uso comercial, pero sin garantias del autor sobre idoneidad en produccion.
- Sin informacion sobre latencia en tiempo real, imprescindible para decidir su uso en control fisico.
- Los resultados provienen de simulacion; no hay evidencia de transferencia a robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan
- Dataset rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
