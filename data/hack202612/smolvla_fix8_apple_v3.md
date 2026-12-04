# hack202612/smolvla_fix8_apple_v3

## Resumen

`hack202612/smolvla_fix8_apple_v3` es un ajuste fino (fine-tune) del modelo vision-language-action (VLA) compacto SmolVLA, desarrollado por el autor hack202612 sobre la base `lerobot/smolvla_base` de Hugging Face. SmolVLA es una arquitectura VLA disenada para control roboticos de bajo coste computacional, publicada en el paper arXiv:2506.01844, que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones para generar comandos motores directamente a partir de observaciones visuales y de estado del robot.

Este ajuste concreto esta especializado en una unica tarea de manipulacion: "Pick the apple and place it in the box" (coger la manzana y colocarla en la caja). Se entreno sobre el dataset `Hrishikesh332/apple_v3_abc_fix8`, compuesto por 18 episodios y 16.190 fotogramas a 30 FPS, para el robot `mecharm270` con una camara denominada `Main_Camera`. El modelo tiene 450.046.176 parametros (aproximadamente 450 M) y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia radica en que demuestra el flujo de trabajo de imitacion de bajo coste con LeRobot: un VLA pequeno que puede desplegarse en hardware de consumo para tareas de robotica reales, y que sirve como ejemplo reproducible de fine-tuning de SmolVLA para un robot y una tarea concretos. No obstante, al tratarse de un ajuste muy especifico y sin resultados de evaluacion publicados, su utilidad practica queda limitada a ese escenario concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta; fine-tune de SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 (aprox. 450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; no orientado a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto que procesa observaciones multimodales (imagenes de camara y estado del robot) y emite acciones motoras. En este ajuste, las entradas son `observation.state` con forma `(7,)` y `observation.images.Main_Camera` con forma `(3, 480, 640)`, y la salida es `action` con forma `(7,)`. El modelo base es `lerobot/smolvla_base`, preentrenado y pensado para fine-tuning en tareas de imitacion concretas mediante la libreria LeRobot.

El entrenamiento se realizo con 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot version 0.6.0. El dataset de entrenamiento contiene 18 episodios y 16.190 fotogramas a 30 FPS para una unica tarea. No se detalla en la informacion disponible la composicion del dataset de preentrenamiento del modelo base, ni si hubo RLHF/DPO (no aplicable en el mismo sentido que en LLM), ni innovaciones tecnicas adicionales mas alla de las propias de SmolVLA.

## Capacidades

- Control roboticos de manipulacion: genera acciones de 7 dimensiones a partir de imagenes y estado del robot.
- Imitacion visual: aprende la tarea "Pick the apple and place it in the box" a partir de demostraciones.
- Procesamiento de vision: consume imagenes de una camara a 480x640 y 30 FPS.
- Integracion con LeRobot: ejecutable mediante `lerobot-rollout` y entrenable con `lerobot-train`.
- Despliegue en hardware de consumo segun la descripcion de SmolVLA.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingues: no disponible (no es un modelo de texto general).

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de coger una manzana y depositarla en una caja sobre el robot `mecharm270`, usando la camara `Main_Camera` como unica entrada visual.
- Reproduccion de flujos de imitacion con LeRobot: sirve como referencia para validar el pipeline `lerobot-rollout` en un robot real con la configuracion exacta de camara y estado.
- Prototipado de politicas VLA de bajo coste: al tener unos 450 M de parametros, permite experimentar con VLA en hardware de consumo antes de escalar a modelos mayores.
- Docencia y formacion en robotica: ejemplo reproducible de fine-tuning de SmolVLA con un dataset pequeno (18 episodios) y una unica tarea.
- Benchmark interno de recoleccion de datos: util para comparar la calidad de nuevos datasets de demostracion frente a `apple_v3_abc_fix8`.
- Base para nuevos fine-tunes: punto de partida para adaptar la tarea a otras frutas u objetos modificando el dataset y reentrenando con `lerobot-train`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors, la inferencia en precision completa requeriria del orden de 1,8 GB solo para pesos, mas memoria para activaciones y vision.
- GPU recomendadas: no disponible en la informacion; SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: probable segun la descripcion del modelo base, pero no confirmada con datos concretos para este fine-tune.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hack202612/smolvla_fix8_apple_v3` | 450 M | no disponible | Pick-and-place manzana | Apache 2.0 | Hugging Face (0 descargas) |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA general (base) | no disponible | Hugging Face |
| Otros VLA comparables (p. ej. RT-2, OpenVLA) | no disponible | no disponible | VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se entreno para la tarea "Pick the apple and place it in the box" con el robot `mecharm270` y la camara `Main_Camera`; no generaliza a otras tareas, objetos o configuraciones sin reentrenamiento.
- Sin resultados de evaluacion: no hay tasas de exito publicadas, por lo que se desconoce su fiabilidad real.
- Dataset muy pequeno: 18 episodios y 16.190 fotogramas, lo que aumenta el riesgo de sobreajuste y baja robustez ante cambios de iluminacion, posiciones o distractores.
- Dependencia de la configuracion exacta: los nombres de camara y las dimensiones de observacion deben coincidir con los del entrenamiento; de lo contrario, el modelo fallara.
- Sesgos: no disponible; al ser un modelo de robotica, los sesgos relevantes serian de distribucion de datos (posiciones, objetos, entorno), no linguisticos.
- Riesgo de alucinacion: no aplicable en el sentido de LLM, pero si existe riesgo de acciones erroneas o inseguras en el robot.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; verificar el cumplimiento en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-03) en los metadatos: posible inconsistencia a tener en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hack202612/smolvla_fix8_apple_v3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Hrishikesh332/apple_v3_abc_fix8
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Hrishikesh332/apple_v3_abc_fix8
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
