# liviutacu11/smolvla_cube

## Resumen
`liviutacu11/smolvla_cube` es un modelo de vision-lenguaje-accion (VLA) compacto basado en SmolVLA, desarrollado por el usuario liviutacu11 mediante fine-tuning del modelo base `lerobot/smolvla_base`. Está diseñado para control robótico de imitación, concretamente para la tarea "Pick up the cube and place it in the bowl" sobre un robot `so_follower` con cámara de muñeca.

El modelo consume observaciones del estado del robot (6 dimensiones) y tres flujos de imagen de 256x256 píxeles, y produce una acción de 6 dimensiones. Con 450 millones de parámetros, formato safetensors y licencia Apache 2.0, es relevante porque demuestra el flujo completo de entrenamiento y despliegue de políticas VLA en hardware de consumo mediante LeRobot, sin necesidad de infraestructura de gran escala.

Se trata de una política fina ajustada para una tarea y robot concretos, no un modelo de propósito general: su utilidad está acotada al entorno de entrenamiento y al tipo de robot especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA, basada en transformer) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | wrist |
| Entradas | observation.state (6,), observation.images.camera1/2/3 (3, 256, 256) |
| Salidas | action (6,) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento
SmolVLA es un modelo VLA compacto que combina percepción visual, comprensión del lenguaje de la tarea y generación de acciones motoras en una única política. El modelo base `lerobot/smolvla_base` se ha fine-tuneado con LeRobot 0.7.2 durante 20.000 pasos, con batch size 8, optimizador AdamW, learning rate 0.0001 y semilla 1000.

El dataset de entrenamiento es `liviutacu11/so101_cube_to_bowl_20261220_141857`, con 50 episodios, 22.538 fotogramas a 30 FPS y la tarea "Pick up the cube and place it in the bowl". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Control robótico de imitación para la tarea específica de recoger un cubo y colocarlo en un cuenco.
- Consumo de estado proprioceptivo del robot (6 dimensiones) y de tres cámaras RGB de 256x256.
- Generación de acciones motoras de 6 dimensiones compatibles con el robot `so_follower`.
- Integración con el ecosistema LeRobot para entrenamiento, rollout e inferencia.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso
- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un cubo y depositarlo en un cuenco sobre un robot `so_follower`, usando las tres cámaras de entrada para localizar el objeto y planificar la acción.
- Prototipado rápido de políticas VLA: sirve como ejemplo reproducible de fine-tuning de SmolVLA con LeRobot para validar pipelines de imitación antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite estudiar el comportamiento de una política VLA compacta entrenada con 50 episodios y 22.538 fotogramas, analizando generalización y sensibilidad a cambios de posición.
- Despliegue en hardware de consumo: con 450 millones de parámetros y 0.9 GB de pesos, puede ejecutarse en equipos con GPU de gama media, facilitando pruebas en entornos sin clústeres.
- Evaluación de flujos de datos y entrenamiento: el dataset asociado y la configuración documentada permiten reproducir el entrenamiento y comparar hiperparámetros.
- Integración en cadenas de montaje educativas: útil para demostrar conceptos de robótica basada en aprendizaje en cursos y talleres con LeRobot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (0.9 GB de repo), la inferencia en precisión completa requiere aproximadamente 2 GB de VRAM, y menos con cuantización.
- GPU recomendadas: no disponible; por tamaño, es viable en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| liviutacu11/smolvla_cube | 450 M | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos VLA de robótica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- El modelo está fine-tuneado para una única tarea ("Pick up the cube and place it in the bowl") y un robot concreto (`so_follower`); no se espera generalización a otras tareas sin reentrenamiento.
- No hay resultados de evaluación publicados, por lo que se desconoce la tasa de éxito real en robot físico.
- El dataset de entrenamiento es pequeño (50 episodios), lo que puede limitar la robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- La entrada de imágenes está fijada a 256x256 y a tres cámaras; cambios en la configuración de sensores requerirán adaptación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no genera texto libre.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset asociado deben verificarse por separado.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/liviutacu11/smolvla_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/liviutacu11/so101_cube_to_bowl_20261220_141857
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=liviutacu11/so101_cube_to_bowl_20261220_141857
