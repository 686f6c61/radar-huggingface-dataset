# kiara-bfh/TeaMate_smolvla_teabags

## Resumen

TeaMate_smolvla_teabags es una política de visión-lenguaje-acción (VLA) para robótica, resultado del ajuste fino del modelo base SmolVLA de Hugging Face sobre un conjunto de datos propio de demostraciones reales. El modelo ha sido entrenado con la librería LeRobot para ejecutar una tarea concreta de manipulación: coger una bolsita de té de un soporte ocupado y depositarla en una taza. El autor del ajuste es el usuario kiara-bfh.

SmolVLA es una arquitectura compacta y eficiente que busca rendimiento competitivo en tareas de manipulación robótica con un coste computacional reducido, de forma que pueda desplegarse en hardware de consumo. Este ajuste concreto cuenta con unos 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, lo que lo sitúa en la franja de modelos ligeros aptos para inferencia en tiempo real sobre un robot de sobremesa.

La relevancia de esta ficha es doble: por un lado, ilustra el flujo completo de imitación en robótica con LeRobot (grabación de datos, entrenamiento y despliegue); por otro, es un ejemplo de política especializada de un solo task, no un modelo de propósito general. Cualquier evaluación debe hacerse en el contexto de la tarea concreta para la que fue entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), ajuste fino de lerobot/smolvla_base |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica; no genera lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Cámaras de entrada | top, wrist (3 cámaras visuales de 256x256) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de acción | action, forma (6,) |
| Dataset de entrenamiento | kiara-bfh/TeaMate_teabags_01_20261211_113941 (51 episodios, 43.277 frames, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Tamaño de batch | 16 |
| Optimizador | adamw |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SmolVLA, una arquitectura de visión-lenguaje-acción compacta que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para producir comandos motores directamente a partir de observaciones (imágenes de cámara y estado del robot). Según la model card, SmolVLA está diseñada para lograr rendimiento competitivo con costes computacionales reducidos y despliegue en hardware de consumo. El paper de referencia es arXiv:2506.01844.

El entrenamiento se realizó mediante imitación supervisada con LeRobot 0.6.2 sobre 51 episodios (43.277 frames a 30 FPS) de la tarea "Pick up one tea bag from an occupied slot in the holder and place it into the cup". Se ejecutaron 20.000 pasos con AdamW, batch de 16 y learning rate 0,0001. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación, ni detalles sobre innovaciones técnicas específicas del ajuste más allá de las propias de SmolVLA.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones a partir de observaciones visuales y de estado del robot.
- Percepción visual multi-cámara: consume tres flujos de imagen de 256x256 (cámaras top y wrist, más una tercera entrada visual).
- Ejecución de una tarea concreta de pick-and-place: coger una bolsita de té de un soporte y colocarla en una taza.
- Integración con LeRobot: se ejecuta mediante el comando `lerobot-rollout` y se entrena con `lerobot-train`.
- Ajuste fino sobre modelo base: puede reentrenarse a partir de lerobot/smolvla_base para otras tareas.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de una política de acción y no de un modelo de lenguaje generativo.

## Casos de uso

- Automatización de preparación de bebidas: el modelo ejecuta de forma autónoma la secuencia de coger una bolsita de té y depositarla en una taza, adecuado para demostraciones de robótica de servicio en entornos controlados.
- Prototipado de políticas VLA con LeRobot: sirve como referencia para equipos que quieran replicar el flujo de grabación de datos, entrenamiento y despliegue con el robot so_follower.
- Investigación en imitación robótica: al ser un ajuste fino sobre SmolVLA con dataset público, permite estudiar el efecto del tamaño del dataset (51 episodios) en el rendimiento de políticas compactas.
- Benchmark de hardware de consumo: con 450 millones de parámetros y 0,9 GB de pesos, es un candidato para probar inferencia en tiempo real en GPUs de gama media o incluso en dispositivos embebidos.
- Base para ajustes adicionales: el modelo puede servir como punto de partida para tareas similares de manipulación de objetos pequeños en soportes y recipientes.
- Educación y demostraciones: útil en talleres y cursos de robótica de imitación para ilustrar el ciclo completo de un proyecto LeRobot con una tarea acotada y medible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política, por lo que no existen tasas de éxito medidas en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros y pesos en safetensors de aproximadamente 0,9 GB, la huella en memoria es reducida y compatible con GPUs de consumo.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 o GPUs de gama media-alta deberían ser suficientes para inferencia en tiempo real, aunque no se confirma en la model card.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta una lista de GPUs validadas.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path=kiara-bfh/TeaMate_smolvla_teabags`; el entrenamiento se realiza con `lerobot-train`. No se documentan otros motores de inferencia como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeaMate_smolvla_teabags | 450 M | SmolVLA ajustado | Pick-and-place de bolsita de té | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | SmolVLA base | Política VLA general preentrenada | no disponible en la información | Hugging Face |
| Otras políticas VLA compactas | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base del que deriva. No se dispone de datos de rendimiento de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea y un único tipo de robot (so_follower); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que su fiabilidad en producción es desconocida.
- Dataset pequeño: 51 episodios y 43.277 frames pueden ser insuficientes para robustez ante variaciones de posición, iluminación o distracciones.
- Dependencia de la configuración de cámaras: las entradas visuales deben coincidir con los nombres y resoluciones de las cámaras usadas en el entrenamiento (top, wrist y una tercera cámara), lo que limita la portabilidad.
- Sin capacidades de lenguaje: no genera texto ni admite tool calling ni razonamiento multi-paso; no debe evaluarse como un LLM.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos reales.
- Riesgo de sobreajuste a las condiciones de grabación: posibles fallos ante cambios en el soporte, la taza o la posición inicial del robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiara-bfh/TeaMate_smolvla_teabags
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kiara-bfh/TeaMate_teabags_01_20261211_113941
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kiara-bfh/TeaMate_teabags_01_20261211_113941
