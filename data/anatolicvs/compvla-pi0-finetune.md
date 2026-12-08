# anatolicvs/compvla-pi0-finetune

## Resumen

CompVLA-pi0-finetune es un conjunto de cuatro políticas de robótica de tipo vision-language-action (VLA) publicadas por el usuario anatolicvs, una por cada tarea del benchmark CompVLA. Cada política parte de los pesos de `lerobot/pi0_base` y se entrena mediante imitación sobre 100 demostraciones por tarea para producir, a partir de tres cámaras y una instrucción en lenguaje natural, un bloque de 25 acciones de 26 dimensiones que incluyen tanto el movimiento del brazo como su rigidez (compliance). El modelo resuelve el problema del control de fuerza en manipulación con contacto rico, donde los VLA convencionales fallan al no modelar la rigidez variable.

La relevancia del modelo es doble: por un lado reproduce el método CompVLA de Kim et al. (2026) con el código oficial, y por otro publica pesos listos para usar en cuatro tareas concretas (Dispense, Erase, Pivot y PnP) sobre un robot Franka. El repositorio ocupa 32,7 GB e incluye pesos en safetensors, configuraciones de preprocesado y postprocesado, trazas de entrenamiento y muestras de validación. La licencia es Gemma, heredada del modelo base, lo que condiciona su uso comercial.

El modelo está pensado para investigadores y desarrolladores de robótica que necesiten evaluar políticas de manipulación con control de compliance sin reentrenar desde cero. No es un modelo de propósito general ni un chatbot: su única salida son acciones motoras y rigideces para un brazo Franka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0 con experto de compliance y flow matching |
| Parametros totales | 4,08 mil millones (por tarea) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la política consume 3 imágenes de 480x640, un estado de 13 números y una instrucción) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (model.safetensors, 8,17 GB por tarea) |

## Arquitectura y entrenamiento

La arquitectura es una política VLA derivada de pi0, que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones basado en flow matching. La innovación de CompVLA es añadir un experto de compliance que predice, junto con cada acción, la rigidez del brazo para esa acción, de modo que el robot pueda adaptar la fuerza al contacto. La entrada son tres imágenes de 480x640 píxeles, un vector de estado de 13 números y una instrucción en inglés; la salida es un bloque de 25 acciones de 26 números cada una.

El entrenamiento se realizó con el código oficial `compvla/CompVLA` (commit `8393e22`, Apache-2.0) sobre el dataset CompVLA de Kim et al. (2026), con licencia CC BY 4.0. Se usaron los primeros 100 episodios de cada tarea (400 episodios, 100.492 fotogramas) y se reservaron 42 episodios (10.462 fotogramas) como conjunto de validación. Cada tarea se entrenó 100.000 pasos con batch de 32, semilla 1000, optimizador AdamW con learning rate pico de 2,5e-05 y decaimiento coseno hasta 2,5e-06, en bfloat16. El coste fue de una NVIDIA H200 por tarea, entre 92,1 y 92,7 horas por tarea (3,3 s por paso), ejecutando las cuatro tareas en paralelo.

## Capacidades

- Generación de bloques de 25 acciones de 26 dimensiones para un brazo Franka, incluyendo posición y rigidez (compliance) por acción.
- Percepción visual a partir de tres cámaras de 480x640 píxeles.
- Comprensión de instrucciones en inglés para seleccionar la tarea (Dispense, Erase, Pivot, PnP).
- Control de fuerza en manipulación con contacto rico, gracias al experto de compliance.
- Ejecución de cuatro tareas concretas de manipulación: dispensar un vaso, borrar una pizarra, pivotar una caja y hacer pick-and-place de cubos.
- No soporta tool calling, agentes multi-paso ni otras capacidades de texto: su salida es exclusivamente motora.

## Casos de uso

- Manipulación con contacto rico en laboratorio: el modelo predice la rigidez del brazo junto con el movimiento, lo que permite ensayar tareas de borrado o pulsado de botones sin un controlador de fuerza programado a mano.
- Pick-and-place de precisión: la tarea PnP coloca un cubo rojo centrado sobre uno amarillo; el modelo sirve para validar pipelines de percepción-acción en un banco de pruebas Franka.
- Benchmark de políticas VLA: los cuatro checkpoints permiten comparar métodos de imitación bajo las mismas condiciones de datos y hardware.
- Reproducción de investigación: el repositorio incluye `train_config.json` y trazas de entrenamiento, por lo que se puede continuar el entrenamiento o auditar la curva de pérdida.
- Prototipado de control de compliance: el experto de compliance puede reutilizarse como referencia para diseñar controladores híbridos posición-fuerza en otras tareas.
- Evaluación de robustez visual: con tres cámaras y 480x640 de resolución, el modelo se puede usar para medir cómo afectan cambios de iluminación o punto de vista a la predicción de acciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre episodios de validación (open-loop action prediction). La fila "No contact" predice fuerza cero y sirve de referencia; la fila "Mean action" predice la acción media. Los intervalos son del 95 % sobre los episodios de validación.

| Tarea | Episodios validación | Error de fuerza a 100k pasos (N) | Error de fuerza a 10k pasos (N) | No contact (N) | Mean action (N) | Error de velocidad lineal (mm/s) |
|---|---|---|---|---|---|---|
| Dispense | 11 | 1,378 [1,076–1,705] | 1,437 | 2,847 | 3,656 | 30,3 |
| Erase | 7 | 2,211 [1,802–2,570] | 2,243 | 4,508 | 4,840 | 46,7 |
| Pivot | no disponible | 0,658 | no disponible | no disponible | no disponible | 51,4 |
| PnP | no disponible | 0,056 | no disponible | no disponible | no disponible | 31,9 |

No se han publicado en la información disponible resultados de benchmarks estándar de VLA (por ejemplo, success rate en simulación o en robot real) ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 8,17 GB en bfloat16 por tarea; con activaciones y tres cámaras de 480x640 se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 80 GB o H100 para entrenamiento o inferencia de alta frecuencia; RTX 4090 (24 GB) es suficiente para inferencia en bfloat16 o float16.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB; en GPUs de 16 GB puede requerir cuantización o reducción de resolución.
- Opciones de despliegue: LeRobot (`CompVLAPolicy.from_pretrained` y `make_pre_post_processors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento consumió 3,3 s por paso en una H200, pero no se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| compvla-pi0-finetune | 4,08 mil millones | 3 imágenes 480x640 + estado 13 + instrucción | VLA con compliance, 4 tareas Franka | gemma | Hugging Face, pesos safetensors |
| lerobot/pi0_base | no disponible | multimodal | VLA base de propósito general | gemma | Hugging Face |
| Políticas de imitación tipo ACT/DP | no disponible | imágenes + estado | manipulación sin compliance explícito | variable | LeRobot |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo ejecuta las cuatro tareas para las que fue entrenado; no generaliza a instrucciones nuevas.
- Entrenado únicamente en inglés; las instrucciones en otros idiomas no están soportadas.
- Los resultados son de predicción de acciones en open-loop sobre episodios de validación; no se publican tasas de éxito en robot real.
- El error de fuerza en Erase (2,211 N) es alto en términos absolutos y supera en algunas tareas la referencia de "Mean action", lo que indica que el control de fuerza no es fiable en todos los casos.
- Licencia Gemma: el uso comercial está sujeto a los términos de Gemma, que deben revisarse antes de desplegar el modelo en producción.
- Riesgo de alucinación motora: al ser una política de imitación, puede generar acciones fuera de distribución ante cambios de iluminación, posición de cámara u objetos no vistos.
- El repositorio ocupa 32,7 GB (cuatro tareas), lo que complica su despliegue en entornos con almacenamiento limitado.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo visual hereda los sesgos de los datos de demostración.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/compvla-pi0-finetune
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Paper CompVLA (arXiv 2609.23614): https://arxiv.org/abs/2609.23614
- Página del proyecto CompVLA: https://compvla.github.io
- Código de entrenamiento: https://github.com/compvla/CompVLA (commit `8393e22`)
- Dataset de validación: https://huggingface.co/datasets/anatolicvs/compvla-heldout-lerobot
