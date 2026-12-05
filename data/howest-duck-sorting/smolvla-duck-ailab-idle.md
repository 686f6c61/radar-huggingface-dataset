# howest-duck-sorting/smolvla-duck-ailab-idle

## Resumen

SmolVLA Duck AILab Idle es una política visión-lenguaje-acción (VLA) compacta, resultado del ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de manipulación robótica. Lo desarrolla el grupo howest-duck-sorting en el marco del ecosistema LeRobot de Hugging Face, y su cometido es controlar un brazo robótico de tipo `so_follower` (SO-101) para ejecutar la tarea de recoger patos de goma. Con 450 millones de parámetros, está pensado para desplegarse en hardware de consumo, lo que lo sitúa en la franja de los VLA "smol" frente a alternativas como OpenVLA o π0.

El modelo consume tres flujos de cámara (superior, frontal y de muñeca) a 256x256 píxeles más un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones a 30 FPS. Se ha entrenado durante 12.000 pasos con un lote de 32 sobre 218 episodios (51.778 fotogramas) del dataset `duck-ailab-merged-idle-v2`. Es relevante porque demuestra el flujo completo de ajuste fino de un VLA sobre datos de imitación propios y su publicación reproducible en el Hub.

La licencia Apache 2.0 y la integración nativa con LeRobot (comandos `lerobot-rollout` y `lerobot-train`) lo convierten en una referencia práctica para laboratorios que quieran replicar políticas de manipulación de bajo coste. No se han publicado resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, sin ventana de texto explícita) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (la tarea se define por instrucción textual en inglés: "pick up ducks") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura visión-lenguaje-acción compacta que combina un codificador visual que procesa tres cámaras RGB de 256x256, un codificador de instrucción en lenguaje natural y un decodificador que emite acciones continuas de 6 dimensiones. El modelo base `lerobot/smolvla_base` se ha ajustado mediante aprendizaje por imitación sobre el dataset `duck-ailab-merged-idle-v2`, compuesto por 218 episodios y 51.778 fotogramas a 30 FPS, todos ellos asociados a la tarea "pick up ducks".

La configuración de entrenamiento es explícita: 12.000 pasos, lote de 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000, sobre LeRobot 0.7.1. El dataset incluye episodios etiquetados como "idle" (reposo) además de episodios de manipulación, lo que probablemente aporta ejemplos de estado estacionario que estabilizan la política. No se documentan detalles sobre el corpus de preentrenamiento del modelo base ni sobre el uso de RLHF o DPO, que no aplican en este ajuste por imitación.

## Capacidades

- Control robótico de manipulación: genera trayectorias de 6 grados de libertad para un brazo `so_follower`.
- Percepción multimodal: integra tres cámaras simultáneas (superior, frontal, muñeca) con resolución de 256x256.
- Condicionamiento por instrucción en lenguaje natural: acepta una tarea textual ("pick up ducks") que guía la política.
- Ejecución en tiempo real a 30 FPS, sincronizada con la frecuencia de captura del dataset.
- Aprendizaje por imitación: reproduce comportamientos demostrados sin necesidad de recompensas explícitas.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reajuste.
- No soporta tool calling, agentes multi-paso ni razonamiento textual general; es una política de control, no un LLM conversacional.
- Capacidades multilingües: no aplicables; la instrucción de tarea es en inglés.

## Casos de uso

- Clasificación y recogida de objetos en laboratorio: el modelo ejecuta la tarea "pick up ducks" sobre un brazo SO-101, sirviendo como banco de pruebas para evaluar políticas VLA en entornos controlados.
- Replicación de experimentos de imitación: al estar publicado con dataset y configuración de entrenamiento, permite reproducir el ajuste fino paso a paso y comparar variantes.
- Punto de partida para ajuste fino con datos propios: usando `lerobot-train` desde `lerobot/smolvla_base` o desde este checkpoint, un equipo puede adaptar la política a nuevas tareas de manipulación con pocos episodios.
- Docencia en robótica de bajo coste: el tamaño de 450 M parámetros y la licencia Apache 2.0 lo hacen apto para cursos universitarios con hardware asequible.
- Evaluación de robustez ante estados de reposo: los episodios "idle" del dataset permiten estudiar cómo se comporta la política cuando no hay objeto que recoger.
- Integración en pipelines de investigación con LeRobot: sirve como política de referencia en comparativas de VLA compactos frente a modelos mayores.
- Prototipado de automatización de picking en cadenas de montaje simples: con las debidas salvaguardas, puede probarse en tareas de recogida repetitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-4 GB en precisión completa (fp32) para 450 M parámetros; menos de 2 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas de escritorio.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), con soporte de LeRobot 0.7.1; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles de forma explícita; el modelo opera a 30 FPS según la frecuencia del dataset, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-duck-ailab-idle | 450 M | no aplica | Manipulación robótica (pick up ducks) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no aplica | VLA generalista base | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en la información | no aplica | VLA generalista | no disponible en la información | no disponible en la información |
| π0 | no disponible en la información | no aplica | VLA generalista | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a la existencia y naturaleza de cada uno.

## Limitaciones y advertencias

- No se han publicado evaluaciones reales de éxito en robot; la propia model card indica que no hay resultados.
- La política está entrenada para una única tarea ("pick up ducks") y un único tipo de robot (`so_follower`); su generalización a otras tareas u objetos no está demostrada.
- Depende de la configuración exacta de cámaras (tres flujos, 256x256) y del vector de estado de 6 dimensiones; cambios en el montaje invalidan la política.
- Los episodios "idle" del dataset pueden inducir comportamiento pasivo en situaciones ambiguas.
- Riesgo de alucinación en el sentido de acciones no demostradas: al ser imitación pura, puede producir trayectorias fuera de distribución ante objetos o iluminaciones no vistas.
- Sesgos conocidos: no documentados; el dataset es pequeño (218 episodios) y de un único entorno.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad en un robot real recae en el integrador.
- El repositorio ocupa 15,8 GB, lo que incluye checkpoints y posiblemente artefactos de entrenamiento; conviene revisar antes de descargar.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código o conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howest-duck-sorting/smolvla-duck-ailab-idle
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/howest-duck-sorting/duck-ailab-merged-idle-v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=howest-duck-sorting/duck-ailab-merged-idle-v2
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
