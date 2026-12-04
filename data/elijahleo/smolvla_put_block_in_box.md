# elijahleo/smolvla_put_block_in_box

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Este repositorio concreto, `elijahleo/smolvla_put_block_in_box`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por el usuario elijahleo para una única tarea de manipulación: introducir un bloque en una caja.

El modelo consume tres cámaras RGB de 256x256 píxeles y un vector de estado de 6 dimensiones, y produce una acción de 6 grados de libertad. Con 450 millones de parámetros, está pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios pequeños y proyectos de robótica con presupuesto limitado.

Es relevante como ejemplo práctico de ajuste fino de políticas robóticas con LeRobot: demuestra el flujo completo de entrenamiento por imitación sobre un dataset de 50 episodios y 17.834 fotogramas a 30 FPS, con una configuración de entrenamiento reproducible (20.000 pasos, batch 8, AdamW, learning rate 1e-4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot |
| Tipo de robot | follower |
| Camaras | back, right_side, gripper, newtop, newside, front |
| Entrada de estado | observation.state, shape (6,) |
| Entradas visuales | 3 camaras, shape (3, 256, 256) |
| Salida | action, shape (6,) |
| Tamano del repo | 0,9 GB |
| Descargas | 25 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de vision-lenguaje-acción que combina un codificador visual con un modelo de lenguaje compacto y un cabezal de acciones, siguiendo el enfoque descrito en el paper arXiv:2506.01844. El modelo procesa simultáneamente observaciones visuales (tres cámaras a 256x256) y el estado propioceptivo del robot (6 dimensiones), y genera comandos de acción de 6 grados de libertad. Su diseño prioriza la eficiencia computacional para permitir despliegue en hardware de consumo.

Este ajuste fino se entrenó sobre el dataset `put_block_in_box`, compuesto por 50 episodios y 17.834 fotogramas capturados a 30 FPS, todos correspondientes a la tarea "Put the block in the box". La configuración de entrenamiento fue de 20.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-4, semilla 0 y LeRobot versión 0.6.1. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO ni decodificación especulativa; el entrenamiento es de imitación supervisada sobre demostraciones.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 grados de libertad para tareas de pick-and-place.
- Percepción visual multi-cámara: procesa tres flujos de imagen simultáneos de 256x256 píxeles.
- Fusión de estado propioceptivo y visión: integra el estado del robot (6 dimensiones) con las observaciones visuales.
- Ejecución de una tarea específica: "Put the block in the box" (introducir el bloque en la caja).
- Despliegue en hardware de consumo: el tamaño de 450M parámetros permite inferencia en GPUs asequibles.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para ejecución y reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües de texto; es un modelo de política robótica, no un modelo de lenguaje general.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de colocar un bloque en una caja sobre un robot follower, usando las tres cámaras y el estado articular para generar las acciones de 6 grados de libertad. Adecuado para validar pipelines de imitación en entornos controlados.
- Prototipado rápido de políticas robóticas: al estar ajustado desde `lerobot/smolvla_base`, sirve como plantilla para que otros equipos repliquen el flujo de entrenamiento con sus propios datasets y cambien únicamente la tarea.
- Docencia e investigación en aprendizaje por imitación: con 50 episodios y 20.000 pasos de entrenamiento, es un caso reproducible y de bajo coste para estudiar el comportamiento de políticas VLA compactas.
- Benchmark de referencia para ajustes finos: permite comparar el rendimiento de distintas configuraciones de entrenamiento (learning rate, batch size, número de episodios) sobre la misma tarea y el mismo modelo base.
- Despliegue en robots de bajo coste: los 450M parámetros y el formato safetensors de 0,9 GB permiten ejecutar la política en estaciones de trabajo con GPU de consumo, sin necesidad de clústeres.
- Integración en flujos LeRobot: se puede lanzar con `lerobot-rollout` indicando el puerto del robot y las cámaras, lo que facilita la evaluación en robot real con una sola orden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M parámetros en safetensors (0,9 GB), la inferencia en FP32 requeriría aproximadamente 1,8 GB de pesos, más el overhead de activaciones y buffers de imagen.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU de consumo con 8 GB o más debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de política robótica.
- Latencia y throughput estimados: no disponibles. La política opera a 30 FPS según el dataset de entrenamiento, pero no se reportan latencias reales de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elijahleo/smolvla_put_block_in_box | 450M | no disponible | Put block in box | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA general (base) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Manipulación por imitación | Apache 2.0 | Hugging Face / LeRobot |

La comparación con alternativas de la misma categoría (políticas VLA compactas) no está disponible con datos de rendimiento, ya que este ajuste fino no publica evaluaciones. El modelo base `lerobot/smolvla_base` es la referencia directa, y las políticas ACT del ecosistema LeRobot son la alternativa metodológica más cercana para imitación en manipulación.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ha sido entrenado para la tarea "Put the block in the box"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que se desconoce su fiabilidad práctica.
- Dataset pequeño: 50 episodios y 17.834 fotogramas son una base limitada; el modelo puede ser sensible a cambios de iluminación, posiciones de objetos o distractores.
- Dependencia de la configuración de cámaras: las tres cámaras deben coincidir con los nombres y disposición usados en el entrenamiento (back, right_side, gripper, newtop, newside, front); una configuración distinta degradará el rendimiento.
- Sin capacidades de lenguaje: no es un modelo conversacional ni soporta tool calling; no debe evaluarse con benchmarks de texto.
- Riesgo de sobreajuste al entorno: al entrenarse en un único setup físico, puede fallar al trasladarse a otro robot del mismo tipo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- Idiomas y sesgos: no aplica en el sentido habitual; los sesgos relevantes son los del dataset de demostraciones (posiciones, velocidades y estrategias del operador que grabó los episodios).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elijahleo/smolvla_put_block_in_box
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset put_block_in_box: https://huggingface.co/datasets/put_block_in_box
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=put_block_in_box
