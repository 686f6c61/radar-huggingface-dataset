# drwahl/g05_so101_block_stack_sim

## Resumen

g05_so101_block_stack_sim es un ajuste fino del modelo de robotica G0.5 (G05) de Galaxea, especializado en una unica tarea de manipulacion: apilar un bloque de 30 mm sobre otro con un brazo robotico SO-101 en simulacion. El autor, drwahl, lo entrena mediante LoRA sobre el backbone Qwen3.5 del checkpoint base lerobot/g05_base, manteniendo congelado el codificador visual y densos el experto de acciones y el embedder de estado. El resultado es un adaptador de 1,9 GB que LeRobot carga sobre los pesos base.

El interes del modelo es metodologico mas que general: demuestra un protocolo reproducible de ajuste fino de un VLA (vision-language-action) sobre un dataset propio de simulacion (drwahl/so101_block_stack_sim) con solo 20k pasos a batch 4, y publica una evaluacion sobre 150 layouts reservados. Alcanza 91,3 apilamientos completados de 150 y 126,7 elevaciones, promediado sobre varias semillas, ejecutando el chunk completo de 32 pasos de accion.

Se distribuye bajo la G0.5 Community License, de uso exclusivamente no comercial, y hereda la arquitectura y el regimen de entrenamiento del checkpoint base salvo por dos cambios declarados: normalizacion con objetivos absolutos de articulacion sobre los cuantiles q01/q99 del dataset (el base entrena deltas) y un `n_action_steps` de 32 frente a los 16 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en transformer: backbone Qwen3.5 con experto de acciones y embedder de estado; ajuste LoRA |
| Parametros totales | no disponible (adaptador LoRA de 1,9 GB; el total depende de los pesos base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | G0.5 Community License (non-commercial + limited patent license) |
| Formato de pesos | safetensors (directorio `adapter/` con adaptador y procesadores) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/g05_base y aplica LoRA con r=32 y alpha=64 sobre el backbone Qwen3.5. El experto de acciones y el embedder de estado se entrenan de forma densa, mientras que la torre de vision permanece congelada. El entrenamiento se ejecuta con la receta `train/g05_so101.yaml` del repositorio vla-test sobre el dataset drwahl/so101_block_stack_sim: 20k pasos con batch 4, siguiendo el mismo protocolo que el autor empleo en drwahl/pi05_so101_block_stack_sim.

Se conservan del checkpoint base el optimizador, la longitud de chunk, ambas funciones de perdida, el dropout de estado del 20% y el scheduler, que mantiene la tasa de aprendizaje en su pico tras 500 pasos de calentamiento. La unica desviacion declarada es la normalizacion: objetivos absolutos de articulacion sobre los cuantiles q01/q99 del dataset, frente a los deltas que usa el base. El adaptador se configura con `n_action_steps` = 32, es decir, el chunk completo, lo que permite a la evaluacion ejecutar mas pasos que los 16 del modelo base.

## Capacidades

- Control robotico de manipulacion: genera trayectorias de accion para un brazo SO-101 orientadas a apilar un bloque de 30 mm sobre otro.
- Politica visuomotora: consume observaciones visuales y estado de articulaciones para producir acciones, con la torre de vision congelada durante el ajuste.
- Ejecucion por chunks: emite bloques de 32 pasos de accion, lo que reduce la frecuencia de replanificacion frente al base.
- Evaluacion reproducible en simulacion sobre 150 layouts reservados mediante `sim/scripts/eval.py`.
- Integracion con LeRobot: el adaptador se carga sobre los pesos base con el ecosistema LeRobot.
- Capacidades generales de lenguaje, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada; el ajuste esta especializado en una unica tarea de robotica.

## Casos de uso

- Investigacion en VLA: servir de referencia reproducible para estudiar como un ajuste LoRA sobre un backbone congelado en vision transfiere a una tarea de manipulacion concreta, comparando contra el protocolo pi05 del mismo autor.
- Benchmark de apilamiento en simulacion: usar la tarea de apilar bloques como prueba estandarizada para medir politicas de robotica con las mismas puertas de evaluacion que el oraculo, sobre los 150 layouts reservados.
- Prototipado de politicas para el brazo SO-101: validar en simulacion una politica antes de invertir en hardware real, dado que el modelo se entrena y evalua integramente en simulador.
- Estudio de normalizacion de acciones: comparar objetivos absolutos sobre q01/q99 frente a deltas del checkpoint base para analizar el efecto en la estabilidad y en la tasa de exito.
- Docencia y divulgacion en robotica: ilustrar el ciclo completo de dataset, entrenamiento LoRA y evaluacion con gates en un caso acotado y de bajo coste computacional (20k pasos a batch 4).
- Base para ajustes derivados: partir del adaptador como inicializacion para variantes de la misma tarea (otros tamanos de bloque, otras posiciones iniciales) reutilizando el protocolo de entrenamiento publicado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Apilamientos completados (de 150 layouts) | 91,3 |
| Elevaciones correctas | 126,7 |
| Configuracion de evaluacion | Chunk completo de 32 pasos, promedio sobre tres semillas adicionales |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos; las cifras anteriores son las unicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 1,9 GB, pero el consumo depende de los pesos base de lerobot/g05_base y del runtime.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (carga del adaptador sobre los pesos base) y el script `sim/scripts/eval.py` del repositorio vla-test; soporte en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drwahl/g05_so101_block_stack_sim | no disponible (adaptador LoRA) | no disponible | 91,3/150 apilamientos; 126,7 elevaciones | G0.5 Community (no comercial) | Hugging Face |
| drwahl/pi05_so101_block_stack_sim | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| lerobot/g05_base | no disponible | no disponible | no disponible (checkpoint base) | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo esta entrenado para apilar un bloque de 30 mm sobre otro con un SO-101 en simulacion; no es un modelo de proposito general.
- Brecha sim a real: el entrenamiento y la evaluacion se realizan en simulador; no hay evidencia publicada de transferencia a hardware fisico.
- Licencia no comercial: la G0.5 Community License prohibe el uso comercial y anade una licencia de patentes limitada; cualquier despliegue en produccion requiere revision legal del archivo LICENSE y del NOTICE con los cambios respecto a Galaxea.
- Dependencia del checkpoint base: el adaptador no funciona de forma autonoma; requiere cargarse sobre lerobot/g05_base con LeRobot.
- Normalizacion distinta del base: los objetivos absolutos sobre q01/q99 pueden afectar a la robustez fuera de la distribucion del dataset.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos; el riesgo de alucinacion en el sentido de lenguaje no aplica directamente, pero si el de fallos de politica (agarres fallidos, colisiones) fuera de los layouts evaluados.
- Idiomas y contexto: no disponibles; el modelo no esta orientado a tareas de texto.
- Metricas limitadas: los resultados provienen de una unica evaluacion del autor, sin replicacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drwahl/g05_so101_block_stack_sim
- Dataset de entrenamiento: https://huggingface.co/datasets/drwahl/so101_block_stack_sim
- Modelo base: https://huggingface.co/lerobot/g05_base
- Protocolo de referencia pi05: https://huggingface.co/drwahl/pi05_so101_block_stack_sim
- Repositorio de entrenamiento vla-test: https://github.com/danwahl/vla-test
- Brazo SO-101 (SO-ARM100): https://github.com/TheRobotStudio/SO-ARM100
