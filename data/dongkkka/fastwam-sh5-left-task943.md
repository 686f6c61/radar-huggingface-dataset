# Dongkkka/fastwam-sh5-left-task943

## Resumen

FastWAM SH5 (task 943, mano izquierda) es una política robótica de imitación publicada por el usuario Dongkkka (Dongguk University) en Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/fastwam_base`, un modelo de acción visual-táctil que combina un experto de vídeo (VAE de Wan) con un codificador de texto UMT5 congelados, y que predice acciones motoras a partir de observaciones multimodales. El modelo está empaquetado en la librería LeRobot y su pipeline es `robotics`.

El modelo resuelve una tarea muy concreta de manipulación: coger un apósito sanitario blanco de una caja con la mano izquierda y sostenerlo. Para ello predice 16 objetivos absolutos de posición articular a 30 Hz, cubriendo 7 articulaciones del brazo y 20 de la mano izquierda, a partir de RGB de la cámara de cabeza, posiciones articulares activas y 45 lecturas táctiles crudas. Es relevante como ejemplo de política viso-táctil de extremo a extremo con integración de flujo de acciones (action flow matching) sobre un backbone de vídeo generativo.

Con 6.021.013.723 parámetros totales y un repositorio de 12 GB, es un modelo de gran tamaño para robótica, aunque la mayor parte corresponde a los componentes congelados (VAE de Wan y UMT5). El checkpoint está pensado para despliegue con Cyclo y LeRobot en revisiones fijadas, y solo ha sido evaluado offline; la integración en robot real aún no está validada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política viso-táctil basada en experto de vídeo (Wan VAE) + codificador de texto UMT5 + transformer de acciones con flow matching |
| Parámetros totales | 6.021.013.723 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Frecuencia de acción | 30 Hz |
| Dimensión de acción | 16 objetivos (7 brazo + 20 mano izquierda, según model card) |
| Entrada visual | RGB 192 × 320 (cámara de cabeza izquierda) |
| Entrada táctil | 45 lecturas crudas |
| Modelo base | lerobot/fastwam_base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de política de imitación construida sobre un backbone generativo de vídeo. El experto de vídeo (VAE de Wan) y el codificador de texto UMT5 se mantuvieron congelados durante el fine-tuning. La parte entrenada incluye las proyecciones de embodiment, el codificador propioceptivo y los últimos cuatro bloques del transformer de acciones. El entrenamiento empleó action flow matching, una variante de flow matching aplicada directamente al espacio de acciones, con latentes VAE del primer fotograma y un stride de entrada de cuatro fotogramas grabados. Los objetivos de acción conservan su cadencia original de 30 Hz.

El fine-tuning se realizó con las demostraciones del lado activo: 78 episodios de entrenamiento y nueve episodios reservados para validación. La selección del checkpoint se hizo por pérdida de flow sobre el conjunto reservado, escogiendo la actualización 2790. La instrucción de tarea es fija ("Use the left hand to pick up a white sanitary pad from the box and hold it"), y los nombres de ejes taxel y coordenadas de acción están definidos en `contract.json`. El modelo se distribuye con un recibo de entrenamiento (`training_receipt.json`) que fija las revisiones de Cyclo y LeRobot necesarias para la inferencia.

## Capacidades

- Predicción de acciones motoras de manipulación: 16 objetivos absolutos de posición articular a 30 Hz (7 articulaciones de brazo y 20 de mano izquierda).
- Fusión multimodal de RGB de cabeza, estado propioceptivo (JointState) y 45 lecturas táctiles crudas (HandPressures).
- Condicionamiento por instrucción de lenguaje natural mediante el codificador UMT5 congelado.
- Ejecución unilateral específica de la mano izquierda, con mapeo de E/S nombrado (`cyclo_io_mapping.json`).
- Integración con LeRobot y Cyclo mediante preprocesador y postprocesador almacenados en el checkpoint.
- No soporta tool calling, agentes multi-paso ni generación de texto libre; es una política de robótica, no un modelo de lenguaje conversacional.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica de laboratorio: recogida y sujeción de objetos blandos (apósitos) desde una caja con la mano izquierda, usando RGB y señal táctil para regular la prensión.
- Investigación en políticas viso-táctiles: servir como referencia reproducible de fine-tuning de FastWAM sobre una tarea concreta, con recibo de entrenamiento y métricas offline publicadas.
- Evaluación de arquitecturas de flow matching en robótica: comparar el rendimiento de action flow matching frente a políticas de regresión directa en tareas de prensión.
- Replay offline y análisis de sensibilidad táctil: el modelo incluye experimentos de presión barajada y de mantener la posición actual, útiles para estudiar la dependencia de la señal táctil.
- Base para transferencia a tareas similares: al partir de `lerobot/fastwam_base`, puede reutilizarse el pipeline de fine-tuning con nuevas demostraciones del lado activo.
- Integración en banco de pruebas Cyclo: el paquete incluye un parche de despliegue y definiciones de mensajes `robotis_interfaces` para ejecutar la política en la interfaz Cyclo.
- Docencia y reproducibilidad: ejemplo completo de contrato de entrada/salida (`contract.json`), checkpoint y métricas para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

La model card publica un único conjunto de métricas de replay offline: error absoluto medio en radianes sobre 108 ventanas reservadas de 16 fotogramas de acción cada una, comparando la entrada observada con variantes degradadas (presión barajada y mantener posición).

| Entrada | MAE brazo (rad) | MAE dedos (rad) |
|---|---:|---:|
| observada | 0,01958 | 0,02011 |
| presión barajada | 0,02838 | 0,03854 |
| mantener posición | 0,02357 | 0,05717 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otras políticas en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6.021 M de parámetros en safetensors y repo de 12 GB, la inferencia en precisión completa requiere del orden de decenas de GB, aunque parte del peso corresponde a componentes congelados que podrían descargarse tras la inicialización.
- GPU recomendadas: no disponibles en la información. Por tamaño, cabría esperar A100/H100 o GPUs de 24 GB o más en cuantización, pero no está confirmado.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del checkpoint (12 GB) sugiere que no en configuraciones de gama baja sin cuantización.
- Opciones de despliegue: Cyclo + LeRobot en las revisiones fijadas en `training_receipt.json`; el paquete incluye `deployment/cyclo_sh5_fastwam.patch` y `deployment/README.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica explícitamente que la latencia en Jetson aún requiere validación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas robóticas (por ejemplo, otras variantes de FastWAM, ACT, Diffusion Policy o RT-2), ni datos de rendimiento que permitan una comparación rigurosa. El único punto de referencia es el modelo base `lerobot/fastwam_base`, del que este checkpoint es un fine-tuning.

## Limitaciones y advertencias

- Evaluación exclusivamente offline: la model card indica que la integración en robot, la latencia en Jetson, el replay en sombra y el éxito real de la tarea aún requieren validación.
- Tarea única y altamente específica: solo predice la tarea 943 con instrucción fija; no es un modelo generalista.
- Dependencia de revisiones fijadas de Cyclo y LeRobot, además de las revisiones upstream del VAE de Wan, UMT5 y tokenizer; cualquier desviación puede romper la inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles; la instrucción está en inglés y el soporte multilingüe no está documentado.
- Riesgo de alucinación en el sentido de acciones incorrectas fuera de distribución: no hay datos sobre robustez ante cambios de iluminación, posición de cámara u objetos distintos.
- Sensibilidad a la señal táctil: el experimento de presión barajada muestra un aumento del MAE (de 0,02011 a 0,03854 en dedos), lo que sugiere dependencia de la calidad táctil.
- Sesgos: no documentados; al tratarse de un dataset pequeño (78 episodios), el modelo puede sobreajustar a las condiciones de recogida.
- Sin métricas de éxito en tarea real, solo error de replay offline.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/fastwam-sh5-left-task943
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Run de entrenamiento (WandB): https://wandb.ai/daniel73919-dongguk-university/sh5-fastwam-whitepad/runs/whsmuo5q
- Repositorio LeRobot: no disponible en la información
- Repositorio Cyclo: no disponible en la información
- Paper: no disponible en la información
