# castanetnicolas/diffusion_state_BS_64_H_8_TASK_three_piece_assembly_ID_q1_175093

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el método Diffusion Policy sobre el framework LeRobot de Hugging Face. No es un modelo de lenguaje: es una política de imitación para robótica manipulativa que trata el control como un proceso generativo de difusión, produciendo trayectorias de acción suaves y multimodales. El autor es el usuario castanetnicolas y el modelo se publicó en noviembre de 2026 bajo licencia Apache 2.0.

El modelo resuelve una tarea concreta: el ensamblaje de tres piezas sobre una base, con instrucción textual "Insert the first piece into the base, then insert the second piece on top of it". Está entrenado sobre 200 episodios y 67.101 fotogramas de un dataset de tipo MimicGen, a 20 FPS, y opera sobre un robot Franka Panda. La entrada combina el estado del robot (9 dimensiones) y un estado de entorno (42 dimensiones), sin observaciones visuales explícitas en las features declaradas, y la salida es un vector de acción de 7 dimensiones.

Con 250.669.703 parámetros y un repositorio de 1,0 GB en safetensors, es una política de tamaño medio pensada para inferencia en tiempo real sobre hardware de sobremesa. Su relevancia actual radica en que ejemplifica el flujo LeRobot de extremo a extremo: dataset público, entrenamiento reproducible, pesos publicados y comando de despliegue directo sobre un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 250.669.703 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; horizonte de predicción de 8 pasos según el identificador del modelo, H_8) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; recibe una instrucción textual en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | Franka Panda (`panda`) |
| Entradas | `observation.state` (9,), `observation.environment_state` (42,) |
| Salidas | `action` (7,) |
| Dataset de entrenamiento | castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects (200 episodios, 67.101 fotogramas, 20 FPS) |
| Pasos de entrenamiento | 200.000 |
| Batch size | 64 |
| Optimizador | Adam |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.1 |
| Tamaño del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

La política sigue el método Diffusion Policy (Chi et al., 2023), que formula el control visuomotor como un proceso de difusión generativo: en lugar de regresar una acción única, el modelo aprende a denoizar una secuencia de acciones condicionada por el estado observado, lo que le permite representar distribuciones multimodales de comportamiento y generar trayectorias suaves y coherentes en el tiempo. El identificador del repositorio indica un horizonte de predicción de 8 pasos (H_8) y un batch size de 64 (BS_64), coherentes con la configuración de entrenamiento declarada.

El entrenamiento se realizó con LeRobot 0.6.1 durante 200.000 pasos, con optimizador Adam, learning rate 1e-4 y semilla 1000, sobre el dataset MimicGen de ensamblaje de tres piezas. Dicho dataset contiene 200 episodios y 67.101 fotogramas a 20 FPS, con estado del robot y estado de entorno como observaciones. No se documenta en la model card el uso de RLHF, DPO ni ningún proceso de ajuste posterior; se trata de aprendizaje por imitación supervisado puro. Tampoco se detalla la composición exacta del dataset más allá de la tarea y las cifras de episodios y fotogramas.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un robot Franka Panda en una tarea de ensamblaje de precisión.
- Control visuomotor condicionado por estado: consume `observation.state` (9,) y `observation.environment_state` (42,).
- Producción de acciones suaves y multimodales gracias al proceso de difusión, adecuado para manipulación con contacto rico.
- Ejecución condicionada por instrucción textual en inglés ("Insert the first piece into the base, then insert the second piece on top of it").
- Despliegue en tiempo real mediante el comando `lerobot-rollout` con estrategia base.
- Entrenamiento reproducible y reentrenable con `lerobot-train` sobre el mismo dataset u otros.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión integrada declarada, audio ni otras capacidades generativas generales.

## Casos de uso

- Ensamblaje de precisión en línea de producción: la política ejecuta la inserción de dos piezas sobre una base con trayectorias suaves generadas por difusión, adecuada para tareas de encaje con tolerancias ajustadas donde el control por regresión tiende a fallar.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de Diffusion Policy sobre el mismo dataset MimicGen, con configuración de entrenamiento documentada (200.000 pasos, Adam, lr 1e-4).
- Benchmark de manipulación con contacto: el ensamblaje de tres piezas es una tarea representativa de contacto rico; la política permite medir tasas de éxito y comparar con otros métodos de imitación.
- Prototipado rápido sobre robot real: el comando `lerobot-rollout` con `--strategy.type=base` permite desplegar la política en un Panda en minutos, sin reentrenamiento, para validar el pipeline antes de escalar.
- Generación de datos sintéticos y aumento de dataset: las trayectorias generadas pueden registrarse y usarse para ampliar el dataset original o para entrenar políticas derivadas.
- Docencia y formación en robótica: ejemplo completo y ligero (1,0 GB, 250 M de parámetros) del flujo LeRobot de dataset, entrenamiento y despliegue, apto para cursos prácticos de aprendizaje por imitación.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0 y en formato safetensors, puede reentrenarse con `lerobot-train` sobre datasets propios de ensamblaje con la misma morfología de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de evaluación vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 250,7 M de parámetros en safetensors (aproximadamente 1,0 GB en fp32), la inferencia cabe holgadamente en GPUs de consumo, estimándose por debajo de 2 GB en fp16 y alrededor de 1 GB en fp32, sin contar buffers intermedios del proceso de difusión.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para inferencia; para reentrenamiento se recomienda una RTX 3090, RTX 4090, A100 o H100 por el coste de 200.000 pasos con batch 64.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la política está pensada para control en tiempo real a 20 FPS según la tasa del dataset, pero no se publican mediciones de latencia por paso de difusión ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_state_BS_64_H_8 (este) | Diffusion Policy sobre LeRobot | 250,7 M | Horizonte de 8 pasos (según identificador) | Apache 2.0 | Hugging Face |
| Otras políticas Diffusion Policy en LeRobot | Diffusion Policy | no disponible | no disponible | habitualmente Apache 2.0 | Hugging Face |
| Políticas ACT en LeRobot | Action Chunking Transformer | no disponible | no disponible | habitualmente Apache 2.0 | Hugging Face |
| Políticas VQ-BeT / SmolVLA en LeRobot | diversas | no disponible | no disponible | habitualmente Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a tipo de método, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política en la tarea de ensamblaje.
- Entrenada exclusivamente sobre un dataset MimicGen de 200 episodios y 67.101 fotogramas; es probable un sobreajuste a las condiciones de ese dataset (posiciones, iluminación, disposición de objetos).
- La instrucción textual está fijada en inglés y la política está condicionada a una única tarea; no generaliza a otras instrucciones ni a otros objetos sin reentrenamiento.
- Diseñada para el robot Franka Panda; no es portable directamente a otras morfologías sin adaptar las dimensiones de estado y acción.
- No se documentan sesgos específicos, pero al ser una política de imitación hereda los sesgos y las limitaciones de las demostraciones humanas del dataset.
- Riesgo de fallo en condiciones fuera de distribución (nuevas posiciones de objetos, oclusión, cambios de iluminación); la model card sugiere reportar estos factores en la evaluación, que aquí no existe.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece ninguna garantía de funcionamiento ni soporte del autor.
- El repositorio tiene un uso muy bajo (29 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que sugiere un artefacto de experimentación más que una política validada en producción.
- No se publican datos de latencia, robustez ni seguridad física; en un robot real debe evaluarse con protocolos de parada de emergencia y límites de fuerza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_64_H_8_TASK_three_piece_assembly_ID_q1_175093
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
