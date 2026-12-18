# matheshpitchai/act_so101_cube_in_box_smoketest

## Resumen

`act_so101_cube_in_box_smoketest` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario `matheshpitchai` en Hugging Face usando la librería LeRobot y está entrenada para una única tarea: introducir un cubo blanco en una caja negra con un robot `so_follower`.

El modelo consume el estado articular (6 dimensiones) y dos cámaras (externa y de muñeca, 480x640) y produce una acción de 6 dimensiones. Su nombre ("smoketest") y su configuración de entrenamiento (200 pasos, batch 8, 50 episodios) indican que es una prueba de humo más que un modelo de producción. Es relevante como ejemplo reproducible del flujo completo de LeRobot para entrenar y desplegar políticas de imitación en robots reales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de "action chunking": en lugar de predecir una sola acción por paso, predice un bloque de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo recibe observaciones visuales de dos cámaras (externa y de muñeca, 480x640) junto con el estado del robot (6 dimensiones) y emite acciones de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `matheshpitchai/so101_cube_in_box`: 50 episodios, 18.122 fotogramas a 30 FPS, tarea "Put the white cube in the black box". La configuración fue de 200 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se reporta uso de RLHF, DPO ni datos adicionales; es aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación: predice acciones articulares de 6 dimensiones para el robot `so_follower`.
- Percepción visual multimodal: procesa simultáneamente imagen externa y de muñeca (480x640, 3 canales).
- Ejecución de una tarea específica: colocar un cubo blanco en una caja negra.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Prueba de humo del pipeline LeRobot: sirve para verificar que la instalación, la calibración del robot `so_follower` y las cámaras funcionan antes de entrenar políticas más serias.
- Validación de hardware de bajo coste: permite comprobar el flujo completo de grabación, entrenamiento e inferencia con el robot SO-101 en un entorno controlado.
- Docencia y formación en aprendizaje por imitación: ejemplo mínimo reproducible para explicar cómo ACT transforma observaciones en acciones.
- Prototipado de tareas pick-and-place: base para adaptar el pipeline a otras tareas de manipulación cambiando el dataset.
- Benchmark interno de infraestructura: medir latencia y throughput de inferencia en la GPU disponible antes de escalar a modelos mayores.
- Referencia de configuración de entrenamiento: los hiperparámetros publicados (200 pasos, lr 1e-5, batch 8) sirven como punto de partida para ajustar entrenamientos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors en un repo de 0,2 GB, es plausible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de dispositivo CUDA (`--policy.device=cuda` en entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada políticas comparables de ACT para el robot SO-101 con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de prueba de humo ("smoketest"): 200 pasos de entrenamiento y 50 episodios son insuficientes para una política robusta en producción.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito.
- Tarea única y muy restringida: solo "Put the white cube in the black box"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de las cámaras y del robot exactos: los nombres de cámara deben coincidir con las claves de observación del entrenamiento (`external`, `wrist`) y el robot debe ser `so_follower`.
- Sin capacidades lingüísticas ni de razonamiento: no es un modelo de propósito general.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo en sí no está validado para entornos de producción.
- Riesgo de sobreajuste al entorno de grabación (posiciones, iluminación, distractores) no evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matheshpitchai/act_so101_cube_in_box_smoketest
- Dataset de entrenamiento: https://huggingface.co/datasets/matheshpitchai/so101_cube_in_box
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=matheshpitchai/so101_cube_in_box
