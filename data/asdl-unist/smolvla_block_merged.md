# asdl-unist/smolvla_block_merged

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación. Este checkpoint concreto, `asdl-unist/smolvla_block_merged`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por el laboratorio ASDL de la Universidad Nacional de Seúl sobre un dataset propio de manipulación de bloques. El modelo consume observaciones multimodales (estado articular de 6 dimensiones más dos cámaras RGB de 480x640) y produce comandos de acción de 6 dimensiones para un robot tipo `so_follower`.

La relevancia de SmolVLA radica en su eficiencia: con aproximadamente 450 millones de parámetros, está pensado para desplegarse en hardware de consumo, algo poco habitual en modelos VLA, que suelen requerir GPUs de datacenter. El modelo se distribuye bajo licencia Apache 2.0 y se integra en el flujo de trabajo de LeRobot, lo que facilita tanto la inferencia en robot real como el reentrenamiento con nuevos datos.

Este checkpoint particular ha sido entrenado durante 8000 pasos sobre 50 episodios (19347 frames a 30 FPS) de una tarea concreta denominada "block1130". Su ámbito de aplicación es, por tanto, muy específico: manipulación de bloques con un robot SO-100/SO-101 y dos cámaras. No incluye resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una política de imitación que combina un codificador visual-lenguaje con un cabezal de acciones, según se describe en el paper arXiv:2506.01844. El modelo consume tres entradas: `observation.state` con forma `(6,)`, `observation.images.top` con forma `(3, 480, 640)` y `observation.images.wrist` con forma `(3, 480, 640)`. Produce una única salida `action` con forma `(6,)`. La arquitectura exacta (número de capas, tipo de atención, mecanismo de fusión multimodal) no se detalla en la model card de este checkpoint.

El ajuste fino se realizó con LeRobot 0.5.2 sobre el dataset `asdl-unist/block_merged`, compuesto por 50 episodios y 19347 frames a 30 FPS de la tarea "block1130". La configuración de entrenamiento fue: 8000 pasos, batch size 16, optimizador AdamW, learning rate 0.0001 y semilla 1000. No se documenta si hubo RLHF, DPO ni qué composición exacta tiene el dataset más allá de la tarea y el número de episodios.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones a partir de estado articular y dos vistas de cámara.
- Percepción visual multimodal: procesa simultáneamente una cámara cenital (`top`) y una cámara en la muñeca (`wrist`) a resolución 480x640.
- Ejecución de una tarea específica de manipulación ("block1130") sobre un robot `so_follower`.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No se documentan capacidades de generación de texto, razonamiento simbólico, tool calling, agentes multi-paso ni multilingüismo; es un modelo puramente orientado a acción.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo ejecuta la tarea "block1130" sobre un robot SO-100/SO-101 con dos cámaras, replicando las condiciones del dataset de entrenamiento. Es adecuado porque fue ajustado específicamente para esa tarea y esa configuración de sensores.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar el efecto del número de episodios (50 en este caso) en el rendimiento de políticas VLA compactas, dado que se publica el dataset y la configuración de entrenamiento.
- Prototipado de bajo coste: al tener 450 M de parámetros y licencia Apache 2.0, permite desplegar una política VLA en hardware asequible sin depender de GPUs de datacenter.
- Reentrenamiento con nuevos datasets: mediante `lerobot-train` y el modelo base `lerobot/smolvla_base`, se puede adaptar a otras tareas de manipulación con el mismo tipo de robot y cámaras.
- Benchmark de referencia para VLA pequeños: útil como baseline en comparativas de políticas compactas frente a modelos VLA de mayor tamaño.
- Educación y docencia en robótica: el flujo completo (grabación de datos, entrenamiento, rollout) está documentado en LeRobot, lo que facilita su uso en cursos prácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (repo de 0.9 GB), la inferencia en FP32 requiere aproximadamente 1.8 GB de VRAM, y en FP16/BF16 alrededor de 0.9 GB, sin contar activaciones ni buffers de imagen.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM debería ser suficiente para inferencia en precisión reducida.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asdl-unist/smolvla_block_merged | 450 M | no disponible | Manipulacion "block1130" (SO-100) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base para ajuste fino | no disponible en la informacion | Hugging Face |
| Otros VLA de gran tamano (p. ej. RT-2, OpenVLA) | no disponible en la informacion | no disponible | Control robotico general | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea "block1130" con un robot `so_follower` y dos cámaras concretas; no generaliza a otras tareas, objetos ni configuraciones de sensores sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni resultados en robot real, por lo que se desconoce su fiabilidad.
- Dataset pequeño: 50 episodios y 19347 frames son un volumen reducido, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y condiciones concretas.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación (`top`, `wrist`); un cambio de montaje o resolución puede degradar el rendimiento.
- Sesgos: no documentados, pero al ser un modelo de acción entrenado en un entorno de laboratorio concreto, hereda las condiciones físicas y de iluminación de ese entorno.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de despliegue.
- No apto para generación de texto ni tareas de lenguaje: es una política de control, no un modelo conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asdl-unist/smolvla_block_merged
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/asdl-unist/block_merged
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=asdl-unist/block_merged
