# flrzep/smolvla_UC1_300

## Resumen

smolvla_UC1_300 es un ajuste fino (fine-tuning) del modelo vision-language-action SmolVLA, desarrollado por el usuario flrzep y publicado en Hugging Face. SmolVLA es una arquitectura compacta y eficiente de tipo VLA (vision-language-action) diseñada por Hugging Face para control robótico mediante aprendizaje por imitación, capaz de ejecutarse en hardware de consumo. Este checkpoint concreto ha sido entrenado sobre un dataset propio de 300 episodios para una tarea de manipulación de componentes mecánicos (eje, rodamiento y carcasa) con un robot rebot_b601_follower y tres cámaras.

El modelo resuelve el problema de mapear observaciones multimodales (estado articular de 7 dimensiones más tres flujos de imagen de 256x256) a acciones de 7 dimensiones en tiempo real a 30 FPS. Es relevante porque demuestra el flujo completo de LeRobot para llevar un modelo base público a una política específica de robot con recursos limitados: 450 millones de parámetros, 30.000 pasos de entrenamiento y licencia Apache 2.0.

Al tratarse de un ajuste fino de nicho con solo 9 descargas y sin resultados de evaluación publicados, debe considerarse un artefacto experimental de investigación más que un modelo listo para producción. Su interés principal es como ejemplo reproducible de entrenamiento VLA con LeRobot 0.6.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; no se detalla la composición interna en la informacion disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto que combina percepcion visual y comprension de instrucciones en lenguaje natural para producir acciones motoras. Segun el paper referenciado (arXiv:2506.01844), esta disenado para lograr rendimiento competitivo con coste computacional reducido y despliegue en hardware de consumo. La model card de este checkpoint no detalla la composicion interna (encoder visual, backbone de lenguaje, cabeza de acciones), por lo que esos detalles no estan disponibles.

El ajuste fino se realizo con LeRobot 0.6.2 sobre el dataset flrzep/UC1_300_640x480_SMOLVLA: 300 episodios, 191.883 frames a 30 FPS, con tres tareas de picking and placing (eje, rodamiento y carcasa). La configuracion de entrenamiento fue de 30.000 pasos, batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 42. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion; se trata de aprendizaje por imitacion supervisado.

Las entradas de la politica son observation.state (7,), tres imagenes observation.images.camera1/2/3 de forma (3, 256, 256), y la salida es action (7,). El robot objetivo es rebot_b601_follower.

## Capacidades

- Generacion de acciones motoras de 7 dimensiones a partir de observaciones visuales y de estado articular.
- Percepcion visual multi-camara: procesa tres flujos de imagen simultaneos de 256x256.
- Comprension de instrucciones de tarea en lenguaje natural (las tres tareas de picking and placing del dataset).
- Control reactivo a 30 FPS, adecuado para tareas de manipulacion de componentes.
- Aprendizaje por imitacion: reproduce comportamientos demostrados en el dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingues.
- No se documenta modo thinking, vision general, audio ni otras capacidades especiales fuera del control robotico.

## Casos de uso

- Manipulacion de componentes en linea de ensamblaje: el modelo puede recoger un eje, un rodamiento o una carcasa y colocarlos en una caja, reproduciendo las demostraciones del dataset. Es adecuado porque fue entrenado especificamente en esas tres tareas con el mismo robot.
- Prototipado rapido de politicas de robotica con LeRobot: sirve como referencia para validar el pipeline completo (grabacion, entrenamiento, rollout) antes de escalar a datasets mayores.
- Investigacion en aprendizaje por imitacion: permite estudiar el efecto del numero de episodios (300) y pasos de entrenamiento (30.000) en una tarea acotada.
- Despliegue en hardware de consumo: con 450 millones de parametros y pesos safetensors, puede ejecutarse en estaciones con GPU de gama media, lo que facilita laboratorios con presupuesto limitado.
- Base para ajustes finos adicionales: al derivar de lerobot/smolvla_base y estar bajo Apache 2.0, puede reentrenarse con nuevos datasets y robots de la misma familia.
- Evaluacion de robustez ante variaciones: util para medir como afectan cambios de posicion de objetos, iluminacion o distracciones en una politica entrenada con datos limitados.
- Docencia y demostraciones de VLA: ejemplo concreto y reproducible de un modelo vision-language-action aplicado a una tarea industrial sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en safetensors (precisions habituales de 16 o 32 bits), la huella de pesos es del orden de 1-2 GB, a lo que se suma el coste de los tres flujos visuales y del runtime de LeRobot.
- GPU recomendadas: no se especifican en la informacion disponible; el paper de SmolVLA indica despliegue en hardware de consumo, por lo que se espera compatibilidad con GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, segun la premisa de SmolVLA de ejecutarse en hardware de consumo; no se detalla el modelo minimo.
- Opciones de despliegue: LeRobot (comando lerobot-rollout con --policy.path=flrzep/smolvla_UC1_300); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; el dataset se grabo a 30 FPS, lo que sugiere que el control esta pensado para operar a esa frecuencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flrzep/smolvla_UC1_300 | 450 M | no disponible | VLA para rebot_b601_follower (3 tareas) | apache-2.0 | Hugging Face, 9 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Otros checkpoints SmolVLA ajustados | no disponible | no disponible | VLA especificos por robot/tarea | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 300 episodios de un unico robot y entorno, la politica puede sobreajustarse a posiciones, iluminacion y objetos concretos del dataset.
- Riesgo de alucinacion: en el contexto robotico, se traduce en acciones incorrectas o inseguras cuando la escena difiere de las demostraciones; no hay evaluacion publicada que cuantifique la tasa de exito.
- Limitaciones de contexto o idioma: no se documenta ventana de contexto; las instrucciones de tarea estan en ingles y limitadas a las tres frases del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el paper deben citarse segun la model card; conviene verificar la licencia del modelo base lerobot/smolvla_base.
- Caveat para produccion: sin resultados de evaluacion, sin demo y con 9 descargas, no es recomendable desplegarlo en entornos criticos sin una validacion exhaustiva en el robot real.
- Dependencia de hardware especifico: requiere el robot rebot_b601_follower y tres camaras con los nombres de observacion exactos (camera1, camera2, camera3).
- Fecha de creacion futura (2026-12-10) en los metadatos del Hub, lo que puede indicar inconsistencias en el registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flrzep/smolvla_UC1_300
- Dataset de entrenamiento: https://huggingface.co/datasets/flrzep/UC1_300_640x480_SMOLVLA
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=flrzep/UC1_300_640x480_SMOLVLA
