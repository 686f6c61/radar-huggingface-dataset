# CyanMask/my_policy_test2_50a

## Resumen

`CyanMask/my_policy_test2_50a` es una política de imitación para robótica entrenada con el método ACT (Action Chunking with Transformers) y publicada en el Hub mediante la librería LeRobot. El modelo predice bloques cortos de acciones en lugar de pasos individuales, una técnica que reduce el error de acumulación en tareas de manipulación y suele mejorar las tasas de éxito en robots reales. Lo desarrolla el usuario CyanMask y se enmarca en el ecosistema de Hugging Face LeRobot para aprendizaje por imitación con datos de teleoperación.

La política está especializada en una única tarea: "Grab BLUE cube" (agarrar un cubo azul). Consume el estado del robot (vector de 6 dimensiones) y dos cámaras (`wrist` y `top`, a 480x640 píxeles) y produce un vector de acción de 6 dimensiones. El entrenamiento se realizó sobre un dataset propio de 50 episodios y 19 747 fotogramas a 30 FPS, con 100 000 pasos de entrenamiento, batch size 8, optimizador AdamW y learning rate 1e-5.

Por su naturaleza, no es un modelo de lenguaje: es un checkpoint de robótica de 51,7 millones de parámetros en formato safetensors (0,2 GB), pensado para ejecutarse sobre un robot `so_follower` con LeRobot. Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de grabación de datos, entrenamiento y despliegue de una política ACT en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación de fotogramas, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so_follower |
| Camaras | wrist, top (480x640, 3 canales) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (6,) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, paper arXiv:2304.13705) es un método de aprendizaje por imitación que combina un codificador visual con un transformer que predice un chunk de acciones futuras en lugar de una sola acción por paso. Esta predicción por bloques mitiga el problema de compounding error típico de las políticas paso a paso y permite ejecutar trayectorias más suaves y estables. La política consume dos vistas de cámara (`wrist` y `top`) más el estado articular del robot y emite un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `CyanMask/record-test_20261215_181225`: 50 episodios, 19 747 fotogramas a 30 FPS, todos correspondientes a la tarea "Grab BLUE cube". La configuración fue de 100 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de ajuste posteriores; se trata de aprendizaje por imitación supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Predicción de bloques de acción (action chunking) para control robótico de manipulación.
- Consumo de observaciones multimodales: estado articular de 6 dimensiones y dos imágenes RGB de 480x640 (`wrist` y `top`).
- Ejecución de una tarea específica de agarre: "Grab BLUE cube".
- Integración nativa con el stack LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento).
- Compatible con el robot `so_follower` de SO-100/SO-101.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- **Manipulación de objetos en laboratorio educativo**: la política se ejecuta con `lerobot-rollout` sobre un `so_follower` para agarrar un cubo azul, sirviendo como práctica de referencia para validar el pipeline completo de LeRobot (grabación, entrenamiento y despliegue).
- **Punto de partida para fine-tuning en nuevas tareas**: el checkpoint puede reentrenarse con `lerobot-train --policy.type=act` sobre un dataset propio, aprovechando la arquitectura ACT y la configuración de hiperparámetros ya validada.
- **Evaluación de infraestructura de teleoperación**: al estar entrenado sobre 50 episodios a 30 FPS, permite comprobar que la latencia de las cámaras, la calibración del robot y el formato de observaciones coinciden con lo esperado antes de escalar a tareas más complejas.
- **Benchmark interno de políticas de imitación**: sirve como línea base para comparar variantes de ACT (distintos tamaños de chunk, número de cámaras, hiperparámetros) en la misma tarea de agarre.
- **Prototipado de pick-and-place con objetos de color**: aunque entrenado para un cubo azul, el patrón es directamente extensible a tareas de selección por color o forma, reutilizando el mismo esquema de observaciones.
- **Reproducibilidad de experimentos**: al estar publicado con configuración completa (pasos, batch, LR, semilla), permite reproducir el entrenamiento y auditar la influencia de cada hiperparámetro en el resultado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No existen tasas de éxito medidas en robot real ni comparaciones con otras políticas en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 51,7 millones de parámetros en safetensors (0,2 GB), una estimación razonable en FP32 ronda los 0,2-0,3 GB de pesos, más el coste de procesar dos imágenes de 480x640 por paso; no se documenta una cifra oficial.
- **GPU recomendadas**: no disponible. Por tamaño, el modelo es ejecutable en GPUs de consumo; la model card no especifica GPU de entrenamiento ni de inferencia.
- **¿Cabe en consumer GPU?**: sí, por tamaño de parámetros (51,7 M) es compatible con GPUs de consumo como RTX 3060/4060 en adelante, aunque no hay confirmación oficial en la documentación.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout` con `--policy.path=CyanMask/my_policy_test2_50a`), con soporte de `--policy.device=cuda` en entrenamiento. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- **Latencia y throughput**: no disponible. La política está pensada para ejecutarse a 30 FPS (frecuencia del dataset), pero no se publican mediciones de latencia por chunk ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas ACT, Diffusion Policy u otros métodos de imitación robótica publicados en LeRobot.

## Limitaciones y advertencias

- **Licencia no especificada**: la model card indica "[More Information Needed]" en el campo de licencia, por lo que no se puede confirmar el uso comercial ni la redistribución.
- **Tarea única y muy acotada**: entrenada exclusivamente para "Grab BLUE cube" con 50 episodios; no generaliza a otras tareas, objetos ni posiciones sin reentrenamiento.
- **Sin evaluación publicada**: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- **Sesgo de dominio**: el modelo está ajustado a un robot `so_follower` concreto y a la configuración de cámaras `wrist` y `top` a 480x640; cambiar la disposición de cámaras o el robot invalida las observaciones esperadas.
- **Riesgo de sobreajuste**: 50 episodios y 100 000 pasos de entrenamiento con batch 8 sugieren un dataset pequeño; la política puede fallar ante variaciones de iluminación, posición del cubo o distractores.
- **Dependencia de LeRobot 0.7.1**: la inferencia y el reentrenamiento requieren la versión de LeRobot indicada; cambios de API pueden romper la compatibilidad.
- **No es un modelo de lenguaje**: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CyanMask/my_policy_test2_50a
- Dataset de entrenamiento: https://huggingface.co/datasets/CyanMask/record-test_20261215_181225
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=CyanMask/record-test_20261215_181225
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
