# langpeu/omx_qr_pick_smolvla_ep60

## Resumen

`langpeu/omx_qr_pick_smolvla_ep60` es una política robótica de tipo vision-language-action (VLA) obtenida mediante fine-tuning de `lerobot/smolvla_base` sobre el dataset `langpeu/omx_qr_pick_v1`. La desarrolla el usuario `langpeu` y resuelve una tarea muy concreta de picking: un brazo robótico ROBOTIS OMX-AI debe recoger un cubo con código QR de una ranura numerada y depositarlo en una caja. Forma parte de un experimento comparativo de 90 modelos que difieren únicamente en la cantidad de datos de entrenamiento; este checkpoint corresponde a los episodios 0-59 (60 episodios, 20 por ranura).

El modelo tiene 450.046.176 parámetros (unos 450 M) y se distribuye en formato safetensors dentro de la librería LeRobot 0.6.1, con un repositorio de 0,9 GB. La entrada combina el estado articular (6 valores) con tres cámaras a 640×480 (vista superior, muñeca y lateral), y la salida son 6 objetivos articulares con un horizonte de acción de 50 pasos. La licencia es Apache 2.0.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para estudiar el efecto del volumen de datos en el aprendizaje de políticas VLA pequeñas sobre hardware de consumo (se entrenó en una RTX 4080). Es útil para quien trabaje con LeRobot, SmolVLA o manipulación robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, fine-tuning de `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción; horizonte de acción de 50 pasos, `n_action_steps` 50) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.6.1 |
| Entrada | `observation.state` (6 articulaciones) + 3 cámaras 640×480 (`camera1` superior, `camera2` muñeca, `camera3` lateral) |
| Salida | 6 objetivos articulares (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper) |
| Dataset de entrenamiento | `langpeu/omx_qr_pick_v1`, episodios 0-59 (20 por ranura) |
| Batch / pasos | 16 / 20.000 |
| Tasa de aprendizaje | 1e-4 |
| Hardware de entrenamiento | RTX 4080 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política VLA compacta de la familia SmolVLA integrada en LeRobot, y se ha ajustado mediante aprendizaje por imitación supervisado sobre demostraciones reales. La entrada multimodal combina el vector de estado articular de 6 dimensiones con tres flujos de imagen de 640×480, y el modelo emite directamente objetivos de posición articular en lugar de acciones en el espacio cartesiano. El chunking de acciones está fijado en 50 pasos (`n_action_steps` 50), lo que permite ejecutar secuencias de control sin recalcular la política en cada paso.

El entrenamiento se realizó con batch de 16 y 20.000 pasos, tasa de aprendizaje 1e-4 y LeRobot 0.6.1 sobre una única RTX 4080. No se documentan en la información disponible detalles sobre el volumen total de tokens, la composición exacta del dataset más allá del número de episodios, ni si se aplicaron etapas de RLHF o DPO (poco habituales en políticas de imitación robótica). Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de SmolVLA.

## Capacidades

- Control robótico de manipulación: genera comandos de posición para 6 articulaciones de un brazo ROBOTIS OMX-AI.
- Condicionamiento por instrucción en lenguaje natural: acepta frases como "Pick up the cube in slot 1 and put it in the box", "slot 2" o "slot 4".
- Percepción multi-cámara: integra tres vistas simultáneas (superior, muñeca y lateral) a 640×480.
- Ejecución de secuencias de acción en bloque (chunk de 50 pasos) para tareas de pick-and-place.
- Generalización limitada a las tres ranuras y a la tarea de picking contempladas en el dataset.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades de visión generales fuera del contexto robótico.
- Capacidades multilingües: no disponibles; las instrucciones de tarea documentadas están en inglés.

## Casos de uso

- Investigación sobre escalado de datos en VLA: este checkpoint forma parte de una serie de 90 modelos que solo difieren en el número de episodios, lo que permite trazar curvas de rendimiento frente a volumen de datos con hardware y configuración constantes.
- Reproducción de experimentos de manipulación: sirve como referencia reproducible (LeRobot 0.6.1, semilla y configuración documentadas) para validar pipelines de entrenamiento de SmolVLA en una RTX 4080.
- Prototipado de picking en laboratorio: permite montar una celda con brazo OMX-AI y tres cámaras y probar la política sobre las ranuras 1, 2 y 4 antes de invertir en datos adicionales.
- Baseline para comparativas de políticas: al tener 450 M de parámetros y un coste de inferencia bajo, es un punto de partida útil frente a políticas más grandes o a métodos clásicos de control.
- Docencia y formación en robótica de imitación: el tamaño reducido del repositorio (0,9 GB) y la licencia Apache 2.0 facilitan su uso en cursos y talleres sin restricciones comerciales.
- Evaluación de robustez ante cambios de iluminación o posición: al estar entrenado con tres vistas fijas, permite estudiar la sensibilidad de SmolVLA a variaciones del entorno real.
- Integración en pipelines LeRobot: se puede cargar con `--policy.path=langpeu/omx_qr_pick_smolvla_ep60` y encadenar con las utilidades de evaluación y despliegue de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados aún no se han medido ("아직 측정하지 않음").

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parámetros en safetensors (fp32/bf16), el peso ocupa aproximadamente 0,9-1,8 GB; sumando los tres flujos de imagen a 640×480 y el estado, la inferencia cabe holgadamente en GPUs de 8 GB o más.
- GPU recomendadas: RTX 4080 (la usada en entrenamiento), RTX 3090, RTX 4090, A100 o H100 para despliegues con varias instancias.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM; incluso podría ejecutarse en GPUs de gama media con cuantización, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: LeRobot 0.6.1 como vía principal (`--policy.path=...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas de acción.
- Latencia y throughput: no disponibles. La ejecución por chunks de 50 pasos reduce la frecuencia de inferencia, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `langpeu/omx_qr_pick_smolvla_ep60` | 450 M | chunk de 50 pasos | Picking QR en OMX-AI | Apache 2.0 | Hugging Face (58 descargas) |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA base para fine-tuning | no disponible | Hugging Face |
| Otros checkpoints de la serie `omx_qr_pick_smolvla_*` | 450 M (misma base) | chunk de 50 pasos | Misma tarea, distinto volumen de datos | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general (por ejemplo, VLA de mayor tamaño como OpenVLA o RT-2) no está disponible en la información proporcionada; además, no serían directamente comparables por tarea, hardware y dataset.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de recoger el cubo QR de las ranuras 1, 2 y 4 y depositarlo en la caja; fuera de ese dominio no se garantiza ningún comportamiento.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de tasa de acierto, por lo que no debe asumirse un rendimiento en producción.
- Dependencia estricta del montaje: los nombres de robot y cámaras (`camera1`, `camera2`, `camera3`) y la resolución 640×480 deben coincidir con los del entrenamiento.
- Riesgo de sobreajuste al entorno de entrenamiento: al proceder de un experimento con solo 60 episodios, la generalización a nuevas posiciones, iluminación u objetos es limitada.
- Sesgos: no documentados; en robótica de imitación los sesgos provienen de las demostraciones y del operador, no evaluados aquí.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o inseguras ante entradas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Fecha de creación futura (2026-11-17) en los metadatos: conviene verificar la procedencia y vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langpeu/omx_qr_pick_smolvla_ep60
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/langpeu/omx_qr_pick_v1
