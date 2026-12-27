# Chaenn/act_policy_so101_onecube_sim_drphysv2_mid_450_real_50

## Resumen

Policy de robótica basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.2 por el usuario Chaenn. Está especializada en una única tarea de manipulación: coger un cubo rojo y colocarlo dentro de un límite negro, usando el brazo robótico `so_follower` (correspondiente a la plataforma SO-101) con dos cámaras (`side` y `wrist`).

El modelo consume el estado articular (vector de 6 dimensiones) y dos imágenes RGB de 480x640 para predecir un vector de acción de 6 dimensiones. Fue entrenado sobre 500 episodios (218.978 frames a 30 FPS) que combinan datos de simulación con dominio randomsizado y 50 episodios reales, según sugiere el identificador del dataset.

Es relevante como ejemplo de flujo end-to-end de imitation learning con LeRobot: un checkpoint pequeño (51,7 M de parámetros, repo de 0,2 GB) desplegable con `lerobot-rollout`, licenciado Apache 2.0 y publicado sin resultados de evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (policy de robótica con ventana fija de observaciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone transformer con un encoder visual y un decoder de acciones que predice fragmentos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de compounding típico de las policies paso a paso. El modelo toma dos vistas (`observation.images.side` y `observation.images.wrist`, ambas 3x480x640) y el estado del robot `observation.state` (6), y produce `action` (6). El backbone concreto (ResNet, ViT u otra variante) y el tamaño del chunk no se detallan en la model card.

El entrenamiento se realizó con LeRobot 0.6.2 durante 170.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-5 (seed 1000). El dataset `Chaenn/so101_onecube_sim_drphysv2_mid_450_real_50` contiene 500 episodios y 218.978 frames a 30 FPS; el nombre indica 450 episodios de simulación con randomización de dominio física (`sim_drphysv2_mid`) y 50 reales, aunque la model card no desglosa esa composición explícitamente. No se especifica número de tokens, RLHF ni DPO (no aplica a imitation learning).

## Capacidades

- Generación de acciones articulares de 6 grados de libertad para el brazo `so_follower`.
- Percepción visual a partir de dos cámaras RGB (vista lateral y de muñeca).
- Ejecución de una tarea específica: "Pick up the red cube and place it inside the black boundary".
- Política de imitación entrenada offline (offline imitation learning); no aprende por refuerzo ni por interacción online.
- No soporta tool calling, function calling, agentes, ni capacidades multilingües.
- No soporta input adicional de texto o instrucciones naturales más allá del campo `task` que identifica la tarea.

## Casos de uso

- Investigación en imitation learning: servir como checkpoint base para comparar métodos ACT frente a otras policies (Diffusion Policy, π0, etc.) en la plataforma SO-101.
- Reproducción de experimentos de sim-to-real: el sufijo `sim...real_50` indica entrenamiento mixto (450 simulados + 50 reales), útil para estudiar transferencia de simulación a robot real con pocos datos reales.
- Benchmark interno de manipulación pick-and-place: evaluar tasas de éxito del pipeline `lerobot-rollout` en tareas de picking con el brazo SO-101.
- Prototipado educativo: modelo pequeño (51,7 M de parámetros, repo de 0,2 GB) apto para enseñar el flujo completo de entrenamiento y despliegue con LeRobot.
- Pruebas de calibración de cámaras y sensores: validar el setup de `so_follower` con dos cámaras resolviendo una tarea determinista.
- Generación de datos sintéticos a partir de la policy en simulación para alimentar modelos mayores (rollouts como datos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, trials ni comparativas con otras policies.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el modelo ocupa ~207 MB, y en fp16 ~103 MB, por lo que en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060 o superior) es suficiente; no requiere A100 ni H100.
- En consumer GPU: sí, cabe holgadamente incluso en GPUs de gama baja o en CPU para inferencia a baja frecuencia (no confirmado oficialmente).
- Opciones de despliegue: `lerobot-rollout` (flujo principal documentado), integración con el stack de LeRobot en PyTorch.
- Latencia y throughput estimados: no disponibles. El rate del dataset es 30 FPS, aunque la latencia real de la policy no está medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACT (esta policy, SO-101) | 51,7 M | ventana de observaciones (no aplica contexto de texto) | apache-2.0 | Hugging Face (Chaenn/...) |
| Diffusion Policy (referencia) | no disponible | no disponible | MIT (según repo original) | Papers + código disponible |
| π0 (Physical Intelligence) | no disponible en la búsqueda | no disponible | no disponible | open weights parciales |
| Otras policies LeRobot (p. ej. SmolVLA) | no disponible | no disponible | no disponible | Hugging Face |

Las comparativas oficiales entre ACT, Diffusion Policy y otras policies de LeRobot no incluyen datos concretos para esta instancia específica; el lector debe consultar la guía de LeRobot para benchmarks por método. No disponible.

## Limitaciones y advertencias

- Sobreajuste a una única tarea: solo entrena el pick-and-place del cubo rojo en un entorno y setup concretos. No generaliza a otras tareas sin reentrenamiento.
- Dependencia del setup hardware y de las cámaras: los nombres de cámara y las calibraciones deben coincidir con las del entrenamiento (`side`, `wrist`, 480x640); cambios de calibración o de robot requieren revalidación.
- Sin evaluación en robot real: la model card no reporta tasas de éxito; se desconoce la fiabilidad real de la policy.
- Riesgo de error por compounding visual: como toda policy de imitación, la ejecución repetida o entornos con iluminación, posiciones de objeto o distractores fuera de la distribución puede degradar el rendimiento.
- Licencia Apache 2.0: uso comercial permitido con las condiciones estándar (atribución y avisos), sin restricción específica conocida.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; no produce lenguaje.
- No incluye mecanismos de seguridad física (parada de emergencia, detección de colisiones); el operador debe garantizarlos externamente.
- Número reducido de descargas (0) y sin likes: modelo sin comunidad ni validación externa; úsese con precaución en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphysv2_mid_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphysv2_mid_450_real_50
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphysv2_mid_450_real_50
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia / rollout: https://huggingface.co/docs/lerobot/main/en/inference
