# howest-duck-sorting/smolvla-duck

## Resumen

SmolVLA-duck es un modelo de vision-lenguaje-accion (VLA) compacto, resultado del ajuste fino del modelo base lerobot/smolvla_base sobre un conjunto de datos propio de manipulacion robotica. Lo desarrolla el equipo howest-duck-sorting, presumiblemente vinculado a la Universidad de Ciencias Aplicadas de Howest (Belgica), y su proposito es controlar un brazo robotico tipo `so_follower` para realizar la tarea de recoger patos de goma y depositarlos en una caja. Con 450 millones de parametros, se posiciona como una politica de imitacion ligera que puede ejecutarse en hardware de consumo.

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, que propone un VLA eficiente con un codificador visual y un transformer de acciones que consume observaciones multimodales (estado de las articulaciones e imagenes de varias camaras) y produce comandos de accion de 6 dimensiones. La relevancia actual radica en que demuestra como un modelo pequeno y un dataset modesto (80 episodios) pueden producir politicas funcionales para tareas de pick-and-place, un caso de uso central en robotica de bajo coste.

Este checkpoint concreto es un ajuste fino orientado a una tarea especifica, no un modelo generalista: sus entradas y salidas estan fijadas a la configuracion del robot y las camaras del autor. Se distribuye bajo licencia Apache 2.0 y esta pensado para reproducir o adaptar el flujo de entrenamiento con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion basada en transformer, segun arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural libre; recibe una instruccion de tarea fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de lerobot/smolvla_base y se ajusta mediante aprendizaje por imitacion supervisado sobre el dataset howest-duck-sorting/duck-sorting-main. La politica consume cuatro observaciones: el estado de las articulaciones (`observation.state`, vector de 6 dimensiones) y tres imagenes RGB de 256x256 (`observation.images.camera1`, `camera2` y `camera3`). Produce una accion de 6 dimensiones por paso. La arquitectura combina un codificador visual con un modulo de fusion vision-lenguaje y un cabezal de acciones, siguiendo el diseno SmolVLA del paper de referencia.

El entrenamiento se realizo con LeRobot 0.7.1 durante 10.000 pasos, con batch size 8, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset contiene 80 episodios y 24.916 fotogramas a 30 FPS, con una unica tarea: "pick up ducks and put them in box". No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; es un ajuste fino puramente de imitacion. El robot objetivo es `so_follower` y las camaras declaradas son "duck camera" y "top camera", aunque la tabla de entradas incluye tres camaras visuales.

## Capacidades

- Generacion de acciones de control robotico de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Percepcion visual multimodal con tres camaras RGB a 256x256.
- Ejecucion de una tarea de manipulacion concreta: recoger patos de goma y colocarlos en una caja.
- Aprendizaje por imitacion: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Integracion nativa con el ecosistema LeRobot para rollout y entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje natural libre; la instruccion de tarea es fija.
- No incluye modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger objetos y depositarlos en un contenedor sobre un brazo `so_follower`, util para prototipos de robotica educativa y de investigacion.
- Reproduccion de experimentos de imitacion: sirve como referencia para validar pipelines de LeRobot con un dataset pequeno (80 episodios) y comprobar la viabilidad de SmolVLA en hardware asequible.
- Base para ajuste fino en tareas similares: partiendo de este checkpoint o del base, se puede reentrenar con nuevos objetos o posiciones para ampliar la politica.
- Docencia en robotica: permite a estudiantes desplegar una politica VLA funcional y estudiar el flujo completo de grabacion, entrenamiento y rollout.
- Pruebas de robustez visual: al usar tres camaras, es adecuado para evaluar como afectan cambios de iluminacion, oclusiones o posiciones de camara al exito de la tarea.
- Benchmark interno de politicas compactas: sirve para comparar el rendimiento de SmolVLA frente a otras politicas de imitacion en la misma tarea y robot.
- Demostraciones de bajo coste: al caber en GPU de consumo, permite montar demos en ferias o aulas sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en safetensors (precision completa), el peso ronda 1,8 GB, por lo que en fp16 cabria en torno a 1 GB y en fp32 alrededor de 2 GB, mas el coste de las tres imagenes de entrada.
- GPU recomendadas: no disponibles en la documentacion; por tamano, una GPU de consumo moderna (RTX 3060 o superior) deberia ser suficiente para inferencia.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para `--policy.path` y ejecucion en CUDA. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck (este modelo) | 450 M | no disponible | Pick-and-place de patos con `so_follower` | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base para ajuste fino | no disponible | Hugging Face |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Politicas de imitacion para manipulacion | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para la tarea "pick up ducks and put them in box" con un robot y una configuracion de camaras concretos; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion publicados: no hay tasas de exito verificadas, lo que impide estimar su fiabilidad en produccion.
- Dataset pequeno (80 episodios, 24.916 fotogramas): riesgo de sobreajuste y de baja robustez ante cambios de iluminacion, posicion de objetos o distracciones.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento; un montaje distinto puede degradar el rendimiento.
- Sin capacidades de lenguaje natural libre ni multilingues: la instruccion de tarea es fija y no se puede reformular.
- Riesgo de alucinacion en el sentido de acciones incorrectas o inseguras: como toda politica de imitacion, puede producir movimientos no deseados fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse con un unico entorno y operador, puede heredar sesgos de las demostraciones.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento fisico del robot recae en el integrador; se recomienda supervision y limites de seguridad.
- No hay cuantizaciones publicadas ni soporte documentado fuera de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/duck-sorting-main
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/duck-sorting-main
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
