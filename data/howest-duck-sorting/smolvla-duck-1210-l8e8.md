# howest-duck-sorting/smolvla-duck-1210-l8e8

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante aprendizaje por imitación. Esta ficha concreta, `howest-duck-sorting/smolvla-duck-1210-l8e8`, es un fine-tune del modelo base `lerobot/smolvla_base` realizado por el usuario `howest-duck-sorting`, especializado en la tarea de recoger patos de goma ("pick up ducks") con un robot de tipo `so_follower` (SO-101).

El modelo consume tres flujos de cámara (superior, frontal y de muñeca) a 256x256 píxeles junto con el estado de las articulaciones (vector de 6 dimensiones) y produce comandos de acción de 6 dimensiones a 30 FPS. Con 322 millones de parámetros, está pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y proyectos de robótica con presupuesto limitado.

Es relevante como ejemplo de fine-tuning de políticas VLA para tareas específicas de manipulación: demuestra el flujo completo de LeRobot, desde la grabación de un dataset de 251 episodios hasta el despliegue del policy en un robot real. No obstante, se trata de un modelo muy especializado, sin resultados de evaluación publicados y con cero descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) compacta, según SmolVLA |
| Parámetros totales | 322.265.056 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo orientado a instrucciones de tarea en inglés, "pick up ducks") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |
| Tipo de robot | so_follower (SO-101) |
| Cámaras de entrada | top_cam, front_cam, wrist_cam (3 x 3x256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Frecuencia de control | 30 FPS |
| Tamaño del repositorio | 10,3 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual con un modelo de lenguaje compacto para generar acciones motoras directamente a partir de observaciones multimodales e instrucciones en lenguaje natural. Esta instancia concreta parte de `lerobot/smolvla_base` y se ha fine-tuneado para la tarea de recogida de patos con un robot SO-101, recibiendo tres vistas de cámara y el estado articular de 6 dimensiones, y emitiendo acciones de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `howest-duck-sorting/so101-duck-1210`, compuesto por 251 episodios y 64.777 fotogramas a 30 FPS, con la instrucción de tarea "pick up ducks". La configuración fue de 12.000 pasos, batch size de 32, optimizador AdamW, learning rate de 1e-4 y semilla 1000. No se especifica en la información disponible si hubo etapas de RLHF, DPO ni detalles sobre la composición del corpus de preentrenamiento del modelo base.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot SO-101 a partir de observaciones visuales y de estado.
- Percepción multimodal: procesa simultáneamente tres cámaras (superior, frontal y de muñeca) a 256x256.
- Condicionamiento por instrucción en lenguaje natural: acepta una descripción de tarea ("pick up ducks") que guía la política.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Ejecución en hardware de consumo: su tamaño de 322M parámetros permite despliegue en GPU asequibles.
- Integración con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train` del ecosistema.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas ni generación de texto libre; es un modelo puramente orientado a acción robótica.

## Casos de uso

- Recogida automatizada de objetos en línea de montaje: el modelo puede ejecutar la tarea "pick up ducks" sobre un robot SO-101, usando las tres cámaras para localizar y agarrar objetos ligeros en posiciones variables dentro del espacio de trabajo.
- Prototipado rápido de políticas VLA en laboratorio: sirve como referencia para equipos que quieran replicar el flujo completo de LeRobot (grabación, entrenamiento, despliegue) antes de invertir en datasets propios.
- Investigación en aprendizaje por imitación: al ser un fine-tune con configuración de entrenamiento documentada (pasos, batch, learning rate, semilla), permite reproducir experimentos y comparar variantes de hiperparámetros.
- Docencia en robótica: su reducido tamaño (322M parámetros) y licencia permisiva lo hacen adecuado para cursos donde los estudiantes entrenan y despliegan políticas en robots de bajo coste como el SO-101.
- Base para fine-tuning en tareas de pick-and-place: partiendo de este checkpoint o del base, se puede adaptar a tareas similares de manipulación con datasets pequeños (cientos de episodios).
- Evaluación de robustez visual: las tres vistas permiten estudiar cómo afectan cambios de iluminación, oclusiones o posiciones de cámara al éxito de la política en entornos controlados.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo, puede ejecutarse en estaciones de trabajo sin aceleradores de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de éxito en robot real, métricas de precisión de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 322M parámetros en precisión completa (fp32) rondaría 1,3 GB solo de pesos, y en fp16/bf16 aproximadamente 0,65 GB, más el coste de los tres flujos de imagen y del codificador visual.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; se recomiendan RTX 3060/4060 o superiores para margen.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas consumer modernas (RTX 20xx en adelante).
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con el backend de inferencia del ecosistema; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS según la configuración del dataset, pero no se publica latencia medida por paso de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck-1210-l8e8 (este) | 322M | VLA fine-tune para SO-101 | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la información | VLA base | no disponible | apache-2.0 (según tag del base) | Hugging Face (LeRobot) |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | Políticas de imitación | no disponible | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para la tarea "pick up ducks" con un robot SO-101 y una configuración de cámaras concreta; no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia del hardware: requiere las tres cámaras con los nombres y disposición exactos (`top_cam`, `front_cam`, `wrist_cam`) y un robot `so_follower`; cambios en la calibración o montaje pueden degradar el comportamiento.
- Dataset pequeño y de un solo operador: 251 episodios y 64.777 fotogramas implican riesgo de sobreajuste a las condiciones de grabación (iluminación, posiciones, fondo).
- Sesgos: no documentados, pero al derivar de demostraciones humanas puede heredar sesgos de los operadores y del entorno de captura.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante observaciones novedosas, con riesgo físico para el robot y el entorno; se recomienda supervisión y límites de seguridad.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base y del dataset.
- Repositorio de gran tamaño (10,3 GB) pese al reducido número de parámetros, lo que puede dificultar la descarga y el versionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck-1210-l8e8
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/so101-duck-1210
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/so101-duck-1210
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
