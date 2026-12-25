# DRT506/act_so101_tape

## Resumen

`DRT506/act_so101_tape` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot de Hugging Face. El modelo predice fragmentos cortos de acciones ("action chunks") en lugar de pasos individuales, una aproximación que reduce el error acumulado en tareas de manipulación y que el artículo original de ACT asocia a tasas de éxito elevadas con datos de teleoperación. Está especializada en una única tarea: recoger y colocar cinta ("tape pick and place") con un robot `so_follower`, presumiblemente de la familia SO-101.

El modelo consume el estado articular del robot (`observation.state`, vector de 6 componentes) junto con dos flujos de imagen de cámaras denominadas `laptop` (480x640) y `phone` (360x640), y produce un vector de acción de 6 componentes. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.668.614 parámetros en los pesos. No es un modelo de lenguaje: es un checkpoint de robótica dentro del ecosistema LeRobot, con licencia Apache 2.0.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación (dataset, entrenamiento, rollout) y como política de referencia para quien quiera replicar la tarea de manipulación de cinta con hardware SO-101 y LeRobot 0.6.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y cabeza de predicción de chunks de acción |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control basada en observaciones) |
| Tipos de cuantizacion | no disponible (safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada o salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT descrita en el artículo arXiv:2304.13705: un transformer que recibe tokens visuales de las dos cámaras y el estado del robot, y que se entrena para predecir un chunk de acciones futuras en lugar de una sola acción. Esta formulación mitiga el problema de la imprecisión de los datos de teleoperación y reduce la acumulación de errores a lo largo de la trayectoria.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `mohitramesh/merged_dataset`, compuesto por 50 episodios, 21.763 fotogramas a 30 FPS y una única tarea ("tape pick and place"). La configuración documentada es de 40.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. Las entradas son `observation.state` (6,), `observation.images.laptop` (3x480x640) y `observation.images.phone` (3x360x640); la salida es `action` (6,). No se documenta uso de RLHF, DPO ni técnicas de refuerzo adicionales.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones de 6 grados de libertad a partir de estado articular y dos vistas de cámara.
- Predicción de chunks de acción, lo que aporta suavidad y coherencia temporal en la ejecución.
- Integración nativa con LeRobot: se ejecuta con `lerobot-rollout` y se reentrena con `lerobot-train`.
- Especialización en una tarea concreta: recoger y colocar cinta.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo: es exclusivamente una política de control.
- No se documentan modos especiales como "thinking mode", visión en lenguaje natural, audio ni percepción más allá de las dos cámaras entrenadas.

## Casos de uso

- Recogida y colocación de cinta con un SO-101: la política ejecuta la tarea entrenada sobre el robot `so_follower` invocando `lerobot-rollout --policy.path=DRT506/act_so101_tape --task="tape pick and place"`.
- Punto de partida para réplicas de laboratorio: el repositorio incluye el dataset, la configuración de entrenamiento y los comandos para reproducir el experimento en LeRobot 0.6.1, útil en docencia o validación de hardware.
- Evaluación de hardware SO-101: se usa como carga de referencia para medir latencia, fiabilidad de comunicación y calibración de las cámaras `laptop` y `phone`.
- Base para fine-tuning en tareas análogas: al ser una política ACT entrenada con 21.763 fotogramas, sirve como inicialización para reentrenar con nuevos objetos o posiciones.
- Integración en un pipeline de demostración de extremo a extremo: grabación con LeRobot, subida del dataset, entrenamiento y rollout sin salir de las herramientas `lerobot-*`.
- Validación de un flujo de trabajo de aprendizaje por imitación en investigación aplicada: comparar la política frente a alternativas ACT o Diffusion Policy sobre la misma tarea de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han aportado resultados de evaluación en robot real para esta política. En la información proporcionada no aparece ningún dato de MMLU, HumanEval, GSM8K ni de tasa de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; con 51,7 millones de parámetros, el checkpoint en safetensors es reducido (repositorio de 0,2 GB) y la carga en GPU es viable en tarjetas de consumo. No obstante, el consumo real depende del codificador visual y de la resolución de las cámaras (480x640 y 360x640), no detallados.
- GPU recomendadas: no disponibles; la model card solo muestra `--policy.device=cuda` en el ejemplo de entrenamiento, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: previsible por tamaño de checkpoint, pero no confirmada en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenar). No se documenta vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRT506/act_so101_tape | 51,7 M | no aplica | tape pick and place | Apache 2.0 | Hub de Hugging Face |
| ACT original (referencia arXiv:2304.13705) | no disponible | no aplica | manipulación robótica general | no disponible | artículo científico |
| Otras políticas ACT en LeRobot | no disponible | no aplica | tareas específicas por checkpoint | variable | Hub de Hugging Face |

No se dispone de comparativas cuantitativas con estas alternativas en la información proporcionada: la model card no publica tasas de éxito propias ni de terceros.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real; no hay evidencia documentada de la tasa de éxito de la política.
- El modelo está especializado en una única tarea ("tape pick and place") y en un robot `so_follower`; no se garantiza generalización a otros objetos, posiciones o robots.
- Depende de las cámaras y claves de observación exactas usadas en el entrenamiento (`laptop` y `phone`); un cambio de resolución o de nombre rompe la inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste al dataset de 50 episodios y 21.763 fotogramas, con una sola tarea y condiciones de captura limitadas.
- No aplica la noción de alucinación en el sentido de modelos de lenguaje, pero sí la de predicciones de acción incorrectas ante distribuciones de entrada no vistas.
- No se documentan sesgos de idioma ni de contenido: el modelo no procesa texto ni datos lingüísticos.
- En producción, conviene validar la política en entorno controlado y monitorizar caídas o fallos de agarre antes de desplegarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRT506/act_so101_tape
- Dataset de entrenamiento: https://huggingface.co/datasets/mohitramesh/merged_dataset
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mohitramesh/merged_dataset
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de aprendizaje por imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
