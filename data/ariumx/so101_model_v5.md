# ARIUMX/so101_model_v5

## Resumen

so101_model_v5 es un modelo de vision-lenguaje-accion (VLA) publicado por el usuario ARIUMX en Hugging Face, construido como fine-tuning de SmolVLM2-500M-Video-Instruct. Se distribuye como un checkpoint de politica para LeRobot, la libreria de robotica de Hugging Face, y esta pensado para control de brazos roboticos tipo SO-100/SO-101 mediante aprendizaje por imitacion. El modelo recibe imagenes multi-vista y el estado de las articulaciones (proprioception), y emite acciones continuas como salida.

La arquitectura subyacente es la de SmolVLA, un VLA compacto disenado para robotica de bajo coste que combina un backbone de vision-lenguaje pequeno con un cabezal de accion entrenado mediante flow matching. Con aproximadamente 450 millones de parametros, el objetivo es ofrecer un modelo entrenable en una sola GPU y desplegable en hardware de consumo, sin renunciar a un rendimiento competitivo frente a VLAs mucho mayores.

El checkpoint concreto es un fine-tune sobre el modelo base SmolVLA, orientado a una tarea especifica de manipulacion con el brazo SO-101. Es relevante para quienes trabajan en robotica de bajo coste porque demuestra el flujo completo de LeRobot: entrenamiento con `lerobot-train`, evaluacion con `lerobot-record` e inferencia con `select_action` sobre un robot real. El modelo no tiene descargas ni likes en el momento de la consulta, y su model card es esencialmente la plantilla generica de SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLM2-500M-Video-Instruct, con cabezal de accion por flow matching |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de entrenamiento usa bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint de LeRobot) |

## Arquitectura y entrenamiento

El modelo se apoya en SmolVLA, un VLA compacto que procesa imagenes de multiples camaras, el estado de proprioception del robot y, opcionalmente, una instruccion en lenguaje natural. La salida son acciones continuas, y el objetivo de entrenamiento es flow matching, una formulacion generativa para modelar distribuciones de acciones. El backbone de vision-lenguaje es SmolVLM2-500M-Video-Instruct, un modelo multimodal pequeno de Hugging Face, sobre el que se anade el cabezal de accion propio de SmolVLA.

El entrenamiento se realiza mediante aprendizaje por imitacion sobre datasets en formato LeRobot. La model card indica que el modelo esta pensado como base para fine-tuning en casos de uso concretos, y documenta el flujo con `lerobot-train`, con opciones como `chunk_size`, `n_action_steps`, `max_action_tokens` y `gradient_checkpointing`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la configuracion exacta del fine-tune que produjo este checkpoint concreto.

## Capacidades

- Control de robot por imitacion: genera acciones continuas para brazos manipuladores a partir de observaciones visuales y de estado.
- Entrada multimodal: acepta imagenes de multiples vistas de camara y el estado de proprioception de las articulaciones.
- Instrucciones en lenguaje natural opcionales para condicionar la tarea.
- Aprendizaje por imitacion con flow matching como objetivo de entrenamiento.
- Integracion nativa con el ecosistema LeRobot (entrenamiento, evaluacion e inferencia).
- Fine-tuning sobre datasets propios en formato LeRobot.
- Soporte de despliegue en hardware de consumo segun la model card.
- Capacidades linguisticas generales limitadas al ingles y al rol de condicionamiento de tarea; no es un modelo de chat.

## Casos de uso

- Manipulacion robotica de bajo coste: control de un brazo SO-101 en tareas de pick-and-place, usando las camaras y el estado de las articulaciones como entrada y emitiendo acciones continuas.
- Fine-tuning para tareas especificas de laboratorio: partir de este checkpoint y entrenar con `lerobot-train` sobre un dataset propio de demostraciones para una tarea concreta.
- Evaluacion de politicas en robot real: usar `lerobot-record` para ejecutar episodios de evaluacion y medir la tasa de exito de la politica en el banco de pruebas fisico.
- Prototipado rapido en robotica educativa: al caber en una sola GPU y estar pensado para hardware de consumo, permite iterar en entornos academicos con presupuesto limitado.
- Investigacion en aprendizaje por imitacion: sirve como baseline reproducible para comparar variantes de VLA compactos sobre el mismo dataset y robot.
- Integracion en pipelines de robotica con LeRobot: encaja en flujos existentes de captura de datos, entrenamiento y despliegue sin adaptadores adicionales.
- Despliegue en estaciones de trabajo con una sola GPU: el tamano de 450 M de parametros facilita la inferencia local en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion para este checkpoint concreto ni compara con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en bfloat16 el peso de los pesos ronda 0,9 GB, por lo que la VRAM necesaria sera moderada y dependera del tamano de las imagenes de entrada y del batch.
- GPU recomendadas: no especificadas; la model card afirma que es desplegable en hardware de consumo y entrenable en una sola GPU.
- Cabe en GPU de consumo: si, segun la model card, aunque no se detallan modelos concretos.
- Opciones de despliegue: libreria LeRobot (`lerobot[smolvla]`), con inferencia via `SmolVLAPolicy.select_action`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| so101_model_v5 (este) | 450 M | no disponible | apache-2.0 | Hugging Face (ARIUMX/so101_model_v5) |
| SmolVLA base (lerobot/smolvla_base) | no disponible | no disponible | no disponible en la informacion | Hugging Face (lerobot/smolvla_base) |
| SmolVLM2-500M-Video-Instruct (modelo base) | ~500 M | no disponible | no disponible en la informacion | Hugging Face (HuggingFaceTB) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una tarea y un robot concretos (SO-101); su rendimiento fuera de ese contexto no esta documentado.
- La model card es la plantilla generica de SmolVLA y no describe el dataset ni la tarea exacta de este fine-tune.
- Solo soporta ingles como idioma de instruccion.
- Riesgo de alucinacion y de acciones incorrectas en entornos no vistos; no se han publicado evaluaciones de robustez.
- Sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base SmolVLM2 y de los datasets empleados.
- Uso previsto como base para fine-tuning, no como politica lista para produccion sin validacion en el robot objetivo.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARIUMX/so101_model_v5
- Paper de SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Documentacion de instalacion de LeRobot: https://huggingface.co/docs/lerobot/installation
- Script de evaluacion lerobot-record: https://github.com/huggingface/lerobot/blob/main/src/lerobot/scripts/lerobot_record.py
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
