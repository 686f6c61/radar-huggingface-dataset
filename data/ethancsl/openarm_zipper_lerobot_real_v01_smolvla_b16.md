# ethanCSL/openarm_zipper_lerobot_real_v01_smolvla_b16

## Resumen

`ethanCSL/openarm_zipper_lerobot_real_v01_smolvla_b16` es un policy de robótica basado en SmolVLA, un modelo visión-lenguaje-acción compacto desarrollado en el contexto de LeRobot (Hugging Face), afinado por el usuario ethanCSL a partir del checkpoint base `lerobot/smolvla_base`. El modelo recibe el estado articular del robot y tres cámaras (cuerpo, muñeca izquierda y muñeca derecha) y produce un vector de acción de 16 dimensiones a 30 FPS.

Resuelve una tarea concreta de manipulación: sostener una bolsa con cremallera con la mano izquierda y cerrarla con la derecha, sobre el robot `openarm_umeow`. Es relevante porque demuestra el flujo completo de imitación con hardware de consumo: fine-tuning de un VLA de 450 millones de parámetros sobre 30 episodios y 15.421 frames capturados en tiempo real.

El checkpoint tiene 450.046.176 parámetros, pesa 0,9 GB en el repositorio y se distribuye con licencia Apache 2.0 en formato safetensors para la librería `lerobot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta SmolVLA, segun el paper arXiv:2506.01844 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (el condicionamiento linguistico proviene de la instruccion de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones especificas del policy:

| Parametro | Valor |
|---|---|
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | openarm_umeow |
| Camaras | body_cam, wrist_cam, right_wrist_cam |
| Entrada de estado | observation.state, forma (6,) |
| Entrada visual | 3 imagenes de (3, 256, 256) |
| Salida | action, forma (16,) |
| Frecuencia de control | 30 FPS |
| Libreria | lerobot (version de entrenamiento 0.6.2) |

## Arquitectura y entrenamiento

SmolVLA es un modelo visión-lenguaje-acción compacto orientado a despliegue en hardware de consumo, descrito en el paper arXiv:2506.01844. El policy consume una instruccion de tarea en lenguaje natural, el vector de estado de 6 dimensiones y tres vistas de cámara de 256x256 píxeles, y emite directamente un vector de acción de 16 dimensiones. No se detalla en la información disponible la composición interna de encoders ni el mecanismo de fusión entre modalidades.

El fine-tuning se realizó con LeRobot 0.6.2 sobre el dataset `ethanCSL/openarm_zipper_lerobot_real_v01`: 30 episodios, 15.421 frames a 30 FPS, con la instrucción "Hold the zipper bag with the left hand and zip it closed with the right hand." La configuración de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la información disponible si hubo etapas de RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generacion de acciones de control continuo para robot manipulador (vector de 16 dimensiones) a partir de observaciones multimodales.
- Condicionamiento por instruccion en lenguaje natural mediante el prompt de tarea.
- Percepcion visual multi-camara: tres vistas simultaneas (cuerpo y dos muñecas) a 256x256.
- Imitacion de politicas aprendidas por demostracion (behavior cloning) sobre hardware real.
- Ejecucion autonoma en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Reentrenamiento y fine-tuning adicional con `lerobot-train` sobre nuevos datasets.
- No dispone de tool calling, agentes multi-paso, razonamiento textual ni capacidades de audio o generacion de texto en el sentido conversacional.

## Casos de uso

- Cierre automatizado de bolsas con cremallera en linea de envasado: el policy ejecuta la secuencia bimanual de sujeción y cierre aprendida del dataset, adecuado porque la tarea está modelada exactamente en los datos de entrenamiento.
- Demostracion de imitación en robot bimanual de bajo coste: sirve como referencia reproducible del flujo completo (captura de 30 episodios, fine-tuning de 20.000 pasos, despliegue) sobre el robot `openarm_umeow`.
- Punto de partida para fine-tuning en tareas de manipulación textil: el checkpoint base `lerobot/smolvla_base` permite reentrenar con nuevos episodios de operaciones sobre tejidos o plásticos flexibles.
- Validación de pipelines de inferencia LeRobot: útil para comprobar integración de cámaras, calibración y frecuencias de 30 FPS antes de escalar a datasets mayores.
- Investigación en políticas VLA compactas: con 450 millones de parámetros y 0,9 GB de pesos, es viable ejecutar experimentos de ablación en una sola GPU de consumo.
- Recolección de datos de evaluación: sirve como política base para comparar tasas de éxito entre configuraciones de cámara, iluminación o posiciones de objeto en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han aportado resultados de evaluación en robot real para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en safetensors, por lo que con pesos en FP16/BF16 el modelo cabe holgadamente en GPUs de consumo de 8 GB o superiores, incluyendo margen para las tres cámaras y el bucle de control. No se publican cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB, como RTX 3060, RTX 4060, RTX 4090; para entrenamiento con batch size 16 se recomienda una GPU de 24 GB o superior, aunque la información disponible no especifica requisitos de entrenamiento.
- Cabe en GPU de consumo: sí, según el tamaño de pesos y la orientación del paper a hardware de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput: el control se ejecuta a 30 FPS según la configuración del dataset; no se publican cifras de latencia por paso ni throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/openarm_zipper_lerobot_real_v01_smolvla_b16 | 450.046.176 | Policy VLA de imitacion para openarm_umeow | no disponible | apache-2.0 | Hugging Face, libreria lerobot |
| lerobot/smolvla_base | no disponible en la informacion | Policy VLA base pretrenada | no disponible | no disponible en la informacion | Hugging Face, libreria lerobot |
| Otros policies LeRobot del mismo robot | no disponible | Policy de imitacion | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es el modelo base `lerobot/smolvla_base`, del que este checkpoint es un fine-tuning. No hay datos de rendimiento de ninguno de los dos en la información disponible, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados; la tasa de éxito real de la tarea es desconocida.
- El entrenamiento se limita a 30 episodios, una cantidad reducida que suele implicar poca generalización a posiciones, iluminación o instancias de bolsa distintas.
- El policy está especializado en un único robot (`openarm_umeow`), una única tarea y una configuración concreta de tres cámaras; cambiar la disposición de cámaras o el robot invalida su uso directo.
- Requiere que los nombres e índices de cámara coincidan con las claves de observación del entrenamiento.
- El condicionamiento es por instrucción de tarea concreta; no se documenta robustez frente a variaciones del prompt.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: al ser un modelo generativo de acciones, puede producir trayectorias erróneas sin señal de confianza.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `lerobot/smolvla_base` y del paper asociado antes de desplegar en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_zipper_lerobot_real_v01_smolvla_b16
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_zipper_lerobot_real_v01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_zipper_lerobot_real_v01
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
