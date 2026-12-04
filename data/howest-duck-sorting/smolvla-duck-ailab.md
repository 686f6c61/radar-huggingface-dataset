# howest-duck-sorting/smolvla-duck-ailab

## Resumen

SmolVLA Duck AI Lab es una política vision-language-action (VLA) compacta especializada en una única tarea robótica: recoger patos de goma ("pick up ducks"). Se trata de un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el equipo `howest-duck-sorting`, probablemente en el contexto de un laboratorio docente o de investigación de la Universidad de Howest. El modelo combina percepción visual (tres cámaras) y estado propioceptivo del robot para emitir acciones de control de seis dimensiones sobre un brazo `so_follower` del ecosistema LeRobot.

La relevancia de este modelo es doble. Por un lado, demuestra el flujo completo de imitación robótica end-to-end con SmolVLA: grabación de un dataset propio (200 episodios, 45.870 frames a 30 FPS), fine-tuning supervisado durante 12.000 pasos y despliegue en hardware de consumo. Por otro lado, sirve como ejemplo reproducible de cómo adaptar un VLA genérico a una tarea concreta con recursos limitados, algo especialmente útil para laboratorios, cursos de robótica y prototipos de manipulación.

Arquitectónicamente hereda el diseño de SmolVLA (paper arXiv:2506.01844): un modelo compacto de aproximadamente 450 millones de parámetros que procesa observaciones multimodales y genera acciones de forma directa, sin planificación simbólica intermedia. No se trata de un modelo de lenguaje general, sino de una política de control entrenada por imitación, por lo que sus capacidades están acotadas a la tarea y al robot para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), derivada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por observación, no por secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no genera texto libre; la instrucción de tarea es una cadena fija "pick up ducks") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SmolVLA, un VLA compacto presentado en el paper arXiv:2506.01844, diseñado para ejecutarse en hardware de consumo. La política consume tres flujos visuales de 3×256×256 píxeles (cámaras `top_cam`, `front_cam` y `wrist_cam`) más un vector de estado propioceptivo de dimensión 6, y produce un vector de acción de dimensión 6. La arquitectura combina un codificador visual, un componente lingüístico para la instrucción de tarea y un cabezal de acción, todo entrenado de forma conjunta mediante imitación supervisada.

El entrenamiento se realizó sobre el dataset `howest-duck-sorting/duck-ailab-merged`, compuesto por 200 episodios y 45.870 frames grabados a 30 FPS, todos ellos de la tarea "pick up ducks". La configuración reportada incluye 12.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.1. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores; se trata de aprendizaje por imitación puro sobre demostraciones humanas. Tampoco se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la tarea y las métricas de episodios y frames.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un brazo `so_follower` orientadas a la tarea de recoger patos de goma.
- Percepción visual multi-cámara: integra tres vistas simultáneas (superior, frontal y de muñeca) a resolución 256×256.
- Fusión de estado propioceptivo y visión: combina el vector de estado del robot (6 dimensiones) con las imágenes para producir la acción.
- Ejecución de una instrucción de tarea fija: acepta la cadena "pick up ducks" como condicionamiento lingüístico.
- Despliegue en hardware de consumo: el tamaño de 450 M de parámetros permite inferencia en GPUs de gama media y en el propio ordenador que controla el robot.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` del ecosistema.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni generación de texto libre.

## Casos de uso

- Docencia en robótica de manipulación: el modelo sirve como ejemplo completo y reproducible de un pipeline de imitación (grabación, entrenamiento y despliegue) para cursos universitarios, gracias a su licencia Apache 2.0 y a su tamaño contenido.
- Prototipado rápido de tareas de pick-and-place: un laboratorio puede reutilizar la receta de fine-tuning con su propio dataset para adaptar SmolVLA a tareas similares de recogida de objetos.
- Investigación en VLA compactos: permite estudiar el comportamiento de SmolVLA en una tarea concreta y comparar variantes de dataset, número de cámaras o hiperparámetros.
- Demostraciones en ferias y eventos: la política puede ejecutarse en bucle con `--duration` para mostrar manipulación autónoma en un stand.
- Benchmark interno de hardware robótico: al ser una tarea acotada, sirve para medir latencia y fiabilidad de un brazo `so_follower` con tres cámaras en distintas configuraciones.
- Base para experimentos de generalización: permite evaluar hasta qué punto un VLA pequeño entrenado con 200 episodios generaliza a posiciones, iluminaciones o distracciones no vistas durante el entrenamiento.
- Reentrenamiento con datos propios: el comando `lerobot-train` documentado en la model card facilita partir de `smolvla_base` y sustituir el dataset por uno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en precisión completa (fp32) el peso ronda 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, a lo que hay que sumar el coste de los tres flujos visuales de 256×256 y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia; una RTX 3060, RTX 4060 o superior es un punto de partida razonable.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs consumer modernas con 8 GB o más.
- Opciones de despliegue: el flujo oficial es `lerobot-rollout` con `--policy.path=howest-duck-sorting/smolvla-duck-ailab`; también puede integrarse mediante la API de LeRobot. No se documentan opciones con vLLM, llama.cpp ni Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, del número de cámaras y del hardware de control, y no se reportan cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck-ailab | 450 M | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |
| Otras políticas VLA compactas (p. ej. variantes de SmolVLA en el Hub) | variable | no aplica | no disponible | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la referencia más directa es el modelo base `lerobot/smolvla_base`, del que este fine-tuning hereda arquitectura y licencia.

## Limitaciones y advertencias

- Especialización extrema: la política solo está entrenada para la tarea "pick up ducks" y el robot `so_follower`; no funcionará correctamente en otras tareas, brazos o configuraciones de cámara.
- Dependencia del montaje físico: los nombres de cámara (`top_cam`, `front_cam`, `wrist_cam`) y sus posiciones deben coincidir con los del entrenamiento; un cambio de calibración o de encuadre degradará el rendimiento.
- Sin evaluación publicada: no hay tasa de éxito ni resultados en robot real, por lo que su fiabilidad en producción es desconocida.
- Riesgo de sobreajuste al dataset: con solo 200 episodios y una única tarea, la generalización a objetos, posiciones o iluminaciones nuevas es incierta.
- Sin capacidades de lenguaje general: no debe usarse como modelo de texto, razonamiento ni agentes conversacionales.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado por imitación puede reproducir los sesgos de comportamiento presentes en las demostraciones humanas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar las dependencias de LeRobot y del modelo base.
- Idiomas y contexto: no aplica en el sentido habitual; la instrucción de tarea es una cadena fija en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck-ailab
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/duck-ailab-merged
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/duck-ailab-merged
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
