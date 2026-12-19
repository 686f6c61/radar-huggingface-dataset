# chaeolz/act_lekiwi11_lekiwi11

## Resumen

`chaeolz/act_lekiwi11_lekiwi11` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face. El modelo ha sido desarrollado por el usuario `chaeolz` y está diseñado para controlar un robot móvil de tipo `lekiwi_client` equipado con dos cámaras (frontal y de muñeca), prediciendo comandos de acción de 9 dimensiones a partir de observaciones visuales de 480x640 píxeles y un vector de estado de 9 componentes.

ACT es un método de aprendizaje por imitación que predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control en tareas de manipulación. Este modelo concreto ha sido entrenado sobre 40 episodios (13.095 frames a 30 FPS) para la tarea "pick a thing and place it into the box", con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB.

Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de políticas robóticas con LeRobot, una herramienta open source que estandariza la recogida de datos, el entrenamiento y la inferencia en robots reales. Es un ejemplo reproducible y ligero (Apache 2.0) para investigadores y desarrolladores que quieran aplicar imitation learning en robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de transformer encoder-decoder diseñada para aprendizaje por imitación en robótica. En lugar de predecir una única acción por paso de tiempo, el modelo predice un chunk de acciones futuras (típicamente de longitud fija), lo que mitiga el problema de compounding error característico de las políticas de imitación y permite un control más suave y estable. La entrada combina observaciones visuales (dos cámaras: `front` y `wrist`, cada una de 3x480x640) con el estado propioceptivo del robot (`observation.state`, vector de 9 dimensiones), y la salida es un vector de acción de 9 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `chaeolz/lekiwi11`, compuesto por 40 episodios y 13.095 frames a 30 FPS para la tarea "pick a thing and place it into the box". La configuración de entrenamiento fue: 70.000 pasos, batch size 12, optimizador AdamW, learning rate 1e-5 y semilla 997. No se especifica si se aplicó data augmentation, regularización temporal ni técnicas de RLHF/DPO (no aplicables en este contexto de imitation learning).

## Capacidades

- Control robótico de manipulación: predice acciones de 9 dimensiones para un robot `lekiwi_client` a partir de observaciones visuales y de estado.
- Procesamiento de visión multi-cámara: consume simultáneamente imágenes de cámara frontal y de muñeca (3x480x640 cada una).
- Aprendizaje por imitación: reproduce la tarea "pick a thing and place it into the box" aprendida de datos de teleoperación.
- Predicción de chunks de acciones: genera secuencias de acciones en lugar de pasos individuales, lo que mejora la estabilidad del control.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es una política de control, no un modelo de lenguaje).

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea "pick a thing and place it into the box" sobre un robot lekiwi, usando las cámaras frontal y de muñeca para localizar el objeto y planificar la trayectoria de agarre y colocación.
- Base para fine-tuning en tareas similares: al estar entrenado con LeRobot, se puede reentrenar con nuevos datasets (por ejemplo, variando objetos o posiciones) usando `lerobot-train --policy.type=act`, aprovechando los pesos preentrenados como inicialización.
- Prototipado rápido de políticas robóticas: sirve como referencia reproducible del flujo completo (grabación de datos, entrenamiento, rollout) para equipos que quieran validar su pipeline de imitation learning antes de escalar a tareas más complejas.
- Investigación en imitation learning: permite reproducir y comparar resultados de ACT en un robot de bajo coste, con configuración de entrenamiento documentada (70.000 pasos, batch 12, lr 1e-5) para estudios de ablación.
- Educación y demos de robótica: al ser un modelo ligero (51,7 M de parámetros, 0,2 GB) y con licencia Apache 2.0, es adecuado para demostraciones en cursos o talleres sobre LeRobot y políticas de imitación.
- Evaluación de robustez en condiciones cambiantes: el modelo puede desplegarse con `lerobot-rollout` para medir su tasa de éxito ante variaciones de iluminación, posición de objetos o distractores, aunque el autor no ha publicado resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia en FP32 requiere aproximadamente 0,2-0,5 GB de VRAM, incluyendo buffers de las dos cámaras de 480x640.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para entrenamiento (70.000 pasos, batch 12) se recomienda una GPU con 8 GB o más (por ejemplo, RTX 3060/4060 o superior).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.) para inferencia; para entrenamiento, se recomienda al menos 8 GB.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para dispositivos CUDA o CPU (`--policy.device=cuda`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput estimados: no disponibles. El control se ejecuta a 30 FPS según el dataset de entrenamiento, pero no se publican métricas de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chaeolz/act_lekiwi11_lekiwi11 | 51,7 M | no aplica (política de control) | sin evaluación publicada | apache-2.0 | Hugging Face |
| ACT original (Zhao et al., 2023) | no disponible | no aplica | éxito reportado en tareas de manipulación (paper) | no disponible | paper + código |
| Políticas LeRobot ACT (otros usuarios) | variable (típicamente 50-100 M) | no aplica | variable según dataset | apache-2.0 (mayoría) | Hugging Face |
| Diffusion Policy (Chi et al., 2023) | no disponible | no aplica | alternativa a ACT en imitation learning | no disponible | paper + código |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas, ya que el autor no ha publicado evaluación. La comparación se limita a aspectos estructurales (parámetros, licencia, disponibilidad).

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito ni métricas de robustez, por lo que no se puede garantizar su funcionamiento en producción.
- Entrenado para una única tarea y robot: solo cubre "pick a thing and place it into the box" en un `lekiwi_client` con cámaras `front` y `wrist`; no generaliza a otras tareas, objetos o configuraciones de robot sin reentrenamiento.
- Dataset pequeño: 40 episodios y 13.095 frames, lo que limita la diversidad de condiciones (posiciones, iluminación, distractores) y aumenta el riesgo de sobreajuste.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir exactamente con los usados en entrenamiento (`front`, `wrist`); un cambio de resolución o montaje puede degradar el rendimiento.
- Sin capacidades lingüísticas ni de razonamiento: no es un modelo de lenguaje; no soporta tool calling, agentes ni multilingüismo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sesgos y alucinaciones: no aplican en el sentido habitual de LLM, pero sí existe riesgo de fallos de control (agarres fallidos, colisiones) ante condiciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaeolz/act_lekiwi11_lekiwi11
- Dataset de entrenamiento: https://huggingface.co/datasets/chaeolz/lekiwi11
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chaeolz/lekiwi11
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
