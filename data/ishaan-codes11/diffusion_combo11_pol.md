# Ishaan-codes11/diffusion_combo11_pol

## Resumen

`diffusion_combo11_pol` es una política de imitación para robótica basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face por el usuario Ishaan-codes11. El modelo resuelve una tarea concreta de manipulación visuomotora: coger un vaso de cristal y colocarlo en una zona roja, usando como entrada el estado articular del robot y tres cámaras (frontal, de muñeca y de polarización).

La arquitectura sigue el enfoque Diffusion Policy (arXiv:2303.04137), que trata el control visuomotor como un proceso generativo de difusión para producir trayectorias de acción suaves y multi-paso, adecuadas para manipulación con contacto rico. El checkpoint tiene 292.717.550 parámetros y ocupa 1,2 GB en el repositorio, en formato safetensors y con licencia Apache 2.0.

Es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en robots SO-100/SO-101 (`so_follower`), con dataset, configuración de entrenamiento y comandos de despliegue publicados, aunque carece de evaluación en robot real y de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 292.717.550 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Datos adicionales del repositorio: tipo de robot `so_follower`; cámaras `front`, `wrist` y `polarization`; entradas `observation.state` (6,), `observation.images.front` (3, 480, 640), `observation.images.wrist` (3, 480, 640) y `observation.images.polarization` (3, 480, 640); salida `action` (6,).

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, que formula la predicción de acciones como un proceso de difusión condicionado por observaciones visuales y de estado. En lugar de predecir una acción puntual, genera una secuencia de acciones (chunk) de forma iterativa, lo que produce trayectorias más suaves y robustas en tareas de manipulación con contacto. La entrada combina el vector de estado articular de 6 dimensiones con tres imágenes RGB de 480x640 píxeles (cámara frontal, de muñeca y de polarización), y la salida es un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323`, compuesto por 50 episodios y 14.235 fotogramas a 30 FPS de la tarea "Pick up the glass cup and place it in the red area.". La configuración fue de 30.000 pasos, batch size 8, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de trayectorias de acción multi-paso para control visuomotor en robots manipuladores.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (50 episodios, 14.235 fotogramas).
- Fusión de múltiples modalidades de observación: estado articular (6 dimensiones) y tres cámaras RGB (frontal, muñeca y polarización).
- Ejecución de una tarea concreta de pick-and-place: coger un vaso de cristal y colocarlo en una zona roja.
- Compatible con el robot `so_follower` (familia SO-100/SO-101) mediante LeRobot.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento simbólico ni procesamiento de audio.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un vaso y depositarlo en una zona roja sobre el robot `so_follower`, usando las tres cámaras como entrada. Es adecuado porque fue entrenado específicamente para esa tarea y ese robot.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline LeRobot completo (dataset, entrenamiento, rollout) para comparar variantes de Diffusion Policy.
- Prototipado de manipulación con contacto: la formulación de difusión genera trayectorias suaves, útil para experimentos con objetos frágiles como el vaso de cristal.
- Evaluación de sensores de polarización en robótica: el modelo incorpora una cámara de polarización como tercera entrada, lo que permite estudiar su aportación frente a cámaras RGB convencionales.
- Benchmark interno de políticas robóticas: puede usarse como línea base en experimentos comparativos con otras políticas de LeRobot (ACT, VQ-BeT, etc.) sobre el mismo dataset.
- Formación y docencia: el repositorio incluye comandos de despliegue (`lerobot-rollout`) y entrenamiento (`lerobot-train`) que facilitan reproducir el flujo en cursos o talleres de robótica.
- Despliegue en entornos de laboratorio con hardware de bajo coste: al estar pensado para `so_follower`, puede ejecutarse en brazos robóticos de bajo coste con una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 292,7 millones de parámetros en safetensors FP32 el checkpoint ocupa aproximadamente 1,2 GB, por lo que la inferencia cabe con holgura en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM para inferencia; para entrenamiento con batch size 8 y tres cámaras a 480x640 se recomienda una GPU de gama media-alta (RTX 3090/4090 o superior).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se especifican requisitos mínimos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=Ishaan-codes11/diffusion_combo11_pol`), integración con el robot `so_follower` y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponible. La frecuencia de control del dataset es de 30 FPS, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otras familias de políticas (ACT, VQ-BeT, TDMPC), pero no se han encontrado métricas públicas que permitan una comparación cuantitativa con este checkpoint concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_combo11_pol | 292.717.550 | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face (LeRobot) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de una única tarea, el modelo probablemente generaliza mal fuera de las condiciones del dataset (posiciones, iluminación, objetos).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de trayectorias erróneas o inseguras en condiciones fuera de distribución.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni instrucciones en lenguaje natural más allá de la etiqueta de tarea usada en el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo se distribuye "tal cual".
- Caveats para producción: no hay evaluación en robot real publicada, el número de descargas es muy bajo (15) y no hay likes, lo que sugiere un checkpoint experimental; la cámara de polarización es un requisito de entrada que puede no estar disponible en todos los montajes; el despliegue exige que los nombres de cámara coincidan con las claves de observación del entrenamiento (`front`, `wrist`, `polarization`); no se documenta el rendimiento en hardware distinto al `so_follower`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/diffusion_combo11_pol
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
