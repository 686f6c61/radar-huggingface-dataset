# drwahl/pi05_so101_block_stack_sim

## Resumen

pi05_so101_block_stack_sim es un ajuste fino del modelo fundacional de robotica pi0.5 (lerobot/pi05_base) especializado en una unica tarea de manipulacion: apilar un bloque de 30 mm sobre otro con un brazo robotico SO-101 en simulacion. Lo desarrolla el usuario drwahl y se distribuye como adaptador LoRA sobre el backbone de lenguaje gemma_2b del modelo base, manteniendo densos el experto de acciones y las cabezas de proyeccion y congelado el codificador visual SigLIP.

El modelo resuelve un problema acotado de vision-lenguaje-accion (VLA): traducir observaciones visuales y una instruccion en una secuencia de acciones de control para el brazo. Su relevancia es fundamentalmente metodologica: demuestra un flujo completo de ajuste fino con LoRA sobre pi0.5, fusion del adaptador en los pesos base y evaluacion sobre 150 disposiciones de bloques reservadas, con cosido de chunks mediante Real-Time Chunking.

No es un modelo de proposito general ni un chatbot: es un checkpoint de politica robotica para un entorno simulado concreto. El repositorio ocupa 13,2 GB, lo que refleja el peso del modelo base pi0.5 mas el adaptador, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5: backbone de lenguaje gemma_2b con LoRA, experto de acciones denso, cabezas de proyeccion densas y codificador visual SigLIP congelado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/` y checkpoint fusionado generado con `train/merge.py`) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, un VLA de Physical Intelligence que combina un backbone de lenguaje gemma_2b con un experto de acciones y un codificador visual SigLIP. En este ajuste fino solo se entrena un adaptador LoRA sobre el backbone de lenguaje; el experto de acciones y las cabezas de proyeccion permanecen densos y entrenables, mientras que SigLIP se mantiene congelado. El resultado es un adaptador que se puede fusionar en los pesos base para obtener un checkpoint que carga sin dependencia del adaptador.

El entrenamiento se realizo con la receta `train/pi05_so101_lora_backbone.yaml` del repositorio vla-test sobre el dataset drwahl/so101_block_stack_sim, compuesto por episodios de simulacion de la tarea de apilado. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. En evaluacion, los chunks de accion se cosen con Real-Time Chunking y se leen de una interpolacion cubica que preserva la forma antes de ejecutarse.

## Capacidades

- Generacion de acciones de control para un brazo SO-101 en simulacion: apilar un bloque de 30 mm sobre otro.
- Percepcion visual mediada por SigLIP para localizar bloques y estimar su disposicion.
- Condicionamiento por instruccion en lenguaje natural a traves del backbone gemma_2b.
- Ejecucion de politicas de accion por chunks con cosido mediante Real-Time Chunking.
- Evaluacion sobre 150 disposiciones de bloques reservadas, puntuada con las mismas compuertas que filtraron el oracle.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en VLA: servir como referencia reproducible de ajuste fino con LoRA sobre pi0.5 para una tarea de manipulacion concreta, permitiendo comparar recetas de entrenamiento.
- Validacion de pipelines de robotica en simulacion: ejecutar la politica sobre las 150 disposiciones reservadas para medir robustez antes de transferir a hardware.
- Desarrollo de tecnicas de cosido de acciones: el uso de Real-Time Chunking y de interpolacion cubica permite estudiar la estabilidad de la politica en la transicion entre chunks.
- Base para ajustes posteriores: al ser un adaptador LoRA fusionable, se puede partir de el para entrenar variantes sobre nuevas tareas o entornos simulados.
- Docencia y divulgacion: ejemplo compacto y de licencia permisiva para explicar el flujo completo de un VLA, desde el dataset hasta la evaluacion.
- Pruebas de infraestructura LeRobot: validar la carga de checkpoints, la fusion de adaptadores y la ejecucion de scripts de evaluacion en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre 150 disposiciones reservadas puntuada con las compuertas del oracle, pero no se proporcionan las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 13,2 GB y el modelo base pi0.5 no documenta requisitos en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio sugiere que la inferencia en precision completa no cabe en GPUs de consumo tipicas, pero no se confirma.
- Opciones de despliegue: scripts de LeRobot y del repositorio vla-test (`sim/scripts/eval.py`), con descarga via `hf download` y fusion del adaptador mediante `train/merge.py`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drwahl/pi05_so101_block_stack_sim | no disponible | no disponible | Apilado de bloques en simulacion con SO-101 | apache-2.0 | Hugging Face |
| drwahl/pi05_so101_block_stack | no disponible | no disponible | Misma tarea, entrenado con episodios de simulacion y hardware | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Modelo fundacional VLA de proposito general | no disponible | Hugging Face |

El modelo hermano drwahl/pi05_so101_block_stack emplea la misma receta pero incluye episodios de hardware y es el indicado para ejecutar en el brazo real. lerobot/pi05_base es el modelo base sin ajuste especifico de tarea.

## Limitaciones y advertencias

- Especializacion extrema: la politica solo esta entrenada para apilar un bloque de 30 mm sobre otro con un SO-101 en simulacion; no generaliza a otras tareas ni objetos.
- Brecha sim a real: el autor indica explicitamente que la variante que corre en el brazo fisico es drwahl/pi05_so101_block_stack, no este checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo, pero la politica puede producir acciones invalidas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; el condicionamiento por lenguaje depende del backbone gemma_2b y no se documenta su cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base lerobot/pi05_base y de los datos de entrenamiento.
- Caveat de produccion: requiere fusionar el adaptador con `train/merge.py` para obtener un checkpoint cargable sin dependencia del adaptador, y el pipeline de evaluacion depende de los scripts del repositorio vla-test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drwahl/pi05_so101_block_stack_sim
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/drwahl/so101_block_stack_sim
- Variante entrenada con hardware: https://huggingface.co/drwahl/pi05_so101_block_stack
- Repositorio de codigo: https://github.com/danwahl/vla-test
- Brazo SO-101: https://github.com/TheRobotStudio/SO-ARM100
- Real-Time Chunking: https://www.physicalintelligence.company/research/real_time_chunking
