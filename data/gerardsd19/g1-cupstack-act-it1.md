# GerardSD19/g1-cupstack-act-it1

## Resumen

`GerardSD19/g1-cupstack-act-it1` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en el Hub de Hugging Face por el usuario GerardSD19 y entrenada con la librería LeRobot de Hugging Face. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica descrita en el artículo arXiv 2304.13705 que mejora la estabilidad y la tasa de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación.

La nomenclatura del repositorio sugiere que la política está especializada en la tarea de apilar tazas ("cupstack") sobre un robot de la familia G1 (posiblemente Unitree G1), entrenada sobre el dataset `GerardSD19/g1-cupstack-it1`. El checkpoint ocupa 0,2 GB y contiene 51.673.736 parámetros, un tamaño coherente con una política ACT de visión y lenguaje de acción. Se publica bajo licencia Apache 2.0 y con el pipeline `robotics` de LeRobot.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluar políticas de imitación en robótica. Resulta útil para desarrolladores que quieran reproducir el flujo de entrenamiento e inferencia de LeRobot o adaptar la política a tareas similares de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador transformer |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (habitualmente ResNet) con un transformer que genera "chunks" de acciones futuras en lugar de una única acción por paso. Esta predicción por bloques reduce el error de acumulación y mejora la suavidad de las trayectorias en tareas de manipulación. El modelo se entrena con datos de teleoperación, en este caso el dataset `GerardSD19/g1-cupstack-it1`, mediante el pipeline `lerobot-train` con `--policy.type=act`.

No se documentan en la información disponible el número de tokens o episodios de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de regularización o aumento de datos específicas. Tampoco se indica si el entrenamiento se realizó desde cero o por ajuste fino de otro checkpoint ACT. La model card únicamente remite a la guía de entrenamiento de LeRobot y a los comandos de entrenamiento e inferencia.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (action chunks) para completar la tarea de apilado de tazas sobre el robot G1.
- Entrada multimodal: procesa observaciones visuales (cámaras) y estado del robot, según el pipeline estándar de ACT en LeRobot.
- Inferencia reproducible: se ejecuta con `lerobot-record` usando `--policy.path` apuntando al checkpoint.
- Integración con el ecosistema LeRobot: compatible con los scripts de entrenamiento, evaluación y grabación de episodios.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión general, audio) más allá del codificador visual propio de ACT.

## Casos de uso

- Reproducción de experimentos de imitación robótica: cargar el checkpoint con `lerobot-record` y evaluar la tasa de éxito en la tarea cupstack sobre el robot G1, sirviendo como línea base para comparar variantes de ACT.
- Ajuste fino para tareas de apilado similares: reutilizar los pesos como inicialización y entrenar con un dataset propio de manipulación de objetos, reduciendo el coste frente a entrenar desde cero.
- Benchmarking de políticas en LeRobot: usar el modelo como referencia en comparativas de políticas (ACT, Diffusion Policy, etc.) dentro del mismo pipeline de evaluación.
- Validación de pipelines de datos de teleoperación: comprobar que el formato del dataset `g1-cupstack-it1` y las observaciones de cámara son correctos antes de escalar a datasets mayores.
- Docencia e investigación en aprendizaje por imitación: ejemplo reproducible y ligero (0,2 GB) para explicar action chunking y evaluación de políticas en robótica.
- Integración en simuladores o gemelos digitales: desplegar la política en un entorno simulado compatible con LeRobot para pruebas de robustez antes de transferir al robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB en disco), la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB en FP32, aproximadamente 1 GB en FP16), aunque el consumo real depende de las cámaras y del bucle de control.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060 o superior permite entrenamiento e inferencia cómodos. Para entrenamiento con datasets grandes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte de dispositivo CUDA o CPU mediante `--policy.device`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GerardSD19/g1-cupstack-act-it1 | 51,7 M | no aplica (política de control) | no disponible | apache-2.0 | Hugging Face Hub |
| ACT original (arXiv 2304.13705) | no disponible | no aplica | tasas de éxito publicadas en el paper, no comparables directamente | no disponible | paper y código de referencia |
| Diffusion Policy (alternativa en LeRobot) | no disponible | no aplica | no disponible en esta ficha | no disponible | LeRobot |
| Otras políticas LeRobot (p. ej. TDMPC, VQ-BeT) | no disponible | no aplica | no disponible en esta ficha | no disponible | LeRobot |

No se dispone de datos suficientes para una comparativa numérica rigurosa; la tabla recoge únicamente la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para la tarea cupstack sobre el robot G1; su generalización a otros objetos, robots o entornos no está documentada.
- Dependencia del dataset: el rendimiento depende de la calidad y cantidad de datos de teleoperación de `GerardSD19/g1-cupstack-it1`, cuyos detalles no se publican.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de aprendizaje que permitan estimar su fiabilidad en producción.
- Riesgo de sobreajuste al entorno de entrenamiento: cambios en iluminación, posición de cámara o fondo pueden degradar el comportamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- No apto para tareas de lenguaje, razonamiento o agentes: es una política de control robótico.

## Enlaces

- Hugging Face: https://huggingface.co/GerardSD19/g1-cupstack-act-it1
- Dataset asociado: https://huggingface.co/datasets/GerardSD19/g1-cupstack-it1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
