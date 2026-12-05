# langpeu/omx_qr_pick_smolvla_ep30

## Resumen

`langpeu/omx_qr_pick_smolvla_ep30` es una política robótica de tipo vision-language-action (VLA) obtenida mediante fine-tuning de `lerobot/smolvla_base` sobre el conjunto de datos `langpeu/omx_qr_pick_v1`. El modelo resuelve una tarea concreta de picking industrial: un brazo robótico ROBOTIS OMX-AI debe recoger un cubo con código QR de una ranura numerada de una cuadrícula y depositarlo en una caja. El autor lo publica como parte de un experimento comparativo de 90 modelos que difieren únicamente en la cantidad de datos de entrenamiento empleada.

La relevancia del modelo es acotada y experimental. No es un modelo de propósito general, sino una política de control entrenada para un montaje físico específico (un brazo OMX, tres cámaras a 640×480 y una disposición de objetos concreta). Su interés para desarrolladores e investigadores radica en que sirve como referencia reproducible de un pipeline LeRobot completo: dataset público, hiperparámetros documentados y pesos en safetensors listos para evaluar con la librería LeRobot 0.6.1.

El modelo tiene 450 millones de parámetros (aproximadamente 0,45 B), un tamaño de repositorio de 0,9 GB y se distribuye bajo licencia Apache 2.0. El autor indica explícitamente que los resultados de evaluación aún no se han medido, por lo que no existen métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), derivada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Especificaciones adicionales del entrenamiento:

| Parametro | Valor |
|---|---|
| Dataset | `langpeu/omx_qr_pick_v1`, episodios 0-29 (30 episodios, 10 por ranura) |
| Batch / pasos | 16 / 20.000 |
| Tasa de aprendizaje | 1e-4 |
| Action chunk | 50 (n_action_steps = 50) |
| Entrada | 6 valores de articulación (`observation.state`) + 3 cámaras 640×480 (`camera1` superior, `camera2` muñeca, `camera3` lateral) |
| Salida | 6 objetivos de articulación (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper) |
| Entorno de entrenamiento | LeRobot 0.6.1, GPU RTX 4080 |
| Fecha de publicación | 2026-11-17 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/smolvla_base`, la implementación de SmolVLA incluida en LeRobot. SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje para la instrucción de tarea y un cabezal de acción que genera secuencias de comandos motores (action chunks). En este caso, el cabezal produce bloques de 50 acciones en el espacio de articulaciones del brazo OMX, condicionados por tres vistas de cámara y el estado articular actual.

El entrenamiento se realizó sobre 30 episodios de demostración (10 por cada una de las tres ranuras: 1, 2 y 4), con batch de 16 y 20.000 pasos a una tasa de aprendizaje de 1e-4. La model card no detalla la composición del dataset más allá de los episodios, ni indica si hubo RLHF, DPO u otras fases de alineamiento (poco habituales en políticas robóticas). Tampoco se documentan innovaciones técnicas adicionales más allá del uso del esquema estándar de SmolVLA con action chunking.

## Capacidades

- Control robótico de manipulación: genera comandos de articulación para un brazo de 6 grados de libertad (incluida la pinza) a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica con frases como "Pick up the cube in slot 1 and put it in the box", variando el número de ranura.
- Fusión multimodal de tres cámaras (superior, muñeca y lateral) a resolución 640×480.
- Ejecución de secuencias de acción en bloque (action chunking de 50 pasos), lo que reduce la frecuencia de inferencia necesaria.
- Especialización en una tarea única de picking y colocación; no se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento.
- No se documentan capacidades de visión general, audio ni generación de texto libre.

## Casos de uso

- Evaluación comparativa de escalado de datos: el modelo forma parte de un conjunto de 90 variantes que difieren solo en el volumen de datos; sirve para estudiar cómo afecta la cantidad de episodios al éxito de la política en una tarea fija.
- Reproducción de pipelines LeRobot: al estar publicados dataset, hiperparámetros y pesos, permite reproducir el entrenamiento y validar la cadena de herramientas de LeRobot 0.6.1.
- Prototipado de picking en laboratorio: con un brazo OMX-AI y el montaje de tres cámaras descrito, se puede desplegar como política de referencia para una tarea de recogida y depósito en caja.
- Docencia e investigación en VLA: útil como ejemplo mínimo y de bajo coste computacional (entrenado en una RTX 4080) para estudiar fine-tuning de SmolVLA.
- Base para fine-tuning posterior: al ser un checkpoint intermedio de un experimento de datos, puede servir como punto de partida para añadir nuevas ranuras u objetos con más episodios.
- Validación de infraestructura de inferencia robótica: permite probar la integración de `--policy.path` en LeRobot y verificar que nombres de robot, cámaras y resoluciones coinciden con el entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados aún no se han medido ("아직 측정하지 않음").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros, en precisión completa (fp32) ocuparía del orden de 1,8 GB de pesos, y en fp16/bf16 alrededor de 0,9 GB, a lo que habría que sumar el coste de los codificadores visuales y el estado de inferencia (estimación orientativa, no publicada por el autor).
- GPU de entrenamiento documentada: RTX 4080 (el entrenamiento se completó en esta GPU según la model card).
- GPU recomendadas para inferencia: no especificadas; por tamaño, cualquier GPU consumer con suficiente VRAM para el runtime de LeRobot debería ser viable.
- Despliegue: la vía documentada es LeRobot con `--policy.path=langpeu/omx_qr_pick_smolvla_ep30`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `langpeu/omx_qr_pick_smolvla_ep30` | 450 M | no disponible | Picking QR en OMX-AI (3 ranuras) | Apache 2.0 | Hugging Face, 56 descargas |
| `lerobot/smolvla_base` | no disponible en la informacion proporcionada | no disponible | VLA base para fine-tuning | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otras variantes del experimento del autor (90 modelos) | no disponible | no disponible | Misma tarea, distinto volumen de datos | no disponible | No listadas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Resultados no medidos: el autor no ha publicado tasas de éxito ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su funcionamiento.
- Especialización extrema: solo funciona en el montaje exacto de entrenamiento (brazo OMX-AI, tres cámaras con nombres `camera1`, `camera2`, `camera3` a 640×480, cuadrícula con ranuras 1, 2 y 4). Cualquier cambio de cámara, resolución o disposición invalida la política.
- Cobertura limitada de instrucciones: solo se entrenó con tres frases de tarea (ranuras 1, 2 y 4); no generaliza a otras ranuras ni objetos.
- Dataset pequeño: 30 episodios en total, lo que aumenta el riesgo de sobreajuste y de baja robustez ante variaciones de iluminación, posición inicial o textura.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser una política robótica el riesgo relevante es el fallo físico (colisiones, agarres erróneos), no el sesgo lingüístico.
- Idiomas: no se declaran idiomas soportados; las instrucciones de tarea están en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluación y la dependencia de hardware concreto limitan su uso en producción sin validación previa.
- Fecha de creación en el repositorio (2026-11-17): conviene verificar la vigencia y compatibilidad con versiones de LeRobot posteriores a la 0.6.1 usada en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langpeu/omx_qr_pick_smolvla_ep30
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/langpeu/omx_qr_pick_v1
- LeRobot (librería): no disponible en la informacion proporcionada (el autor no incluye enlace directo)
- Paper de SmolVLA: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
