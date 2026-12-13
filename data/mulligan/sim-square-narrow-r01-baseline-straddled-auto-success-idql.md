# mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql

## Resumen

`sim-square-narrow-r01-baseline-straddled-auto-success-idql` es un agente de control robotico basado en aprendizaje por refuerzo offline, publicado por el usuario `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es una politica entrenada para resolver la tarea de simulacion `sim-square-narrow`, un entorno de manipulacion robotica en el que el agente debe operar sobre una pieza cuadrada en un espacio estrecho. El checkpoint se distribuye en formato PyTorch (`.pt`) junto con ficheros de normalizacion `stats.json`.

Tecnicamente implementa IDQL (Implicit Diffusion Q-Learning), un algoritmo que combina un actor de difusion con un critico escalar IQL. Es decir, la politica genera acciones mediante un proceso de difusion condicionado por el estado, mientras que el critico estima el valor de las acciones candidatas para seleccionar la mejor. El repositorio incluye cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001, lo que permite evaluar la varianza entre ejecuciones.

Su relevancia es acotada pero clara para quien investiga RL offline aplicado a robotica: ofrece un baseline reproducible con datos de teleoperacion, rollouts de politica y DAgger, y esta vinculado a un conjunto de evaluaciones publicadas en Policy Arena. El tamano del repositorio es de 1,4 GB, coherente con cinco checkpoints de un modelo pequeno de difusion mas los normalizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de robotica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) mas `stats.json` con normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R1 |
| Brazo experimental | `baseline-straddled-auto-success` |
| Celda de campana | `square_narrow_r1_baseline_uniform_no_cf_straddled_auto_success` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que modela la distribucion de acciones condicionada al estado y un critico escalar entrenado con Implicit Q-Learning que puntua las muestras del actor. En inferencia se generan varias acciones candidatas mediante el proceso de difusion y se selecciona la de mayor valor segun el critico, lo que introduce un mecanismo de filtrado tipo rejection sampling sobre la politica generativa. No se dispone de datos sobre el numero exacto de parametros, capas o pasos de difusion del actor.

El entrenamiento se realizo sobre tres conjuntos de datos del proyecto: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperacion), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la politica base) y `sim-square-narrow-c01-dagger-baseline` (datos agregados mediante DAgger). Se entrenaron cinco semillas hasta el paso 150001, y cada checkpoint tiene su fichero de configuracion de ejecucion asociado en el repositorio de codigo de Mulligan, lo que permite reproducir el entrenamiento. No se documentan detalles sobre composicion exacta del dataset, numero de transiciones ni hiperparametros en la informacion disponible.

## Capacidades

- Control robotico de manipulacion en simulacion para la tarea `sim-square-narrow`.
- Generacion de acciones continuas mediante actor de difusion condicionado por estado.
- Seleccion de acciones guiada por critico IQL (evaluacion de multiples candidatas por paso).
- Aprendizaje offline a partir de datos mixtos: teleoperacion, rollouts de politica y DAgger.
- Evaluacion multi-semilla para estimar robustez y varianza del entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No dispone de capacidades multilingues, vision ni audio documentadas.

## Casos de uso

- Reproduccion de baselines en RL offline: los cinco checkpoints y sus configuraciones permiten replicar el experimento y comparar contra nuevas variantes del agente en la misma tarea.
- Investigacion en algoritmos de difusion para politica: sirve como referencia IDQL para medir el efecto de cambios en el actor, el critico o el muestreo de acciones.
- Estudio de DAgger en robotica simulada: el uso de datos `c01-dagger-baseline` permite analizar como la agregacion de datos mejora la politica frente a la teleoperacion pura.
- Evaluacion de robustez entre semillas: al incluir seed-1 a seed-5, se puede cuantificar la varianza del rendimiento y detectar inestabilidades del entrenamiento.
- Punto de partida para fine-tuning en tareas estrechas: el checkpoint puede inicializar politicas para entornos de manipulacion con espacio reducido y luego ajustarse con datos propios.
- Benchmarking interno en laboratorios de robotica: integrable en pipelines de evaluacion automatizada contra Policy Arena para comparar agentes de la misma campana.
- Docencia en aprendizaje por refuerzo offline: ejemplo completo y licenciado en MIT de un agente IDQL con datos y configuraciones publicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el dataset de evaluacion `sim-square-narrow-r00-r03-eval`, pero no incluye metricas numericas de exito, retorno ni comparaciones en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,4 GB, por lo que un unico checkpoint es previsiblemente mucho menor y cabe en GPUs de consumo, pero no se confirma el tamano por checkpoint.
- GPU recomendadas: no disponibles. Por el perfil de la tarea (control continuo en simulacion), una GPU de consumo moderna es suficiente en la mayoria de casos, aunque no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes IDQL comparables ni resultados de la campana que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Especifico de una unica tarea (`sim-square-narrow`); no es un modelo general y no debe reutilizarse fuera de ese entorno sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades conversacionales.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican al paradigma del modelo.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar la procedencia de los datasets asociados antes de un despliegue productivo.
- No hay metricas publicas de rendimiento en la informacion disponible, por lo que no se puede garantizar el nivel de exito de la politica sin evaluarla.
- El modelo se entreno hasta el paso 150001; no se indica si converge o si existen checkpoints intermedios utiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
