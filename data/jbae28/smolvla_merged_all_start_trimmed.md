# jbae28/smolvla_merged_all_start_trimmed

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado originalmente por Hugging Face dentro del ecosistema LeRobot, orientado a control robótico por imitación. Esta ficha concreta, `jbae28/smolvla_merged_all_start_trimmed`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio del autor, destinado a una única tarea de manipulación: coger un cubo amarillo y depositarlo dentro de una caja blanca. El modelo consume el estado del robot (vector de 6 dimensiones) y tres cámaras RGB de 256x256, y produce un vector de acción de 6 dimensiones.

El interés de este artefacto es práctico: demuestra el flujo completo de ajuste fino de un VLA pequeño sobre hardware de consumo, con un total de 450 millones de parámetros y un repositorio de apenas 0,9 GB. No es un modelo de propósito general ni un LLM conversacional: es una política de control entrenada para una tarea concreta sobre un robot `so_follower` (SO-100/SO-101 de LeRobot).

La relevancia radica en que ejemplifica el patrón actual de VLA de bajo coste: modelos que caben en una GPU consumer, se entrenan con decenas de miles de pasos y se despliegan con la CLI de LeRobot. La model card no reporta resultados de evaluación, por lo que su utilidad real debe validarse en el banco de pruebas del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, segun SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Entradas | `observation.state` (6,), 3 imagenes `observation.images.camera1/2/3` (3, 256, 256) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` |
| Camaras | `front`, `arm` (segun model card; las claves de observacion son camera1/2/3) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | jbae28/merged_all_start_trimmed (201 episodios, 102.801 frames, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Batch size | 128 |
| Optimizador | AdamW |
| Learning rate | 1e-4 |
| Seed | 1000 |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual y de lenguaje con un cabezal de acciones, disenada para ejecutarse en hardware de consumo. El paper de referencia (arXiv:2506.01844) describe un modelo eficiente en computo con rendimiento competitivo frente a VLA de mayor tamano. En esta ficha no se detalla la composicion interna exacta (backbone visual, encoder de lenguaje, politica de difusion o regresion), por lo que esos detalles deben consultarse en el paper y en la documentacion de LeRobot.

El ajuste fino se realizo con LeRobot 0.6.1 sobre 201 episodios y 102.801 frames a 30 FPS, con 20.000 pasos, batch de 128 y AdamW a learning rate 1e-4. La tarea es unica y concreta ("Pick up the yellow cube and drop it inside the white box"). No se documenta el uso de RLHF/DPO ni de tecnicas de decodificacion especulativa; se trata de aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico por imitacion para la tarea de recoger un cubo amarillo y dejarlo en una caja blanca.
- Fusion de estado propioceptivo (6 dimensiones) con tres vistas RGB de 256x256.
- Generacion de comandos de accion de 6 dimensiones a partir de observaciones multimodales.
- Despliegue en hardware de consumo segun la descripcion del modelo base SmolVLA.
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes multi-paso, razonamiento conversacional ni capacidades multilingues: es una politica de control, no un LLM.

## Casos de uso

- Manipulacion pick-and-place en laboratorio: ejecutar la tarea entrenada sobre un robot `so_follower` con las tres camaras configuradas, usando `lerobot-rollout` con la tarea exacta de entrenamiento.
- Prototipado de pipelines de imitacion: servir como punto de partida para validar el flujo completo de grabacion, entrenamiento y despliegue con LeRobot antes de escalar a tareas propias.
- Banco de pruebas de VLA en hardware consumer: al ocupar 0,9 GB y 450 M de parametros, permite iterar en una GPU de gama media sin infraestructura dedicada.
- Reentrenamiento sobre datos propios: usar `lerobot-train` partiendo de `lerobot/smolvla_base` o de este checkpoint para adaptar la politica a nuevas posiciones de objeto o iluminacion.
- Educacion y docencia en robotica: ejemplo reproducible de ajuste fino de un VLA con hiperparametros documentados (20k pasos, batch 128, lr 1e-4).
- Evaluacion comparativa de politicas: base para medir tasas de exito en la tarea del cubo frente a otras politicas LeRobot, una vez que el usuario realice sus propias pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (fp32/bf16) el peso ronda 0,9-1,8 GB, por lo que deberia caber en GPUs consumer con 4-8 GB de VRAM, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible en la model card; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU consumer: probablemente si, segun la descripcion del modelo base; sin cifras confirmadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jbae28/smolvla_merged_all_start_trimmed | 450 M | VLA (politica de control) | no aplica | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en esta ficha | VLA (modelo base) | no aplica | no disponible en esta ficha | Hugging Face |
| Otros VLA de la familia LeRobot | no disponible | VLA | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea y un unico tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion publicados: la tasa de exito real es desconocida.
- Depende de la configuracion exacta de camaras y de las claves de observacion (`camera1`, `camera2`, `camera3`); un desajuste en nombres o indices rompe la inferencia.
- Sensible a cambios de iluminacion, posicion de objetos y distractores, no documentados en la model card.
- No es un modelo de lenguaje: no admite prompting conversacional, tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Riesgo de sobreajuste al dataset de 201 episodios y a la posicion inicial recortada ("start_trimmed").
- No se documentan sesgos; al ser una politica robotica, los sesgos relevantes serian de distribucion de datos (posiciones, objetos, condiciones de captura).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbae28/smolvla_merged_all_start_trimmed
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/jbae28/merged_all_start_trimmed
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=jbae28/merged_all_start_trimmed
