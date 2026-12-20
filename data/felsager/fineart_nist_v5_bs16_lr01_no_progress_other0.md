# felsager/fineart_nist_v5_bs16_lr01_no_progress_other0

## Resumen

FineART-VLA es una política robótica de extremo a extremo desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ (pi05) con una cabeza de lenguaje entrenada. El modelo predice su siguiente subtarea en lenguaje natural (Sistema 2) y la ejecuta mediante un experto de acciones basado en flow matching (Sistema 1), empleando técnicas de aislamiento de conocimiento para proteger el VLM preentrenado durante el ajuste.

Esta ficha concreta corresponde a un fine-tuning publicado por el usuario `felsager` sobre el modelo base `lerobot/pi05_base`, entrenado con el dataset `felsager/isaac_nist_v5` (2300 episodios, 1,8 millones de frames a 30 FPS) para tareas de ensamblaje mecánico con un robot `ur5e_hand_e` equipado con dos cámaras (vista superior y de muñeca). El modelo consume el estado articular (10 dimensiones) y dos imágenes RGB de 480x640, y produce una acción de 10 dimensiones.

Es relevante porque representa un ejemplo de política VLA (Vision-Language-Action) aplicada a tareas industriales de precisión (ensamblaje de engranajes y clavijas NIST), con un flujo de entrenamiento reproducible mediante LeRobot 0.6.2. El repositorio ocupa 285,7 GB y no cuenta con descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en π₀.₅ (pi05) con cabeza de lenguaje y experto de acciones por flow matching |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

FineART-VLA extiende π₀.₅ con una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje natural (Sistema 2), mientras que un experto de acciones basado en flow matching ejecuta dicha subtarea (Sistema 1). El diseño incorpora aislamiento de conocimiento (knowledge insulation) para preservar las capacidades del VLM preentrenado durante el ajuste. El modelo base es `lerobot/pi05_base`.

El fine-tuning concreto se realizó sobre el dataset `felsager/isaac_nist_v5`, con 2300 episodios y 1 816 651 frames a 30 FPS, cubriendo cinco tareas de ensamblaje: "assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear" y "assemble the small gear". La configuración de entrenamiento fue: 30 000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, semilla 0 y LeRobot 0.6.2. El robot objetivo es `ur5e_hand_e` con cámaras `top` y `wrist`.

## Capacidades

- Política robótica de imitación de extremo a extremo para tareas de ensamblaje mecánico.
- Predicción de subtareas en lenguaje natural (Sistema 2) y ejecución motora mediante flow matching (Sistema 1).
- Entrada multimodal: estado articular de 10 dimensiones y dos cámaras RGB de 480x640 (vista superior y de muñeca).
- Salida de acciones continuas de 10 dimensiones a 30 FPS.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente, mediante la descomposición en subtareas del Sistema 2.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Ensamblaje de engranajes en línea de producción: el modelo ejecuta las cinco tareas de ensamblaje del dataset (engranaje mediano, engranaje grande, engranaje pequeño, clavija cuadrada grande y clavija redonda grande) sobre un robot `ur5e_hand_e` con las cámaras calibradas.
- Automatización de tareas NIST de referencia: las tareas del dataset corresponden a benchmarks de ensamblaje NIST, útiles para evaluar políticas de manipulación de precisión en entornos controlados.
- Investigación en políticas VLA con descomposición en subtareas: el modelo permite estudiar cómo el Sistema 2 (lenguaje) guía al Sistema 1 (acciones) en tareas de múltiples pasos.
- Reentrenamiento y ajuste fino con LeRobot: el flujo `lerobot-train` permite adaptar la política a nuevos datasets y robots del mismo tipo.
- Despliegue con `lerobot-rollout`: ejecución directa en robot real con `--strategy.type=base` para pruebas de duración limitada (por ejemplo, 60 segundos).
- Generación de datos sintéticos o de simulación: el dataset de entrenamiento proviene de Isaac (nombre `isaac_nist_v5`), lo que sugiere uso en pipelines de simulación a realidad.
- Evaluación comparativa de políticas de imitación: sirve como referencia reproducible para comparar configuraciones de entrenamiento (batch size, learning rate) en tareas de ensamblaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 285,7 GB, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la política opera a 30 FPS según la tasa de frames del dataset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineART-VLA (este fine-tuning) | no disponible | no disponible | sin evaluación publicada | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| FineART-VLA original (Scale AI y Hugging Face) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: el rendimiento real en robot no está verificado.
- El modelo está entrenado específicamente para el robot `ur5e_hand_e` con cámaras `top` y `wrist`; su uso en otra configuración requiere reentrenamiento.
- Las tareas se limitan a las cinco tareas de ensamblaje del dataset `isaac_nist_v5`; no se documenta generalización a objetos o posiciones nuevas.
- La licencia es `gemma`, con las restricciones de uso comercial que dicha licencia impone; debe revisarse antes de un despliegue en producción.
- El repositorio ocupa 285,7 GB, lo que implica requisitos de almacenamiento considerables.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma (los campos de idiomas no están disponibles).
- El modelo tiene 0 descargas y 0 valoraciones, por lo que no hay evidencia comunitaria de su funcionamiento.
- La model card advierte de que el contenido de evaluación está sin completar y que cualquier factor que afecte a la dificultad (posiciones nuevas, iluminación, distracciones, otro robot del mismo tipo) debe tenerse en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs16_lr01_no_progress_other0
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
