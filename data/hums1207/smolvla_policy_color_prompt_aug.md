# hums1207/smolvla_policy_color_prompt_aug

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto, `hums1207/smolvla_policy_color_prompt_aug`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `hums1207/organize_cloth_color_prompt`, y esta especializado en una tarea de manipulacion bimanual con un robot `dual_so102_client`.

El modelo resuelve el problema del control robotico por imitacion: dado un estado de articulaciones de 6 dimensiones y tres imagenes de camara de 256x256 pixeles, predice un vector de accion de 14 dimensiones. Su relevancia radica en que demuestra que es posible ajustar un VLA compacto (450 millones de parametros) para tareas especificas con pocos datos (36 episodios, 72.357 frames) y desplegarlo en hardware de consumo.

Arquitectura VLA basada en transformers, con licencia Apache 2.0, formato safetensors y un tamano de repositorio de 0.9 GB. El modelo esta pensado para inferencia en tiempo real a 30 FPS sobre robots fisicos, no para generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformers |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en la tarea de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en una unica red. El modelo consume tres imagenes de 256x256 (camara superior y dos camaras de muneca) junto con el estado de las articulaciones (vector de 6 dimensiones) y una instruccion textual, y produce un vector de accion continuo de 14 dimensiones que corresponde a las dos manos del robot `dual_so102_client`. El paper asociado es arXiv:2506.01844.

El fine-tuning se realizo con LeRobot 0.6.0 durante 20.000 pasos, con batch size de 8, optimizador AdamW y learning rate de 0.0001, semilla 1000. El dataset de entrenamiento `hums1207/organize_cloth_color_prompt` contiene 36 episodios y 72.357 frames a 30 FPS, con una unica tarea compuesta: coger un rotulador rojo con la mano derecha y un mango amarillo con la izquierda, rodar por tres caminos verdes, colocar el rotulador en la esquina derecha, doblar las mangas azules hacia los marcadores rojos y volver a la posicion inicial. No se especifica si se aplico RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control robotico por imitacion: predice acciones de 14 dimensiones para un robot bimanual a partir de observaciones visuales y estado de articulaciones.
- Percepcion visual multi-camara: procesa tres flujos de imagen simultaneos (camara superior y dos camaras de muneca) a 256x256.
- Seguimiento de instrucciones en lenguaje natural: la tarea se especifica como un prompt textual detallado en ingles.
- Manipulacion bimanual coordinada: el vector de accion de 14 dimensiones sugiere control de dos brazos de 7 grados de libertad cada uno.
- Ejecucion en tiempo real: entrenado con datos a 30 FPS, pensado para inferencia en bucle cerrado sobre el robot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento general ni generacion de texto libre; es un modelo puramente de politica robotica.

## Casos de uso

- Automatizacion de tareas de plegado de ropa: el modelo esta entrenado especificamente para doblar mangas azules hacia marcadores rojos, por lo que puede desplegarse en una celula de manipulacion textil para esa tarea concreta.
- Manipulacion bimanual con rotulador y mango: sirve para tareas que requieren coordinar dos efectores (rodar caminos con un rotulador sujeto por una mano y un mango por la otra), util en laboratorios de robotica que replican el setup `dual_so102_client`.
- Investigacion en aprendizaje por imitacion: como fine-tuning de referencia de SmolVLA, permite estudiar como afecta el numero de episodios (36) y el prompt de color al rendimiento de un VLA compacto.
- Prototipado rapido en hardware de consumo: al tener 450 millones de parametros, puede ejecutarse en una GPU de gama media para validar politicas antes de escalar a modelos mayores.
- Benchmark de generalizacion a variaciones de color: el nombre del repositorio sugiere aumento de datos con prompts de color, util para evaluar robustez ante consignas cromaticas.
- Educacion y demos de LeRobot: sirve como ejemplo completo de pipeline `lerobot-train` y `lerobot-rollout` para ensenar el flujo de trabajo de entrenamiento y despliegue de politicas VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parametros en safetensors (0.9 GB de repositorio), la inferencia en fp32 requeriria aproximadamente 1,8 GB solo para pesos, mas activaciones y buffers de imagen.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) deberia ser suficiente para inferencia.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 8 GB o mas, aunque el dato no esta confirmado en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el metodo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de politica robotica.
- Latencia y throughput: no disponibles; el entrenamiento usa datos a 30 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se confirma la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hums1207/smolvla_policy_color_prompt_aug | 450 M | no disponible | Politica VLA bimanual (tarea de plegado) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base preentrenado | Apache 2.0 (segun repositorio base) | Hugging Face |
| Otros VLA de la familia SmolVLA | no disponible | no disponible | Politica robotica general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para una tarea concreta (plegado de mangas y manejo de rotulador) sobre un robot `dual_so102_client`; no generaliza a otras tareas ni robots sin reentrenamiento.
- Dataset muy pequeno: 36 episodios y 72.357 frames son pocos datos, lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su fiabilidad en produccion.
- Dependencia del prompt exacto: la instruccion textual debe coincidir con la tarea de entrenamiento; variaciones en el texto pueden degradar el comportamiento.
- Dependencia de la configuracion de camaras: las claves de observacion (`cam_top`, `cam_wrist_left`, `cam_wrist_right`) y las dimensiones deben coincidir exactamente con las usadas en entrenamiento.
- Idiomas: no hay soporte multilingue declarado; la unica instruccion documentada esta en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion requiere validacion propia.
- Riesgo de alucinacion en el sentido de acciones incorrectas: como politica de imitacion, puede generar trayectorias no seguras ante estados fuera de distribucion, con el consiguiente riesgo fisico en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hums1207/smolvla_policy_color_prompt_aug
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/hums1207/organize_cloth_color_prompt
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hums1207/organize_cloth_color_prompt
