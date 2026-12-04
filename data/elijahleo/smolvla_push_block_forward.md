# elijahleo/smolvla_push_block_forward

## Resumen

SmolVLA es un modelo visión-lenguaje-acción (VLA) compacto desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante aprendizaje por imitación. Esta ficha concreta, `elijahleo/smolvla_push_block_forward`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios para la tarea específica "Push the block forward" (empujar un bloque hacia delante). El modelo consume el estado del robot (6 dimensiones) y tres cámaras RGB de 256x256 píxeles, y produce un vector de acción de 6 dimensiones a 30 FPS.

El interés de este modelo reside en que demuestra el flujo completo de LeRobot: partir de un VLA preentrenado y ajustarlo con un dataset pequeño (15.044 fotogramas, unos 8 minutos de datos a 30 FPS) para obtener una política de manipulación funcional. SmolVLA está pensado para desplegarse en hardware de consumo, lo que lo hace accesible para laboratorios y desarrolladores que no disponen de clústeres de GPU. El modelo tiene 450 millones de parámetros y se distribuye con licencia Apache 2.0.

No obstante, conviene subrayar que se trata de una política de imitación de propósito muy concreto: no es un modelo de lenguaje general ni un asistente, sino un controlador entrenado para una única tarea sobre una configuración de robot y cámaras determinada. Cualquier uso fuera de ese contexto requerirá reentrenamiento o ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA (transformer multimodal con codificador visual y cabeza de acciones) |
| Parametros totales | 450.046.176 (450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (modelo robótico; la instrucción de tarea es textual, en inglés: "Push the block forward") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tamano del repositorio | 0,9 GB |
| Tipo de robot | follower |
| Camaras | back, right_side, gripper, newtop, newside, front (en la práctica, el modelo declara 3 entradas visuales de 256x256) |
| Entrada de estado | `observation.state` de forma `(6,)` |
| Salida de accion | `action` de forma `(6,)` |
| Frecuencia de datos | 30 FPS |
| Modelo base | `lerobot/smolvla_base` |
| Libreria | LeRobot 0.6.1 |

## Arquitectura y entrenamiento

SmolVLA es un modelo visión-lenguaje-acción que combina un codificador visual para las imágenes de cámara, una representación del estado proprioceptivo del robot y una instrucción textual de tarea, y genera directamente un vector de acciones motoras. La arquitectura sigue el diseño descrito en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamaño manteniendo un rendimiento competitivo y permitiendo inferencia en hardware de consumo. El checkpoint aquí descrito es un ajuste fino del modelo base `lerobot/smolvla_base`, no un entrenamiento desde cero.

El ajuste fino se realizó con LeRobot 0.6.1 sobre el dataset `push_block_forward`: 50 episodios, 15.044 fotogramas a 30 FPS, con la tarea "Push the block forward". La configuración de entrenamiento fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 0. No se documenta en la información disponible el número de tokens de preentrenamiento del modelo base, la composición del dataset de preentrenamiento ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo de imitación robótica, el paradigma habitual es aprendizaje supervisado sobre demostraciones, no alineamiento por preferencias.

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para un robot tipo follower a partir de observaciones multimodales.
- Percepción visual multi-cámara: procesa tres imágenes RGB de 256x256 píxeles (cámaras declaradas como back, right_side, gripper, newtop, newside y front).
- Fusión de estado propioceptivo: integra un vector de estado de 6 dimensiones junto con las imágenes.
- Condicionamiento por instrucción textual: la tarea se especifica mediante un prompt de texto ("Push the block forward").
- Ejecución en tiempo real: los datos están a 30 FPS, adecuado para control de bucle cerrado.
- Despliegue en hardware de consumo: según la model card, SmolVLA está diseñado para ejecutarse en hardware asequible.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni generación de texto libre; es una política de acción, no un LLM conversacional.
- Capacidades multilingües: no disponibles; la instrucción de tarea está en inglés.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo ejecuta la tarea "Push the block forward" sobre un robot follower con la configuración de cámaras entrenada. Es adecuado porque ha sido ajustado específicamente sobre 50 episodios de esa tarea, por lo que su comportamiento está calibrado para esa geometría y ese objeto.
- Prototipado rápido de políticas VLA: sirve como ejemplo reproducible del flujo `lerobot-train` → `lerobot-rollout`, permitiendo a un equipo validar su cadena de hardware y software antes de invertir en datasets mayores.
- Base para ajuste fino con datos propios: al derivar de `lerobot/smolvla_base` y tener licencia Apache 2.0, puede reentrenarse con un dataset propio (por ejemplo, otras tareas de empuje o recogida) usando el mismo pipeline de LeRobot.
- Docencia e investigación en aprendizaje por imitación: el tamaño reducido (450 M parámetros, 0,9 GB) y el bajo coste de inferencia lo hacen idóneo para cursos y experimentos donde se necesita iterar rápido sin grandes recursos de GPU.
- Evaluación de robustez de políticas: al ser una política concreta y acotada, es útil como banco de pruebas para medir cómo afectan cambios de iluminación, posición de objetos o distractores al éxito de la tarea (siempre que se realicen las evaluaciones pertinentes, que el autor no ha publicado).
- Integración en pipelines de robótica con LeRobot: puede desplegarse mediante el comando `lerobot-rollout` con `--strategy.type=base` para ejecución en bucle sin grabación de episodios, integrándose en un sistema de control mayor.
- Referencia para comparación de VLA pequeños: útil como línea base en estudios que comparen VLA compactos frente a modelos mayores en tareas de manipulación simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de métricas de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 1,8 GB; en fp16/bf16 unos 0,9 GB. A ello hay que sumar el coste del codificador visual y de los buffers de inferencia, por lo que un presupuesto de 2-4 GB de VRAM es razonable, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería bastar; se espera funcionamiento en RTX 3060, RTX 4060, RTX 4090, A100 y H100. La model card afirma que el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer modernas; no se especifica una lista oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`) es la vía documentada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles. Los datos de entrenamiento están a 30 FPS, lo que sugiere que el modelo debe poder inferir a esa frecuencia para control en tiempo real, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elijahleo/smolvla_push_block_forward` | 450 M | no disponible | Empujar bloque (tarea única) | Apache 2.0 | Hugging Face (23 descargas) |
| `lerobot/smolvla_base` | ~450 M (misma familia) | no disponible | VLA base preentrenada, ajustable | Apache 2.0 | Hugging Face (modelo base oficial) |
| Políticas ACT / Diffusion Policy en LeRobot | variable (decenas de M) | no disponible | Manipulación por imitación | Apache 2.0 (segun implementacion) | Hugging Face / LeRobot |

La comparación con modelos de la misma categoría (VLA pequeños) es limitada porque no se han publicado métricas de rendimiento para este checkpoint. Frente a `lerobot/smolvla_base`, la diferencia es que este modelo está especializado en una única tarea y no es reutilizable directamente para otras. Frente a políticas más ligeras como ACT o Diffusion Policy, SmolVLA incorpora condicionamiento por lenguaje y percepción visual multimodal, a costa de un mayor número de parámetros.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ha sido entrenado para la tarea "Push the block forward" con una configuración concreta de robot y cámaras; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia del hardware: las cámaras y el robot deben coincidir con los nombres y la geometría usados en el entrenamiento; cambios de montaje o calibración pueden degradar el comportamiento.
- Dataset pequeño: 50 episodios y 15.044 fotogramas son una base limitada, lo que incrementa el riesgo de sobreajuste a posiciones, iluminación y objetos concretos.
- Sesgos: no documentados, pero al derivar de un dataset reducido puede heredar sesgos de las demostraciones (posiciones iniciales, condiciones de luz, tipo de objeto).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del modelo base y del dataset subyacente.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.
- Sin soporte documentado de cuantización ni de motores de inferencia alternativos a LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elijahleo/smolvla_push_block_forward
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/push_block_forward
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=push_block_forward
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
