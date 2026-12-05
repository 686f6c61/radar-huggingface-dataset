# AdrienCpt/g01_smolvla_so101_pickplace_v1

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación a partir de observaciones visuales y de estado. Esta ficha concreta, `AdrienCpt/g01_smolvla_so101_pickplace_v1`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `nchph/so101_pickplace_v1`, orientado a una tarea específica de pick-and-place con un robot SO-101 (brazo tipo follower de 6 grados de libertad).

El modelo resuelve el problema de generar acciones de control continuas de 6 dimensiones a partir de tres cámaras (muñeca y frontal, entre otras) y el estado articular del robot, sin necesidad de planificación explícita ni de un modelo de mundo separado. Su interés radica en que demuestra que un VLA de apenas 450 millones de parámetros puede ejecutarse en hardware de consumo, lo que rebaja drásticamente la barrera de entrada para experimentación en robótica.

La relevancia actual del modelo es doble: por un lado, valida el flujo de trabajo de LeRobot 0.7.0 para entrenamiento y despliegue de políticas de imitación; por otro, sirve como ejemplo reproducible de fine-tuning sobre un dataset pequeño (20 episodios, 13.300 frames) para una tarea concreta. Es, por tanto, una pieza didáctica y práctica más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer multimodal con cabeza de política de acciones |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje conversacional) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea son en inglés en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot 0.7.0 |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Cámaras | wrist, front (3 entradas visuales de 256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acciones | action, shape (6,) |
| Dataset de entrenamiento | nchph/so101_pickplace_v1 (20 episodios, 13.300 frames, 30 FPS) |
| Tarea | "Pick the cup and place it on the circle of the phone case" |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual y un codificador de lenguaje con un decodificador de acciones, siguiendo el paradigma de políticas de imitación condicionadas por instrucción en lenguaje natural. La arquitectura está pensada para ser compacta y desplegable en hardware de consumo, con un total de 450 millones de parámetros. El modelo consume tres imágenes de 256x256 píxeles y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones por paso de control.

El entrenamiento de este fine-tuning se realizó sobre el dataset `nchph/so101_pickplace_v1`, compuesto por 20 episodios y 13.300 frames a 30 FPS, con una única tarea descrita en lenguaje natural. La configuración reportada es de 32 pasos de entrenamiento, batch size 4, optimizador AdamW y learning rate 1e-4, con semilla 1000, usando LeRobot 0.7.0. Se trata, por tanto, de un ajuste muy ligero sobre el modelo base, no de un entrenamiento desde cero; no se documentan detalles sobre composición del dataset base de SmolVLA, uso de RLHF/DPO ni innovaciones técnicas adicionales en esta ficha.

## Capacidades

- Generación de acciones de control continuas de 6 dimensiones para un brazo robótico SO-101 (so_follower).
- Percepción visual multimodal a partir de tres cámaras (muñeca y frontal) con resolución de 256x256.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica como texto ("Pick the cup and place it on the circle of the phone case").
- Ejecución de una tarea específica de pick-and-place aprendida por imitación.
- Integración con el ecosistema LeRobot para rollout, evaluación y reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento matemático ni generación de texto general; es un modelo de política robótica, no un LLM conversacional.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un vaso y colocarlo sobre el círculo de una funda de móvil, adecuado para prototipos de manipulación con el brazo SO-101.
- Base para fine-tuning en nuevas tareas: al partir de `lerobot/smolvla_base` y requerir solo 32 pasos de entrenamiento sobre 20 episodios, sirve como plantilla para adaptar políticas a tareas propias con datasets pequeños.
- Docencia y formación en robótica de imitación: el flujo `lerobot-train` y `lerobot-rollout` permite a estudiantes reproducir el pipeline completo en hardware asequible.
- Evaluación de pipelines de datos: útil para validar la calidad de grabaciones (frames, FPS, sincronización de cámaras) antes de escalar a datasets mayores.
- Investigación en políticas VLA compactas: permite comparar el rendimiento de un modelo de 450M parámetros frente a alternativas mayores en tareas de manipulación acotadas.
- Despliegue en robots de bajo coste: al caber en hardware de consumo, puede ejecutarse en estaciones de trabajo con GPU consumer para demostraciones en ferias, aulas o laboratorios con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M parámetros en safetensors (fp32 por defecto en el repo de 0,9 GB), la inferencia requiere aproximadamente 2 GB de VRAM en fp32 y menos de 1 GB en fp16, aunque esta cifra es una estimación, no un dato publicado.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; se sugiere una RTX 3060 o superior para comodidad.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU consumer modernas, dado el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS según el dataset, pero no se reportan métricas de latencia en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdrienCpt/g01_smolvla_so101_pickplace_v1 | 450M | 3 imágenes 256x256 + estado (6,) | Pick-and-place SO-101 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | multimodal VLA | Política VLA general base | apache-2.0 (según repo base) | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible en la información | visión + estado | Manipulación por imitación | no disponible | LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único tipo de robot (so_follower); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Dataset muy pequeño (20 episodios, 13.300 frames) y solo 32 pasos de entrenamiento: riesgo alto de sobreajuste y baja robustez ante cambios de iluminación, posición de objetos o distracciones.
- No se han publicado evaluaciones de éxito en robot real; se desconoce la tasa de acierto.
- Las cámaras y sus nombres deben coincidir exactamente con las claves de observación del entrenamiento (`wrist`, `front`, y la tercera cámara), lo que limita la portabilidad del despliegue.
- Riesgo de alucinación de acciones no aplica en el sentido de texto, pero sí de comportamientos erráticos fuera de la distribución de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones; conviene revisarlas.
- No se documentan sesgos ni evaluaciones de seguridad; el uso en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdrienCpt/g01_smolvla_so101_pickplace_v1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/nchph/so101_pickplace_v1
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nchph/so101_pickplace_v1
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
