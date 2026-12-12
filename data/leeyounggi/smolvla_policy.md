# Leeyounggi/smolvla_policy

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y de estado, y de instrucciones en lenguaje natural. El modelo base `lerobot/smolvla_base` se describe en el paper arXiv:2506.01844 y esta pensado para alcanzar rendimiento competitivo con un coste computacional reducido, de forma que pueda desplegarse en hardware de consumo. La ficha que nos ocupa, `Leeyounggi/smolvla_policy`, es un fine-tuning de ese modelo base sobre un dataset propio de 30 episodios.

Este fine-tuning concreto se ha entrenado para una tarea de manipulacion bimanual en un robot de tipo `dual_so102_sim_mirror` con tres camaras (`cam_top`, `cam_wrist_left`, `cam_wrist_right`): colocar simultaneamente con ambos brazos pegamentos rojos y negros en sus cestas correspondientes y, despues, hacer lo mismo con pares de gomas apiladas. El modelo consume un vector de estado de 6 dimensiones y tres imagenes de 256x256, y produce un vector de accion de 14 dimensiones.

Con 450.046.176 parametros (segun los pesos en safetensors), licencia Apache 2.0 y libreria LeRobot, es un ejemplo de politica de imitacion ligera y reproducible. Su relevancia practica es limitada fuera del entorno robotico exacto para el que se entreno, pero sirve como referencia de como se publica y despliega una politica VLA de tamano reducido en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun SmolVLA (arXiv:2506.01844); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se define en ingles en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base (fine-tune) |
| Tipo de robot | dual_so102_sim_mirror |
| Camaras | cam_top, cam_wrist_left, cam_wrist_right |
| Entrada de estado | observation.state, shape (6,) |
| Entradas visuales | 3 imagenes, shape (3, 256, 256) |
| Salida de accion | action, shape (14,) |
| Dataset de entrenamiento | Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629 |
| Episodios / frames | 30 episodios / 40110 frames a 30 FPS |
| Pasos de entrenamiento | 20000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 0.0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.0 |

## Arquitectura y entrenamiento

SmolVLA es una politica de tipo vision-lenguaje-accion que combina percepcion visual, una representacion del estado del robot y una instruccion en lenguaje natural para generar acciones de control. La model card describe el modelo base como "compacto y eficiente", capaz de lograr rendimiento competitivo con costes computacionales reducidos y desplegable en hardware de consumo. No se detallan en la informacion proporcionada el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion exacta del corpus de preentrenamiento del modelo base.

El fine-tuning se realizo con LeRobot 0.6.0 durante 20000 pasos, con batch size 16, optimizador AdamW y learning rate 1e-4, sobre un dataset de 30 episodios y 40110 frames grabados a 30 FPS para una tarea bimanual concreta. No se indica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal atribuible al metodo es la reduccion de escala del modelo VLA para permitir inferencia en hardware asequible, sin datos concretos de latencia en esta ficha.

## Capacidades

- Generacion de acciones de control robotico a partir de observaciones visuales (tres camaras) y de estado (vector de 6 dimensiones).
- Ejecucion de tareas de manipulacion bimanual guiadas por una instruccion en lenguaje natural.
- Percepcion visual multi-camara con resolucion de 256x256 por imagen.
- Control de un robot de tipo `dual_so102_sim_mirror` con salida de accion de 14 dimensiones.
- Aprendizaje por imitacion: reproduce comportamientos derivados de demonstrations teleoperadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, vision general, audio ni capacidades multilingues en la informacion proporcionada.

## Casos de uso

- Manipulacion bimanual de laboratorio: el modelo ejecuta la tarea exacta para la que fue entrenado (colocar pegamentos y gomas en sus cestas) en un robot `dual_so102_sim_mirror`, usando las tres camaras y el estado de 6 dimensiones como entrada.
- Reproduccion de experimentos de imitacion: sirve como punto de partida reproducible para validar el pipeline de LeRobot 0.6.0 con 20000 pasos y batch 16 sobre un dataset pequeno de 30 episodios.
- Base para fine-tuning en tareas similares: al derivar de `lerobot/smolvla_base` y publicarse con licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre nuevos datasets de manipulacion bimanual.
- Prototipado de politicas VLA en hardware de consumo: el tamano de 450 millones de parametros y el enfoque "compacto" del modelo base lo hacen apto para pruebas en estaciones con GPU de gama media, aunque no se publican requisitos exactos.
- Evaluacion de robustez ante variaciones de escena: util para medir como se comporta una politica entrenada con pocos episodios cuando cambian posiciones de objetos o iluminacion (la model card sugiere registrar estos factores en la evaluacion).
- Docencia y divulgacion de robotica de imitacion: el repositorio incluye comandos `lerobot-rollout` y `lerobot-train` que permiten demostrar el ciclo completo grabacion-entrenamiento-despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 450 millones de parametros en precision de 16 bits ocupa aproximadamente 0,9 GB solo en pesos, a lo que habria que sumar el codificador visual y el estado de inferencia; no se confirma esta cifra en la documentacion.
- GPU recomendadas: no disponible. La model card del modelo base afirma que puede desplegarse en hardware de consumo, sin especificar modelos.
- Compatibilidad con GPU de consumo: probable segun la afirmacion del modelo base, pero sin confirmacion de modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` (estrategia `base`) y entrenamiento con `lerobot-train`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leeyounggi/smolvla_policy | 450.046.176 | no disponible | Politica VLA bimanual (fine-tune) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | Politica VLA base | no disponible | Hugging Face |
| Alternativas VLA de mayor escala (p. ej. familias tipo OpenVLA) | no disponible | no disponible | Politica VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea ("colocar pegamentos rojos y negros en sus cestas y despues las gomas apiladas") y un unico tipo de robot (`dual_so102_sim_mirror`); fuera de ese entorno su utilidad es muy limitada.
- Dataset pequeno: solo 30 episodios y 40110 frames, lo que aumenta el riesgo de sobreajuste y de baja generalizacion ante cambios de posicion, iluminacion o distractores.
- Sin evaluacion publicada: no hay tasas de exito ni resultados de benchmarks, por lo que no puede afirmarse su fiabilidad en produccion.
- Dependencia de hardware y calibracion: requiere un robot del tipo indicado, tres camaras con nombres de observacion coincidentes y un puerto correctamente configurado; errores de calibracion o de indices de camara degradan el comportamiento.
- Idiomas: no se documenta soporte multilingue; la instruccion de tarea se proporciona en ingles.
- Riesgo de alucinacion en el sentido de acciones incorrectas: como politica de imitacion, puede generar trayectorias no validas ante observaciones fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y del dataset asociado antes de un despliegue comercial.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un dataset reducido y de una unica tarea, el comportamiento esta fuertemente condicionado por la distribucion de las demonstrations.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leeyounggi/smolvla_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/so102_daiso_camera_home_return_30ep_20261212_020629
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
