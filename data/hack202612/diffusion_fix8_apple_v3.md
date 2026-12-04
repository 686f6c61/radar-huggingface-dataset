# hack202612/diffusion_fix8_apple_v3

## Resumen

`hack202612/diffusion_fix8_apple_v3` es una política de control visuomotor entrenada con el método Diffusion Policy (arXiv:2303.04137) y publicada a través de la librería LeRobot de Hugging Face. El modelo trata el control del robot como un proceso generativo de difusión: en lugar de predecir una única acción, genera trayectorias de acción multimodales y suaves, lo que resulta especialmente útil en tareas de manipulación con contacto rico. Está entrenado específicamente para la tarea "Pick the apple and place it in the box" sobre un robot MechArm 270 con una única cámara frontal.

El modelo tiene 263.023.431 parámetros (dato real extraído de los pesos safetensors) y un tamaño de repositorio de 18,9 GB, lo que incluye los checkpoints de entrenamiento además de los pesos finales. Consume una observación compuesta por el estado del robot (vector de 7 dimensiones) y una imagen RGB de 480x640, y produce un vector de acción de 7 dimensiones. Es, por tanto, un modelo de imitación de propósito muy concreto, no un modelo de lenguaje ni un modelo generalista.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación/experimentación (autor `hack202612`, 0 descargas y 0 likes en el momento de la consulta), entrenado sobre un dataset propio de solo 18 episodios y 16.190 fotogramas a 30 FPS. No dispone de resultados de evaluación publicados. Su interés práctico está en servir como ejemplo reproducible del pipeline de LeRobot para entrenar y desplegar políticas de difusión en robótica real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor, sobre backbone de red convolucional/transformer según implementación LeRobot) |
| Parámetros totales | 263.023.431 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un único paso con historial de acciones según config de LeRobot) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea está definida en inglés: "Pick the apple and place it in the box") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma Diffusion Policy: un proceso de difusión que modela la distribución de secuencias de acciones condicionada a las observaciones (estado del robot e imagen de la cámara `Main_Camera`). La entrada visual es una imagen RGB de 3x480x640 y la entrada de estado es un vector de 7 dimensiones; la salida es una acción de 7 dimensiones. El entrenamiento se realizó con LeRobot 0.6.0, 30.000 pasos, batch size 32, optimizador Adam, learning rate 0.0001 y semilla 1000.

El dataset de entrenamiento es `hack202612/apple_v3_abc_fix8`, con 18 episodios, 16.190 fotogramas a 30 FPS y una única tarea de manipulación. No se documenta el número total de tokens (no aplica), la composición del dataset más allá de la tarea, ni si hubo etapas de RLHF/DPO (no aplica en imitación robótica). La innovación técnica relevante es el uso de difusión para generar trayectorias de acción multimodales y suaves, que mejora el rendimiento en tareas con contacto frente a políticas deterministas de regresión directa.

## Capacidades

- Control visuomotor de manipulación robótica: genera trayectorias de acción de 7 dimensiones a partir de estado e imagen.
- Ejecución de la tarea concreta "Pick the apple and place it in the box" sobre robot MechArm 270.
- Generación de acciones multimodales y suaves gracias al proceso de difusión (útil en contacto rico).
- Entrada visual única (`Main_Camera`, 480x640) más estado propioceptivo de 7 dimensiones.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM; su "razonamiento" es el proceso iterativo de difusión sobre acciones.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera del control robótico.

## Casos de uso

- Recogida y colocación de objetos en línea de montaje: el modelo ejecuta la secuencia "coger la manzana y depositarla en la caja" sobre un MechArm 270, adecuado para tareas de pick-and-place repetitivas con un único objeto y posición controlada.
- Prototipado de políticas de imitación con LeRobot: sirve como referencia reproducible para validar el pipeline `lerobot-train` y `lerobot-rollout` antes de escalar a datasets mayores.
- Investigación en Diffusion Policy: permite reproducir y comparar el comportamiento de una política de difusión entrenada con 30.000 pasos sobre un dataset pequeño (18 episodios).
- Docencia y formación en robótica de imitación: ejemplo completo de model card con configuración de entrenamiento, dataset y comandos de despliegue para prácticas guiadas.
- Benchmark interno de hardware robótico: útil para medir latencia de inferencia de una política de difusión de ~263 M de parámetros en una GPU concreta antes de invertir en datasets mayores.
- Base para fine-tuning en tareas análogas: al estar bajo Apache-2.0, puede reentrenarse con un dataset propio de pick-and-place sobre el mismo robot y cámara.
- Validación de calibración de cámara y robot: el despliegue exige que los nombres de cámara coincidan con las claves de observación (`observation.images.Main_Camera`), lo que lo convierte en una prueba útil de la configuración del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 263 M de parámetros en fp32 los pesos ocupan aproximadamente 1,05 GB, más el coste de activaciones de la imagen 3x480x640 y del proceso de difusión (varias pasos de denoising). Estimación orientativa: 2-4 GB en fp32, menos en fp16/bf16.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos ~4 GB de VRAM debería poder ejecutar la inferencia; una RTX 3060/4060 o superior es suficiente en términos de memoria.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque la latencia real depende del número de pasos de difusión y del preprocesado de imagen.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=hack202612/diffusion_fix8_apple_v3`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles. El proceso de difusión implica múltiples pasos de denoising por acción, lo que típicamente limita la frecuencia de control; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hack202612/diffusion_fix8_apple_v3 | Diffusion Policy (LeRobot) | 263 M | Estado 7 + imagen 480x640 | Apache-2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot (p. ej. `lerobot/act_*`) | Action Chunking Transformer | no disponible | Estado + imagen | Apache-2.0 (habitual) | Hugging Face |
| Políticas TDMPC / SAC de LeRobot | RL / control | no disponible | Estado (+ imagen según variante) | Apache-2.0 (habitual) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a tipo de método, licencia y disponibilidad; los parámetros y contextos de las alternativas no están confirmados en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset contiene solo 18 episodios de una única tarea y un único objeto ("manzana"), por lo que la política está fuertemente sesgada hacia esa posición, iluminación y configuración de cámara.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de generar trayectorias no válidas fuera de la distribución de entrenamiento (objetos distintos, posiciones nuevas, cambios de iluminación).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; la tarea está fijada en inglés y no admite instrucciones en lenguaje natural variables.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero el modelo se distribuye sin garantías y sin evaluación publicada; el usuario asume el riesgo de despliegue.
- Sin resultados de evaluación: no hay tasas de éxito en robot real, lo que impide estimar su fiabilidad en producción.
- Dependencia de hardware concreto: requiere robot MechArm 270 y cámara con la misma configuración (480x640, 30 FPS) y nombres de observación exactos; cualquier desviación invalida el despliegue.
- Tamaño del repositorio (18,9 GB) muy superior al de los pesos (~1 GB), lo que sugiere checkpoints intermedios; conviene revisar qué ficheros se descargan.
- Fecha de creación futura (2026-12-03) y autor sin historial ni descargas: tratar como artefacto experimental, no como modelo validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hack202612/diffusion_fix8_apple_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/hack202612/apple_v3_abc_fix8
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hack202612/apple_v3_abc_fix8
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
