# mulligan/sim-square-narrow-r01-baseline-idql

## Resumen

`mulligan/sim-square-narrow-r01-baseline-idql` es un agente de control robotico basado en el algoritmo IDQL (Implicit Q-Learning con actor de difusion) entrenado especificamente para la tarea de simulacion `sim-square-narrow`, una variante del clasico benchmark de manipulacion "square" del entorno de simulacion tipo Robosuite con tolerancia reducida. Lo publica el proyecto Mulligan, cuyo paper de referencia es arXiv:2610.05882, y forma parte de un conjunto de checkpoints organizados por rondas (R1), brazos experimentales ("baseline") y semillas (1 a 5).

El checkpoint contiene una politica de difusion como actor y un critico escalar IQL, almacenados en `policy.pt` junto con normalizadores en `stats.json`. No es un modelo de lenguaje: es un controlador de politica continua para entornos fisicos simulados, por lo que ni la longitud de contexto ni los idiomas aplican en el sentido habitual de los modelos fundacionales.

Es relevante porque muestra una receta reproducible de offline reinforcement learning con validacion exhaustiva: cada semilla se ha evaluado sobre 8.000 estados iniciales en una grilla de evaluacion held-out, con tasas de exito entre el 80,99 % y el 87,46 %. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion + critico escalar IQL (IDQL) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (politica de observaciones, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en `policy.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No aplica (control robotic) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json` de normalizacion |
| Tarea | `sim-square-narrow` (manipulacion en simulacion) |
| Ronda / brazo | R1 / baseline |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150.001 |
| Celda de campana | `square_narrow_r1_baseline_uniform_no_cf_human_only` |
| Tamano del repositorio | 1,4 GB |
| Pipeline HF | robotics |

## Arquitectura y entrenamiento

El agente sigue la formulacion IDQL: un critico de Q-learning implicito (IQL) estima valores sin evaluar acciones fuera del dataset, y una politica de difusion modela la distribucion de acciones condicionada al estado y al valor estimado. La model card indica explicitamente que el checkpoint es una "state-based IDQL agent", es decir, opera sobre observaciones de estado, no sobre imagenes.

El entrenamiento se realizo hasta el paso 150.001 y utiliza una mezcla de tres datasets publicados por el mismo autor: `sim-square-narrow-c00-teleop-baseline` (teleoperacion base), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de la politica base) y `sim-square-narrow-c01-dagger-baseline` (agregacion de datos con DAgger sobre la politica base). La celda de campana indica una configuracion "uniform, no cf, human only": muestreo uniforme, sin filtrado de conservatividad adicional (no cf) y con datos de origen humano en la parte base. Se publican cinco semillas independientes para medir varianza entre entrenamientos. No se detalla el numero de transiciones, la composicion exacta de observaciones ni el esquema de aumentos.

El paper arXiv:2610.05882 documenta la investigacion del proyecto Mulligan; la model card no proporciona el detalle de hiperparametros, que reside en los ficheros `release/run-configs/sim-square-narrow-r01-baseline-idql__seed-{1..5}.json` del repositorio de codigo.

## Capacidades

- Control de politica continua para la tarea `sim-square-narrow` en simulacion: produce acciones a partir del estado observado.
- Integracion en el benchmark Mulligan como brazo "baseline" de la ronda R1 para comparar contra otros algoritmos y configuraciones.
- Evaluacion reproducible: los resultados se registran en la grilla held-out de estados iniciales de 8.000 entradas y se publican en Policy Arena.
- Compatible con los tres datasets de entrenamiento publicados (teleoperacion, rollouts de politica y DAgger).
- Reproducibilidad entre semillas: cinco ejecuciones con configuraciones de run documentadas.
- No hay soporte de tool calling, agentes multi-paso, razonamiento textual, vision, audio ni capacidades multilingues, al no tratarse de un modelo de lenguaje.
- No se documenta un modo "thinking" ni etiquetas think: la model card no menciona nada al respecto.

## Casos de uso

- Evaluacion comparativa en investigación de offline RL: usar los cinco checkpoints de semilla para medir varianza del algoritmo IDQL en `sim-square-narrow` y comparar contra otros brazos de la campana R1 en Policy Arena.
- Entrenamiento de estudiantes por destilacion: emplear la politica como profesor para generar rollouts sobre los que entrenar controladores mas pequenos o modelos basados en vision.
- Inicializacion de pipelines DAgger: partir de estos checkpoints y recolectar datos de agregacion para mejorar variantes con observaciones distintas, siguiendo el flujo ya presente en el dataset `c01-dagger-baseline`.
- Referencia de linea base en entornos "square" con tolerancia reducida: repartir los 8.000 estados iniciales de la grilla de evaluacion para establecer tasas de exito por semilla y decidir si una nueva variante supera la linea base (80,99 %–87,46 %).
- Simulacion masiva para estudio de robustez: ejecutar los checkpoints en paralelo en un cluster de simulacion para caracterizar modos de fallo y regiones del espacio de estados donde la politica degrada.
- Seleccion de checkpoint para despliegue simulado: entre las cinco semillas, la semilla 5 obtiene la mejor tasa de exito (6.997/8.000) y puede servir de referencia por defecto, reservando las demas para analisis de incertidumbre.

## Benchmarks y rendimiento

Evaluacion sobre la grilla held-out de estados iniciales del dataset `sim-square-narrow-r00-r03-eval` (8.000 rollouts por semilla):

| Semilla | Dataset | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 1 | 6479/8000 | 80,99 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 1 | 6922/8000 | 86,53 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 1 | 6672/8000 | 83,40 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 1 | 6872/8000 | 85,90 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 1 | 6997/8000 | 87,46 % |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, por no tratarse de un modelo de lenguaje. La model card no aporta comparativas directas frente a otros algoritmos de la campana.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint `policy.pt` pesa una fraccion de los 1,4 GB del repositorio, pero no se indica el numero de parametros ni la huella en memoria.
- GPU recomendadas: no disponible. Son modelos de politicas para simulacion, por lo que el cuello de botella suele ser la ejecucion masiva del simulador y no la memoria del modelo.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano de los ficheros y la naturaleza de politica de difusion pequena, es plausible, pero no se confirma en la model card.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` y `stats.json`); no se publican versiones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta categoria.
- Latencia y throughput: no disponibles.
- Nota de seguridad: la model card advierte de que los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

No se dispone de datos de otros brazos de la campana Mulligan ni de checkpoints publicos comparables en la informacion proporcionada; por tanto, no se puede construir una tabla comparativa con alternativas concretas. No disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-baseline-idql | No disponible | No aplica | 80,99 %–87,46 % en grilla held-out (5 semillas) | MIT | Hugging Face |
| Alternativas de la misma campana | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser una politica entrenada con datos humanos de teleoperacion y rollouts de una politica base, hereda el sesgo de esa distribucion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es que la politica genere trayectorias fuera de la distribucion de entrenamiento en estados no vistos.
- Generalizacion fuera de entorno: entrenado exclusivamente para `sim-square-narrow`; no se garantiza transferencia a otras tareas ni a un entorno fisico real.
- Varianza entre semillas: el rango observado (80,99 % a 87,46 %) es notable; conviene usar el conjunto de semillas como cota de incertidumbre, no una unica ejecucion.
- Limitacion de contexto: no aplica como ventana de tokens; la politica usa solo el estado observado y no una historia larga.
- Restricciones de licencia: MIT, permite uso comercial con atribucion y sin garantia explicita.
- Caveat de seguridad en produccion: los checkpoints son pickles de PyTorch; cargarlos solo desde fuentes fiables. El repositorio registra el SHA-256 de cada fichero en `release.json`.
- Caveat documental: la model card no detalla parametros totales, arquitectura exacta del actor de difusion ni hiperparametros de entrenamiento; hay que consultar el codigo y los run configs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-idql
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Evaluaciones: https://arena.mulligan.page
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de politica base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset DAgger de linea base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval

Nota: los resultados de busqueda web devueltos corresponden a paginas no relacionadas (restaurante, terapia manual, golf y torneos de cartas) y no se han incluido como enlaces relevantes.
