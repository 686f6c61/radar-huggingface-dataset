# felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_less_steps

## Resumen

SmolVLA es un modelo de visión-lenguaje-acción (VLA) compacto desarrollado en el ecosistema LeRobot de Hugging Face, diseñado para control robótico mediante aprendizaje por imitación y suficientemente ligero como para ejecutarse en hardware de consumo. Esta ficha concreta corresponde a un ajuste fino del modelo base `lerobot/smolvla_base` publicado por el usuario felsager, orientado a tareas de recogida de cubos de colores con un robot UR5e.

El modelo recibe el estado articular del robot y tres vistas de cámara (superior, de muñeca y una tercera cámara etiquetada como `empty_camera_0`) a 480x640 y devuelve un vector de 10 acciones, operando a 30 FPS. Cuenta con aproximadamente 450 millones de parámetros en pesos completos (safetensors) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que demuestra que un VLA de menos de 500 millones de parámetros puede entrenarse con 1000 episodios (239.640 frames) y desplegarse en un equipo de escritorio con GPU consumer, reduciendo la barrera de entrada para investigación en manipulación robótica frente a modelos VLA de varios miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en transformer, familia SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; procesa observaciones por paso a 30 FPS) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (las tareas se especifican en ingles: "pick up the blue cube.", "pick up the yellow cube.", "pick up the green cube.", "pick up the red cube.") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria lerobot) |

Datos adicionales de despliegue:

| Parametro | Valor |
|---|---|
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist, empty_camera_0 |
| Entrada observation.state | (10,) |
| Entrada observation.images.* | (3, 480, 640) |
| Salida action | (10,) |
| Dataset de entrenamiento | felsager/vla_cubes_v4 (1000 episodios, 239640 frames, 30 FPS) |
| Pasos de entrenamiento | 50000 |
| Batch size | 128 |
| Optimizador | AdamW |
| Learning rate | 0.001 |
| Seed | 0 |
| Version de LeRobot | 0.6.2 |
| Tamano del repositorio | 6.6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo de vision-lenguaje-accion compacto que combina un codificador visual, un codificador de instrucciones en lenguaje natural y un modulo de accion que genera comandos motores a partir de la fusion de ambas modalidades junto con el estado del robot. El modelo base `lerobot/smolvla_base` se ajusta de forma supervisada sobre el dataset `felsager/vla_cubes_v4`, compuesto por 1000 episodios de teleoperacion (239.640 frames a 30 FPS) con cuatro tareas de recogida de cubos por color.

El ajuste fino se realizo durante 50.000 pasos con batch size 128, optimizador AdamW y learning rate 0.001, usando LeRobot 0.6.2. El nombre del repositorio indica variantes de configuracion respecto al ajuste por defecto: acciones relativas ("rel_acts"), un calentamiento del learning rate mas largo ("longer_warmup") y un numero reducido de pasos ("less_steps"). No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, el numero total de tokens o la existencia de etapas de RLHF o DPO, que en este tipo de modelos de control no son habituales.

## Capacidades

- Generacion de acciones de control roboticos a 30 FPS a partir de observaciones multimodales (estado articular + imagenes de camaras).
- Percepcion visual multi-camara: procesa tres flujos de imagen de 480x640 simultaneamente (top, wrist y empty_camera_0).
- Condicionamiento por instruccion en lenguaje natural para seleccionar la tarea (recoger cubo azul, amarillo, verde o rojo).
- Aprendizaje por imitacion: ejecuta politicas entrenadas a partir de demostraciones teleoperadas.
- Soporte de tool calling: no disponible; es un modelo de politica robotica, no un LLM conversacional.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; ejecuta trayectorias paso a paso por control reactivo.
- Capacidades multilingues: no disponibles; las instrucciones estan en ingles.
- Capacidad especial: salida de acciones relativas ("rel_acts" en el nombre del checkpoint), pensada para facilitar la transferencia entre configuraciones de robot.

## Casos de uso

- Recogida de cubos en laboratorio: el modelo ejecuta las cuatro tareas de pick de cubos de color directamente con el comando `lerobot-rollout`, ideal para validar el pipeline completo de LeRobot antes de escalar a tareas mas complejas.
- Punto de partida para ajuste fino en nuevas tareas de pick-and-place: al estar construido sobre `lerobot/smolvla_base` y requerir solo 1000 episodios de teleoperacion, sirve como referencia para entrenar politicas con un presupuesto de datos y computo reducido.
- Prototipado con robot UR5e y pinza: la configuracion de entradas (10 dimensiones de estado, salida de 10 acciones) coincide con la del robot ur5e_hand_e, por lo que puede desplegarse directamente sobre ese hardware sin reentrenamiento.
- Investigacion en aprendizaje por imitacion: permite reproducir el ajuste fino (50.000 pasos, batch 128, AdamW, lr 0.001, seed 0) y comparar variantes de configuracion como acciones relativas o calentamiento del learning rate.
- Benchmark de despliegue en hardware consumer: con 450 millones de parametros y pesos safetensors, el modelo permite medir latencia y tasa de exito de un VLA en GPU de consumo frente a modelos de varios miles de millones de parametros.
- Integracion en pipelines de robotica con LeRobot: se carga directamente con `--policy.path=felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_less_steps` en `lerobot-rollout`, lo que facilita su inclusion en scripts de evaluacion automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en pesos completos, la inferencia en precision nativa requiere varios GB de VRAM, y el repositorio ocupa 6,6 GB en disco, por lo que se recomienda al menos una GPU con 8-12 GB para cargar el checkpoint completo con imagenes de 480x640.
- GPU recomendadas: no disponibles en la documentacion; el paper de SmolVLA (arXiv:2506.01844) describe el modelo como desplegable en hardware de consumo.
- GPU consumer: el diseno del modelo (450M de parametros) apunta a que cabe en tarjetas consumer de gama media y alta, aunque la model card no especifica modelos concretos.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`, duracion configurable, por ejemplo 60 segundos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles; el modelo opera a la frecuencia del dataset (30 FPS) pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_less_steps | 450M | 3 imagenes 480x640 + estado (10,) | Sin resultados publicados | Apache 2.0 | Hugging Face (16 descargas) |
| lerobot/smolvla_base | No disponible | No disponible | Descrito en arXiv:2506.01844 como competitivo con menor coste computacional | Apache 2.0 | Hugging Face |
| Otros modelos VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no incluye datos de terceros modelos VLA para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el modelo se ha entrenado exclusivamente con cubos de cuatro colores sobre una mesa, por lo que su comportamiento fuera de esa distribucion no esta caracterizado.
- Riesgo de alucinacion: en un VLA las "alucinaciones" se manifiestan como acciones incorrectas o trayectorias fallidas; el modelo esta condicionado a cuatro instrucciones fijas y no se ha evaluado su robustez ante objetos, fondos o iluminacion distintos.
- Limitaciones de contexto o idioma: las instrucciones estan en ingles y limitadas a las cuatro tareas del dataset; no hay soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con obligacion de incluir el aviso de licencia.
- Caveat para produccion: no hay metricas de tasa de exito en robot real; la camara `empty_camera_0` aparece en las entradas de observacion y su proposito (posiblemente un hueco no usado o una camara redundante) no esta documentado.
- El nombre del checkpoint sugiere configuraciones atipicas (acciones relativas, calentamiento del learning rate mas largo, menos pasos) que pueden afectar a la transferencia a otros robots.
- La model card es una plantilla de LeRobot con secciones sin rellenar (evaluacion y demo), lo que reduce la informacion disponible sobre fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_less_steps
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/vla_cubes_v4
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visor del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4
