# ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100_act_b32

## Resumen

`ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100_act_b32` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot de Hugging Face. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. Está asociado al paper arXiv:2304.13705.

El checkpoint está especializado en una única tarea: con un robot bimanual de tipo ALOHA, el brazo izquierdo coge un bloque rojo, lo transfiere al brazo derecho y lo deposita sobre una almohadilla azul. Se entrenó con el dataset `robotwin_handover_block_lerobot_source_and_robotwin_clean_100`, compuesto por 110 episodios y 31.153 fotogramas a 30 FPS.

Es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en robótica: datos LeRobot, entrenamiento ACT y pesos en safetensors listos para desplegar en un robot ALOHA con tres cámaras. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.685.006 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y transformador |
| Parametros totales | 51.685.006 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por observación, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | aloha |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada observation.state | STATE, shape (14,) |
| Salida action | ACTION, shape (14,) |
| Tamano del repositorio | 0,2 GB |
| Descargas | 18 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador visual (procesa las imágenes de las tres cámaras) con un transformador que modela la secuencia de observaciones y acciones. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que mitiga el problema de compounding error típico de las políticas paso a paso y mejora la estabilidad en tareas de contacto como el handover de un bloque.

El entrenamiento se realizó con datos de teleoperación del dataset `ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100`: 110 episodios, 31.153 fotogramas a 30 FPS, con instrucciones lingüísticas variadas para la misma tarea (coger el bloque rojo con el brazo izquierdo, pasarlo al derecho y colocarlo en la almohadilla azul). No se dispone de información sobre número total de tokens, composición detallada del dataset, ni si se aplicó RLHF o DPO (no aplica en este paradigma). El sufijo `b32` del nombre sugiere un tamaño de batch de 32 durante el entrenamiento, aunque no se confirma en la model card.

## Capacidades

- Control robótico bimanual: genera comandos de acción de 14 dimensiones para un robot ALOHA a partir de observaciones de estado y tres cámaras.
- Aprendizaje por imitación: reproduce la tarea de handover de un bloque rojo entre brazos y su colocación en una almohadilla azul.
- Predicción de action chunks: emite secuencias cortas de acciones para mayor estabilidad en manipulación.
- Procesamiento visual multi-cámara: consume imágenes de 480x640x3 de cámara alta y dos cámaras de muñeca.
- Condicionamiento por instrucción lingüística: el dataset incluye múltiples formulaciones de la misma tarea, aunque no se detalla si el modelo consume texto en inferencia.
- No soporta generación de texto, código, matemáticas, tool calling, agentes ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de pick-and-place bimanual en laboratorio: el modelo puede ejecutar el ciclo completo de coger, transferir y depositar un objeto entre dos brazos, adecuado por su entrenamiento específico en handover con ALOHA.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de ACT, ajustar hiperparámetros o evaluar protocolos de recogida de datos con LeRobot.
- Prototipado de manipulación cooperativa: útil para estudiar coordinación entre brazos en tareas de transferencia, donde la predicción de chunks reduce el error acumulado.
- Benchmark interno de políticas robóticas: al estar entrenado con un dataset concreto y público, permite reproducir experimentos y medir éxito en la tarea de handover.
- Formación de operarios y demostraciones: puede desplegarse en un ALOHA real para mostrar el flujo de teleoperación aprendido en entornos educativos o de divulgación.
- Base para fine-tuning en tareas similares: al ser apache-2.0 y safetensors, se puede reentrenar con nuevos episodios LeRobot para variantes de la tarea (otros colores, posiciones o almohadillas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en GPU consumer (estimación orientativa por debajo de 1 GB en fp32, sin confirmación del autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) sería suficiente, aunque no se especifica en la model card.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería oficial), con soporte de inferencia sobre robot ALOHA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del robot, y no se reportan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/...act_b32 (este) | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face, LeRobot |
| Otros checkpoints ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable (apache-2.0 en muchos) | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | no disponible | variable | Hugging Face, LeRobot |
| Políticas VLA (p. ej. RT-2, OpenVLA) | no disponible | no aplica | no disponible | variable | Hugging Face / repos |

No se dispone de datos comparativos de rendimiento en la información proporcionada; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea de handover de un bloque rojo a una almohadilla azul; no generaliza a otras tareas sin fine-tuning.
- Sin benchmarks publicados: no hay métricas de tasa de éxito ni de robustez en la model card.
- Dependencia del hardware: requiere un robot ALOHA con la configuración de cámaras y estado especificada (14 dimensiones de estado y acción); no es portable a otras plataformas sin adaptación.
- Sesgos de datos: el dataset tiene 110 episodios y 31.153 fotogramas, lo que puede limitar la variabilidad de posiciones, iluminación y condiciones; riesgo de sobreajuste a las demostraciones.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia apache-2.0: permite uso comercial y modificación, pero el usuario debe asumir la responsabilidad sobre el despliegue físico y la seguridad del robot.
- Idiomas: no disponible; el condicionamiento lingüístico del dataset es en inglés, aunque no se confirma que el modelo consuma texto en inferencia.
- Advertencia de producción: validar en entorno controlado antes de desplegar en aplicaciones reales; no hay información sobre latencia, estabilidad a largo plazo ni fallos documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100_act_b32
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_robotwin_clean_100
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
