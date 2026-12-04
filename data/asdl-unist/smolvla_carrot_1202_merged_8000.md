# asdl-unist/smolvla_carrot_1202_merged_8000

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para control robotico de bajo coste computacional y despliegue en hardware de consumo. Esta ficha concreta, `asdl-unist/smolvla_carrot_1202_merged_8000`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por el grupo asdl-unist para una tarea especifica de manipulacion robotica (recogida de zanahorias, tarea "carrot1202") sobre un robot de tipo `so_follower`.

El modelo consume observaciones multimodales (estado articular de 6 dimensiones y dos camaras de 480x640 píxeles, superior y de muneca) y produce acciones de 6 dimensiones a 30 FPS. Con 450 millones de parametros, se posiciona en la gama ligera de los modelos VLA, lo que permite inferencia en GPUs de consumo y ciclos de entrenamiento cortos (8000 pasos sobre 50 episodios).

Su relevancia radica en demostrar el flujo completo de ajuste fino de politicas de imitacion en robotica real con LeRobot 0.5.2, aunque se trata de un modelo de nicho orientado a una unica tarea y sin resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo compacto de vision-lenguaje-accion que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para generar comandos motores a partir de observaciones multimodales e instrucciones de tarea en lenguaje natural. El modelo base es `lerobot/smolvla_base`, preentrenado por Hugging Face.

Este ajuste fino se entreno sobre el dataset `asdl-unist/carrot_1202_merged`, compuesto por 50 episodios y 12.069 fotogramas a 30 FPS para la tarea "carrot1202". La configuracion de entrenamiento fue de 8000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.5.2. Se trata de aprendizaje por imitacion supervisado sobre demostraciones, sin informacion disponible sobre RLHF/DPO ni sobre innovaciones tecnicas adicionales en este ajuste concreto.

## Capacidades

- Generacion de acciones de control robotico de 6 dimensiones a partir de observaciones visuales y de estado.
- Procesamiento de dos flujos de camara simultaneos (superior y de muneca) a 480x640 píxeles.
- Condicionamiento por instruccion de tarea en lenguaje natural ("carrot1202").
- Control de robot tipo `so_follower` en tareas de manipulacion.
- Inferencia a 30 FPS compatible con despliegue en hardware de consumo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo de politica robotica, no un LLM conversacional.
- No dispone de modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Manipulacion robotica de recogida de objetos: el modelo ejecuta la tarea "carrot1202" sobre un `so_follower`, generando acciones de 6 dimensiones a partir de las camaras superior y de muneca; es adecuado porque fue ajustado especificamente sobre demostraciones de esa tarea.
- Investigacion en aprendizaje por imitacion: sirve como punto de partida reproducible (8000 pasos, semilla 1000, hiperparametros documentados) para experimentos academicos de VLA en robotica de bajo coste.
- Prototipado rapido en laboratorio: con 450M de parametros y 0,9 GB de repo, permite iterar en GPUs de consumo sin infraestructura dedicada.
- Benchmark de ajuste fino con LeRobot: util para validar pipelines de entrenamiento (`lerobot-train`) y despliegue (`lerobot-rollout`) en configuraciones reales.
- Base para transferencia a tareas similares: al derivar de `smolvla_base`, puede reajustarse sobre nuevos datasets de manipulacion con la misma morfologia de robot.
- Docencia y demostraciones de robotica: su tamano reducido y licencia Apache 2.0 facilitan su uso en cursos y talleres sin restricciones de licencia.
- Validacion de captura de datos multimodal: permite comprobar la coherencia entre las dos camaras y el estado articular en un lazo cerrado de control a 30 FPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450M de parametros en safetensors (0,9 GB de repo) la huella en precision nativa es del orden de 1-2 GB, aunque no se confirma en la informacion.
- GPU recomendadas: no especificadas en la informacion; el paper describe el modelo como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base (hardware de consumo), aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con soporte de dispositivo CUDA (`--policy.device=cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la captura de datos es a 30 FPS, pero no se confirma la tasa de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asdl-unist/smolvla_carrot_1202_merged_8000 | 450M | no disponible | Manipulacion "carrot1202" | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general (base) | no disponible | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: ajustado exclusivamente para la tarea "carrot1202" y el robot `so_follower`; no generaliza a otras tareas sin reajuste.
- Sin resultados de evaluacion publicados: no hay tasas de exito ni validacion en robot real, por lo que el rendimiento en produccion es incierto.
- Dataset pequeno: solo 50 episodios y 12.069 fotogramas, lo que limita la robustez ante variaciones de posicion, iluminacion o distracciones.
- Dependencia de configuracion exacta: los nombres de camara (`top`, `wrist`) y el tipo de robot deben coincidir con los del entrenamiento.
- Riesgo de sobreajuste a las condiciones de captura del dataset original.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero puede generar acciones incorrectas ante observaciones fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el paper deben citarse segun lo indicado.
- Sin soporte declarado de cuantizacion ni de idiomas; no es un modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/asdl-unist/smolvla_carrot_1202_merged_8000
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/asdl-unist/carrot_1202_merged
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=asdl-unist/carrot_1202_merged
