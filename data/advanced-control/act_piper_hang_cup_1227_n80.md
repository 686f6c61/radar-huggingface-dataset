# advanced-control/act_piper_hang_cup_1227_n80

## Resumen
`advanced-control/act_piper_hang_cup_1227_n80` es una política robótica de imitación entrenada con el método ACT (Action Chunking with Transformers) y publicada en el Hub mediante la librería LeRobot. El modelo pertenece al usuario `advanced-control` y está pensado para controlar un robot tipo Piper en una tarea concreta de manipulación (recoger un vaso, según la nomenclatura `hang_cup`), a partir de observaciones de estado articular e imágenes de tres cámaras.

La arquitectura es una red transformer con codificador visual que predice bloques de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de imitación. El checkpoint ocupa unos 0,2 GB y contiene 51.670.663 parámetros, un tamaño manejable para inferencia en GPU de consumo. El entrenamiento se hizo sobre un dataset de 80 episodios y 39.562 fotogramas a 15 FPS, con 100.000 pasos de optimización, batch 8 y AdamW con learning rate 1e-5.

Su relevancia es práctica: es un ejemplo reproducible de política ACT lista para desplegar con LeRobot sobre hardware real, con licencia Apache 2.0 y pesos en safetensors, lo que permite inspeccionarla, reentrenarla o adaptarla a otras tareas de manipulación con relativamente pocos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador visual y decodificación de chunks de acción (método ACT, Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; consume observaciones de estado y tres imágenes por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) a partir de observaciones, en lugar de un único paso por inferencia. La entrada del modelo combina `observation.state` con forma `(7,)` y tres imágenes RGB de `(3, 360, 640)` procedentes de las cámaras `camera_hand`, `camera_chest` y `camera_top`; la salida es `action` con forma `(7,)`. Esto implica una política de 7 grados de libertad que integra percepción visual multi-vista y estado proprioceptivo en cada paso de control.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_1227_n80`: 80 episodios, 39.562 fotogramas a 15 FPS, con la etiqueta de tarea genérica `"task"`. La configuración registrada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composición adicional del dataset, aumento de datos, RLHF ni DPO; se trata de aprendizaje supervisado por imitación sobre demostraciones de teleoperación.

## Capacidades
- Generación de acciones robóticas de 7 dimensiones a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara sincronizada: mano, pecho y vista superior, a resolución 360x640 por cámara.
- Predicción por chunks de acción, lo que reduce el error de acumulación típico de políticas paso a paso.
- Ejecución de una tarea de manipulación concreta: la nomenclatura del repo apunta a colgar o sujetar un vaso (`hang_cup`) con un robot Piper.
- Compatible con el flujo de despliegue `lerobot-rollout` para ejecución en robot real.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso
- Automatización de una celda de manipulación con robot Piper: la política puede ejecutarse con `lerobot-rollout` para reproducir la tarea de manipulación del vaso, dado que fue entrenada sobre 80 episodios teleoperados de esa misma tarea.
- Punto de partida para reentrenamiento con datos propios: al ser una política ACT estándar de LeRobot, puede usarse como referencia de configuración (`--policy.type=act`) y ajustarse con un dataset pequeño en tareas de pick-and-place similares.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible con configuración documentada (100.000 pasos, batch 8, AdamW, lr 1e-5) para comparar variantes de ACT y de aumento de datos.
- Evaluación de percepción multi-vista en robótica: el modelo consume tres vistas a la vez, por lo que es útil para estudiar cuánto aporta cada cámara en tareas de precisión como sujetar un objeto cilíndrico.
- Despliegue en hardware de bajo presupuesto: con 51,7 M de parámetros y 0,2 GB de repo, cabe en GPU de consumo para inferencia en tiempo real a 15 FPS de frecuencia de datos.
- Prototipado de pipelines de datos robóticos: el repo enlaza directamente al dataset y a la herramienta de visualización de LeRobot, lo que facilita inspeccionar episodios y validar la calidad de las demostraciones antes de reentrenar.
- Docencia y demos de robótica: ejemplo completo y autocontenido de extremo a extremo (dataset, configuración, política y comandos de ejecución) para cursos de aprendizaje automático aplicado a robots.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han aportado resultados de evaluación en robot real (tabla de tareas, ensayos y tasa de éxito vacía).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y tres imágenes de 360x640, la política es ligera y cabe holgadamente en GPU de consumo, aunque la cifra exacta depende de la implementación de LeRobot y del backend.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 8 GB de VRAM es suficiente en la práctica, y el entrenamiento original se asocia a `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4070, RTX 4090 y similares), si bien no hay medición publicada.
- Opciones de despliegue: `lerobot-rollout` para ejecución en robot real y `lerobot-train` para reentrenamiento, ambos parte de LeRobot 0.6.1. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El dataset de entrenamiento se grabó a 15 FPS, lo que da una referencia de la frecuencia de control esperada, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_hang_cup_1227_n80` | 51,67 M | 3 imágenes 360x640 + estado (7,) por paso | No disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT de LeRobot en el Hub | Variable, típicamente decenas de millones | Depende de la tarea y las cámaras | No disponible de forma agregada | Apache 2.0 en la mayoría | Hugging Face (LeRobot) |
| Políticas de imitación alternativas (p. ej., Diffusion Policy) | No disponible para esta comparación | Depende de la tarea | No disponible para esta comparación | Variable | Hugging Face / repos de investigación |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría, porque el autor no ha publicado evaluación en robot real.

## Limitaciones y advertencias
- No hay evaluación publicada en robot real: se desconoce la tasa de éxito de la tarea `hang_cup` y su robustez ante cambios de posición, iluminación o distractores.
- La etiqueta de tarea en el dataset es genérica (`"task"`), lo que dificulta identificar con precisión la instrucción exacta usada durante el entrenamiento.
- Sesgos y generalización: al entrenarse con 80 episodios de un único robot y montaje de cámaras, la política probablemente no generalice a otro robot del mismo tipo, a otras posiciones de cámara ni a objetos distintos sin reentrenamiento.
- Dependencia fuerte del hardware: las claves de observación (`camera_hand`, `camera_chest`, `camera_top`) y el estado de 7 dimensiones deben coincidir exactamente con el montaje usado en el entrenamiento.
- Riesgo de acumulación de error y comportamiento fuera de distribución si el objeto no aparece en la configuración esperada; no hay mecanismo de detección de fallo documentado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre el comportamiento en entornos reales ni sobre seguridad física del robot.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su única salida es un vector de acción de 7 componentes.
- Cualquier despliegue en producción debe incluir límites de par, paradas de emergencia y supervisión humana, dado que no se han documentado pruebas de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_1227_n80
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_hang_cup_1227_n80
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_1227_n80
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
