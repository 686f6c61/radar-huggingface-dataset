# learner1119/act-posco-real10-square-joint27-80k

## Resumen

`act-posco-real10-square-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers), implementado en LeRobot 0.4.4. La desarrolla el usuario `learner1119` y su objetivo es controlar un brazo robótico con mano articulada para trasladar una saggar cuadrada (un recipiente cerámico) hasta una bandeja situada a su derecha. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales y estado de las articulaciones a acciones motoras.

El modelo se entrena sobre datos de teleoperación reales capturados a 10 fps en el entorno POSCO (identificador 12-09), concretamente sobre los episodios de la tarea "square" del dataset `learner1119/261209-POSCO-merge-10fps-sim-text`, excluyendo 8 episodios reservados para validación. La representación de estado y acción es un vector de 27 articulaciones: 7 del brazo activo más 20 de la mano, con objetivos articulares absolutos.

Su relevancia es acotada pero clara para quien trabaja en manipulación robótica con LeRobot: documenta una receta completa y reproducible (chunk de 30, normalización media/desviación, AdamW a 5e-5, batch 32, imágenes de 192 x 336, 80.000 pasos en una NVIDIA B200) para una política de una sola tarea con checkpoint cada 10.000 pasos. El repositorio ocupa 0,2 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` por checkpoint (`checkpoint-<step>/model.pt`), pesos más estadísticas de normalización |
| Tarea | una sola tarea: trasladar la saggar cuadrada con brazo y mano derechos a la bandeja derecha |
| Dimensión de estado/acción | 27 articulaciones (7 brazo + 20 mano), objetivos absolutos |
| Entrada visual | cámaras de cabeza y muñeca activa, imágenes 192 x 336 |
| Frecuencia de datos | 10 fps |
| Pasos de entrenamiento | 80.000, checkpoint cada 10.000 |
| Semilla | 42 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visomotora que predice un chunk de acciones futuras en lugar de una acción por paso, lo que reduce el error de acumulación y suaviza el control. En esta instancia el modelo consume las imágenes de dos cámaras (cabeza y muñeca de trabajo) junto con el vector de estado de 27 articulaciones, y emite objetivos articulares absolutos para el mismo vector de 27 dimensiones, con un horizonte de chunk de 30.

El entrenamiento usa el dataset de teleoperación real POSCO 12-09 a 10 fps, restringido a los episodios de la tarea "square" y excluyendo 8 episodios reservados (cada décimo de la tarea) para seleccionar el checkpoint por error de acción. La optimización emplea AdamW con tasa de aprendizaje 5e-5, batch de 32 y normalización media/desviación de las entradas y salidas, durante 80.000 pasos con semilla 42 en una única NVIDIA B200. El autor referencia el script `posco_act_task_train.py` como receta de entrenamiento. No se documentan aumentos de datos, RLHF/DPO ni innovaciones adicionales más allá del chunking propio de ACT.

## Capacidades

- Control visomotor de una única tarea: mover la saggar cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas a partir de observaciones de dos cámaras y del estado de 27 articulaciones.
- Coordinación brazo-mano: el vector de 27 dimensiones incluye 7 articulaciones del brazo y 20 de la mano, por lo que el modelo aprende agarre y transporte de forma conjunta.
- Ejecución a partir de teleoperación real, no de simulación, lo que incorpora ruido y variabilidad del entorno físico.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de una celda de manipulación POSCO: desplegar la política en el mismo puesto de trabajo para trasladar saggares cuadradas de forma repetitiva, aprovechando que fue entrenada exactamente con esa geometría y disposición de cámaras.
- Referencia de receta de entrenamiento ACT en LeRobot: reutilizar los hiperparámetros documentados (chunk 30, AdamW 5e-5, batch 32, 192 x 336, 80.000 pasos) como punto de partida para nuevas tareas de una sola etapa.
- Evaluación de selección de checkpoint por error de acción: el conjunto reservado de 8 episodios permite reproducir el criterio de elección entre los checkpoints guardados cada 10.000 pasos.
- Prototipado de agarre con mano de 20 articulaciones: útil para estudiar cómo una política conjunta brazo-mano resuelve presas sobre objetos rígidos de sección cuadrada.
- Pruebas de robustez ante variaciones de iluminación y posición: al provenir de datos reales a 10 fps, sirve para medir la degradación de una política de imitación fuera de la distribución de entrenamiento.
- Base para fine-tuning en tareas de recogida y depósito: el checkpoint puede adaptarse a objetos o bandejas similares con un conjunto reducido de episodios adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que el checkpoint se selecciona por error de acción sobre 8 episodios reservados, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto que probablemente cabe en GPU de consumo, pero no se confirma en la información.
- GPU de entrenamiento documentada: 1 x NVIDIA B200 para 80.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible en tarjetas con 8-16 GB, pero es una estimación no verificada.
- Opciones de despliegue: LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt`; no se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto/chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-real10-square-joint27-80k | ACT (LeRobot 0.4.4) | Una tarea, brazo-mano 27 DoF | Chunk 30 | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT de LeRobot | ACT | Tareas diversas de imitación | Configurable | según repo | Amplia en el ecosistema LeRobot |
| Políticas tipo Diffusion Policy | Difusión | Imitación visomotora | Horizonte configurable | según repo | Disponibles en LeRobot |
| Políticas tipo VLA (p. ej. OpenVLA) | Transformer visión-lenguaje-acción | Múltiples tareas con instrucciones | Contexto largo | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparables para este checkpoint concreto; la comparación se limita a categoría y configuración.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, bandejas ni disposiciones sin reentrenamiento o fine-tuning.
- Dependencia fuerte del entorno: cámaras de cabeza y muñeca, iluminación, fondo y posición inicial deben coincidir con las del dataset POSCO 12-09.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin métricas publicadas de éxito en el mundo real: el único criterio documentado es el error de acción sobre 8 episodios reservados, que no equivale a tasa de éxito.
- Riesgo de acumulación de error y deriva fuera de distribución en episodios largos o con perturbaciones no vistas.
- Sin soporte lingüístico, tool calling ni razonamiento: no es adecuado para tareas cognitivas o de lenguaje.
- Repositorio sin descargas ni validación comunitaria: la reproducibilidad depende de la receta del script `posco_act_task_train.py`, no incluido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-real10-square-joint27-80k
- Dataset de referencia citado: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
