# howest-duck-sorting/smolvla-duck-1210

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Esta ficha concreta, `smolvla-duck-sorting/smolvla-duck-1210`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` realizado por el usuario `howest-duck-sorting` para la tarea especifica de recoger patos de goma ("pick up ducks") con un robot SO-101.

El modelo resuelve el problema de la imitacion visual-motora de bajo coste: convierte tres flujos de camara (256x256) y un vector de estado de 6 dimensiones en un vector de acciones de 6 dimensiones a 30 FPS, todo ello con 450 millones de parametros, lo que permite su despliegue en hardware de consumo. Es relevante porque demuestra el flujo completo de LeRobot: grabar un dataset propio, ajustar un VLA pequeno y ejecutarlo en un robot de bajo coste sin infraestructura de servidor.

El checkpoint se publico el 10 de diciembre de 2026, no tiene descargas ni valoraciones, y su model card no incluye resultados de evaluacion en robot real. La arquitectura subyacente combina un codificador visual, un modelo de lenguaje pequeno y un cabezal de acciones, segun el paper SmolVLA (arXiv:2506.01844).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) SmolVLA, ajuste fino de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot soporta ejecucion en FP32/BF16 segun dispositivo) |
| Idiomas soportados | no disponible (la tarea se define en ingles: "pick up ducks") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual para las tres camaras (`top_cam`, `front_cam`, `wrist_cam`, cada una a 256x256), un modelo de lenguaje pequeno que procesa la instruccion de tarea en lenguaje natural y un modulo de fusion que produce acciones continuas de 6 grados de libertad. El modelo consume `observation.state` de forma `(6,)` y tres tensores visuales `(3, 256, 256)`, y emite un vector `action` de forma `(6,)`. El objetivo de SmolVLA es lograr un rendimiento competitivo en manipulacion con un coste computacional reducido, apto para hardware de consumo.

El ajuste fino se realizo sobre el dataset `howest-duck-sorting/so101-duck-1210`, con 251 episodios, 64.777 fotogramas a 30 FPS y una unica tarea ("pick up ducks"). La configuracion de entrenamiento fue: 12.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.1. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitacion, el entrenamiento es supervisado sobre demostraciones.

## Capacidades

- Control robotico por imitacion: genera acciones de 6 dimensiones para un robot SO-101 (`so_follower`) a partir de observaciones visuales y de estado.
- Percepcion multimodal: procesa simultaneamente tres camaras RGB a 256x256 y el estado articular.
- Condicionamiento por lenguaje: acepta una instruccion de tarea en texto ("pick up ducks") que guia la politica.
- Manipulacion de objetos: la tarea entrenada es recoger patos de goma; no se documentan otras habilidades.
- Ejecucion en hardware de consumo: 450 M de parametros y pesos en safetensors, desplegable con LeRobot en GPU de gama media.
- Integracion con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train` para ejecucion y reentrenamiento.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Capacidades multilingues: no disponible; la unica instruccion documentada esta en ingles.
- Modo thinking, vision general o audio: no disponible (la vision es solo para control motor).

## Casos de uso

- Clasificacion y recogida de objetos en linea de montaje: el modelo puede recoger patos de goma de una cinta o superficie y depositarlos en una ubicacion, usando las tres camaras para localizar el objeto y el estado articular para planificar el agarre.
- Prototipado rapido de tareas de manipulacion: un equipo puede grabar 251 episodios con un SO-101, ajustar el modelo en 12.000 pasos y validar la tarea en menos de un dia, gracias a la receta de LeRobot.
- Demostraciones educativas de VLA: el checkpoint sirve para ensenar el flujo completo de aprendizaje por imitacion (grabacion, entrenamiento, rollout) en cursos de robotica, dado su tamano reducido y su licencia permisiva.
- Benchmark de referencia para nuevos datasets: al ser un ajuste fino reproducible (semilla 1000, hiperparametros documentados), permite comparar la calidad de nuevos datasets de recogida de objetos contra esta linea base.
- Investigacion en robustez visual: al exponer tres vistas, permite estudiar como afectan cambios de iluminacion, posicion del objeto o distracciones al rendimiento de un VLA pequeno.
- Despliegue en robot de bajo coste para tareas repetitivas: el modelo cabe en GPUs de consumo y puede ejecutarse a 30 FPS en un puesto de trabajo con una RTX 4090 o similar, sin servidor dedicado.
- Generacion de datos sinteticos de accion: las trayectorias generadas pueden usarse como referencia para comparar politicas o para aumentar datasets de imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito en robot real, ni de comparaciones con otras politicas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parametros, los pesos en FP32 ocupan aproximadamente 1,8 GB; en BF16, unos 0,9 GB. A ello hay que sumar las activaciones de tres imagenes de 256x256 y el estado, por lo que una GPU con 4-6 GB de VRAM es suficiente en la mayoria de configuraciones.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 para entrenamiento; para inferencia basta una GPU de gama media.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de VRAM (GTX 1660 Super, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=howest-duck-sorting/smolvla-duck-1210`), con soporte de dispositivos CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: la politica se entrena y ejecuta a 30 FPS (frecuencia del dataset), por lo que se espera un ciclo de inferencia inferior a 33 ms en GPU moderna; no se publican mediciones exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck-1210 (este) | 450 M | no disponible | Recoger patos con SO-101 | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para ajuste fino | Apache 2.0 | Hugging Face (modelo base) |
| OpenVLA | no disponible en la informacion | no disponible | VLA generalista | no disponible | no disponible |
| pi0 (Physical Intelligence) | no disponible en la informacion | no disponible | VLA generalista | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o tasas de exito con alternativas; la comparativa se limita a parametros, licencia y disponibilidad cuando estos constan.

## Limitaciones y advertencias

- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su fiabilidad fuera del conjunto de entrenamiento.
- Tarea unica y estrecha: solo se entreno para "pick up ducks"; no generaliza a otras tareas sin nuevo ajuste fino.
- Dependencia del hardware: requiere un robot SO-101 (`so_follower`) y exactamente tres camaras con los nombres `top_cam`, `front_cam` y `wrist_cam`; cualquier cambio de configuracion invalida la politica.
- Sensibilidad al entorno: al ser aprendizaje por imitacion, es probable que falle ante cambios de iluminacion, posicion de objetos o distracciones no presentes en los 251 episodios.
- Sesgos: no documentados, pero el dataset refleja una unica configuracion fisica y un unico operador, lo que puede introducir sesgos de posicion y estilo de agarre.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones fisicamente invalidas o inseguras fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Idiomas: la unica instruccion documentada esta en ingles; no se garantiza el comportamiento con instrucciones en castellano.
- Repositorio sin actividad: 0 descargas y 0 valoraciones en el momento de la consulta, lo que reduce la evidencia externa sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck-1210
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/so101-duck-1210
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/so101-duck-1210
