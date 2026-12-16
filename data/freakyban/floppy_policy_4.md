# Freakyban/Floppy_policy_4

## Resumen

Floppy_policy_4 es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Freakyban en Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face a partir de teleoperación real sobre un robot `so_follower` equipado con dos cámaras (`top` y `wrist`).

La política resuelve una tarea concreta de manipulación: "put the cube in the box" (introducir un cubo en una caja). Consume el estado articular de 6 dimensiones y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Es relevante como ejemplo reproducible de un flujo completo de imitación en robótica: grabación de datos con LeRobot, entrenamiento de ACT y despliegue en robot real mediante `lerobot-rollout`.

El modelo tiene 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors. No dispone de licencia declarada ni de resultados de evaluación publicados, y su uso está restringido a la tarea y configuración de robot para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice "chunks" de acciones (varias acciones futuras de forma conjunta) en lugar de una sola acción por paso. La política recibe observaciones multimodales (estado articular de 6 dimensiones y dos imágenes de 3x480x640) y emite un vector de acción de 6 dimensiones. El entrenamiento se realizó con LeRobot 0.7.2 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000.

El dataset de entrenamiento es `Freakyban/Floppy_Woopy_cube_20261216_165050`, con 50 episodios y 17.528 frames grabados a 30 FPS sobre la tarea "put the cube in the box". El robot utilizado es `so_follower` con dos cámaras (`top` y `wrist`). No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en una política de imitación supervisada.

## Capacidades

- Control robótico por imitación para la tarea específica "put the cube in the box".
- Entrada multimodal: estado articular de 6 dimensiones más dos cámaras RGB (vista superior y vista de muñeca).
- Salida de acciones de 6 dimensiones (típicamente posición articular o del efector final, según la configuración del robot).
- Predicción de chunks de acciones, lo que reduce el error de acumulación y mejora la estabilidad del control.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política ejecuta la tarea de colocar un cubo en una caja sobre un robot `so_follower` con dos cámaras, replicando las trayectorias teleoperadas del dataset.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline completo de LeRobot (grabación, entrenamiento ACT, despliegue) con una tarea sencilla y bien acotada.
- Base para fine-tuning en tareas similares: al estar entrenada con 50 episodios de una tarea de manipulación, puede reentrenarse con nuevos datos para variantes como cambiar la posición del cubo o la caja.
- Benchmark interno de infraestructura robótica: útil para medir latencia de inferencia, throughput de cámaras y estabilidad del lazo de control en un robot real antes de escalar a tareas más complejas.
- Educación y formación en robótica: ejemplo didáctico de cómo se entrena y despliega una política ACT con LeRobot, con comandos reproducibles.
- Prototipado de control visual: la combinación de cámara `top` y `wrist` permite estudiar cómo el modelo usa información visual de distintas perspectivas para generar acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (fp32), el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para la política; se recomienda una GPU dedicada (por ejemplo, RTX 3060 o superior) para garantizar latencia baja en el lazo de control a 30 FPS.
- Cabe en GPU consumer: sí, en práctica totalidad de GPU NVIDIA consumer recientes.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para PyTorch y CUDA; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset se grabó a 30 FPS, por lo que la inferencia debería ejecutarse al menos a esa frecuencia para un control fluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Floppy_policy_4 (ACT) | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face (LeRobot) |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | no disponible | según repositorio | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | según repositorio | Hugging Face |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría, ya que la model card no publica tasas de éxito ni métricas de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política entrenada con 50 episodios de una única tarea, su comportamiento está fuertemente sesgado hacia las condiciones del dataset (posiciones, iluminación, robot concreto).
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje, solo estado articular e imágenes.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: la política está entrenada para un robot `so_follower` con cámaras `top` y `wrist` a 480x640 y 30 FPS; cambiar la configuración de cámaras, el robot o la tarea invalidará el modelo. No hay evaluación publicada en robot real, por lo que la tasa de éxito es desconocida. El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Freakyban/Floppy_policy_4
- Dataset de entrenamiento: https://huggingface.co/datasets/Freakyban/Floppy_Woopy_cube_20261216_165050
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Freakyban/Floppy_Woopy_cube_20261216_165050
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
