# DRT506/diffusion48

## Resumen

`DRT506/diffusion48` es una política de imitación para robótica basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face. La Diffusion Policy (Cadene et al., arXiv:2303.04137) trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multi-paso suaves, lo que mejora el rendimiento en tareas de manipulación con contacto rico.

El modelo está especializado en una única tarea: "Pick up the red cube and place it in the green box", ejecutada por un robot `so101_follower` con dos cámaras (`front` y `wrist`) a 480x640 y 30 FPS. Consume el estado articular (vector de 6 dimensiones) y las dos imágenes, y produce un vector de acción de 6 dimensiones. El checkpoint contiene 89.244.790 parámetros y ocupa 0,4 GB en el repositorio.

Es relevante como ejemplo reproducible de un flujo completo de aprendizaje por imitación en robótica de bajo coste: dataset de 360 episodios y 132.717 fotogramas, configuración de entrenamiento documentada (100.000 pasos, batch 8, Adam, lr 1e-4) y scripts de despliegue con `lerobot-rollout`. No obstante, al ser un modelo de autor individual con 0 descargas y sin evaluación publicada, debe tratarse como un artefacto experimental y no como una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 89.244.790 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por paso, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Especificaciones adicionales del pipeline:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so101_follower` |
| Camaras | `front`, `wrist` |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.front` | VISUAL, forma `(3, 480, 640)` |
| Entrada `observation.images.wrist` | VISUAL, forma `(3, 480, 640)` |
| Salida `action` | ACTION, forma `(6,)` |
| Frecuencia de control | 30 FPS |
| Dataset de entrenamiento | `DRT506/final-dataset` (360 episodios, 132.717 fotogramas) |
| Pasos de entrenamiento | 100.000 |
| Batch size | 8 |
| Optimizador | Adam, learning rate 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de Diffusion Policy: una red neuronal condicionada por las observaciones (estado articular e imágenes de las cámaras frontal y de muñeca) que aprende a invertir un proceso de difusión para muestrear secuencias de acciones. En lugar de una regresión directa acción-por-paso, el modelo denoisa ruido de forma iterativa para producir una trayectoria de acción coherente en el tiempo, lo que reduce el ruido de alta frecuencia típico de los métodos de imitación clásicos y mejora la estabilidad en tareas con contacto físico. La información disponible no detalla el backbone visual concreto (por ejemplo, ResNet o ViT), el número de pasos de difusión ni la longitud del horizonte de acción.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `DRT506/final-dataset`, compuesto por 360 episodios y 132.717 fotogramas a 30 FPS de la tarea "Pick up the red cube and place it in the green box". Se ejecutaron 100.000 pasos de optimización con batch size 8, optimizador Adam y learning rate 0,0001, con semilla 1000. No se documenta el uso de RLHF, DPO ni ajuste por refuerzo; se trata de aprendizaje por imitación supervisado a partir de demostraciones. Tampoco se indica el número de tokens ni la composición del dataset más allá de los episodios y fotogramas citados.

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción de 6 dimensiones a partir de estado articular e imágenes.
- Generación de acciones multi-paso suaves mediante difusión, adecuada para tareas con contacto.
- Fusión de dos vistas de cámara (`front` y `wrist`) con el estado propioceptivo del robot.
- Ejecución de una tarea concreta de pick-and-place: "Pick up the red cube and place it in the green box".
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- No dispone de capacidades de lenguaje, tool calling, razonamiento multi-paso simbólico, visión general ni audio; no es un modelo multimodal de propósito general.

## Casos de uso

- Recogida y colocación de objetos en laboratorio: el modelo ejecuta la tarea de coger un cubo rojo y depositarlo en una caja verde sobre un robot `so101_follower`, usando las cámaras frontal y de muñeca para localizar el objeto y el estado articular para controlar la pinza.
- Reproducción de un flujo completo de aprendizaje por imitación: sirve como referencia para grabar 360 episodios con LeRobot, entrenar una Diffusion Policy durante 100.000 pasos y desplegarla con `lerobot-rollout`, útil para formar a nuevos usuarios del framework.
- Banco de pruebas de evaluación de políticas: al estar documentados el dataset, la configuración y la tarea, permite comparar variantes de Diffusion Policy (distintos backbones, horizontes o pasos de difusión) manteniendo constantes los datos y el robot.
- Investigación en manipulación con contacto: la naturaleza generativa de la difusión produce trayectorias suaves que pueden analizarse en tareas donde la fricción y el agarre son críticos.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con `lerobot-train` sobre nuevos datasets de pick-and-place para el mismo robot `so101_follower`.
- Demostración educativa de robótica de bajo coste: el tamaño del repositorio (0,4 GB) y el uso de un robot de tipo SO-101 facilitan su reproducción en entornos académicos con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet". No hay tasas de éxito en robot real, ni comparativas con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 89,2 millones de parámetros en safetensors (0,4 GB en el repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM incluyendo buffers de las dos cámaras a 480x640; esta cifra es una estimación basada en el tamaño de los pesos y no un dato publicado.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar la política; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del checkpoint, aunque no hay confirmación del autor.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=DRT506/diffusion48` y `--strategy.type=base`; entrenamiento con `lerobot-train --policy.type=diffusion`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput estimados: no disponible. La política está pensada para operar a 30 FPS, pero no se publican mediciones de tiempo de inferencia por paso.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de políticas comparables publicadas en la información proporcionada. La comparativa se limita a características estructurales de la familia Diffusion Policy frente a otros enfoques de imitación en LeRobot.

| Modelo / enfoque | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRT506/diffusion48 (Diffusion Policy) | 89.244.790 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer) | no disponible | no disponible | no disponible | no disponible | implementado en LeRobot |
| Otras politicas de imitacion en LeRobot (p. ej. TDMPC, VQ-BeT) | no disponible | no disponible | no disponible | no disponible | implementadas en LeRobot |

No se han encontrado en la información disponible checkpoints concretos de estos enfoques con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 360 episodios de un único operador y una única tarea, la política puede sobreajustarse a las condiciones de iluminación, posiciones de objeto y características del robot de la grabación.
- Riesgo de fallo en generalización: sin evaluación publicada, no hay evidencia de que la política funcione fuera de las posiciones, objetos y condiciones vistas en entrenamiento; la model card sugiere reportar variaciones de posición, iluminación, distractores o robots distintos.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; la instrucción de tarea es una cadena fija en inglés y no hay comprensión de lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de licencia; debe citarse también el método Diffusion Policy y LeRobot según la model card.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, fue creado y actualizado en diciembre de 2026 y no incluye vídeo de demostración ni resultados de evaluación; debe considerarse un artefacto experimental. Requiere hardware específico (`so101_follower` con cámaras `front` y `wrist` a 480x640 y 30 FPS) y que los nombres de cámara coincidan con las claves de observación del entrenamiento. El despliegue con `--strategy.type=base` no graba episodios y, sin `--duration`, se ejecuta indefinidamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRT506/diffusion48
- Dataset de entrenamiento: https://huggingface.co/datasets/DRT506/final-dataset
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=DRT506/final-dataset
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
