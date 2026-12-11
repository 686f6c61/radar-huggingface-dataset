# Ishaan-codes11/smolvla_combo11_rgb_only

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, presentado en el artículo arXiv:2506.01844. La variante aquí documentada, `Ishaan-codes11/smolvla_combo11_rgb_only`, es un ajuste fino de `lerobot/smolvla_base` orientado a una tarea concreta de manipulación robótica: coger un vaso de cristal y colocarlo en una zona roja. El modelo consume observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB) y produce acciones de 6 dimensiones para un robot tipo `so_follower`.

El interés de SmolVLA radica en su eficiencia: con aproximadamente 450 millones de parámetros, está diseñado para ejecutarse en hardware de consumo, algo poco habitual en modelos VLA. Este ajuste concreto emplea un conjunto de datos de 50 episodios y 14.235 fotogramas a 30 FPS, entrenado durante 30.000 pasos con un tamaño de lote de 8 y tasa de aprendizaje de 1e-4.

Se trata de una política de imitación específica de tarea, no de un modelo generalista: su utilidad está acotada al escenario y la morfología del robot con los que fue entrenada, y no se han publicado resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, según SmolVLA (arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se define en inglés: "Pick up the glass cup and place it in the red area.") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, siguiendo el diseño descrito en el artículo arXiv:2506.01844. La política recibe como entrada el estado del robot (`observation.state`, vector de 6 dimensiones) y dos flujos de imagen RGB de 480x640 píxeles procedentes de las cámaras `front` y `wrist`, y emite un vector de acción de 6 dimensiones. El modelo parte de los pesos preentrenados de `lerobot/smolvla_base` y se ajusta mediante aprendizaje por imitación supervisado.

El ajuste fino se realizó sobre el conjunto de datos `Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210`, compuesto por 50 episodios y 14.235 fotogramas grabados a 30 FPS para la tarea de recoger un vaso de cristal y depositarlo en una zona roja. La configuración de entrenamiento fue de 30.000 pasos, tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, usando LeRobot 0.6.2. No se dispone de información sobre composición del dataset más allá de los episodios indicados, ni sobre uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y propioceptivas.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB (frontal y de muñeca) a 480x640.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante el texto "Pick up the glass cup and place it in the red area.".
- Ejecución de políticas de imitación en tiempo real a 30 FPS, coherente con la frecuencia de grabación del dataset.
- Ajuste fino adicional: al derivar de `lerobot/smolvla_base`, puede reentrenarse con nuevos datasets mediante `lerobot-train`.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión general (más allá de la percepción visual para control).

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un vaso y depositarlo en una zona marcada, adecuado para prototipos de manipulación con el robot `so_follower` y dos cámaras.
- Validación de pipelines de imitación con LeRobot: sirve como referencia para comprobar el flujo completo de grabación, entrenamiento y despliegue (`lerobot-rollout`) en un caso concreto y reproducible.
- Investigación en VLA de bajo coste: al tener 450 M de parámetros y licencia Apache 2.0, permite experimentar con modelos de acción compactos en hardware de consumo.
- Base para ajuste fino en tareas similares: puede reentrenarse con nuevos datasets de manipulación usando `lerobot-train` y `lerobot/smolvla_base` como punto de partida.
- Demostraciones educativas de aprendizaje por imitación: útil para mostrar el ciclo completo de captura de datos, entrenamiento y ejecución en robótica.
- Pruebas de robustez visual: al depender de dos cámaras RGB, permite evaluar cómo afectan cambios de iluminación, posición de objetos o distracciones a una política específica.
- Benchmark interno de despliegue en robot real: con `--strategy.type=base` y `--duration`, se puede medir latencia y comportamiento en ejecución continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (repo de 1,2 GB), la inferencia en precisión nativa requiere del orden de 1-2 GB, aunque no se confirma en la documentación.
- GPU recomendadas: no especificadas; SmolVLA se describe como desplegable en hardware de consumo.
- ¿Cabe en GPU de consumo? El diseño compacto de SmolVLA sugiere que sí, pero no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles; la política opera a 30 FPS según la frecuencia del dataset, pero no se confirma el rendimiento real en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_combo11_rgb_only (este) | 450 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Otros VLA compactos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Política específica de tarea: entrenada únicamente para "Pick up the glass cup and place it in the red area."; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la morfología: diseñada para el robot `so_follower` con cámaras `front` y `wrist`; otros robots o configuraciones de cámara pueden no funcionar.
- Dataset reducido: 50 episodios y 14.235 fotogramas, lo que limita la robustez ante variaciones de iluminación, posiciones u objetos.
- Sin evaluación publicada: no hay tasas de éxito ni métricas de rendimiento que respalden su fiabilidad en producción.
- Sesgos: no documentados; al derivar de un dataset concreto, puede heredar sesgos de las condiciones de grabación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es ejecutar acciones incorrectas ante observaciones fuera de distribución.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Repositorio sin descargas ni likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/smolvla_combo11_rgb_only
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_no_pol_20261210
