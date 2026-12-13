# ilab2021136/task3_act_augshift

## Resumen

`ilab2021136/task3_act_augshift` es una política de aprendizaje por imitación entrenada con el método Action Chunking with Transformers (ACT) y publicada mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política robótica visomotora que consume el estado articular de un robot y dos flujos de imagen (cámara cenital y cámara de muñeca) y emite comandos de acción de 6 dimensiones. El autor es el usuario `ilab2021136` y el modelo se distribuye con licencia Apache 2.0.

El modelo resuelve una tarea concreta de manipulación: "Move all cubes from the basket to the paper" (mover todos los cubos de la cesta al papel). Se entrenó sobre un dataset propio de 50 episodios teleoperados, 54.682 fotogramas a 30 FPS, recogidos con un robot `so_follower` (la variante follower del SO-100/SO-101 de LeRobot). Con 51.668.614 parámetros y un repositorio de 0,2 GB, es un modelo compacto que cabe sin problema en GPUs de consumo.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de imitación robótica (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`) y como punto de partida para quien quiera replicar la tarea o adaptar el flujo a su propio robot. No hay resultados de evaluación publicados, por lo que su rendimiento real en el robot no está cuantificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer condicionado por observaciones, con encoder visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; usa ventana de observaciones por chunk) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas; la instrucción de tarea es una cadena fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones futuras en lugar de un único paso, lo que reduce el error de acumulación y estabiliza el control. La arquitectura combina un backbone visual (procesa las imágenes `top` y `wrist` de 3×480×640) con un transformer que atiende conjuntamente a las representaciones visuales y al estado articular de 6 dimensiones, y un decodificador que emite un chunk de acciones de 6 dimensiones. El modelo sigue el paper arXiv:2304.13705 (Zhao et al., 2023) y la implementación de referencia de LeRobot.

El entrenamiento se realizó con LeRobot 0.6.0 durante 150.000 pasos, batch de 16, optimizador AdamW, learning rate 2e-5 y semilla 1000. El dataset contiene 50 episodios y 54.682 fotogramas a 30 FPS de la tarea de trasvase de cubos. No se documenta en la información disponible el uso de RLHF/DPO (no aplica a este tipo de política), ni la composición exacta del dataset más allá de la tarea y el robot. El sufijo "augshift" del nombre sugiere aumento de datos con desplazamientos, pero no se detalla en la model card.

## Capacidades

- Control robótico visomotor: genera comandos de acción de 6 dimensiones a partir de estado articular y dos cámaras.
- Predicción por chunks de acción: emite secuencias cortas de acciones, lo que mejora la suavidad y reduce el error acumulado.
- Percepción visual multi-cámara: integra vista cenital y de muñeca para localizar objetos y guiar la pinza.
- Ejecución de una tarea de manipulación concreta: trasladar cubos de una cesta a un papel.
- Despliegue directo con `lerobot-rollout` sobre el robot `so_follower`.
- No soporta tool calling, agentes multi-paso ni razonamiento simbólico: es una política de imitación, no un modelo de propósito general.
- Sin capacidades multilingües, de código, matemáticas, visión general, audio ni modo de razonamiento.

## Casos de uso

- Replicación de la tarea de pick-and-place: usar el modelo como referencia para reproducir el flujo completo de LeRobot (grabación, entrenamiento, despliegue) en un robot SO-100/SO-101 follower con dos cámaras.
- Base para fine-tuning en tareas similares: partir de estos pesos y reentrenar con un dataset propio de manipulación de objetos pequeños para acelerar la convergencia frente a entrenar desde cero.
- Docencia y divulgación de imitación robótica: ejemplo compacto (0,2 GB, 51,7 M de parámetros) para explicar ACT, chunks de acción y el pipeline de LeRobot en cursos o talleres.
- Pruebas de integración de hardware: validar la calibración de cámaras y del robot `so_follower` ejecutando la política con `lerobot-rollout` y comparando el comportamiento esperado.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia de una política ACT en distintas GPUs para dimensionar despliegues de robótica de bajo coste.
- Generación de datos sintéticos o aumento: usar las trayectorias generadas como punto de partida para estudiar variantes de aumento (el nombre "augshift" apunta a ello) y su efecto en la robustez.
- Prototipado de automatización de laboratorio: adaptar la tarea de trasvase de cubos a un escenario real de clasificación de piezas pequeñas en un banco de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en FP32 los pesos ocupan aproximadamente 0,2 GB, y el cuello de botella es el procesamiento de dos imágenes de 480×640 por paso. Una GPU con 4-8 GB es suficiente en la práctica.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; RTX 3060/4060 o superiores son más que suficientes. A100/H100 no aportan ventaja relevante para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en iGPU con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) es la vía documentada; la inferencia se ejecuta en PyTorch con `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La política opera a 30 FPS según el dataset, pero no se confirma que la inferencia alcance ese ritmo en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observaciones | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilab2021136/task3_act_augshift` (ACT) | 51,7 M | Estado 6D + 2 cámaras 480×640 | Sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| ACT de referencia (LeRobot, paper 2304.13705) | ~50 M (configuración típica) | Estado + cámaras | Tasas de éxito reportadas en el paper para tareas de manipulación | MIT/Apache según implementación | Repositorio LeRobot |
| Diffusion Policy (Chi et al., 2023) | variable, típicamente 10-100 M | Estado + cámaras | Competitivo en manipulación; a menudo superior en tareas multimodales | MIT (implementación de referencia) | Repositorios públicos |
| VQ-BeT / otras políticas de imitación | variable | Estado + cámaras | Depende de la tarea | variable | Repositorios públicos |

La comparación cuantitativa no está disponible: no hay métricas de éxito de este checkpoint frente a alternativas en la misma tarea. La comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay evidencia cuantitativa de tasa de éxito en robot real; no debe asumirse que funciona fuera del entorno de entrenamiento.
- Especialización extrema: solo ejecuta la tarea "Move all cubes from the basket to the paper" con el robot `so_follower` y la configuración de cámaras `top` y `wrist`; no generaliza a otras tareas ni robots sin reentrenamiento.
- Dependencia de calibración: cambios en la posición de las cámaras, la iluminación, el fondo o la posición inicial de los objetos pueden degradar el comportamiento.
- Sesgos de datos: al entrenarse con 50 episodios teleoperados por una persona, hereda los sesgos de esa demostración (posiciones, velocidades, estrategias de agarre) y puede fallar ante distribuciones no vistas.
- Riesgo de alucinación en sentido robótico: puede generar acciones plausibles pero incorrectas (colisiones, agarres fallidos) sin señal de confianza; requiere supervisión y parada de seguridad.
- Sin capacidades de lenguaje ni de razonamiento: no interpreta instrucciones variables; la tarea es una cadena fija.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar la licencia del paper y de LeRobot subyacentes.
- Repositorio de 0,2 GB y 0 descargas: modelo de nicho, sin comunidad ni soporte; cualquier problema debe resolverse contra la documentación de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_augshift
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
