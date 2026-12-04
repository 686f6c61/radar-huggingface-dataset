# nathantandrews/smolvla_so101_paperball

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del proyecto LeRobot, diseñado para controlar robots manipuladores mediante instrucciones en lenguaje natural y observaciones visuales. Esta ficha concreta, `nathantandrews/smolvla_so101_paperball`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por un usuario independiente para una tarea especifica de manipulacion robotica: recoger una bola de papel y depositarla en una caja.

El modelo combina un codificador visual, un modelo de lenguaje preentrenado y un decodificador de acciones en una arquitectura unica de aproximadamente 450 millones de parametros, lo que permite su despliegue en hardware de consumo. Frente a modelos VLA de mayor tamano como OpenVLA, SmolVLA busca mantener un rendimiento competitivo con un coste computacional mucho menor, lo que lo hace adecuado para prototipado rapido en robotica de bajo coste.

Esta variante ha sido entrenada sobre el dataset `nathantandrews/so101_paperball`, compuesto por 53 episodios y 27.530 fotogramas a 30 FPS grabados con un robot SO-101. Es relevante como ejemplo practico de como un usuario puede ajustar un VLA generico a una tarea concreta con relativamente pocos datos y desplegarlo sobre un brazo robotico economico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en transformer, derivada de SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en lenguaje natural, pero no se especifican idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Camaras | front (mas entradas visuales de camaras vacias en el dataset) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 0.9 GB |
| Libreria | lerobot |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que integra percepcion visual, comprension del lenguaje y generacion de acciones motoras en un unico modelo. La arquitectura sigue el diseno presentado en el paper arXiv:2506.01844, orientado a reducir el coste computacional manteniendo un rendimiento competitivo en tareas de manipulacion. El modelo consume observaciones multimodales (imagenes de camaras y estado de las articulaciones del robot) junto con una instruccion textual de tarea, y produce un vector de accion de 6 dimensiones que controla el efector del robot.

Este ajuste fino concreto se entreno durante 10.000 pasos con un tamano de lote de 8, optimizador AdamW y una tasa de aprendizaje de 0,0001, usando la semilla 1000 y la version 0.7.0 de LeRobot. El dataset de entrenamiento contiene 53 episodios y 27.530 fotogramas a 30 FPS, todos correspondientes a la tarea "Pick up the paper ball and drop it into the box". No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras tecnicas de alineacion adicionales; al tratarse de aprendizaje por imitacion, el entrenamiento se basa en demostraciones.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y de estado.
- Percepcion visual multimodal: procesa multiples flujos de camara (resoluciones 256x256 y 480x640) junto con el estado de las articulaciones.
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica mediante texto ("Pick up the paper ball and drop it into the box").
- Aprendizaje por imitacion de tarea unica: especializado en una tarea concreta de recogida y deposito de objetos.
- Despliegue en hardware de consumo: el tamano del modelo (450 M de parametros) permite ejecutarlo en GPUs de gama consumer.
- Integracion con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` para ejecucion y reentrenamiento.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, thinking mode, audio ni otras capacidades de los modelos de lenguaje genericos, ya que se trata de un modelo de robotica, no de un LLM conversacional.

## Casos de uso

- Manipulacion robotica de recogida y deposito: el modelo ejecuta de forma autonoma la tarea de recoger una bola de papel y dejarla en una caja, usando las camaras y el estado del brazo SO-101 como entrada. Es su uso directo y principal.
- Prototipado de politicas de imitacion: sirve como punto de partida para que desarrolladores entrenen sus propias politicas con `lerobot-train` a partir de `lerobot/smolvla_base` y un dataset propio.
- Investigacion en robotica de bajo coste: permite validar pipelines de VLA sobre hardware economico (SO-101) sin necesidad de GPUs de datacenter, gracias a sus 450 M de parametros.
- Educacion y demostraciones: util para ensenar conceptos de aprendizaje por imitacion y vision-lenguaje-accion en entornos academicos con recursos limitados.
- Benchmarking de VLA compactos: sirve como referencia para comparar el rendimiento de modelos VLA pequenos frente a alternativas de mayor tamano en tareas de manipulacion acotadas.
- Automatizacion de tareas repetitivas de pick-and-place: en entornos controlados, puede desplegarse para tareas de clasificacion o recogida de objetos, siempre que las condiciones coincidan con las del dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de exito en robot real, ni de comparaciones cuantitativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros, la inferencia en precision completa requiere aproximadamente 1,8 GB solo para los pesos, mas el coste de las activaciones y los flujos de camara.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del modelo, es plausible su ejecucion en GPUs de consumo como RTX 3060/4060 o superiores, aunque el autor no lo confirma.
- Cabe en GPU consumer: si, segun la descripcion del modelo base SmolVLA, que indica que puede desplegarse en hardware de consumo; no se detalla el modelo concreto de GPU.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--strategy.type=base`; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nathantandrews/smolvla_so101_paperball | 450 M | no disponible | Manipulacion SO-101 (tarea unica) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generico base para ajuste fino | no disponible | Hugging Face |
| OpenVLA | no disponible en la informacion proporcionada | no disponible | VLA generico | no disponible | no disponible |

Solo se dispone de datos verificables del modelo base `lerobot/smolvla_base`, del cual esta ficha es un ajuste fino. No se dispone de informacion suficiente para comparar cuantitativamente con OpenVLA u otras alternativas VLA; los datos de esos modelos no estan incluidos en la informacion proporcionada y no deben inventarse.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado unicamente para la tarea "Pick up the paper ball and drop it into the box"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni validacion en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dependencia de las condiciones del dataset: cambios en posiciones de objetos, iluminacion, distractores o un robot distinto del mismo tipo pueden degradar el rendimiento.
- Configuracion de camaras rigida: las claves de observacion deben coincidir exactamente con las usadas en el entrenamiento (incluidas las camaras vacias), lo que limita la portabilidad.
- Sin datos sobre sesgos, alucinacion o comportamiento multilingue: al ser un modelo de robotica, no aplican los mismos criterios que en LLM, pero tampoco se documentan riesgos especificos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion requiere validacion propia.
- Dataset pequeno: 53 episodios y 27.530 fotogramas son un volumen reducido, lo que puede limitar la robustez frente a variaciones.
- Fecha de creacion futura en los metadatos (2026-12-02): conviene verificar la vigencia y el estado del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nathantandrews/smolvla_so101_paperball
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/nathantandrews/so101_paperball
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guia de LeRobot para SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nathantandrews/so101_paperball
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de aprendizaje por imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
