# hf-intelligence-index/robot-policy-r63b46092

## Resumen

`hf-intelligence-index/robot-policy-r63b46092` es una política de control visuomotor para robótica basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face. Resuelve una tarea concreta de manipulación de contacto: empujar un bloque con forma de T hasta una diana con la misma forma. El modelo consume el estado propio del robot (2 dimensiones) y el estado del entorno (3 dimensiones) y produce una acción de 2 dimensiones, es decir, comandos de movimiento para el robot de tipo `pusht_mirror`.

Se trata de una política pequeña, de 63.124.354 parámetros, con pesos en formato safetensors y un repositorio de 0,5 GB. El modelo se entrenó sobre el dataset `hf-intelligence-index/fx-robot-policy`, con 206 episodios y 25.650 fotogramas a 10 FPS, durante 2.000 pasos de entrenamiento con un batch de 64, optimizador Adam y tasa de aprendizaje de 0,0001.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de entrenamiento de una política de imitación con generación de trayectorias por difusión y como artefacto listo para desplegar con `lerobot-rollout` sobre un robot `pusht_mirror` real o simulado. No es un modelo de propósito general ni de lenguaje natural: es un controlador específico de una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (generación de trayectorias de acción mediante difusión) sobre observaciones de estado; integrada en LeRobot |
| Parametros totales | 63.124.354 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; política de control con ventana de observaciones; salida de acción de 2 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de texto; tarea robótica en inglés en la descripción) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot (0.7.1 para el entrenamiento) |
| Pipeline | robotics |
| Tipo de robot | pusht_mirror |
| Entradas | observation.state (STATE, shape 2), observation.environment_state (ENV, shape 3) |
| Salidas | action (ACTION, shape 2) |
| Tarea | "Push the T-shaped block onto the T-shaped target." |
| Tamano del repositorio | 0,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura sigue el método Diffusion Policy (paper arXiv:2303.04137): el control visuomotor se modela como un proceso generativo de difusión que produce trayectorias de acción multi-paso y suaves, adecuadas para manipulación con contacto rico. El modelo toma como entrada el estado del robot y el estado del entorno (no se documentan entradas de imagen en la model card, aunque el pipeline admite cámaras en el despliegue) y devuelve una acción de 2 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `hf-intelligence-index/fx-robot-policy`: 206 episodios, 25.650 fotogramas a 10 FPS, todos etiquetados con la tarea de empujar el bloque en forma de T hacia la diana. La configuración registrada es de 2.000 pasos, batch de 64, optimizador Adam, tasa de aprendizaje 0,0001 y semilla 1000. No consta uso de RLHF, DPO ni datos sintéticos adicionales. La model card no detalla innovaciones adicionales fuera del propio esquema de difusión.

## Capacidades

- Control visuomotor de manipulación con contacto rico: genera trayectorias de acción suaves y multi-paso mediante difusión.
- Tarea específica: empujar un bloque en forma de T hasta una diana en forma de T.
- Entrada basada en estado: estado del robot (2 dimensiones) y estado del entorno (3 dimensiones).
- Salida de acción continua de 2 dimensiones para el robot `pusht_mirror`.
- Integración nativa con LeRobot: entrenamiento (`lerobot-train`) y despliegue (`lerobot-rollout`).
- No dispone de capacidades de lenguaje natural, razonamiento simbólico, tool calling, agentes, visión declarada en la model card ni audio.
- No usa etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como referencia para validar la instalación de LeRobot y el pipeline completo de grabación, entrenamiento y rollout con `pusht_mirror`.
- Evaluación de políticas de difusión: permite comparar configuraciones (pasos, batch, tasa de aprendizaje) frente a la configuración registrada de 2.000 pasos y batch 64.
- Punto de partida para fine-tuning: el checkpoint puede reentrenarse con `lerobot-train --policy.type=diffusion` sobre datasets propios de empuje de bloques o tareas análogas con nuevas posiciones de objeto.
- Simulación y pruebas de integración: el modelo se puede ejecutar en entorno simulado con el pipeline `robotics` para comprobar la interfaz de observaciones y acciones antes de pasar al robot físico.
- Investigación en manipulación de contacto: permite estudiar la suavidad de trayectorias generadas por difusión en tareas de empuje con baja dimensionalidad de acción (2 dimensiones).
- Educación y demostración: como artefacto de 0,5 GB y 63 millones de parámetros, es manejable para demostrar aprendizaje por imitación en un portátil con GPU de consumo, sin necesidad de infraestructura de gran escala.
- Referencia para pipelines de datos: el dataset asociado (206 episodios, 25.650 fotogramas, 10 FPS) puede usarse para estudiar el formato de grabación y las claves de observación de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación real sobre robot para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 63.124.354 parámetros en safetensors, los pesos ocupan aproximadamente 0,25 GB en precisión de 32 bits por parámetro; el modelo completo con estado del optimizador no está documentado.
- El repositorio ocupa 0,5 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU de consumo reciente (por ejemplo, RTX 3060 o superiores) debería ser suficiente, aunque no hay datos oficiales.
- Despliegue: `lerobot-rollout` con `--strategy.type=base`, `--robot.type=pusht_mirror`, `--policy.path=hf-intelligence-index/robot-policy-r63b46092` y dos cámaras OpenCV de 640x480 a 30 FPS en el ejemplo de la model card.
- Entrenamiento: la model card recomienda `--policy.device=cuda`; la configuración registrada usó 2.000 pasos y batch 64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| hf-intelligence-index/robot-policy-r63b46092 | 63.124.354 | Tarea única de empuje T-block sobre pusht_mirror | no disponible | Hugging Face, librería lerobot |
| Otras políticas de difusión para pusht | no disponible | no disponible | no disponible | no disponible |
| Políticas ACT (Action Chunking Transformer) de LeRobot | no disponible | no disponible | no disponible | Hugging Face, librería lerobot |

No se dispone en la información proporcionada de resultados de benchmarks ni de comparativas con modelos alternativos de la misma categoría; únicamente se indica que el método Diffusion Policy es el referenciado en el paper arXiv:2303.04137. No se han identificado en esta ficha otros modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada para una sola tarea y un solo tipo de robot (`pusht_mirror`), por lo que no debe esperarse generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin resultados de evaluación publicados: la model card indica que no hay evaluación real sobre robot; no hay tasa de éxito documentada.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución; la propia model card marca la licencia como "[More Information Needed]".
- Datos de entrenamiento limitados: 206 episodios y 25.650 fotogramas a 10 FPS; puede no cubrir variaciones de iluminación, posiciones extremas o distracciones.
- Entradas de estado únicamente: la model card declara entradas de estado (observación del robot y del entorno) y no documenta entradas de imagen, aunque el comando de despliegue pasa cámaras; conviene verificar las claves de observación esperadas.
- Sesgos no disponibles: no hay información sobre sesgos del dataset ni su composición.
- Riesgo de alucinación: no aplica en el sentido de lenguaje natural, pero existe riesgo de trayectorias no válidas fuera de la distribución de entrenamiento.
- Configuración de entrenamiento corta y punto de partida: 2.000 pasos con tasa 0,0001; el modelo debe considerarse base más que optimizado para producción.
- Disponibilidad limitada: 0 descargas y 0 likes en el momento de la consulta; no hay demo ni vídeo adjunto.
- Dependencia estricta de LeRobot 0.7.1 o compatible: los formatos de checkpoint y las claves de observación pueden requerir ajustes en versiones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/robot-policy-r63b46092
- Dataset adjunto: https://huggingface.co/datasets/hf-intelligence-index/fx-robot-policy
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hf-intelligence-index/fx-robot-policy
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de entrenamiento con datos y políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
