# AIRLab-POLIMI/smolvla-piper-apples-sim

## Resumen

SmolVLA apple harvesting, simulation only (AgileX PiPER, joint space) es un modelo de politica robotica basado en SmolVLA, desarrollado por AIRLab-POLIMI y publicado en Hugging Face bajo el identificador `AIRLab-POLIMI/smolvla-piper-apples-sim`. Se trata de un fine-tuning de `lerobot/smolvla_base` orientado a una tarea concreta: recoger manzanas de un seto una a una y depositarlas en una cesta utilizando un brazo robotico AgileX PiPER de 6 articulaciones con pinza paralela.

El modelo se entreno exclusivamente con 600 episodios de simulacion teleoperados del dataset `AIRLab-POLIMI/piper-apples-sim-teleop`, durante 55.000 pasos (cinco epocas) con batch 96 y un schedule coseno con lr pico de 1e-4. Aunque se entreno sin datos reales, el equipo reporta transferencia al brazo fisico con manzanas artificiales (105/149 recogidas sin ayuda del operador), lo que lo convierte en un caso interesante de sim-to-real en manipulacion robotica.

El modelo tiene 450.046.176 parametros, un tamano de repositorio de 0,9 GB y se distribuye en formato safetensors dentro de la libreria LeRobot. Su relevancia radica en que demuestra que un VLA (vision-language-action) pequeno puede resolver una tarea de manipulacion agricola concreta con un coste computacional moderado y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, politica de control robotico) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, una politica VLA (vision-language-action) disenada para control robotico en el ecosistema LeRobot. La entrada del modelo combina dos camaras (`observation.images.camera1` para la camara de muneca y `observation.images.camera2` para la camara frontal, renombradas desde `ego` y `front` mediante `rename_map` en `train_config.json`) junto con un estado de 8 dimensiones que comprende 6 articulaciones, la posicion de la pinza y el esfuerzo de la pinza. La salida es una accion de 7 dimensiones (6 articulaciones mas la pinza) emitida en chunks de 43 pasos.

El entrenamiento se realizo exclusivamente sobre los 600 episodios teleoperados del dataset de simulacion `AIRLab-POLIMI/piper-apples-sim-teleop`, con 55.000 pasos totales (cinco epocas), batch size 96 y un schedule coseno con learning rate pico de 1e-4. No se emplearon datos reales durante el entrenamiento. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, ya que este es un modelo de accion y no un modelo de lenguaje generativo en el sentido habitual.

## Capacidades

- Control robotico en espacio de articulaciones para un brazo AgileX PiPER de 6 articulaciones con pinza paralela.
- Percepcion visual dual: procesa simultaneamente una camara de muneca y una camara frontal.
- Generacion de acciones en chunks de 43 pasos, lo que permite planificacion de movimiento de horizonte corto.
- Ejecucion de una tarea especifica de recoleccion: agarrar manzanas de un seto y depositarlas en una cesta.
- Generalizacion limitada a escenarios simulados no vistos durante el entrenamiento (fila en espaldera y fila densa).
- Transferencia sim-to-real demostrada en brazo fisico con manzanas artificiales.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas ni tool calling: es un modelo puramente de accion robotica.

## Casos de uso

- Recoleccion agricola simulada: el modelo se usa para evaluar politicas de recoleccion de fruta en entornos simulados antes de desplegar en campo, aprovechando que fue entrenado sobre 600 episodios teleoperados y reporta 561/609 manzanas entregadas en el conjunto de test principal.
- Transferencia sim-to-real en manipulacion: sirve como punto de partida para validar una politica entrenada solo en simulacion sobre un brazo fisico AgileX PiPER, con resultados reportados de 105/149 manzanas recogidas sin asistencia del operador.
- Investigacion en politicas VLA de bajo coste: con 450 millones de parametros y 0,9 GB de pesos, es adecuado para experimentos academicos que necesitan iterar rapido sobre tareas de manipulacion sin requerir grandes clusters de GPU.
- Benchmark de generalizacion a escenarios no vistos: el modelo permite medir el rendimiento en filas en espaldera (261/354) y filas densas (126/294), lo que resulta util para estudiar la robustez de politicas VLA frente a cambios de distribucion visual.
- Base para fine-tuning en otras tareas de cosecha: al estar construido sobre `lerobot/smolvla_base` y distribuirse con licencia Apache 2.0, puede reentrenarse con nuevos datasets teleoperados para otras frutas o configuraciones de brazo.
- Integracion en pipelines de robotica con LeRobot: se carga directamente mediante `SmolVLAPolicy.from_pretrained("AIRLab-POLIMI/smolvla-piper-apples-sim")`, lo que facilita su incorporacion en flujos de evaluacion y despliegue existentes en LeRobot.
- Docencia y prototipado en robotica: su tamano moderado y su tarea acotada lo hacen util en cursos o proyectos de manipulacion donde se quiera mostrar el ciclo completo teleoperacion, entrenamiento y despliegue.

## Benchmarks y rendimiento

Los resultados reportados por el autor en la model card son los siguientes (no se dispone de comparaciones con otros modelos en la informacion proporcionada):

| Escenario | Resultado |
|---|---|
| Laboratorio simulado, test principal (3 pasadas sobre 60 escenas, 609 manzanas) | 561/609 entregadas |
| Laboratorio simulado, conjunto held-out (609 manzanas) | 561/609 entregadas |
| Fila en espaldera simulada, no vista en entrenamiento | 261/354 |
| Fila densa simulada | 126/294 manzanas objetivo |
| Brazo fisico con manzanas artificiales | 105/149 recogidas sin ayuda del operador |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje generalista. Tampoco se dispone de metricas de latencia o throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos en safetensors de 0,9 GB, la inferencia en precision completa requiere aproximadamente 2 GB de VRAM, y en cuantizacion de 8 bits o 4 bits podria reducirse por debajo de 1 GB, aunque estos datos no estan confirmados en la model card.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en A100 o H100 para entrenamiento o evaluacion a mayor escala.
- Cabe en GPU consumer: si, dado el tamano de 450 millones de parametros y 0,9 GB de pesos.
- Opciones de despliegue: LeRobot (carga via `SmolVLAPolicy.from_pretrained`), con soporte para integracion en el ecosistema LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo de accion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIRLab-POLIMI/smolvla-piper-apples-sim | 450.046.176 | no disponible | 561/609 en test simulado; 105/149 en brazo fisico | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA de la familia SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base `lerobot/smolvla_base`, del que no se detallan parametros, contexto ni resultados. No se dispone de datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo fue entrenado exclusivamente con datos de simulacion; aunque se reporta transferencia al brazo fisico, el rendimiento en entornos reales con condiciones de iluminacion, textura de fruta o variabilidad de cultivo no esta caracterizado en la informacion disponible.
- La tarea es muy especifica (recoger manzanas de un seto y depositarlas en una cesta con un brazo AgileX PiPER); no es un modelo generalista y no se espera que funcione fuera de esa configuracion sin reentrenamiento.
- El rendimiento degrada notablemente en escenarios no vistos durante el entrenamiento: 261/354 en fila en espaldera y 126/294 en fila densa, frente a 561/609 en el test principal.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido de modelos de lenguaje (no aplica directamente a un modelo de accion), ni sobre comportamientos fallidos concretos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del modelo base `lerobot/smolvla_base` y de la libreria LeRobot, cuyas condiciones deben verificarse por separado.
- No se dispone de informacion sobre cuantizacion, contexto, idiomas ni latencia, lo que limita la evaluacion para despliegue en produccion.
- El modelo tiene solo 17 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim
- Dataset de entrenamiento: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-teleop
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo de simulacion y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
