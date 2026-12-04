# Ishaan-codes11/act_pick_place_glass_cup_no_pol_trimmed

## Resumen

`act_pick_place_glass_cup_no_pol_trimmed` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en 2023 que predice fragmentos de acciones (action chunks) en lugar de pasos individuales. El modelo lo ha entrenado el usuario Ishaan-codes11 y se ha publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica real.

La política está especializada en una única tarea: coger un vaso de cristal y colocarlo en una zona roja. Se ha entrenado con 50 episodios de teleoperación (11.973 fotogramas a 30 FPS) sobre un robot `so_follower` con dos cámaras (frontal y de muñeca). Con 51,7 millones de parámetros, es un modelo compacto que cabe holgadamente en cualquier GPU consumer.

Su relevancia es acotada: no es un modelo de propósito general, sino una política de imitación de tarea única, útil como referencia para reproducir el flujo de entrenamiento de ACT con LeRobot o como punto de partida para experimentos de manipulación con el brazo SO-100/SO-101. No hay resultados de evaluación publicados ni métricas de éxito en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación fija por paso) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento, presumiblemente fp32) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras de entrada | `front` y `wrist`, 3×480×640 cada una |
| Entrada de estado | `observation.state`, shape (6,) |
| Salida de acción | `action`, shape (6,) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (encoder tipo ResNet preentrenado en ImageNet) que procesa las dos cámaras, una proyección del estado proprioceptivo del robot (6 dimensiones) y un transformer encoder-decoder que genera un chunk de acciones futuras. La innovación clave del método es predecir varios pasos de acción de golpe, lo que reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución. Además, ACT usa una cabeza de estilo CVAE con una variable latente que modela la variabilidad de las demostraciones humanas.

El entrenamiento se realizó con 30.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-5, semilla 1000, sobre LeRobot 0.6.2. El dataset consta de 50 episodios y 11.973 fotogramas a 30 FPS de una única tarea ("Pick up the glass cup and place it in the red area"). No se documenta aumento de datos, composición del dataset más allá del número de episodios, ni si hubo filtrado de episodios fallidos (el sufijo "no_pol_trimmed" sugiere que se eliminó algún tipo de padding o política previa del dataset original).

## Capacidades

- Manipulación robótica de tarea única: coger un vaso de cristal y depositarlo en una zona roja designada.
- Control de un brazo `so_follower` con 6 grados de libertad a partir de estado proprioceptivo.
- Percepción visual con dos cámaras simultáneas (frontal y de muñeca) a 480×640.
- Generación de chunks de acciones para ejecución suave y reducción de error acumulado.
- Integración con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Reproducción del pipeline de ACT con LeRobot: sirve como ejemplo funcional de política entrenada y publicada, útil para validar la instalación, el flujo de `lerobot-rollout` y la configuración de cámaras antes de entrenar políticas propias.
- Benchmark de referencia para tareas pick-and-place: permite comparar la curva de entrenamiento y el comportamiento de una política ACT con 30.000 pasos y 50 episodios frente a configuraciones alternativas (más episodios, otras arquitecturas como Diffusion Policy o π0).
- Base para fine-tuning en tareas similares: al estar entrenada sobre un `so_follower` con dos cámaras, se puede reentrenar con un dataset propio de manipulación de objetos similares y reutilizar la configuración de entrada/salida.
- Docencia y divulgación en robótica de imitación: el modelo y su dataset asociado permiten ilustrar el ciclo completo teleoperación → dataset → entrenamiento → despliegue en un brazo de bajo coste.
- Pruebas de infraestructura de inferencia robótica: con 51,7 M de parámetros y 0,2 GB de pesos, es adecuado para validar latencias y throughput en GPUs consumer o incluso en CPU antes de escalar a políticas mayores.
- Investigación en robustez visual: al depender de dos cámaras y de una escena concreta, sirve para estudiar cómo afectan cambios de iluminación, posición del objeto o distractores al éxito de una política ACT entrenada con pocos episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas, ni métricas de pérdida de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (51,7 M de parámetros × 4 bytes ≈ 207 MB de pesos, más activaciones de las dos cámaras a 480×640).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU para inferencia a baja frecuencia.
- Opciones de despliegue: `lerobot-rollout` (flujo oficial documentado en la model card), con backend PyTorch sobre CUDA o CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput estimados: no disponibles. La política está pensada para ejecutarse a 30 FPS (frecuencia del dataset), pero no se publican medidas de latencia por paso ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_pick_place_glass_cup_no_pol_trimmed | 51,7 M | ACT (imitación) | Pick-and-place de un vaso | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot Hub | variable (típicamente 50-80 M) | ACT | Tareas específicas por dataset | variable (habitualmente Apache 2.0) | Hugging Face Hub |
| Diffusion Policy (referencia metodológica) | variable | Diffusion | Manipulación diversa | variable | Repositorios de investigación |
| π0 (referencia de política generalista) | varios miles de millones | VLA | Manipulación general | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, tipo y licencia.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para una tarea y un entorno concretos; no generaliza a otros objetos, posiciones o instrucciones.
- Sin evaluación publicada: no hay evidencia de tasa de éxito en robot real, por lo que no se puede recomendar para producción sin validación propia.
- Dependencia de la configuración de cámaras: los nombres `front` y `wrist`, las resoluciones 480×640 y la frecuencia de 30 FPS deben coincidir exactamente con las del entrenamiento; cualquier desviación degrada el comportamiento.
- Dependencia del robot: entrenada para `so_follower`; usarla en otro robot requiere recalibración y probablemente reentrenamiento.
- Dataset pequeño: 50 episodios y 11.973 fotogramas son insuficientes para robustez frente a variaciones de iluminación, fondos, distractores o posiciones iniciales del objeto.
- Riesgo de sobreajuste al entorno de grabación: cambios en la mesa, el color del vaso o la zona roja pueden provocar fallos silenciosos.
- Sin capacidades de lenguaje ni razonamiento: no admite instrucciones en lenguaje natural más allá del texto de tarea fijo usado en el condicionamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar la atribución y citar LeRobot y el paper de ACT.
- Fecha de creación futura en los metadatos (2026-12-04): conviene verificar la integridad del repositorio antes de usarlo en flujos automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/act_pick_place_glass_cup_no_pol_trimmed
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
