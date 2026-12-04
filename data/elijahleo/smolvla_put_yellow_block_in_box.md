# elijahleo/smolvla_put_yellow_block_in_box

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación. Este repositorio concreto, `elijahleo/smolvla_put_yellow_block_in_box`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios para una tarea única: coger un bloque amarillo y depositarlo en una caja. No es un modelo de propósito general, sino una política de control entrenada para un robot y una tarea específicos.

El modelo resuelve el problema de desplegar políticas VLA en hardware de consumo: con unos 450 millones de parámetros y un repositorio de 0,9 GB, puede ejecutarse en GPUs asequibles, a diferencia de los VLA de gran escala que requieren infraestructura de datacenter. La arquitectura combina un codificador visual, un modelo de lenguaje compacto y un decodificador de acciones, siguiendo el paradigma presentado en el paper SmolVLA (arXiv:2506.01844).

Es relevante ahora porque demuestra el flujo completo de LeRobot: grabación de datos, entrenamiento por imitación y despliegue en robot real con un único comando. Su licencia Apache 2.0 y su tamaño reducido lo convierten en un punto de partida práctico para quien quiera replicar el pipeline en su propio robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, segun paper SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | follower |
| Entradas | observation.state (6,), 3 camaras visuales (3, 256, 256) |
| Salidas | action (6,) |
| Tamano del repositorio | 0,9 GB |
| Libreria | lerobot |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que procesa observaciones multimodales (estado articular de 6 dimensiones y tres flujos de imagen de 256x256 píxeles) y emite un vector de acción de 6 dimensiones. El modelo base fue preentrenado por Hugging Face y este repositorio lo ajusta mediante aprendizaje por imitación supervisado sobre el dataset `put_yellow_block_in_box`.

El ajuste fino se realizó con 20.000 pasos, batch size de 8, optimizador AdamW y learning rate 1e-4, con semilla 0, usando LeRobot 0.6.1. El dataset contiene 50 episodios y 22.749 fotogramas a 30 FPS, todos correspondientes a la tarea "Pick up a yellow block and put it in the box". No se documentan fases de RLHF ni DPO, algo esperable en políticas de imitación. Las cámaras declaradas en la model card (`back`, `right_side`, `gripper`, `newtop`, `newside`, `front`) no coinciden exactamente con las claves de observación indicadas en la tabla de entradas (`camera1`, `camera2`, `camera3`), lo que conviene verificar antes del despliegue.

## Capacidades

- Control robótico por imitación para una tarea concreta: recoger un bloque amarillo y colocarlo en una caja.
- Fusión de tres vistas de cámara con el estado articular del robot para generar acciones de 6 grados de libertad.
- Ejecución en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Ajuste fino adicional sobre el modelo base con `lerobot-train` para nuevas tareas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.
- No se documentan capacidades de visión general más allá de la percepción necesaria para la política.

## Casos de uso

- Recogida y colocación en línea de montaje: la política ejecuta la tarea de pick-and-place sobre un bloque amarillo concreto, adecuada para validar una celda robotizada antes de escalar a producción.
- Prototipado de pipelines de imitación: sirve como referencia de extremo a extremo para grabar datos, entrenar y desplegar con LeRobot, gracias a su tamaño de 450 M de parámetros y su licencia permisiva.
- Docencia e investigación en robótica: permite reproducir un experimento VLA completo en hardware de consumo, sin necesidad de clústeres GPU.
- Benchmark interno de políticas VLA: al ser un ajuste fino acotado, sirve como línea base para comparar nuevas técnicas de imitación sobre la misma tarea.
- Pruebas de integración de cámaras y calibración: el modelo exige tres flujos visuales sincronizados, lo que lo convierte en una prueba útil para validar la configuración de sensores de un robot follower.
- Automatización de tareas repetitivas de bajo riesgo: clasificación de piezas por color y depósito en contenedores, siempre que el entorno coincida con el de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (aproximadamente 1,8 GB en fp32 y unos 0,9 GB en fp16), se estima un consumo inferior a 4 GB en fp16 incluyendo buffers de visión, aunque es una estimación, no un dato publicado.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060 o superior debería ser suficiente para inferencia en tiempo real a 30 FPS.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento); no se documenta soporte de vLLM, llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la política está pensada para operar a 30 FPS, la misma frecuencia del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_put_yellow_block_in_box | 450 M | no disponible | Pick-and-place de bloque amarillo | Apache 2.0 | Hugging Face (23 descargas) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base preentrenada, ajustable | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | Control por imitación genérico | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha visto la tarea "Pick up a yellow block and put it in the box"; fuera de ese contexto su comportamiento es impredecible.
- Sin evaluación publicada: no hay tasas de éxito medidas, por lo que no puede afirmarse su fiabilidad en producción.
- Dependencia del entorno: cambios de iluminación, posición de objetos, fondo o tipo de robot pueden degradar el rendimiento al no haberse entrenado con esa variabilidad.
- Posible inconsistencia de configuración: los nombres de cámara de la model card no coinciden con las claves de observación de la tabla de entradas; hay que verificar el mapeo antes de ejecutar.
- Dataset pequeño: 50 episodios y 22.749 fotogramas son insuficientes para generalización robusta; el sobreajuste a la escena de grabación es probable.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones erráticas o inseguras ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin soporte conversacional ni multilingüe: no debe emplearse como modelo de lenguaje o asistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elijahleo/smolvla_put_yellow_block_in_box
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Dataset de entrenamiento: https://huggingface.co/datasets/put_yellow_block_in_box
