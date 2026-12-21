# AIphysicalteam4/act_cutlery_v1_100k

## Resumen

`AIphysicalteam4/act_cutlery_v1_100k` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo ha publicado el usuario AIphysicalteam4 en Hugging Face, entrenado con la librería LeRobot sobre el dataset `AIphysicalteam4/Cutlery_Arrangement` (rama v1, 186 episodios, commit a49f448), cuyo objetivo es la disposición de cubiertos.

El modelo resuelve el problema de control robótico de precisión a partir de datos de teleoperación: en lugar de predecir una acción por paso, genera un chunk de acciones futuras, lo que reduce el error acumulado y mejora la estabilidad en tareas manipulativas. Es relevante porque ejemplifica el flujo completo de entrenamiento y despliegue de políticas de imitación con LeRobot, con pesos en formato safetensors y licencia Apache 2.0.

El repositorio ocupa 1,0 GB y los metadatos del Hub indican 51.673.736 parámetros totales. No es un modelo de lenguaje: no tiene ventana de contexto, no procesa texto ni idiomas, y su única modalidad es la robótica (observaciones de cámara y estado del robot a acciones de control).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder de observaciones y decoder de chunks de acciones |
| Parametros totales | 51.673.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación descrito en el paper arXiv:2304.13705. La arquitectura combina un backbone transformer con un encoder de observaciones (imágenes de cámara y estado propioceptivo del robot) y un decoder que predice un chunk de acciones de longitud fija. Al predecir varios pasos de acción de una vez, el modelo mitiga el problema de compounding error típico de las políticas que predicen una sola acción por paso, y suele alcanzar tasas de éxito altas en tareas de manipulación entrenadas con datos teleoperados.

El entrenamiento se realizó con LeRobot sobre la rama v1 del dataset `AIphysicalteam4/Cutlery_Arrangement` (186 episodios, commit a49f448); la rama main contiene la versión v2 con 272 episodios y no se usó para este checkpoint. No se dispone de información sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones adicionales más allá del propio mecanismo de action chunking. El nombre del repositorio (`100k`) sugiere 100.000 pasos de entrenamiento, pero no está confirmado en la model card.

## Capacidades

- Control robótico por imitación: genera chunks de acciones a partir de observaciones de cámara y estado del robot.
- Manipulación de objetos: entrenado específicamente para la tarea de disposición de cubiertos (Cutlery Arrangement).
- Inferencia y evaluación integradas en LeRobot mediante `lerobot-record` con `--policy.path`.
- Compatible con robots de la familia SO-100 (`so100_follower` aparece en el ejemplo de evaluación de la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Automatización de montaje de cubiertos en entornos de cocina o restauración: la política predice chunks de acciones para colocar cubiertos en su posición, reduciendo el error acumulado frente a políticas paso a paso.
- Prototipado de pipelines de imitación con LeRobot: sirve como checkpoint de referencia para validar el flujo `lerobot-train` → `lerobot-record` antes de entrenar políticas propias.
- Evaluación comparativa de políticas ACT: al estar entrenado sobre un dataset concreto (186 episodios v1), permite medir el efecto del número de episodios frente a la versión v2 (272 episodios) en la misma tarea.
- Investigación en action chunking: útil para estudiar cómo la longitud del chunk afecta a la estabilidad y la tasa de éxito en tareas de manipulación de precisión.
- Despliegue en robots de bajo coste tipo SO-100: el tamaño de 51,7 M de parámetros y los 1,0 GB de repo permiten ejecutar inferencia en hardware modesto junto al robot.
- Generación de datos de evaluación: combinado con `lerobot-record` y el prefijo `eval_`, permite grabar episodios de evaluación etiquetados para analizar fallos de la política.
- Integración en cadenas de montaje ligeras: como componente de control de un brazo robótico en tareas repetitivas de clasificación y colocación de utensilios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y pesos safetensors, la huella de pesos es de aproximadamente 0,2 GB en fp32, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas; el ejemplo de entrenamiento usa `--policy.device=cuda`. Para inferencia, cualquier GPU con soporte CUDA es suficiente; para entrenamiento se recomienda una GPU con al menos 8-16 GB de VRAM (estimación no confirmada).
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX con CUDA; no hay datos oficiales de VRAM mínima.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIphysicalteam4/act_cutlery_v1_100k | 51,7 M | no aplica | Disposición de cubiertos (ACT) | apache-2.0 | Hugging Face (38 descargas) |
| Políticas ACT de LeRobot (referencia) | no disponible | no aplica | Manipulación general | apache-2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (referencia) | no disponible | no aplica | Manipulación general | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente sobre la rama v1 del dataset (186 episodios); no incorpora los 272 episodios de la rama main (v2), por lo que su cobertura de escenarios puede ser menor.
- Especializado en una única tarea (disposición de cubiertos) y en el robot usado durante la teleoperación; no se garantiza generalización a otros objetos, entornos o morfologías de robot.
- Riesgo de fallo ante condiciones de iluminación, posiciones de cámara o configuraciones distintas a las del dataset de entrenamiento.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- El nombre `100k` sugiere 100.000 pasos de entrenamiento, pero no está confirmado en la model card.
- Repositorio con 38 descargas y 0 likes: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AIphysicalteam4/act_cutlery_v1_100k
- Dataset: https://huggingface.co/datasets/AIphysicalteam4/Cutlery_Arrangement
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
