# lucazanett/act_wiping_policy_adaptive_01_no_force_c50_v07

## Resumen

`act_wiping_policy_adaptive_01_no_force_c50_v07` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario `lucazanett` en Hugging Face Hub. El modelo no es un modelo de lenguaje: es un policy de control robótico que, a partir de observaciones (estado articular de 12 dimensiones y dos cámaras RGB de 480x640), predice fragmentos de acción de 11 dimensiones para ejecutar la tarea "Wipe the white board clean." sobre un robot `hrii_panda`.

La relevancia de este tipo de modelos reside en el paradigma de aprendizaje por imitación: ACT predice chunks de acción en lugar de pasos individuales, lo que reduce el error acumulado y permite tasas de éxito altas con datasets de teleoperación relativamente pequeños. En este caso, el entrenamiento se realizó con 101 episodios y 157.375 frames a 50 FPS mediante LeRobot 0.7.0, con 400.000 pasos de entrenamiento.

El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.628.683 parámetros totales. Es un modelo de nicho, orientado a la reproducción de una tarea concreta de limpieza de pizarra, sin benchmarks ni evaluación publicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.628.683 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como salida) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de acciones individuales. La arquitectura combina un codificador visual para las dos cámaras (`behind_rgb` y `wrist_rgb`, 3x480x640 cada una) con un transformer que fusiona las observaciones visuales y el estado articular (`observation.state`, vector de 12 dimensiones) para generar un chunk de acciones de 11 dimensiones. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `lucazanett/wiping_policy_adaptive_01_no_force`: 101 episodios, 157.375 frames, 50 FPS, tarea única "Wipe the white board clean.". Configuración: 400.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta si hubo aumento de datos, regularización temporal o técnicas de decodificación especulativa; la model card no aporta detalles adicionales sobre la composición del dataset ni sobre innovaciones técnicas más allá del propio método ACT.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 11 dimensiones a partir de estado articular y dos vistas RGB.
- Predicción de chunks de acción, lo que reduce la frecuencia de replanificación y el error acumulado.
- Procesamiento visual con dos cámaras simultáneas (vista trasera y vista de muñeca).
- Ejecución de una tarea concreta: limpiar una pizarra blanca.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Automatización de limpieza de pizarras en entornos de laboratorio o aula: el policy ejecuta la tarea "Wipe the white board clean." sobre un robot `hrii_panda` con dos cámaras, usando `lerobot-rollout` con `--task="Wipe the white board clean."`.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT entrenado con LeRobot 0.7.0, con hiperparámetros y dataset públicos para comparar métodos de chunking.
- Punto de partida para fine-tuning en tareas de limpieza o manipulación de superficies: el checkpoint puede reentrenarse con `lerobot-train` sobre datasets propios con el mismo esquema de observaciones.
- Validación de pipelines de teleoperación: permite comprobar que el hardware (robot `hrii_panda`, cámaras `behind_rgb` y `wrist_rgb`, 640x480) y la calibración son correctos antes de escalar a datasets mayores.
- Benchmark interno de políticas robóticas: al ser un policy de tarea única con dataset y configuración documentados, es útil como línea base en experimentos de comparación de métodos de imitación.
- Demostraciones de robótica en entornos educativos: el repositorio de 0,2 GB y la integración con LeRobot facilitan desplegar una demo funcional en hardware asequible con GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y dos imágenes de 3x480x640, el modelo es pequeño y cabe holgadamente en GPU consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,6 M) y tamaño del repo (0,2 GB), aunque no se detalla el modelo mínimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 50 FPS y el ejemplo de rollout usa cámaras a 30 FPS, pero no se publican cifras de latencia del policy.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para robótica) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en la model card ni en los metadatos del Hub, por lo que el uso comercial queda sin marco legal explícito.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede verificar el rendimiento en producción.
- Tarea única: el policy está entrenado exclusivamente para "Wipe the white board clean."; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de hardware concreto: requiere un robot `hrii_panda` y dos cámaras con los nombres y resoluciones exactos (`behind_rgb`, `wrist_rgb`, 3x480x640); cambios de cámara, iluminación o posición de objetos pueden degradar el rendimiento.
- Dataset pequeño: 101 episodios y 157.375 frames; la robustez ante variaciones no está documentada.
- Riesgo de sobreajuste a las condiciones de teleoperación del dataset; no se documentan técnicas de aumento de datos ni regularización.
- Sin soporte de lenguaje natural: no es un modelo de propósito general y no debe evaluarse con benchmarks de LLM.
- Advertencia de reproducibilidad: el repositorio se creó y actualizó el 2026-12-19 según metadatos del Hub; no hay historial de versiones documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_wiping_policy_adaptive_01_no_force_c50_v07
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_adaptive_01_no_force
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_adaptive_01_no_force
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
