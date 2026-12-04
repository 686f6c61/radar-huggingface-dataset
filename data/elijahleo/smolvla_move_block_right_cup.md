# elijahleo/smolvla_move_block_right_cup

## Resumen

SmolVLA es una familia de modelos vision-language-action (VLA) compactos desarrollada por Hugging Face, disenada para control robotico de bajo coste computacional y desplegable en hardware de consumo. Este repositorio concreto, `elijahleo/smolvla_move_block_right_cup`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un dataset propio de demostraciones teleoperadas para una unica tarea: mover un bloque a la derecha de una taza.

El modelo sigue el paradigma de imitacion aprendizaje: consume el estado articular del robot junto con tres flujos de camara y emite un vector de accion de 6 dimensiones que se ejecuta en el robot follower. Con 450 millones de parametros, se situa en el rango de modelos VLA ligeros, pensados para iteracion rapida y despliegue en estaciones de trabajo con GPU consumer.

Es relevante como ejemplo de flujo completo de LeRobot: un investigador puede clonar el repositorio, grabar su propio dataset, fine-tunear desde el checkpoint base y desplegar con el CLI `lerobot-rollout`. La licencia Apache 2.0 facilita su reutilizacion comercial y academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, segun paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), 3 x `observation.images.*` (3, 256, 256) |
| Salidas | `action` (6,) |
| Tipo de robot | follower |
| Camaras declaradas | back, right_side, gripper, newtop, newside, front |
| Tamano del repo | 0.9 GB |
| Libreria | lerobot 0.6.1 |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un modelo de lenguaje pequeno y un cabezal de accion, segun el paper arXiv:2506.01844. El modelo procesa simultaneamente tres imagenes de 256x256 y el vector de estado del robot de 6 dimensiones, y produce una accion de 6 dimensiones por paso de control. La model card no detalla la composicion interna exacta (capas, atencion, fusion multimodal) mas alla de la referencia al paper.

El fine-tuning se realizo sobre el dataset `move_block_right_cup`, compuesto por 50 episodios y 22.708 frames a 30 FPS, con una unica instruccion en lenguaje natural: "Move the block to the right of the cup". La configuracion de entrenamiento fue de 20.000 pasos, batch de 8, optimizador AdamW, learning rate 1e-4 y semilla 0. No se menciona uso de RLHF, DPO ni tecnicas de refuerzo; el paradigma es imitacion supervisada pura sobre demostraciones.

## Capacidades

- Control robotico de una tarea especifica de manipulacion: mover un bloque a la derecha de una taza.
- Fusion multimodal de tres vistas de camara con el estado articular del robot.
- Generacion de acciones continuas de 6 dimensiones a 30 FPS.
- Condicionamiento por instruccion en lenguaje natural (task prompt).
- Ejecucion en bucle cerrado con `lerobot-rollout` sobre robots tipo follower.
- Fine-tuning adicional sobre nuevos datasets mediante `lerobot-train`.
- No dispone de tool calling, agentes multi-paso, razonamiento simbolico ni capacidades de texto general.

## Casos de uso

- Investigacion en imitacion aprendizaje: usar este checkpoint como referencia reproducible de un pipeline LeRobot completo, desde la grabacion del dataset hasta el despliegue.
- Prototipado rapido de tareas pick-and-place: la tarea "mover bloque junto a taza" sirve como banco de pruebas para validar hardware, calibracion de camaras y latencia de control antes de escalar a tareas mas complejas.
- Educacion en robotica: el modelo y su dataset asociado permiten demostrar en clase el ciclo completo de un VLA con coste computacional bajo.
- Benchmark interno de fine-tuning: comparar el rendimiento de distintas configuraciones (learning rate, numero de pasos, aumentos de datos) contra este checkpoint como linea base.
- Pruebas de robustez visual: evaluar como afectan cambios de iluminacion, posicion de objetos o camaras adicionales al exito de la politica.
- Base para aprendizaje por refuerzo o DAgger: partir de esta politica preentrenada y aplicar correcciones humanas para mejorar la tasa de exito en produccion.
- Demostraciones de integracion con LeRobot CLI: validar el flujo `lerobot-rollout` en un robot follower real antes de invertir en datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 M de parametros en precision completa (fp32) rondaria 1,8 GB de pesos, y en bf16/fp16 unos 0,9 GB, mas overhead de vision y activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente; se recomienda CUDA por el flag `--policy.device=cuda` del CLI de entrenamiento.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integracion con LeRobot 0.6.1; no se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el dataset esta grabado a 30 FPS, lo que sugiere que la politica debe operar a esa frecuencia en tiempo real, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elijahleo/smolvla_move_block_right_cup | 450 M | VLA fine-tuned | Mover bloque junto a taza | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA base | Multiples tareas (preentrenado) | apache-2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | VLA | Manipulacion general | no disponible | no disponible |
| pi0 (Physical Intelligence) | no disponible en la informacion | VLA | Manipulacion general | no disponible | no disponible |

La comparativa cuantitativa con alternativas no esta disponible porque la model card no aporta resultados de evaluacion ni referencias cruzadas. El punto de comparacion mas directo es el propio `lerobot/smolvla_base`, del que este modelo es un fine-tuning especializado.

## Limitaciones y advertencias

- Especializacion extrema: solo ha sido entrenado para la tarea "Move the block to the right of the cup"; no generaliza a otras instrucciones ni objetos.
- Sin evaluacion publicada: la model card declara explicitamente que no hay resultados de exito en robot real, por lo que el rendimiento real es desconocido.
- Dataset muy pequeno: 50 episodios y 22.708 frames son insuficientes para robustez ante variaciones de iluminacion, posicion de objetos o distractores.
- Dependencia de la configuracion de camaras: el modelo espera tres vistas concretas (nombres y orden declarados); un montaje distinto degradara el rendimiento.
- Riesgo de sobreajuste al entorno de grabacion: posiciones de la taza, el bloque y el robot probablemente esten fijadas en el dataset.
- Sin capacidades de lenguaje general: no es un chatbot ni un modelo de texto; las expectativas deben limitarse a control motor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Sin informacion sobre sesgos, alucinacion o comportamiento fuera de distribucion; se recomienda validacion exhaustiva antes de cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elijahleo/smolvla_move_block_right_cup
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset: https://huggingface.co/datasets/move_block_right_cup
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=move_block_right_cup
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet del CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
