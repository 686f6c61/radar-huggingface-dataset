# Dongkkka/fastwam-sh5-right-task905

## Resumen

FastWAM SH5 task 905 es una política robótica de imitación (vision-language-action) especializada en una única tarea de manipulación bimanual con la mano derecha: coger una compresa sanitaria blanca de una caja y sostenerla. Lo desarrolla el usuario Dongkkka (Universidad de Dongguk) y se distribuye como un fine-tune del modelo base `lerobot/fastwam_base`, sobre la librería LeRobot. El modelo combina percepción visual (cámara de cabeza izquierda), propiocepción (posiciones articulares) y lectura táctil cruda (45 taxels) para predecir 16 objetivos absolutos de posición articular a 30 Hz: 7 articulaciones del brazo y 20 de la mano.

Técnicamente es un modelo de flujo de acciones (action flow matching) construido sobre un experto vídeo de la familia Wan, con el VAE visual y el codificador de texto UMT5 congelados durante el ajuste fino. Solo se actualizaron las proyecciones de embodiment, el codificador propioceptivo y los últimos cuatro bloques del transformer de acciones. Con 6.021 millones de parámetros y un repositorio de 12 GB, es un checkpoint de investigación orientado a evaluación offline, no a despliegue en producción.

Su relevancia es acotada: es un ejemplo de política táctil-visomotora de código abierto para un robot específico (plataforma SH5, presumiblemente un brazo con mano antropomórfica de 20 articulaciones), con métricas de replay offline publicadas y advertencias explícitas de que la integración en robot real, la latencia en Jetson y el éxito de la tarea aún no se han validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action flow matching sobre experto vídeo (familia Wan) con VAE visual y encoder de texto UMT5; transformer de acciones con proyecciones de embodiment |
| Parametros totales | 6.021.013.723 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de acción de 16 frames a 30 Hz) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política de imitación que predice acciones mediante flow matching condicionado por observaciones multimodales. La entrada visual es un frame RGB de 192 × 320 de la cámara de cabeza izquierda, codificado con latentes VAE de primer frame; a ello se suman las posiciones articulares activas y 45 lecturas táctiles crudas. El backbone de generación de acciones es un transformer que se apoya en un experto vídeo preentrenado de la familia Wan y en el codificador de texto UMT5 para la instrucción de tarea. Durante el fine-tune se congelaron el experto vídeo y el encoder UMT5; solo se actualizaron las proyecciones de embodiment, el codificador propioceptivo y los últimos cuatro bloques del transformer de acciones.

El entrenamiento usó 78 episodios de demostración de la parte activa (mano derecha) y nueve episodios reservados para validación. Se empleó un stride de cuatro frames grabados y las acciones conservan su cadencia original de 30 Hz. La selección del checkpoint se hizo por pérdida de flow en validación, eligiendo la actualización 1638. El proceso está documentado en un run de Weights & Biases.

## Capacidades

- Predicción de 16 objetivos absolutos de posición articular a 30 Hz: 7 articulaciones del brazo derecho y 20 de la mano derecha.
- Condicionamiento visomotor: usa RGB de cámara de cabeza izquierda a 192 × 320.
- Condicionamiento propioceptivo: posiciones articulares activas como entrada.
- Percepción táctil: integra 45 lecturas crudas de presión de la mano activa (HandPressures).
- Condicionamiento por instrucción en lenguaje natural mediante UMT5 (la instrucción de la tarea está fijada en `contract.json`).
- Ejecución unilateral con mapeo de E/S nombrado (`cyclo_io_mapping.json`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en manipulación táctil: reproducir el experimento de recogida y sostenido de un objeto blando con realimentación de presión, usando el checkpoint como referencia para estudiar la contribución de la señal táctil (los ablations shuffled y hold del autor permiten comparar).
- Evaluación offline de políticas VLA: usar el protocolo de replay con 108 ventanas reservadas y métricas MAE en radianes para comparar variantes de arquitectura o de preprocesado sin necesidad de robot físico.
- Benchmark de fusión multimodal: emplear el modelo como baseline que combina visión, propiocepción y tacto, y medir el efecto de eliminar o perturbar cada modalidad.
- Desarrollo de pipelines LeRobot/Cyclo: servir de ejemplo de integración de un predictor FastWAM con preprocesador y postprocesador almacenados y dependencias fijadas por commit.
- Estudio de eficiencia de fine-tune: analizar el ajuste selectivo (solo proyecciones, encoder propioceptivo y últimos cuatro bloques) como estrategia de bajo coste sobre un experto vídeo congelado.
- Pruebas de integración en robot real: validar latencia en Jetson y éxito de la tarea en la plataforma SH5, tareas que el autor deja explícitamente pendientes.

## Benchmarks y rendimiento

El autor publica únicamente métricas de replay offline (MAE en radianes sobre 108 ventanas reservadas de 16 frames de acción), comparando la entrada observada con dos controles: presión barajada (otro punto del mismo episodio) y hold (repetir la posición articular medida actual).

| Entrada | MAE brazo (rad) | MAE dedos (rad) |
|---|---:|---:|
| observada | 0,02489 | 0,01900 |
| presión barajada | 0,03038 | 0,02916 |
| hold | 0,03744 | 0,04763 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de robótica como LIBERO) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 6.021 millones de parámetros en safetensors, el peso en fp32 ronda los 24 GB y en fp16 unos 12 GB, a lo que hay que sumar el VAE Wan, el encoder UMT5 y el tokenizador descargados de sus revisiones upstream, por lo que el consumo real será superior.
- GPU recomendadas: no disponible. Por tamaño de pesos, un despliegue en fp16 requiere al menos una GPU de 24 GB (RTX 4090, A10G, L4 en cuantización) y probablemente A100/H100 si se mantiene el stack completo en fp32.
- ¿Cabe en GPU de consumo? El checkpoint en fp16 podría caber en una RTX 4090 de 24 GB, pero el conjunto con VAE y encoder de texto probablemente no sin cuantización; no hay datos confirmados.
- Opciones de despliegue: LeRobot y Cyclo en los commits fijados en `training_receipt.json`, con el predictor FastWAM fijado. El autor menciona una entrada de UI de Cyclo mediante el parche `deployment/cyclo_sh5_fastwam.patch` y definiciones de mensajes `robotis_interfaces` en el SDK Zenoh. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala explícitamente que la latencia en Jetson aún requiere validación.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas concretas (parámetros, contexto, rendimiento y licencia de los modelos comparables no están disponibles). Como referencia de categoría, podría situarse frente a otras políticas VLA de LeRobot (por ejemplo, familias ACT o Diffusion Policy), pero no se dispone de sus especificaciones en esta ficha para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastWAM SH5 task 905 | 6.021 M | no disponible | MAE offline 0,0249 / 0,0190 rad | no disponible | Hugging Face |
| Alternativas VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea y una única instrucción ("Use the right hand to pick up a white sanitary pad from the box and hold it"); no generaliza a otras tareas sin reentrenamiento.
- Solo ejecución unilateral derecha: no se documenta soporte para la mano izquierda ni para coordinación bimanual.
- Validación incompleta: el autor indica que la integración en robot, la latencia en Jetson, el replay en sombra y el éxito real de la tarea aún no se han validado; solo hay evaluación offline.
- Dependencias frágiles: requiere commits concretos de Cyclo y LeRobot, revisiones upstream específicas del VAE Wan y del encoder UMT5, además de parches y definiciones de mensajes; cualquier desviación puede romper la inferencia.
- Dataset pequeño: 78 episodios de entrenamiento y 9 de validación, lo que limita la robustez ante variaciones de iluminación, posiciones de objetos o condiciones de la mesa.
- Sesgos y alucinación: no hay información publicada sobre sesgos; en políticas de imitación el riesgo equivalente es la extrapolación errónea fuera de la distribución de demostraciones, que puede producir movimientos inseguros.
- Licencia no disponible: no se puede confirmar el uso comercial; tratar como restringido hasta verificarlo con el autor y con la licencia del modelo base `lerobot/fastwam_base`.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Sin datos de cuantización ni de formatos alternativos a safetensors, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/fastwam-sh5-right-task905
- Modelo base: https://huggingface.co/lerobot/fastwam_base
- Run de entrenamiento (Weights & Biases): https://wandb.ai/daniel73919-dongguk-university/sh5-fastwam-whitepad/runs/py9czk9p
- Librería LeRobot: https://github.com/huggingface/lerobot
- Cyclo (proyecto referenciado para inferencia): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
