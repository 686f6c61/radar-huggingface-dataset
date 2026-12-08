# autorobo/dit_vials_all_v1_t1_run3

## Resumen

`autorobo/dit_vials_all_v1_t1_run3` es una política de robótica basada en Multi-Task Diffusion Transformer (DiT), entrenada con LeRobot y publicada por el usuario autorobo. El modelo implementa el método descrito en el paper 2507.05331, que extiende Diffusion Policy con un transformer de difusión grande y condicionamiento conjunto de texto e imagen para aprendizaje robótico multi-tarea. Está pensado para controlar un brazo robótico SO-101 en una tarea concreta de manipulación: coger un vial y colocarlo en una gradilla.

Con 248.855.302 parámetros reales en safetensors (el paper menciona aproximadamente 450M para la arquitectura completa), el modelo consume dos cámaras RGB de 480x640 (una ego y una externa D455) más un vector de estado de 6 dimensiones, y produce acciones de 6 dimensiones. Es relevante como ejemplo reproducible de imitación visual-motora con condicionamiento textual, empaquetado en el ecosistema LeRobot y con licencia Apache 2.0, lo que facilita su inspección y reentrenamiento.

El repositorio ocupa 12,4 GB y no registra descargas ni likes en el momento de la consulta. No se han publicado resultados de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) multi-tarea con condicionamiento texto + vision; objetivos de difusion y flow-matching |
| Parametros totales | 248.855.302 (safetensors); ~450M segun el paper de la arquitectura |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual en la tarea entrenada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | so101_follower |
| Camaras | ego, external_D455 (3x480x640 cada una) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Libreria | lerobot 0.6.1 |
| Dataset de entrenamiento | autorobo/vials_all_v1 (621 episodios, 387.069 frames, 30 FPS) |
| Tarea entrenada | "Pick up the vial and place it in the rack" |

## Arquitectura y entrenamiento

La política sigue el diseño Multi-Task DiT: un transformer de difusión que modela la distribución de acciones condicionada por observaciones visuales (dos cámaras) y un vector de estado proprioceptivo, además de una instrucción textual de tarea. El método soporta tanto el objetivo de difusión clásico como flow-matching, lo que permite entrenar políticas de alta destreza con un presupuesto de parámetros relativamente contenido (el paper reporta ~450M). La salida es una secuencia de acciones de 6 grados de libertad que se ejecuta en el robot SO-101.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `autorobo/vials_all_v1`, compuesto por 621 episodios y 387.069 frames a 30 FPS de una única tarea de picking de viales. La configuración reportada incluye 90.000 pasos, batch size 64, optimizador Adam, learning rate 2e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni fases de ajuste por refuerzo; se trata de aprendizaje por imitación supervisado sobre demostraciones.

## Capacidades

- Control visomotor de un brazo SO-101 para la tarea "Pick up the vial and place it in the rack".
- Condicionamiento conjunto de texto e imagen: la instrucción de tarea modula la política junto con las observaciones visuales.
- Fusión de dos vistas de cámara (ego y external_D455) con estado proprioceptivo de 6 dimensiones.
- Generación de acciones de 6 dimensiones compatibles con el robot SO-101.
- Soporte de los objetivos de difusión y flow-matching en el marco Multi-Task DiT (según el paper de referencia).
- Integración nativa con el ecosistema LeRobot (rollout, entrenamiento, visualización de dataset).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo general ni modalidades de audio.

## Casos de uso

- Automatización de picking de viales en laboratorio: el modelo ejecuta la secuencia de agarre y colocación en gradilla sobre un SO-101, adecuado para tareas repetitivas de manipulación de muestras.
- Prototipado de políticas de imitación con LeRobot: sirve como referencia funcional para validar el pipeline `lerobot-train` y `lerobot-rollout` antes de escalar a nuevos datasets.
- Reentrenamiento con nuevos datasets: al ser Apache 2.0 y estar empaquetado en LeRobot, puede usarse como inicialización o baseline para tareas de manipulación similares.
- Evaluación de arquitecturas DiT para robótica: útil como caso de estudio de condicionamiento texto+visión con dos cámaras y estado de 6 dimensiones.
- Docencia y reproducción de experimentos: la configuración de entrenamiento está completamente especificada (pasos, batch, LR, semilla), lo que facilita la reproducibilidad.
- Integración en cadenas de montaje con objetos cilíndricos: el modelo aprende a manipular viales, un formato habitual en entornos farmacéuticos y de laboratorio.
- Benchmark interno de políticas: sirve como punto de comparación para nuevas políticas entrenadas sobre el mismo dataset `vials_all_v1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 248,9M parámetros en fp32 el peso ronda 1 GB, y en fp16/bf16 aproximadamente 0,5 GB, más el coste de las activaciones y del proceso de difusión iterativo.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte CUDA suficiente para LeRobot debería poder ejecutar la política, aunque no se documenta el mínimo.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación oficial ni requisitos mínimos publicados.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`) con backend PyTorch/CUDA; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_t1_run3 | 248,9M (safetensors) | 2 camaras 480x640 + estado (6,) | Pick vial en SO-101 | apache-2.0 | Hugging Face |
| Diffusion Policy (baseline del paper) | no disponible | vision + estado | Manipulacion robotica | no disponible | Referencia academica |
| Otras politicas LeRobot multi_task_dit | variable | variable | Multiples tareas | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este modelo concreto.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay tasas de éxito ni validación en robot real documentadas.
- Entrenado para una única tarea ("Pick up the vial and place it in the rack"); no se garantiza generalización a otras tareas u objetos.
- Depende de la configuración exacta de cámaras (`ego` y `external_D455`) y del robot `so101_follower`; cambios de montaje, iluminación o calibración pueden degradar el comportamiento.
- Riesgo de sobreajuste al dataset `vials_all_v1` (621 episodios de una sola tarea).
- No se documentan sesgos, pero al ser una política visomotora puede fallar ante posiciones, colores o fondos no representados en el dataset.
- No hay información sobre cuantización ni despliegue en hardware de bajos recursos.
- Aunque la licencia es Apache 2.0, el uso comercial requiere validación propia: no hay garantías de seguridad en entornos reales con personas.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/dit_vials_all_v1_t1_run3
- Dataset: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper de referencia (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
