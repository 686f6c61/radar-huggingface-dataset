# mcemri/commenv-task-docs-seed3

## Resumen

`mcemri/commenv-task-docs-seed3` es un checkpoint de investigacion publicado por el autor independiente mcemri, consistente en un ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3-4B. No se trata de un modelo de proposito general, sino de un artefacto experimental para estudiar comunicacion emergente en sistemas multiagente: tres copias del modelo cooperan para responder preguntas cuyas evidencias estan repartidas entre documentos separados.

El escenario de entrenamiento divide nueve parrafos de Wikipedia entre tres agentes, de modo que ninguno posee por si solo la informacion necesaria para responder. Los agentes intercambian mensajes a traves de un tablero compartido durante un maximo de seis turnos y cada uno debe emitir una respuesta final. El entrenamiento se ejecuta durante 30 pasos partiendo del modelo sin ajustar, con semilla aleatoria 44 (tercera semilla de la misma configuracion experimental).

Su relevancia es acotada y estrictamente investigadora: permite reproducir y comparar resultados de coordinacion multiagente con un modelo de 4.000 millones de parametros y licencia Apache-2.0. No es un modelo destinado a produccion ni a uso general; el propio autor lo describe como "checkpoints de investigacion, no un producto".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); no se detalla en la model card |
| Parametros totales | 4.000 millones (aproximado, segun el modelo base Qwen3-4B); no se especifica en la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpetas `export/global_step_10`, `_20`, `_30` / `policy`, 8,8 GB cada una); checkpoint del entrenador en `ckpt/global_step_30` (22,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros, y se ajusta con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos. El entorno de entrenamiento es multiagente: tres instancias del modelo reciben cada una tres de nueve parrafos de Wikipedia y deben resolver preguntas de HotpotQA y MuSiQue, cuyas evidencias estan distribuidas entre agentes distintos. La comunicacion se realiza en un tablero compartido con un limite de seis turnos y cada agente debe producir una respuesta final evaluable.

La innovacion tecnica no reside en la arquitectura, que es la del modelo base sin modificaciones estructurales, sino en el procedimiento de entrenamiento: la recompensa se asigna en funcion de si el equipo llega a la respuesta correcta, lo que induce estrategias de comunicacion entre agentes. Se publican tres checkpoints intermedios (pasos 10, 20 y 30) para analizar la evolucion del comportamiento. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion exacta del dataset mas alla de las dos fuentes citadas, ni si se aplicaron etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y multihop sobre documentos.
- Razonamiento colaborativo multiagente: tres instancias coordinadas resuelven preguntas con evidencia distribuida.
- Comunicacion estructurada mediante tablero compartido con limite de turnos.
- Respuesta final obligatoria por parte de cada agente del equipo.
- Capacidades heredadas del modelo base Qwen3-4B (generacion general, codigo, matematicas), aunque no se evaluan ni documentan en esta publicacion.
- Soporte de tool calling: no documentado en la model card.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Investigacion en comunicacion emergente: permite reproducir el experimento con la semilla 44 y comparar la tasa de acierto con las semillas primera (46%) y segunda (43%) para estudiar la varianza entre ejecuciones.
- Analisis de coordinacion multiagente: util para medir como evoluciona la capacidad de cooperacion entre los pasos 10, 20 y 30 usando los tres checkpoints publicados.
- Estudio de protocolos de comunicacion: el tablero compartido con seis turnos maximos sirve como banco de pruebas para analizar que mensajes generan los agentes y como se transmiten las evidencias.
- Evaluacion de tecnicas de RL: GRPO aplicado a un modelo de 4.000 millones de parametros con recompensa a nivel de equipo, replicable sobre el checkpoint del entrenador para extender el numero de pasos.
- Docencia e investigacion academica: escenario controlado y de bajo coste computacional para explicar sistemas multiagente con modelos abiertos.
- Base para experimentos derivados: al estar bajo Apache-2.0 y en formato Transformers, se puede partir de los pesos para probar variantes del entorno (mas agentes, mas documentos, otros turnos).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 800 preguntas reservadas (400 de HotpotQA, 400 de MuSiQue), midiendo el porcentaje de agentes con la respuesta correcta al jugar en equipo:

| Configuracion | Antes del entrenamiento | Tras 30 pasos |
|---|---|---|
| Equipo de tres agentes (semilla 3, esta publicacion) | 36% | 47% |
| Equipo de tres agentes (semilla 1) | no disponible | 46% |
| Equipo de tres agentes (semilla 2) | no disponible | 43% |
| Agente unico con los nueve parrafos | 53% | 55% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 8,8 GB por checkpoint; en precision de 16 bits la inferencia requiere aproximadamente 9-10 GB de VRAM, mas memoria para el contexto y el estado del entorno multiagente (tres instancias simultaneas en el escenario original).
- GPU recomendadas: para replicar el escenario completo con tres agentes, se necesita memoria agregada para tres copias del modelo; una A100 de 40 GB o 80 GB permite ejecutar el equipo completo con holgura. Para una sola instancia, una RTX 4090 (24 GB) es suficiente.
- Cabe en GPU de consumo: si, una sola instancia en RTX 3090, RTX 4090 o similares con 16-24 GB de VRAM; el equipo de tres agentes requiere planificacion cuidadosa de memoria o cuantizacion.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` (`AutoModelForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles. El checkpoint del entrenador ocupa 22,5 GB y solo es necesario para continuar el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| commenv-task-docs-seed3 | 4.000 millones (aprox.) | no disponible | RL multiagente sobre Qwen3-4B | Apache-2.0 | Hugging Face |
| commenv-task-docs (semilla 1) | 4.000 millones (aprox.) | no disponible | RL multiagente sobre Qwen3-4B | Apache-2.0 | Hugging Face |
| Qwen3-4B (modelo base) | 4.000 millones | no disponible en esta ficha | LLM generalista | Apache-2.0 | Hugging Face |

La comparacion con modelos generalistas de la misma categoria no resulta significativa, ya que este checkpoint no se evalua en tareas estandar sino en un entorno multiagente especifico. No se dispone de datos de benchmarks comparables con otras alternativas.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como no apto para produccion.
- Rendimiento limitado: la tasa de acierto en equipo (47%) queda por debajo del agente unico con todos los documentos (55%), lo que indica que la coordinacion no compensa la perdida de informacion.
- Alta varianza entre semillas: 47%, 46% y 43% en las tres ejecuciones, con solo 30 pasos de entrenamiento.
- Entrenamiento muy corto: 30 pasos de GRPO no permiten extraer conclusiones sobre capacidades generales.
- Sesgos: no documentados; al derivar de Qwen3-4B y entrenarse sobre Wikipedia, HotpotQA y MuSiQue, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el escenario de respuesta obligatoria por agente puede inducir respuestas inventadas cuando la evidencia no llega.
- Idiomas: no se especifican; el entrenamiento se realiza sobre corpus en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no esta validado para ello y su naturaleza experimental lo desaconseja.
- El checkpoint del entrenador tiene un archivo `trainer_state.pt` ausente, lo que puede complicar la reanudacion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-docs-seed3
- Ejecucion original (semilla 1): https://huggingface.co/mcemri/commenv-task-docs
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo, resultados y conversaciones evaluadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
