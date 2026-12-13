# mindyli1104/act_clean_paper_balls_v1

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice bloques cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion robotica. Este repositorio concreto, `mindyli1104/act_clean_paper_balls_v1`, es una politica entrenada con LeRobot sobre el robot `so101_follower` para la tarea de recoger bolas de papel de una mesa y depositarlas en una caja.

El modelo cuenta con 51.668.614 parametros (aproximadamente 51,7 millones) y consume como entrada el estado de las articulaciones (vector de 6 dimensiones) junto con dos flujos de imagen RGB de 480x640 procedentes de camaras de muneca y cenital. Produce como salida un vector de accion de 6 dimensiones. El repositorio ocupa 0,2 GB y los pesos estan en formato safetensors.

Es relevante como ejemplo de politica de imitacion ligera y desplegable en hardware asequible, entrenada con solo 25 episodios (23.371 fotogramas a 30 FPS) durante 25.000 pasos. No es un modelo de lenguaje ni un modelo fundacional general: es una politica robotica especifica de tarea, sin resultados de evaluacion publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se pasa como cadena al entorno de ejecucion) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so101_follower` |
| Camaras | `wrist`, `top` (RGB 3x480x640) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Dataset de entrenamiento | `mindyli1104/clean_paper_balls_v1` (25 episodios, 23.371 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 25.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador visual (procesa las dos imagenes de 480x640) con un transformer que fusiona las observaciones (estado de 6 dimensiones e imagenes) y genera un bloque de acciones futuras en lugar de un unico paso. Esta prediccion por chunks, descrita en el paper arXiv:2304.13705, mitiga el problema de compounding error tipico de las politicas paso a paso y permite un control mas suave. El modelo sigue el paradigma de aprendizaje por imitacion a partir de datos de teleoperacion.

El entrenamiento se realizo con LeRobot 0.7.2 sobre 25 episodios teleoperados de la tarea "Pick up all paper balls on the desk and throw them into the box", con 23.371 fotogramas a 30 FPS, durante 25.000 pasos con batch de 8, AdamW y learning rate 1e-05. No se indica en la informacion disponible si hubo aumento de datos, regularizacion especifica ni tecnicas de RLHF/DPO (no aplicables a este tipo de politica). Tampoco se detalla la composicion exacta del dataset mas alla del numero de episodios y fotogramas.

## Capacidades

- Control robotico de manipulacion: genera comandos de accion de 6 dimensiones para el robot `so101_follower`.
- Percepcion visual multimodal: procesa simultaneamente dos camaras RGB (muneca y cenital) a 480x640.
- Aprendizaje por imitacion: reproduce la tarea aprendida de recoger bolas de papel y depositarlas en una caja.
- Prediccion de chunks de accion: emite secuencias cortas de acciones en lugar de pasos aislados.
- Ejecucion en tiempo real: disenado para inferencia a 30 FPS en el bucle de control.
- Integracion con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico, capacidades multilingues ni modo thinking; es una politica motora, no un modelo de lenguaje.

## Casos de uso

- Recogida automatizada de residuos ligeros: la politica esta entrenada especificamente para detectar y recoger bolas de papel de una superficie y depositarlas en una caja, por lo que encaja en demos de limpieza de escritorio o laboratorio.
- Prototipado de aprendizaje por imitacion: sirve como referencia reproducible para validar el pipeline completo de LeRobot (grabacion, entrenamiento y despliegue) con un dataset pequeno de 25 episodios.
- Investigacion en manipulacion con robots de bajo coste: el robot `so101_follower` y las dos camaras RGB permiten experimentar con vision y control sin hardware industrial.
- Benchmark interno de politicas ACT: util como linea base para comparar variaciones de arquitectura, numero de episodios o configuracion de camaras en la misma tarea.
- Educacion y formacion: ejemplo didactico de como una politica transformer transforma observaciones visuales y de estado en acciones motoras.
- Pruebas de robustez ante cambios de iluminacion o posicion: al ser una tarea acotada, permite medir la sensibilidad de la politica a variaciones del entorno (aunque no hay resultados publicados de dichas pruebas).
- Integracion en flujos de robotica de escritorio: desplegable con `lerobot-rollout` en un PC con GPU y el robot fisico, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parametros los pesos en precision de entrenamiento ocupan del orden de 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; cualquier GPU con CUDA compatible con PyTorch y suficiente para dos flujos de video 480x640 a 30 FPS deberia ser suficiente (no confirmado).
- Cabe en GPU consumer: si, por el tamano del modelo (estimacion orientativa).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica).
- Latencia y throughput: no disponibles; el bucle de control opera a 30 FPS segun el dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_clean_paper_balls_v1 (este) | 51,7 M | estado (6,) + 2 imagenes 480x640 | Recoger bolas de papel (so101_follower) | no disponible | Hugging Face, 0 descargas |
| Otras politicas ACT en LeRobot Hub | variable | variable | variable | variable | no disponible (no se aportan datos concretos) |
| Diffusion Policy (referencia metodologica) | no disponible | no disponible | manipulacion por imitacion | no disponible | no disponible |

No se dispone de datos concretos de modelos comparables en la informacion proporcionada; la comparativa con alternativas especificas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 25 episodios de un unico entorno, la politica puede sobreajustarse a posiciones, iluminacion y disposicion concretas de la mesa y los objetos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de acciones erroneas o inseguras fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje; la tarea se pasa como cadena al entorno, pero el modelo no la interpreta semanticamente.
- Restricciones de licencia: la licencia no esta disponible ("More Information Needed"), por lo que no se puede confirmar el uso comercial.
- Sin resultados de evaluacion: no hay tasas de exito publicadas, lo que impide valorar su fiabilidad real.
- Dependencia de hardware especifico: requiere el robot `so101_follower` y dos camaras con los nombres `wrist` y `top`; otro hardware o configuracion de camaras puede invalidar la politica.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-13) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mindyli1104/act_clean_paper_balls_v1
- Dataset: https://huggingface.co/datasets/mindyli1104/clean_paper_balls_v1
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mindyli1104/clean_paper_balls_v1
