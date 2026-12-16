# IanHHH698/dp_train_umi_data_docker

## Resumen

`IanHHH698/dp_train_umi_data_docker` es una política de imitación robótica basada en Diffusion Policy, publicada en Hugging Face Hub por el usuario IanHHH698 y entrenada con la librería LeRobot 0.7.0. El modelo implementa el método Diffusion Policy (Chi et al., 2023), que formula el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multimodales y suaves, lo que resulta especialmente adecuado para tareas de manipulación con contacto físico rico.

La política está pensada para el robot `fastumi_handheld` con una única cámara frontal y fue entrenada sobre el dataset `IanHHH698/pick_teapot_v1_combined_mask_umi_to_lerobot` (180 episodios, 52.751 fotogramas a 20 FPS). Aunque el nombre del dataset sugiere la tarea de recoger una tetera, la model card declara la tarea `closed_drawer`, lo que constituye una inconsistencia a tener en cuenta.

Con 76.495.884 parámetros, un repositorio de 0,6 GB y pesos en formato safetensors, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware de robótica, no a despliegue en servidores de lenguaje. Su relevancia radica en ser un ejemplo reproducible del flujo completo de LeRobot: grabación de datos con UMI, conversión a formato LeRobot, entrenamiento de una política de difusión y rollout en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 76.495.884 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 |
| Tipo de robot | fastumi_handheld |
| Camaras | front |
| Entrada observation.state | STATE, shape (16,) |
| Entrada observation.images.front | VISUAL, shape (3, 224, 224) |
| Salida action | ACTION, shape (10,) |
| Tamano del repositorio | 0,6 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: un proceso de difusión que modela la distribución condicional de secuencias de acción dado el estado del robot y la observación visual. La entrada combina un vector de estado de 16 dimensiones con una imagen RGB de 224x224 píxeles procedente de la cámara frontal; la salida es un vector de acción de 10 dimensiones. Esta formulación produce trayectorias de acción suaves y multimodales, lo que reduce el modo-averaging típico de las políticas deterministas en tareas de manipulación con contacto.

El entrenamiento se realizó con LeRobot 0.7.0 durante 100.000 pasos, con batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000. El dataset de entrenamiento contiene 180 episodios y 52.751 fotogramas a 20 FPS, procedentes de datos UMI convertidos al formato LeRobot y combinados con máscaras. No se documenta el número de tokens ni la composición detallada del dataset, ni si hubo etapas de refinamiento posteriores al entrenamiento por imitación.

## Capacidades

- Generación de trayectorias de acción para control visuomotor en robot real.
- Manipulación con contacto físico rico gracias a la naturaleza generativa de la política.
- Condicionamiento sobre una imagen RGB frontal de 224x224 y un vector de estado de 16 dimensiones.
- Producción de acciones de 10 dimensiones compatibles con el robot `fastumi_handheld`.
- Integración nativa con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recogida de objetos en robot de mano: la política puede ejecutar la tarea declarada (`closed_drawer`) sobre el robot `fastumi_handheld` mediante `lerobot-rollout`, aprovechando la generación de trayectorias suaves de Diffusion Policy para manipulación con contacto.
- Investigación en imitación robótica: sirve como referencia reproducible del flujo UMI a LeRobot, con dataset, configuración de entrenamiento y política publicados en el mismo Hub.
- Punto de partida para fine-tuning: el repositorio puede reentrenarse con `lerobot-train --policy.type=diffusion` sobre nuevos datasets para adaptar la política a otras tareas de manipulación.
- Evaluación de pipelines de conversión de datos: permite validar la conversión de datos UMI combinados con máscaras al formato LeRobot comparando el rendimiento de la política resultante.
- Prototipado de control visuomotor en laboratorio: con 76,5 millones de parámetros y pesos safetensors de 0,6 GB, la política es lo bastante pequeña para iterar rápidamente en experimentos de laboratorio con una sola cámara.
- Benchmark interno de Diffusion Policy: puede utilizarse como baseline para comparar variantes de arquitectura o de representación de observaciones en tareas de manipulación con contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,5 millones de parámetros en safetensors y un repositorio de 0,6 GB, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, por lo que se asume una GPU NVIDIA, pero no se especifica modelo.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta una lista concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 20 FPS, pero no se publica latencia de inferencia de la política.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, la política se enmarca en la familia Diffusion Policy de LeRobot, pero no se ofrecen métricas que permitan compararla con alternativas como ACT o políticas basadas en transformers.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IanHHH698/dp_train_umi_data_docker | 76.495.884 | no aplica | no disponible | no disponible | Hugging Face Hub |
| Alternativas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |
| ACT (Action Chunking Transformer) en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |

## Limitaciones y advertencias

- La licencia no está especificada ("More Information Needed"), por lo que no se puede asumir uso comercial sin consultar al autor.
- No hay resultados de evaluación en robot real, de modo que el rendimiento real de la política es desconocido.
- Existe una inconsistencia entre el nombre del dataset (`pick_teapot_v1...`) y la tarea declarada en la model card (`closed_drawer`); conviene verificar cuál es la tarea real antes de desplegar.
- La política está condicionada a un robot concreto (`fastumi_handheld`) y a una cámara frontal con resolución 224x224; cambiar de robot, de cámara o de resolución probablemente degrada el rendimiento.
- El dataset de entrenamiento es pequeño (180 episodios, 52.751 fotogramas), lo que limita la generalización a posiciones de objeto, iluminación o distractores no vistos.
- Riesgo de sobreajuste al entorno de grabación y de fallo ante cambios de dominio; no se documentan pruebas de robustez.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni multilingüismo.
- El repositorio se creó y actualizó en la misma fecha (2026-12-16), sin historial de versiones que permita evaluar su evolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IanHHH698/dp_train_umi_data_docker
- Dataset de entrenamiento: https://huggingface.co/datasets/IanHHH698/pick_teapot_v1_combined_mask_umi_to_lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=IanHHH698/pick_teapot_v1_combined_mask_umi_to_lerobot
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
