# komiljon123/rc-smolvla-kickoff

## Resumen

rc-smolvla-kickoff es un ajuste fino (fine-tuning) del modelo de robotica SmolVLA, desarrollado por el usuario komiljon123 a partir del checkpoint base lerobot/smolvla_base. Se trata de una politica visuomotora (vision-language-action) entrenada para controlar un brazo robotico UR12e con una pinza, tomando como entrada tres camaras (muneca, izquierda y derecha), el estado de las articulaciones y una instruccion textual en lenguaje natural, y produciendo como salida un chunk de 50 acciones de 7 dimensiones a 20 Hz.

El modelo se publica en el contexto del hackathon Reality Check y se ha entrenado sobre el dataset w3joe/reality-check-dataset (v3.0, episodios humanos). Su relevancia radica en que demuestra el flujo completo de ajuste de un VLA pequeno (unos 450 millones de parametros) para una tarea concreta de manipulacion robotica, con pesos en formato safetensors y compatibles con la libreria LeRobot 0.7.0.

Arquitectonicamente hereda la estructura de SmolVLA: un backbone de vision-lenguaje SmolVLM2-500M-Video-Instruct (incluido en el repositorio como copia sin modificar para permitir la carga offline) acoplado a una cabeza de accion que genera secuencias de comandos motores. No es un modelo de proposito general: es una politica especializada en una celula robotica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (backbone vision-lenguaje SmolVLM2-500M-Video-Instruct + cabeza de accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea son texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base y se ajusta de forma supervisada sobre el dataset w3joe/reality-check-dataset v3.0 (episodios humanos) para el hackathon Reality Check. La entrada combina tres flujos de imagen (`observation.images.camera1/2/3`, correspondientes a muneca, camara izquierda y camara derecha), un vector de estado de 7 dimensiones (`observation.state`: 6 articulaciones del UR12e en radianes mas apertura de pinza entre 0 cerrado y 0.8 abierto) y un texto de tarea. La salida es un chunk de 50 pasos con 7 objetivos absolutos (6 posiciones articulares siguientes mas apertura de pinza) a 20 Hz.

El checkpoint indicado en la model card es `smolvla-kickoff-20k`, con checkpoint `last`, sobre LeRobot 0.7.0. El repositorio incluye una copia sin modificar de HuggingFaceTB/SmolVLM2-500M-Video-Instruct (Apache-2.0) para que la politica pueda cargarse sin conexion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de aprendizaje por imitacion (behavior cloning) sobre episodios de demostracion, lo habitual es que no se emplee RLHF.

## Capacidades

- Control visuomotor de un brazo UR12e con pinza a partir de tres camaras y del estado articular.
- Generacion de trayectorias de accion en chunks de 50 pasos a 20 Hz con objetivos articulares absolutos.
- Condicionamiento por instruccion textual de tarea (task text) en lenguaje natural.
- Aprendizaje por imitacion a partir de episodios humanos de demostracion.
- Carga offline gracias a la inclusion del backbone SmolVLM2-500M-Video-Instruct en el repositorio.
- Integracion con el ecosistema LeRobot 0.7.0 para entrenamiento, evaluacion y despliegue.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo ejecuta tareas de pick-and-place sobre un UR12e usando las tres camaras y el texto de tarea, lo que permite prototipar rapidamente politicas para una celula concreta.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida para experimentos de fine-tuning de VLA pequenos, dado su tamano contenido (450 M de parametros) y su licencia Apache-2.0.
- Reproduccion de experimentos del hackathon Reality Check: permite replicar el entrenamiento `smolvla-kickoff-20k` sobre el dataset publico y comparar configuraciones.
- Evaluacion de robustez visuomotora: al depender de tres vistas (muneca, izquierda, derecha), es util para estudiar como afecta la oclusion o el cambio de iluminacion a la politica.
- Despliegue en entornos con conectividad limitada: la copia local del backbone permite cargar el modelo sin acceso a Hugging Face, adecuado para laboratorios aislados.
- Base para control de bajo nivel en brazos UR: la salida en posiciones articulares absolutas a 20 Hz facilita la integracion con controladores industriales que aceptan consignas de articulacion.
- Docencia y formacion: ejemplo completo de pipeline LeRobot desde dataset hasta politica desplegable para cursos de robotica y aprendizaje automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3.8 GB e incluye el backbone SmolVLM2-500M; en precision completa (fp32) los 450 M de parametros suponen aproximadamente 1.8 GB solo de pesos, mas el estado de activaciones y las tres camaras. En fp16/bf16 se puede estimar en torno a 1-2 GB de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer con 8-12 GB de VRAM deberia ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, pero no hay confirmacion oficial.
- Opciones de despliegue: LeRobot 0.7.0 (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para politicas roboticas de este tipo.
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es 20 Hz, lo que implica un presupuesto de 50 ms por paso de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-smolvla-kickoff | 450 M | no disponible | VLA para UR12e | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base | no disponible | Hugging Face |
| SmolVLM2-500M-Video-Instruct | ~500 M | no disponible | Vision-lenguaje video | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: entrenado para un UR12e concreto con tres camaras y una pinza; no es transferible sin reentrenamiento a otro robot o configuracion de sensores.
- Dependencia del formato de entrada: espera exactamente `observation.images.camera1/2/3`, un estado de 7 dimensiones y texto de tarea; cualquier desviacion puede degradar el comportamiento.
- Riesgo de alucinacion motora: como politica de imitacion, puede generar trayectorias no seguras ante situaciones fuera de distribucion; requiere limites de seguridad en el controlador del robot.
- Sesgos del dataset: al entrenarse sobre episodios humanos de un dataset concreto, hereda sus sesgos de posiciones, objetos y condiciones de iluminacion.
- Idiomas: no se documenta el soporte multilingue del texto de tarea; se desconoce si funciona con instrucciones en castellano.
- Licencia Apache-2.0 permite uso comercial, pero el backbone SmolVLM2 se incluye bajo su propia licencia Apache-2.0 con atribucion a HuggingFaceTB, que debe mantenerse.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito en tareas, por lo que la evaluacion en el entorno real es imprescindible antes de produccion.
- Versionado: depende de LeRobot 0.7.0; cambios de version pueden romper la carga del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/komiljon123/rc-smolvla-kickoff
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/w3joe/reality-check-dataset
- Backbone incluido: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Libreria LeRobot: https://github.com/huggingface/lerobot
