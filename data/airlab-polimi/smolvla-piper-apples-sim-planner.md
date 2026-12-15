# AIRLab-POLIMI/smolvla-piper-apples-sim-planner

## Resumen

SmolVLA-piper-apples-sim-planner es un modelo de politica visuomotora (VLA, Vision-Language-Action) para robotica, desarrollado por AIRLab-POLIMI y publicado en Hugging Face. Se trata de un fine-tuning de `lerobot/smolvla_base` orientado a una tarea concreta: la recoleccion de manzanas de un seto, una a una, con un brazo robotico AgileX PiPER y su posterior deposito en una cesta. El modelo consume dos camaras (muñeca y frontal) y un estado de 8 dimensiones, y produce acciones de 7 dimensiones (6 articulaciones mas pinza) en chunks de 40 pasos.

Con 450 millones de parametros y un repositorio de 2,7 GB en formato safetensors, el modelo esta disenado para ejecutarse en hardware de inferencia de gama media, lo que lo hace relevante para laboratorios de robotica que necesitan politicas VLA ligeras y desplegables en simulacion o en robots reales sin infraestructura de gran escala. Su licencia Apache 2.0 facilita la reutilizacion comercial y academica. El checkpoint publicado corresponde al paso 44k (epoca 4) del entrenamiento, el utilizado en el estudio de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (politica VLA basada en transformer, libreria LeRobot) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | AIRLab-POLIMI/piper-apples-sim-planner |
| Entradas | observation.images.camera1 (muñeca), observation.images.camera2 (frontal), estado de 8 dimensiones |
| Salidas | accion de 7 dimensiones en chunks de 40 |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de la libreria LeRobot, una politica visuomotora que combina codificacion visual de dos camaras con un estado propioceptivo de 8 dimensiones (6 articulaciones, posicion de pinza y esfuerzo de pinza) para predecir acciones de 7 dimensiones en el espacio articular. Las acciones se emiten en chunks de 40 pasos, lo que reduce la frecuencia de inferencia necesaria durante la ejecucion.

El entrenamiento parte de `lerobot/smolvla_base` y se realiza un fine-tuning supervisado sobre las demostraciones del dataset `AIRLab-POLIMI/piper-apples-sim-planner`, generadas por un recolector automatico en simulacion. Se emplea un batch de 96 y un schedule coseno con learning rate pico de 1e-4. El checkpoint publicado corresponde al paso 44k (epoca 4). En el dataset original, las camaras se denominan `ego` y `front` y fueron renombradas a `camera1` y `camera2` durante el entrenamiento. No se dispone de informacion sobre el numero total de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas en espacio articular (6 articulaciones mas pinza) a partir de observaciones visuales y de estado.
- Percepcion visual multimodal mediante dos camaras simultaneas (muñeca y frontal).
- Prediccion de acciones en chunks de 40 pasos, adecuada para control continuo de un brazo manipulador.
- Ejecucion de una tarea de manipulacion especifica: recoger manzanas de un seto y depositarlas en una cesta.
- Integracion con el ecosistema LeRobot mediante `SmolVLAPolicy.from_pretrained`.
- Soporte de inferencia en simulacion y en robot real (AgileX PiPER) segun el codigo de los autores.
- No se dispone de informacion sobre tool calling, agentes multi-paso, capacidades multilingues, modo de razonamiento ni otras modalidades (audio, video).

## Casos de uso

- Investigacion en manipulacion robotica: el modelo sirve como punto de partida para estudiar politicas VLA ligeras en tareas de recoleccion, comparando el rendimiento en escenas vistas y no vistas con un checkpoint reproducible de 450M de parametros.
- Recoleccion agricola simulada: permite validar pipelines de recoleccion autonoma de fruta en entornos simulados antes de transferir el control a un robot fisico AgileX PiPER.
- Benchmark de generalizacion visuomotora: los autores reportan resultados en escenas de test, held-out y una fila en espaldera no vista, lo que lo convierte en una referencia para medir generalizacion de politicas VLA.
- Desarrollo de politicas de control en espacio articular: al emitir acciones de 7 dimensiones en chunks de 40, el modelo se integra directamente en controladores de bajo nivel que requieren comandos articulares a frecuencia moderada.
- Prototipado de sistemas de recoleccion con dos camaras: sirve para evaluar la contribucion de la camara de muñeca frente a la frontal en tareas de agarre y deposito.
- Docencia y formacion en robotica: su tamano moderado y su licencia Apache 2.0 permiten usarlo en cursos y talleres de aprendizaje por imitacion con LeRobot.
- Base para fine-tuning en tareas agricolas similares: al derivar de `lerobot/smolvla_base`, puede adaptarse a otras tareas de manipulacion con nuevos datasets de demostraciones.

## Benchmarks y rendimiento

Los resultados reportados por los autores en su laboratorio simulado (tres pasadas sobre 60 escenas, 609 manzanas) son los siguientes:

| Conjunto de evaluacion | Manzanas recogidas |
|---|---|
| Test principal | 592/609 |
| Held-out | 567/609 |
| Fila en espaldera no vista | 155/354 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que se trata de un modelo de robotica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en safetensors (2,7 GB de repositorio), la inferencia en precision completa requiere del orden de 2-3 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 450M de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria LeRobot (`SmolVLAPolicy.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIRLab-POLIMI/smolvla-piper-apples-sim-planner | 450M | no disponible | 592/609 en test principal (tarea especifica) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada, salvo la referencia al modelo base `lerobot/smolvla_base` del que deriva.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (recoleccion de manzanas con AgileX PiPER en simulacion); no es un modelo generalista.
- El rendimiento cae de forma notable en la fila en espaldera no vista (155/354 frente a 592/609 en test principal), lo que indica limitaciones de generalizacion a configuraciones no presentes en el dataset.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de distribucion.
- No se especifican idiomas soportados ni capacidades de lenguaje natural; el modelo es visuomotor y no genera texto.
- Aunque la licencia es Apache 2.0, no se detallan restricciones adicionales; conviene verificar el uso comercial en robotica real, dado que el entrenamiento se realizo en simulacion.
- El checkpoint corresponde al paso 44k (epoca 4); no se documenta el rendimiento de otros checkpoints.
- El modelo depende de la libreria LeRobot y de un esquema concreto de observaciones (`camera1`, `camera2`, estado de 8 dimensiones) y acciones de 7 dimensiones en chunks de 40; cualquier integracion debe respetar ese contrato.
- No se dispone de informacion sobre latencia, throughput ni requisitos de hardware verificados en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AIRLab-POLIMI/smolvla-piper-apples-sim-planner
- Dataset: https://huggingface.co/datasets/AIRLab-POLIMI/piper-apples-sim-planner
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Codigo de simulacion y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
