# mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql

## Resumen

`mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql` es un agente de control robotico basado en estado (no en vision) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusion) para la tarea de simulacion `sim-square-narrow`. Lo desarrolla el proyecto Mulligan, una infraestructura de evaluacion y entrenamiento de politicas roboticas que publica checkpoints, configuraciones de ejecucion y datasets de rollouts en Hugging Face.

El modelo resuelve el problema de aprender una politica de manipulacion a partir de datos mixtos: teleoperacion humana, rollouts de politicas base y datos de tipo DAgger recogidos en tres campanas sucesivas (c00, c01, c02 y c03). La variante "baseline-with-c03-rollouts" incorpora rollouts de la campana c03 sobre el conjunto base, lo que la situa en la ronda R3 del ciclo de entrenamiento.

El repositorio ocupa 1,4 GB e incluye cinco checkpoints independientes (semillas 1 a 5) en formato PyTorch (`policy.pt`), junto con normalizadores en `stats.json` y un `release.json` con hashes SHA-256. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto en el sentido habitual de los LLM. Su relevancia esta en que documenta de forma reproducible una receta completa de aprendizaje por refuerzo offline con evaluacion exhaustiva sobre una rejilla de estados iniciales (8000 episodios por semilla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (implicit Q-learning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control por estado, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle), normalizadores en `stats.json` |
| Tarea | `sim-square-narrow` (manipulacion en simulacion) |
| Ronda de modelo | R3 |
| Semillas incluidas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un critico escalar entrenado con IQL (que evita consultar acciones fuera de la distribucion del dataset mediante expectiles) y un actor generativo de difusion que modela la distribucion de acciones condicionada al estado. La seleccion de accion combina el muestreo del actor de difusion con la evaluacion del critico, lo que permite filtrar candidatos de baja calidad sin necesidad de interaccion online. La entrada es el estado del entorno, no imagenes.

El entrenamiento usa datos de cuatro campanas: teleoperacion humana base (c00), rollouts de politica base (c01, c02, c03) y datos DAgger de las campanas c01, c02 y c03. La celda de campana declarada es `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`, lo que indica muestreo uniforme, ausencia de filtrado por critic (no_cf) y uso exclusivo de datos humanos mas rollouts, sin componentes adicionales. Cada semilla tiene su propio fichero de configuracion en `release/run-configs/` dentro del repositorio de codigo de Mulligan, y las recetas alli publicadas permiten reentrenar cada checkpoint. No se especifica en la informacion disponible el numero de transiciones, el tamano de las redes ni los hiperparametros concretos.

## Capacidades

- Control robotico por estado para la tarea `sim-square-narrow`: genera acciones continuas a partir del estado del entorno.
- Aprendizaje por refuerzo offline: la politica se extrae de un dataset fijo sin interaccion durante el entrenamiento.
- Soporte de datos heterogeneos: combina teleoperacion humana, rollouts de politica y datos DAgger.
- Evaluacion reproducible: cinco semillas independientes con resultados por episodio publicados en un dataset aparte.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de generacion de texto.

## Casos de uso

- Investigacion en RL offline: punto de partida reproducible para comparar IDQL frente a otros algoritmos (IQL puro, CQL, TD3+BC) sobre la misma tarea y los mismos datasets, con cinco semillas ya entrenadas.
- Reproduccion de experimentos: las configuraciones en `release/run-configs/` y el `release.json` con hashes SHA-256 permiten reentrenar y verificar cada checkpoint de forma exacta.
- Benchmark de manipulacion en simulacion: la rejilla de evaluacion de 8000 estados iniciales por semilla sirve como referencia para medir la varianza entre semillas de un mismo algoritmo.
- Estudio de DAgger en RL offline: los datasets c01, c02 y c03 con datos DAgger permiten analizar como la incorporacion iterativa de correcciones humanas afecta a la tasa de exito.
- Base para ajuste fino con datos propios: al ser un checkpoint PyTorch con licencia MIT, se puede reentrenar con nuevos datasets de la misma tarea o transferir el critico a variantes del entorno.
- Docencia y divulgacion: ejemplo completo y abierto de un pipeline de RL offline con evaluacion estadistica, util para cursos de robotica o aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados de evaluacion sobre rejilla de estados iniciales held-out, 8000 episodios por semilla:

| Semilla | Episodios | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 7448 | 93,10 % |
| seed-2 | 8000 | 7606 | 95,08 % |
| seed-3 | 8000 | 7373 | 92,16 % |
| seed-4 | 8000 | 7558 | 94,48 % |
| seed-5 | 8000 | 7575 | 94,69 % |

La media aritmetica de las cinco semillas es del 93,90 % y el rango entre la mejor y la peor es de 2,92 puntos porcentuales. No se han publicado en la informacion disponible resultados comparativos con otros algoritmos sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada uno es sustancialmente menor, pero no se detalla el tamano de las redes.
- GPU recomendadas: no especificadas. Al tratarse de un actor de difusion de estado, la inferencia requiere GPU para latencias bajas, pero tambien puede ejecutarse en CPU para evaluacion por lotes.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El actor de difusion implica varios pasos de denoising por accion, lo que condiciona la frecuencia de control alcanzable.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros algoritmos o checkpoints sobre la misma tarea y los mismos datasets, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, los agentes IDQL de este repositorio se situan en la misma familia que otras politicas de RL offline con actor generativo (por ejemplo, variantes de diffusion policy o de Q-learning conservador), pero sin datos publicados aqui no es posible establecer una comparacion de rendimiento, contexto ni licencia frente a alternativas concretas.

## Limitaciones y advertencias

- Especifico de tarea y entorno: solo valido para `sim-square-narrow` en simulacion; no se ha demostrado transferencia a un robot real ni a otras tareas.
- Entrada basada en estado: no procesa imagenes ni texto, lo que limita su aplicabilidad a entornos donde el estado completo este disponible.
- Varianza entre semillas: la tasa de exito oscila entre el 92,16 % y el 95,08 %, de modo que una unica semilla puede sobreestimar o subestimar el rendimiento real.
- Riesgo de sobreajuste al dataset: al ser RL offline, la politica puede explotar sesgos de la distribucion de datos y degradarse fuera de la rejilla de estados iniciales evaluada.
- Carga de pesos: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece ninguna garantia sobre el comportamiento del agente en produccion.
- Documentacion incompleta: no se publican numero de parametros, hiperparametros, composicion exacta de los datasets ni resultados frente a lineas base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts de politica base c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Datos DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Rollouts de politica base c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- Datos DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Rollouts de politica base c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts
- Datos DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
