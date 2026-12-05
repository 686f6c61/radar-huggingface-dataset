# FiloSamo/smolvla_hachaton_01

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y comandos en lenguaje natural. Este repositorio concreto, `FiloSamo/smolvla_hachaton_01`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 99 episodios y 47.509 fotogramas, orientado a dos tareas específicas de inspección sobre un robot SO101.

El modelo resuelve el problema de la política de imitación visual-motora: dado un estado articular de 6 dimensiones y tres cámaras RGB de 256x256, predice una acción de 6 dimensiones a 30 FPS. Su relevancia radica en que demuestra que un modelo VLA de apenas 450 millones de parámetros puede ejecutarse en hardware de consumo, algo impensable en VLA de mayor escala, y en que sirve como ejemplo reproducible de fine-tuning con LeRobot 0.7.1.

Al estar entrenado únicamente sobre dos tareas ("inspect red brick" e "inspect yellow brick"), no es un modelo de propósito general: es una política de robot especializada, de ahí que sus capacidades lingüísticas y de razonamiento general no sean evaluables ni relevantes para su uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer multimodal con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (comandos de tarea en inglés en el dataset: "inspect red brick", "inspect yellow brick") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | SO101_Follower |
| Camaras | top camera, wrist cam, inspect cam (3 x RGB 256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Dataset de entrenamiento | FiloSamo/inspect_red_yellow_merged (99 episodios, 47.509 fotogramas, 30 FPS) |
| Libreria | lerobot 0.7.1 |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual para procesar las tres cámaras (top, wrist e inspect) con un codificador de lenguaje para la instrucción de tarea y un decodificador que genera directamente el vector de acción de 6 dimensiones. La arquitectura sigue el diseño descrito en el paper arXiv:2506.01844, pensado explícitamente para ser compacto y desplegable en hardware de consumo, a diferencia de VLA de mayor escala que requieren GPUs de datacenter.

El ajuste fino se realizó durante 30.000 pasos con batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 1000, sobre el dataset `FiloSamo/inspect_red_yellow_merged`, que contiene 99 episodios y 47.509 fotogramas a 30 FPS de dos tareas de inspección de ladrillos rojo y amarillo. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación posteriores; se trata de aprendizaje por imitación supervisado estándar dentro de LeRobot.

## Capacidades

- Generación de acciones motoras de 6 dimensiones para un robot SO101_Follower a partir de observaciones multimodales.
- Percepción visual mediante tres cámaras RGB simultáneas (top, wrist e inspect) a resolución 256x256.
- Condicionamiento por instrucción de tarea en lenguaje natural ("inspect red brick", "inspect yellow brick").
- Fusión de estado articular (6 dimensiones) con información visual para predecir la siguiente acción.
- Ejecución de políticas de imitación en tiempo real a 30 FPS.
- Integración nativa con el ecosistema LeRobot (rollout, entrenamiento y evaluación).
- No soporta tool calling, function calling, razonamiento multi-paso general ni generación de texto libre; su salida es exclusivamente el vector de acción.

## Casos de uso

- Inspección automatizada de piezas en línea de montaje: la política detecta y examina ladrillos rojos o amarillos con la cámara de inspección, idónea para control de calidad repetitivo en un banco de pruebas con robot SO101.
- Prototipado rápido de tareas robóticas con LeRobot: sirve como plantilla reproducible para que un equipo grabe 99 episodios, entrene 30.000 pasos y despliegue una política en menos de un día.
- Investigación en aprendizaje por imitación: al ser un fine-tune de `smolvla_base` con configuración documentada (lr, batch, semilla), permite estudiar el efecto del dataset y los hiperparámetros en el éxito de la tarea.
- Educación y formación en robótica: su tamaño de 450 M de parámetros y despliegue en hardware de consumo lo hacen adecuado para laboratorios docentes con GPUs modestas.
- Benchmarking de VLA compactos: permite comparar el rendimiento de SmolVLA frente a políticas más grandes en tareas de manipulación acotadas.
- Demostraciones de ferias y hackathones: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en vivo durante 60 segundos sin grabar episodios, útil para mostrar el sistema funcionando.
- Base para nuevos fine-tunes: cualquier equipo con un SO101 puede reentrenar desde `lerobot/smolvla_base` siguiendo el mismo pipeline y sustituir las tareas de inspección por las suyas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet"), por lo que no existen tasas de éxito medidas en robot real ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste de las tres cámaras y del codificador visual.
- GPU recomendadas: no documentadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder ejecutar la política, incluyendo RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas consumer modernas con 6 GB o más, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout` y `lerobot-train`), con soporte de dispositivo CUDA mediante `--policy.device=cuda`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: la política está entrenada y pensada para operar a 30 FPS, pero no se publican medidas de latencia por paso ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiloSamo/smolvla_hachaton_01 | 450 M | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | referencia del paper SmolVLA | apache-2.0 | Hugging Face |
| Políticas VLA de mayor escala (p. ej. OpenVLA) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El único punto de referencia directo es `lerobot/smolvla_base`, del que este modelo es un fine-tune, pero no se ofrecen métricas comparativas entre ambos.

## Limitaciones y advertencias

- Modelo especializado: solo ha sido entrenado para dos tareas ("inspect red brick" e "inspect yellow brick") sobre un robot SO101_Follower; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dataset pequeño: 99 episodios y 47.509 fotogramas son una base limitada, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y disposición concretas del entorno de grabación.
- Dependencia de hardware específico: requiere un robot SO101_Follower calibrado y tres cámaras con los nombres y la configuración exactos con los que se entrenó; cualquier cambio invalida las observaciones.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante objetos, fondos o condiciones de luz no vistas durante el entrenamiento.
- Idiomas: los comandos de tarea están en inglés y no se documenta soporte multilingüe.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción es responsabilidad del integrador.
- Sin información sobre sesgos: no se documentan análisis de sesgo, seguridad física ni protocolos de parada de emergencia, que deben implementarse externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FiloSamo/smolvla_hachaton_01
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/FiloSamo/inspect_red_yellow_merged
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=FiloSamo/inspect_red_yellow_merged
