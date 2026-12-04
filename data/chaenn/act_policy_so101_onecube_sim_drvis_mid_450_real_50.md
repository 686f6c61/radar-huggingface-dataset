# Chaenn/act_policy_so101_onecube_sim_drvis_mid_450_real_50

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y permite ejecutar políticas de control robótico con alta tasa de éxito. Este repositorio concreto, publicado por el usuario Chaenn, contiene una política ACT entrenada con LeRobot 0.6.2 para el robot seguidor SO-101 en una tarea de manipulación de un cubo rojo.

El modelo resuelve una tarea única y muy concreta: "Pick up the red cube and place it inside the black boundary". Consume el estado articular del robot (6 dimensiones) y dos cámaras (lateral y de muñeca, a 480x640 píxeles y 30 FPS), y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un repositorio de 0,2 GB en safetensors, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de consumo.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigación en robótica que demuestra el flujo de entrenamiento de ACT en LeRobot con datos mixtos de simulación (450 episodios) y realidad (50 episodios). La model card no incluye resultados de evaluación en robot real, por lo que su rendimiento efectivo fuera del conjunto de entrenamiento no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; usa observaciones de estado y dos imagenes por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT se basa en un transformer que codifica las observaciones (estado articular de 6 dimensiones y dos imágenes RGB de 480x640) y decodifica un chunk de acciones futuras de 6 dimensiones, en lugar de predecir una sola acción por paso. Esta predicción por bloques es la innovación central del método: reduce el horizonte efectivo de decisión y mitiga el error compounding típico de las políticas de imitación paso a paso. La implementación corresponde a LeRobot 0.6.2 y el paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó durante 170.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El conjunto de datos, Chaenn/so101_onecube_sim_drvis_mid_450_real_50, contiene 500 episodios y 218.753 fotogramas a 30 FPS, con una mezcla de 450 episodios de simulación (con domain randomization visual, a juzgar por el sufijo "drvis" del nombre) y 50 episodios reales. No se documenta el número de tokens ni el uso de RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Control robótico por imitación para el robot SO-101 (so_follower) en una tarea de pick-and-place.
- Fusión multimodal de estado articular (6 dimensiones) y dos flujos visuales (cámara lateral y de muñeca).
- Predicción de chunks de acciones de 6 dimensiones para control a 30 FPS.
- Ejecución autónoma de la política mediante `lerobot-rollout` con estrategia base.
- Entrenamiento y reentrenamiento mediante `lerobot-train` con `--policy.type=act`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No procesa audio ni texto libre; la tarea se especifica como cadena fija en el comando de rollout.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la secuencia de coger el cubo rojo y depositarlo dentro del límite negro, adecuada para validar pipelines de imitación antes de escalar a tareas más complejas.
- Benchmark de sim-to-real: el dataset mezcla 450 episodios simulados con 50 reales, por lo que el modelo sirve para estudiar la transferencia de políticas entrenadas en simulación con domain randomization visual a un robot físico.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT de 51,7 M de parámetros, se puede reentrenar con `lerobot-train` sobre nuevos datasets de SO-101 con coste computacional bajo.
- Docencia y formación en robótica de imitación: el flujo completo (grabación, entrenamiento, rollout) está documentado en LeRobot y el modelo sirve como ejemplo reproducible de extremo a extremo.
- Pruebas de integración de hardware SO-101: útil para verificar calibración de cámaras, puertos y cinemática del seguidor antes de desplegar políticas más críticas.
- Investigación en chunking de acciones: permite comparar empíricamente el efecto del tamaño de chunk y de la mezcla sim-real sobre la estabilidad del control, aunque la model card no reporta esas métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de comparaciones con otras políticas sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors y dos cámaras a 480x640, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada; el comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, pero sin cifra oficial de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El dataset y la inferencia operan a 30 FPS, lo que marca el requisito temporal del bucle de control, pero no se reportan medidas de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repositorio) | 51,7 M | estado 6D + 2 imagenes 480x640 | pick-and-place cubo rojo en SO-101 | apache-2.0 | Hugging Face, 33 descargas |
| ACT generico (paper arXiv:2304.13705) | no disponible | variable segun implementacion | manipulacion por imitacion con chunking | no disponible | referencia metodologica |
| Diffusion Policy | no disponible | variable | manipulacion por imitacion | no disponible | no disponible en esta busqueda |
| Otras politicas LeRobot para SO-101 | no disponible | no disponible | tareas de manipulacion | variable | no disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento de los modelos comparables en el mismo entorno.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con 450 episodios simulados y solo 50 reales, la política puede sobreajustarse a las condiciones visuales de la simulación y fallar ante cambios de iluminación, fondo u objetos no vistos.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento (posiciones de objeto, distracciones, otro robot del mismo tipo).
- Limitaciones de contexto e idioma: la tarea está fijada a una instrucción concreta; no hay soporte multilingüe ni generalización a tareas no entrenadas.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni evaluación de seguridad para despliegue en producción.
- Caveat para producción: no hay resultados de evaluación en robot real, ni tasas de éxito, ni análisis de fallos; el repositorio tiene 33 descargas y 0 likes, lo que sugiere escasa validación comunitaria.
- El modelo depende de nombres de cámara (`side`, `wrist`) y de la configuración exacta de `so_follower`; cualquier desviación en el hardware o en la calibración invalida la política.
- No se documentan limitaciones de longitud de contexto porque el modelo no opera sobre texto, pero el horizonte de predicción de chunks limita la planificación a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drvis_mid_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drvis_mid_450_real_50
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drvis_mid_450_real_50
