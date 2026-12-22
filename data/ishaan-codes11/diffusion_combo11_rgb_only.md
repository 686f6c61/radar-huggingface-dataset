# Ishaan-codes11/diffusion_combo11_rgb_only

## Resumen

`Ishaan-codes11/diffusion_combo11_rgb_only` es una política de imitación para robótica basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face. El modelo aprende una tarea concreta de manipulación —"Pick up the glass cup and place it in the red area"— a partir de 50 episodios y 14.235 fotogramas grabados a 30 FPS con un robot `so_follower` y dos cámaras (`front` y `wrist`).

La política trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multimodales y suaves, lo que resulta adecuado para tareas de manipulación con contacto físico rico. La entrada combina el estado del robot (vector de 6 dimensiones) con dos imágenes RGB de 480x640 y produce como salida un vector de acción de 6 dimensiones.

Es relevante como ejemplo reproducible de un flujo completo de aprendizaje por imitación en robótica real: dataset abierto, configuración de entrenamiento explícita, comandos de despliegue con `lerobot-rollout` y licencia Apache 2.0. No obstante, se trata de un modelo de nicho, con muy pocas descargas (8) y sin resultados de evaluación publicados, por lo que debe considerarse un artefacto experimental más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor) |
| Parametros totales | 277.840.246 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Tipo de robot | so_follower |
| Cámaras | front, wrist |
| Entrada `observation.state` | STATE, forma (6,) |
| Entrada `observation.images.front` | VISUAL, forma (3, 480, 640) |
| Entrada `observation.images.wrist` | VISUAL, forma (3, 480, 640) |
| Salida `action` | ACTION, forma (6,) |
| Tamaño del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo sigue el enfoque Diffusion Policy descrito en el paper arXiv:2303.04137, que formula el control visuomotor como un proceso de difusión generativo. La política consume observaciones multimodales (estado propioceptivo de 6 dimensiones e imágenes RGB de dos cámaras a 480x640) y genera secuencias de acciones de 6 dimensiones mediante un proceso de denoising iterativo, lo que permite representar distribuciones multimodales de comportamiento y producir trayectorias suaves en tareas de manipulación con contacto.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210`, compuesto por 50 episodios, 14.235 fotogramas a 30 FPS y la tarea "Pick up the glass cup and place it in the red area". La configuración fue de 30.000 pasos de entrenamiento, batch size 8, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta en la información disponible el número de tokens de entrenamiento (no aplica), la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO (no aplican a este tipo de política).

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción de 6 dimensiones a partir de observaciones de estado e imágenes.
- Aprendizaje por imitación: reproduce la tarea "Pick up the glass cup and place it in the red area" aprendida de demostraciones humanas.
- Fusión multimodal de dos cámaras RGB (`front` y `wrist`) junto con el estado del robot.
- Generación de trayectorias multimodales y suaves mediante difusión, adecuada para tareas con contacto físico.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo thinking.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un vaso de cristal y depositarlo en una zona roja, usando las cámaras `front` y `wrist` para percibir la posición del objeto y del robot. Es adecuado porque fue entrenado específicamente para esa tarea y ese robot.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de Diffusion Policy con un dataset y una configuración de entrenamiento públicos.
- Prototipado rápido de políticas robóticas: con `lerobot-rollout` se puede desplegar la política en un robot `so_follower` en minutos, lo que facilita validar el flujo completo antes de entrenar políticas propias.
- Generación de datos sintéticos de trayectorias: las trayectorias de acción generadas por difusión pueden utilizarse como referencia para analizar el comportamiento multimodal en tareas de contacto.
- Benchmark interno de manipulación: al estar acotada a una tarea concreta, puede emplearse como caso base para medir el impacto de cambios en el dataset, el número de pasos o el batch size.
- Educación y formación en robótica: el repositorio incluye comandos de despliegue y entrenamiento, lo que lo convierte en un ejemplo didáctico de un pipeline completo de LeRobot.
- Evaluación de robustez frente a cambios de iluminación o posiciones: al no haber resultados de evaluación publicados, el modelo puede usarse como punto de partida para estudiar su degradación en condiciones distintas a las del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 277,8 millones de parámetros en safetensors (repo de 1,1 GB), la inferencia en FP32 requeriría aproximadamente 1,1 GB de VRAM solo para pesos, más el coste de las dos imágenes de entrada y del proceso de difusión; en FP16/BF16 se reduciría a unos 0,6 GB de pesos.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 4-6 GB de VRAM debería ser suficiente para inferencia; para entrenamiento con batch size 8 y 30.000 pasos se recomienda una GPU con al menos 8-12 GB, como una RTX 3060/4070 o superior. No hay datos oficiales que confirmen estas estimaciones.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` para inferencia y `lerobot-train` para entrenamiento). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La política se ejecuta a 30 FPS según el dataset, pero no se publican mediciones de latencia ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ishaan-codes11/diffusion_combo11_rgb_only | Diffusion Policy (LeRobot) | 277,8 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face, 8 descargas |
| Otras políticas Diffusion Policy en LeRobot Hub | Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | variable | Hugging Face |
| ACT (Action Chunking Transformer) en LeRobot | Transformer de imitación | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas VLA (p. ej. OpenVLA) | Vision-Language-Action | miles de millones | no aplica | benchmarks publicados en papers | variable | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas. Las filas de modelos alternativos se incluyen solo como referencia de categoría; sus cifras no están verificadas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con 50 episodios de una única tarea y un único robot, la política está fuertemente sesgada hacia las condiciones del dataset (posiciones, iluminación, objeto y robot concretos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización deficiente: la política puede producir trayectorias incorrectas ante objetos, posiciones o condiciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma. La ventana de observación está limitada a las dos imágenes RGB y al vector de estado definidos en el dataset; no hay memoria de largo plazo más allá de lo que capture la arquitectura de difusión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No obstante, el modelo depende de LeRobot y de Diffusion Policy, cuyas licencias y citas deben respetarse.
- Caveats para producción: no hay evaluación en robot real publicada, el número de descargas es muy bajo (8) y no se documentan pruebas de robustez. No debe desplegarse en entornos de producción sin una validación exhaustiva propia.
- Dependencia de hardware específico: el modelo está entrenado para el robot `so_follower` y para cámaras con nombres `front` y `wrist`; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Tamaño del dataset reducido: 50 episodios y 14.235 fotogramas son insuficientes para garantizar generalización más allá de la tarea y el entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/diffusion_combo11_rgb_only
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
