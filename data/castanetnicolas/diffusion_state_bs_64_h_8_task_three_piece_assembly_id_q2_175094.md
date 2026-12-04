# castanetnicolas/diffusion_state_BS_64_H_8_TASK_three_piece_assembly_ID_q2_175094

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el método Diffusion Policy y empaquetada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica real. No es un modelo de lenguaje: es una política de robótica que consume el estado del robot (9 dimensiones) y el estado del entorno (42 dimensiones) y produce comandos de acción de 7 dimensiones para un brazo Franka Emika Panda. El modelo trata el control como un proceso generativo de difusión, lo que le permite producir trayectorias de acción suaves y multimodales, especialmente útil en tareas de manipulación con contacto rico.

El modelo ha sido entrenado sobre el dataset MimicGen `three_piece_assembly_d1_state_objects`, con 200 episodios y 67.101 fotogramas a 20 FPS, para la tarea de insertar dos piezas en una base de forma secuencial. Con 250.669.703 parámetros y un tamaño de repositorio de 1,0 GB, es un modelo de tamaño medio orientado a inferencia en tiempo real sobre hardware de escritorio con GPU.

Su relevancia actual radica en que ejemplifica el flujo de trabajo moderno de LeRobot: entrenamiento reproducible con hiperparámetros documentados, pesos en safetensors y un comando de despliegue directo (`lerobot-rollout`) para ejecutar la política en un robot físico. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo basado en difusión) |
| Parametros totales | 250.669.703 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; horizonte de predicción H=8 pasos según el nombre del repo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | panda (Franka Emika Panda) |
| Entradas | observation.state (9,), observation.environment_state (42,) |
| Salidas | action (7,) |
| Librería | lerobot 0.6.1 |
| Tarea | "Insert the first piece into the base, then insert the second piece on top of it." |

## Arquitectura y entrenamiento

La política sigue el método Diffusion Policy (Chi et al., 2023, arXiv:2303.04137), que formula el control visuomotor como un proceso de difusión generativo: en lugar de predecir una única acción de forma determinista, el modelo aprende a denoizar trayectorias de acción completas, lo que le permite representar distribuciones multimodales de comportamiento y generar movimientos suaves y coherentes. El nombre del repositorio indica un batch size de 64 y un horizonte de predicción de 8 pasos (H_8). La entrada combina el estado propioceptivo del robot (9 dimensiones) con el estado del entorno (42 dimensiones), lo que sugiere que la política se apoya en información de estado de los objetos en lugar de (o además de) imágenes de cámara.

El entrenamiento se realizó con LeRobot 0.6.1 durante 200.000 pasos, con optimizador Adam, learning rate 0,0001, batch size 64 y semilla 1000, sobre el dataset MimicGen `three_piece_assembly_d1_state_objects` (200 episodios, 67.101 fotogramas, 20 FPS). No se documenta en la model card el uso de RLHF, DPO ni ningún proceso de ajuste posterior; se trata de aprendizaje por imitación supervisado puro sobre demostraciones. No se especifica el número de tokens ni la composición detallada del dataset más allá de la tarea y las métricas de episodios y fotogramas.

## Capacidades

- Control visuomotor de un brazo Franka Panda para tareas de ensamblaje con contacto rico.
- Generación de trayectorias de acción multimodales y suaves mediante difusión, adecuadas para inserción de piezas.
- Consumo de estado propioceptivo (9 dimensiones) y estado del entorno (42 dimensiones) como observaciones.
- Producción de acciones de 7 dimensiones (típicamente 6 articulaciones más pinza en un Panda).
- Ejecución en tiempo real mediante `lerobot-rollout` con estrategia base.
- Reentrenamiento y ajuste con `lerobot-train` sobre nuevos datasets en formato LeRobot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Ensamblaje de precisión en línea de producción: la política inserta piezas secuencialmente en una base, aprovechando la generación de trayectorias suaves de Diffusion Policy para minimizar fuerzas de contacto y fallos de inserción.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un entrenamiento Diffusion Policy con hiperparámetros documentados y dataset público, útil para comparar variantes de arquitectura o de datos.
- Prototipado rápido de tareas de manipulación: con `lerobot-rollout` y un robot Panda calibrado, se puede validar la política en un entorno de laboratorio en minutos, sin reentrenar.
- Generación de datos sintéticos y aumento de datasets: la política puede ejecutarse para producir rollouts que alimenten posteriores entrenamientos o análisis de robustez.
- Benchmarking de hardware robótico: al tener un tamaño de 250 M de parámetros y pesos safetensors de 1 GB, permite medir latencia de inferencia y throughput en distintas GPU dentro de un pipeline de control a 20 FPS.
- Educación y formación en robótica: el flujo completo (dataset MimicGen, entrenamiento LeRobot, despliegue en Panda) constituye un caso didáctico end-to-end para cursos de aprendizaje por imitación.
- Base para fine-tuning en tareas de inserción similares: al estar bajo Apache 2.0, se puede adaptar a nuevas geometrías de piezas o a variantes del entorno con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real, ni de métricas de error de acción, ni de comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 250,7 M de parámetros en safetensors (aproximadamente 1 GB en fp32), la inferencia cabe holgadamente en GPU de consumo. En fp16 el peso ronda los 0,5 GB, aunque el repositorio ocupa 1,0 GB por incluir posiblemente optimizador y otros artefactos.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM es suficiente para la inferencia; para entrenamiento se recomienda una RTX 3090/4090 o superior (A100/H100 para entrenamientos largos o con batch grande).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset se grabó a 20 FPS, lo que sugiere que el bucle de control debe operar en ese orden de magnitud, pero no se publican mediciones de latencia por paso de difusión.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_state_BS_64_H_8_TASK_three_piece_assembly_ID_q2_175094 | Diffusion Policy (LeRobot) | 250,7 M | H=8 pasos (según nombre del repo) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | Action Chunking Transformer (LeRobot) | no disponible | no disponible | Apache 2.0 (habitual en LeRobot) | Hugging Face / LeRobot |
| Políticas TDMPC / VQ-BeT en LeRobot | Model-based / discretización de acciones | no disponible | no disponible | Apache 2.0 (habitual en LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy original (Chi et al.) | Diffusion Policy (referencia) | no disponible | no disponible | no disponible | Paper y código en el repositorio original |

La comparación cuantitativa con alternativas no está disponible: no se han publicado tasas de éxito ni métricas de rendimiento para esta política, y las alternativas de LeRobot no ofrecen aquí datos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones en robot real; se desconoce la tasa de éxito y la robustez ante variaciones de posición, iluminación o distractores.
- Entrenada para una tarea y un robot concretos (Panda, ensamblaje de tres piezas); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Depende de las claves de observación exactas (`observation.state`, `observation.environment_state`) y de la configuración de cámaras del entorno de entrenamiento; un desajuste en nombres o calibración provoca fallos en el despliegue.
- El dataset de entrenamiento es limitado (200 episodios, 67.101 fotogramas) y procede de MimicGen, lo que puede introducir sesgos hacia las distribuciones de posiciones y objetos simulados o generados.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución en estados no vistos durante el entrenamiento.
- No es un modelo de lenguaje: no soporta idiomas, tool calling ni razonamiento simbólico; cualquier uso en esos contextos es inadecuado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- El repositorio no incluye demo en vídeo ni resultados de evaluación, lo que dificulta la verificación previa a su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_64_H_8_TASK_three_piece_assembly_ID_q2_175094
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
