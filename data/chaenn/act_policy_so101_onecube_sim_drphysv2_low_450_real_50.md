# Chaenn/act_policy_so101_onecube_sim_drphysv2_low_450_real_50

## Resumen
`Chaenn/act_policy_so101_onecube_sim_drphysv2_low_450_real_50` es una política robótica de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot. Predice bloques de acciones cortos en lugar de pasos individuales, a partir de observaciones de estado articular y dos cámaras.

El modelo está asociado a un dataset de 500 episodios (218 978 fotogramas a 30 FPS) para la tarea "Pick up the red cube and place it inside the black boundary" sobre un robot `so_follower` con cámaras `side` y `wrist`. Tiene 51 668 614 parámetros y un tamaño de repo de 0,2 GB.

Es relevante como ejemplo reproducible de entrenamiento de políticas ACT en simulación con mezcla de datos reales (450 episodios simulados y 50 reales, según el identificador), y como artefacto listo para ejecutar con el CLI `lerobot-rollout`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51 668 614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (política robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que predice secuencias de acciones (action chunks) mediante un transformer con codificador visual y condicionamiento en el estado. La política consume `observation.state` de forma `(6,)` y dos imágenes de `(3, 480, 640)` (`side` y `wrist`), y produce `action` de forma `(6,)`.

El entrenamiento se realizó con LeRobot 0.6.2, 170 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre el dataset `Chaenn/so101_onecube_sim_drphysv2_low_450_real_50` (500 episodios, 218 978 fotogramas, 30 FPS). No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste, ni detalles de composición del dataset más allá de la tarea y los recuentos.

## Capacidades
- Control robótico por imitación: predice acciones de 6 dimensiones para el robot `so_follower`.
- Percepción visual multimodal: procesa simultáneamente las cámaras `side` y `wrist` a 480x640.
- Ejecución de una tarea concreta: "Pick up the red cube and place it inside the black boundary".
- Predicción por chunks: genera bloques de acciones en lugar de un único paso.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso
- Manipulación pick-and-place de un cubo rojo en borde negro: uso directo de la política en un robot `so_follower` calibrado, con cámaras configuradas en los nombres `side` y `wrist`, mediante `lerobot-rollout`.
- Banco de pruebas de simulación a real: comparar el comportamiento de una política entrenada con 450 episodios simulados y 50 reales para estudiar transferencia sim-to-real.
- Recolección y reproducción de trayectorias: usarla como política base (`--strategy.type=base`) para validar el pipeline de inferencia antes de grabar episodios adicionales.
- Evaluación de robustez visual: probar cambios de iluminación, posición del cubo o distracciones sobre las dos cámaras y medir la tasa de éxito.
- Punto de partida para reentrenamiento: servir como checkpoint inicial o referencia para entrenar nuevas políticas ACT con otros datasets mediante `lerobot-train`.
- Integración en documentación y tutoriales de LeRobot: ejemplo reproducible de flujo completo de entrenamiento e inferencia con la versión 0.6.2.
- Automatización de tareas de laboratorio en un único objeto: escenario controlado donde se requiere la precisión de un bucle de control a 30 FPS.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Con 51,7 millones de parámetros, la memoria de pesos es pequeña (aproximadamente 0,2 GB en FP32), pero el coste real depende del procesamiento de dos imágenes de 480x640 y del tamaño de los action chunks.
- GPU recomendadas: no disponible. El CLI de LeRobot permite `--policy.device=cuda`; no se especifican modelos concretos.
- GPU consumer: no disponible de forma explícita. Por el tamaño de parámetros es plausible ejecutarla en GPU consumer, pero no hay datos confirmados.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: en la información proporcionada no se incluyen modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Tarea única: entrenada exclusivamente para "Pick up the red cube and place it inside the black boundary"; no se espera generalización a otras tareas sin reentrenamiento.
- Sin resultados de evaluación: la model card no aporta tasas de éxito, por lo que el rendimiento real es desconocido.
- Dependencia del hardware: requiere el robot `so_follower` y cámaras `side` y `wrist` con resolución y nombres exactos.
- Sensibilidad a condiciones: no se documenta robustez frente a cambios de iluminación, posiciones nuevas o distractores.
- Idiomas: no aplica; no es un modelo de lenguaje y no tiene capacidades multilingües.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los componentes de LeRobot y del dataset asociado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de fallo de la política ante estados fuera de distribución.
- Metadatos incompletos: no se indica cuantización, contexto ni detalles de composición del dataset más allá de los recuentos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphysv2_low_450_real_50
- Dataset: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphysv2_low_450_real_50
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphysv2_low_450_real_50
