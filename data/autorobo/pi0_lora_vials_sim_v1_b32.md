# autorobo/pi0_lora_vials_sim_v1_b32

## Resumen

`autorobo/pi0_lora_vials_sim_v1_b32` es un checkpoint de política Visión-Lenguaje-Acción (VLA) obtenido mediante fine-tuning con LoRA del modelo fundacional robótico π₀ (Pi0) de Physical Intelligence, en su implementación de LeRobot. El autor (usuario `autorobo`) lo ha entrenado sobre el dataset simulado `autorobo/vials_sim_v1` para una única tarea de manipulación: coger un vial y colocarlo en una gradilla. El resultado es un adaptador ligero (repo de 2,7 GB, compatible con safetensors) que se carga sobre la base `lerobot/pi0_base` y se ejecuta con la CLI `lerobot-rollout` sobre un robot `so101_follower` con dos cámaras (ego y RealSense D455).

El interés de esta ficha es doble. Por un lado, documenta un caso de uso real de fine-tuning eficiente de un modelo VLA de propósito general para una tarea concreta con solo 191 episodios y 67 357 frames a 30 FPS, lo que ilustra la viabilidad del ajuste fino con datos limitados en robótica. Por otro lado, sirve como referencia de las limitaciones de estos checkpoints: no hay evaluación publicada, no hay métricas de éxito y el modelo está entrenado exclusivamente en simulación, por lo que su transferencia al mundo real no está demostrada.

La relevancia actual radica en que π₀ es uno de los pocos modelos VLA abiertos con implementación madura en LeRobot, y este checkpoint muestra el flujo completo de entrenamiento y despliegue documentado por Hugging Face. No obstante, conviene tratarlo como un artefacto experimental de un único autor, con cero likes y 13 descargas en el momento de la consulta, y sin garantías de robustez fuera del entorno simulado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ (Pi0); implementación LeRobot de OpenPI |
| Parametros totales | no disponible (repo de 2,7 GB; adaptador LoRA sobre `lerobot/pi0_base`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en inglés en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning LoRA del checkpoint `lerobot/pi0_base`, que a su vez es la adaptación en LeRobot del π₀ original de Physical Intelligence. π₀ es una política VLA generalista que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para producir comandos motores de 6 dimensiones a partir de observaciones visuales (dos cámaras RGB de 480×640) y el estado del robot (vector de 6 componentes). La implementación de LeRobot se deriva del repositorio OpenPI de Physical Intelligence.

El entrenamiento se realizó sobre el dataset `autorobo/vials_sim_v1`: 191 episodios, 67 357 frames a 30 FPS, con la única instrucción "Pick up the vial and place it in the rack". La configuración reportada es de 24 000 pasos, batch size 32, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.1. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de imitación conductual (behavior cloning) sobre demostraciones, lo habitual es que no se apliquen estas técnicas, pero la model card no lo confirma. Tampoco se detalla la composición del dataset más allá del número de episodios y frames, ni si hubo aumentos de datos o variaciones de iluminación y posiciones de objetos.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so101_follower` a partir de observaciones visuales y del estado articular.
- Percepción visual multimodal: consume dos flujos de imagen (cámara ego y RealSense D455) a 480×640 y 30 FPS.
- Interpretación de instrucciones en lenguaje natural: la tarea se especifica como texto ("Pick up the vial and place it in the rack").
- Ejecución de una tarea concreta de pick-and-place: coger un vial y depositarlo en una gradilla.
- Despliegue mediante CLI de LeRobot (`lerobot-rollout`) y entrenamiento mediante `lerobot-train`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingües.

## Casos de uso

- **Automatización de pick-and-place en laboratorio simulado**: el modelo se usaría para recoger viales y colocarlos en gradillas dentro de un simulador, aprovechando que fue entrenado exactamente para esa tarea con 191 episodios. Es adecuado como política de referencia para validar pipelines de imitación antes de pasar a hardware real.
- **Punto de partida para fine-tuning con datos propios**: dado que es un adaptador LoRA sobre `lerobot/pi0_base`, un equipo puede reutilizar la configuración (24 000 pasos, batch 32, lr 1e-4) como receta base para entrenar su propia tarea con un dataset pequeño, reduciendo el coste frente a entrenar desde cero.
- **Banco de pruebas de integración LeRobot**: sirve para verificar la cadena completa `lerobot-rollout` con un robot `so101_follower` y dos cámaras, comprobando que los nombres de cámara (`ego`, `external_D455`) coinciden con las claves de observación del dataset.
- **Evaluación de transferencia sim-to-real**: al estar entrenado solo en simulación, puede emplearse como caso de estudio para medir la brecha de rendimiento al desplegarlo en un robot físico, aunque no hay resultados publicados que lo avalen.
- **Generación de datos sintéticos de demostración**: las trayectorias generadas pueden servir como referencia para comparar con demostraciones humanas o para aumentar un dataset de imitación.
- **Docencia y prototipado en robótica con IA**: por su licencia Apache 2.0 y su integración con LeRobot, es apto para cursos y talleres donde se quiera mostrar el ciclo completo de entrenamiento y despliegue de una política VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, ni comparaciones con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El repo ocupa 2,7 GB, pero al ser un adaptador LoRA sobre `lerobot/pi0_base`, la memoria real depende del tamaño de la base y del backend de inferencia, que no se especifican.
- **GPU recomendadas**: no disponibles. La CLI de LeRobot usa `--policy.device=cuda`, lo que implica una GPU NVIDIA, pero no se indica modelo concreto.
- **¿Cabe en GPU de consumo?**: no se puede confirmar sin conocer el tamaño de la base π₀ y la cuantización empleada.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas VLA de robótica.
- **Latencia y throughput**: no disponibles. El control opera a 30 FPS según el dataset, pero no se reporta la latencia de inferencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `autorobo/pi0_lora_vials_sim_v1_b32` | no disponible (LoRA sobre π₀) | no disponible | Pick-and-place de vial en simulación | apache-2.0 | Hugging Face, 13 descargas |
| `lerobot/pi0_base` | no disponible | no disponible | Política VLA generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| π₀ original (Physical Intelligence) | no disponible | no disponible | Política VLA generalista multi-robot | no disponible en esta ficha | OpenPI (open source) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- **Sin evaluación publicada**: no hay tasas de éxito ni validación en robot real; el rendimiento es desconocido.
- **Entrenado solo en simulación**: el dataset `vials_sim_v1` es simulado, por lo que la transferencia al mundo real (sim-to-real) no está demostrada y probablemente requiera ajuste adicional.
- **Tarea única y estrecha**: solo ejecuta "Pick up the vial and place it in the rack"; no generaliza a otras instrucciones ni objetos.
- **Dependencia de hardware concreto**: asume un robot `so101_follower` con cámaras `ego` y `external_D455`; los nombres de cámara deben coincidir con las claves de observación.
- **Riesgo de alucinación motora**: como toda política de imitación, puede generar acciones fuera de distribución ante posiciones, iluminación o distractores no vistos en entrenamiento.
- **Sesgos**: no documentados; al entrenarse con 191 episodios de un único autor, puede heredar sesgos de las demostraciones (posiciones, velocidades, estilo de agarre).
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base `lerobot/pi0_base` y el π₀ original pueden tener condiciones propias que conviene verificar antes de producción.
- **Madurez**: 0 likes y 13 descargas; es un artefacto experimental, no un modelo validado para producción.
- **Idiomas**: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/pi0_lora_vials_sim_v1_b32
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_sim_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_sim_v1
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Guía de LeRobot para π₀: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
