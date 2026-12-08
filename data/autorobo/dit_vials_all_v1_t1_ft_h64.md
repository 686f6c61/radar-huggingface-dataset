# autorobo/dit_vials_all_v1_t1_ft_h64

## Resumen

El modelo `autorobo/dit_vials_all_v1_t1_ft_h64` es una política de imitación robótica basada en Multi-Task Diffusion Transformer (DiT), publicada por el usuario autorobo en Hugging Face el 7 de diciembre de 2026. Se trata de un modelo de robótica (pipeline `robotics`) entrenado con la librería LeRobot de Hugging Face para una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla. No es un modelo de lenguaje: consume observaciones de estado y dos cámaras y produce acciones de 6 dimensiones para un robot `so101_follower`.

La arquitectura subyacente, descrita en el paper arXiv 2507.05331, extiende Diffusion Policy con un Diffusion Transformer de gran tamaño y condicionamiento conjunto de texto y visión para aprendizaje robótico multitarea. Admite objetivos de difusión y de flow-matching, y según la model card alcanza alta destreza con aproximadamente 450M de parámetros. Los pesos reales del repositorio suman 248.855.302 parámetros (unos 249M), lo que sugiere una variante recortada del diseño original.

Es relevante ahora porque ilustra el patrón actual de políticas robóticas open source listas para desplegar: pesos en safetensors, licencia Apache 2.0, integración directa con el CLI de LeRobot y un dataset de entrenamiento público (621 episodios, 387.069 frames a 30 FPS). Su utilidad es acotada: es una política de una sola tarea, sin resultados de evaluación publicados y con cero descargas, por lo que debe tratarse como un artefacto experimental más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión |
| Parametros totales | 248.855.302 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual en inglés: tarea "Pick up the vial and place it in the rack") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | so101_follower |
| Cámaras de entrada | ego, external_D455 (3, 480, 640) cada una |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Tamaño del repositorio | 9.9 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño Multi-Task Diffusion Transformer presentado en el paper arXiv 2507.05331, que sustituye el backbone convolucional clásico de Diffusion Policy por un Diffusion Transformer con condicionamiento multimodal (texto de la tarea e imágenes de cámaras). La política admite tanto objetivos de difusión como de flow-matching; la model card no especifica cuál se usó en este checkpoint concreto. El condicionamiento textual permite en principio reutilizar el mismo backbone para varias tareas, aunque este checkpoint se ha entrenado sobre una única instrucción.

Los datos de entrenamiento provienen del dataset `autorobo/vials_all_v1`: 621 episodios, 387.069 frames a 30 FPS, con la tarea "Pick up the vial and place it in the rack". La configuración de entrenamiento reportada es de 20.000 pasos, batch size 64, optimizador Adam, learning rate 2e-05, semilla 1000 y LeRobot 0.6.1. No se documenta el número de tokens ni la composición exacta del dataset más allá del conteo de episodios y frames, ni si hubo RLHF, DPO o ajuste fino posterior. El sufijo `ft_h64` del nombre sugiere un ajuste fino con algún hiperparámetro h64, pero la model card no lo aclara.

## Capacidades

- Generación de acciones de manipulación robótica de 6 dimensiones a partir de estado propioceptivo y dos vistas de cámara.
- Ejecución de una tarea específica de pick-and-place: coger un vial y colocarlo en una gradilla.
- Condicionamiento por instrucción textual (task prompt), lo que permite en teoría especificar la tarea en tiempo de inferencia.
- Aprendizaje por imitación (imitation learning) sobre demostraciones humanas teleoperadas.
- Integración nativa con LeRobot: rollout, entrenamiento y visualización de dataset mediante CLI.
- Soporte de dos cámaras simultáneas (ego y external_D455) a 480x640 y 30 FPS.
- No soporta tool calling, function calling, agentes multi-step, visión general, audio ni modo thinking; no es un modelo de lenguaje.

## Casos de uso

- Automatización de laboratorio en tareas de vial: el modelo ejecuta el ciclo completo de coger un vial y depositarlo en una gradilla, adecuado para entornos donde la tarea está bien delimitada y el robot es un so101_follower.
- Prototipado de pipelines de imitation learning: sirve como referencia para validar la cadena completa de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas propias.
- Benchmark interno de políticas DiT: al ser un checkpoint público con configuración de entrenamiento documentada, permite comparar contra variantes propias con los mismos hiperparámetros.
- Investigación en condicionamiento multimodal: útil para estudiar cómo afecta el prompt textual y la combinación de dos cámaras al rendimiento en manipulación fina.
- Reproducción de experimentos: el dataset y la configuración están publicados, lo que permite reentrenar y comparar resultados de forma controlada.
- Base para ajuste fino en tareas similares de pick-and-place: al estar en safetensors y con licencia Apache 2.0, se puede partir de estos pesos para adaptarlos a otros objetos o gradillas.
- Demostraciones educativas: ejemplo didáctico de política robótica end-to-end con LeRobot para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito, comparativas con otras políticas ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 248,9M de parámetros en fp32, los pesos ocupan aproximadamente 1 GB; el consumo real depende del runtime de LeRobot y de los buffers de las dos cámaras a 480x640.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 4-8 GB de VRAM debería poder cargar los pesos, pero LeRobot no documenta requisitos mínimos en esta model card.
- ¿Cabe en GPU consumer? Probablemente sí por tamaño de parámetros, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=autorobo/dit_vials_all_v1_t1_ft_h64`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La model card no reporta frecuencia de control efectiva ni tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_t1_ft_h64 | 248,9M | 2 cámaras 480x640 + estado (6,) | Pick-and-place de vial | Apache 2.0 | Hugging Face (0 descargas) |
| Diffusion Policy (original) | no disponible | imágenes + estado | Manipulación general | no disponible | Repositorio de investigación |
| Multi-Task DiT (paper 2507.05331) | ~450M | texto + visión | Multitarea robótica | no disponible | Paper |
| Otras políticas LeRobot del Hub | variable | variable | variable | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible porque no hay benchmarks publicados para este checkpoint ni métricas armonizadas con las otras políticas. La diferencia más llamativa respecto al diseño del paper es el número de parámetros: 248,9M frente a los ~450M que menciona la model card como referencia del método.

## Limitaciones y advertencias

- Política de una sola tarea: entrenada exclusivamente para "Pick up the vial and place it in the rack"; no se espera generalización a otras instrucciones aunque el prompt lo sugiera.
- Sin evaluación publicada: no hay tasas de éxito, por lo que no se puede afirmar que funcione de forma fiable ni siquiera en su tarea objetivo.
- Sesgos de dataset: 621 episodios de un único entorno, con posiciones, iluminación y objetos propios del dataset `vials_all_v1`; probablemente frágil ante cambios de disposición, distractores o condiciones de luz.
- Dependencia de hardware específico: asume robot `so101_follower` y cámaras `ego` y `external_D455` con nombres y calibración concretos; cambiar la configuración invalida el modelo.
- Riesgo de alucinación en sentido robótico: puede ejecutar acciones plausibles pero incorrectas (fallos de agarre, colisiones) sin señal de incertidumbre.
- Idiomas: el condicionamiento textual está en inglés y no se documenta soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y de garantías hace desaconsejable su despliegue en producción sin validación propia.
- Repositorio de 9,9 GB con cero descargas y cero likes: artefacto experimental, sin comunidad que lo valide.
- No aplica a tareas de NLP: no es un LLM y no debe usarse para generación de texto, código ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_t1_ft_h64
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper del método: https://huggingface.co/papers/2507.05331 (arXiv 2507.05331)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía Multi-Task DiT en LeRobot: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
