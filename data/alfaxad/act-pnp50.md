# Alfaxad/act-pnp50

## Resumen

`Alfaxad/act-pnp50` es un checkpoint publicado en Hugging Face por Alfaxad Eyembe, con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. Por la información disponible (configuración de entrenamiento heredada de LeRobot y pesos preentrenados de TorchVision ResNet18 ImageNet), se trata de un modelo de política de acción para robótica, presumiblemente una variante de Action Chunking Transformer (ACT) entrenada sobre el ecosistema LeRobot, aunque la model card no describe explícitamente la arquitectura ni la tarea.

La relevancia del artefacto es limitada: tiene 1 descarga y 0 likes, no declara idiomas, pipeline ni métricas, y su licencia es peculiar. El autor licencia únicamente sus contribuciones de configuración (`config.json` y `train_config.json`) bajo MITNC-1.0 (MIT + No Claude), y excluye expresamente el checkpoint del modelo y los valores por defecto heredados de LeRobot. Los pesos de ResNet18 tienen términos upstream separados.

No hay información pública sobre el dataset de entrenamiento, el robot objetivo, el número de tokens o la longitud de contexto. Cualquier evaluación de este checkpoint requiere inspeccionar directamente los ficheros del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (configuración heredada de LeRobot; probable ACT con backbone ResNet18) |
| Parámetros totales | 51.668.614 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.0-for-original-contributions` (MIT + No Claude, solo para contribuciones originales de configuración) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura. Los únicos indicios técnicos son la referencia a LeRobot (framework de robótica de Hugging Face) y la mención de pesos preentrenados ResNet18 ImageNet de TorchVision, lo que apunta a un modelo de política visual (visión + estado → acciones) típico de ACT o de una política basada en ResNet. El número de parámetros (51,7 M) es coherente con un backbone ResNet18 (~11,7 M) más cabezas de acción y transformadores auxiliares.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas. Tampoco se indica si el checkpoint es un entrenamiento completo o un fine-tuning parcial. La ausencia de `pipeline` en los metadatos del Hub sugiere que no está registrado como tarea estándar de transformers.

## Capacidades

- No disponible: la model card no describe capacidades funcionales.
- Por el contexto de LeRobot y ResNet18, se infiere que el modelo está orientado a predicción de acciones robóticas a partir de observaciones visuales, pero esto no está confirmado en la documentación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- No se documenta generación de texto ni código.

## Casos de uso

- **Control de robots manipuladores en laboratorio**: si el checkpoint corresponde a una política ACT entrenada con LeRobot, podría usarse para inferir acciones de pinza y brazo a partir de imágenes de cámara. Requiere verificar la configuración y el robot objetivo en `config.json`.
- **Reproducción de experimentos de imitación**: el repositorio incluye `train_config.json`, lo que permite replicar el pipeline de entrenamiento en LeRobot y comparar resultados con otros checkpoints del mismo autor.
- **Base para fine-tuning en tareas de pick-and-place**: el backbone ResNet18 preentrenado en ImageNet y los 51,7 M de parámetros permiten ajustar el modelo en GPUs de consumo para tareas de manipulación específicas.
- **Evaluación de licencias en pipelines de robótica**: el caso de uso más claro es el estudio de cómo aplicar la licencia MITNC-1.0 a contribuciones de configuración mientras se respetan los términos de ResNet18 y de LeRobot.
- **Integración en simulación robótica**: si la política está entrenada para un entorno concreto, podría desplegarse en simuladores compatibles con LeRobot para validar políticas antes de pasar a hardware real.
- **Auditoría de checkpoints de bajo uso**: dado que el modelo tiene 1 descarga y 0 likes, sirve como ejemplo de artefacto con documentación insuficiente para producción y como caso de estudio de trazabilidad de licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 51,7 M de parámetros, en fp32 ocuparía aproximadamente 207 MB de pesos; en fp16, unos 103 MB; en int8, unos 52 MB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con al menos 1 GB de VRAM podría cargar los pesos, pero no se documenta el consumo real de activaciones ni el coste de la visión.
- Compatibilidad con GPU de consumo: probable en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que el pipeline de LeRobot esté disponible; no confirmado.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. Al ser un checkpoint de robótica en safetensors, el despliegue esperado sería vía LeRobot o PyTorch, no vía servidores de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas ACT/LeRobot de ~50 M de parámetros) con datos públicos de rendimiento, contexto o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, tarea, dataset ni métricas; no es apta para producción sin inspección previa del repositorio.
- Licencia restrictiva y ambigua: solo las contribuciones de configuración de Alfaxad Eyembe están bajo MITNC-1.0; el checkpoint y los valores por defecto de LeRobot quedan fuera de esa concesión. El uso comercial del modelo no está claramente autorizado.
- Términos upstream: los pesos ResNet18 de TorchVision tienen su propia licencia, que debe revisarse por separado.
- Sin idiomas declarados: no hay soporte multilingüe documentado.
- Riesgo de alucinación: no aplica de forma directa si el modelo es una política de acción, pero no hay evaluación de fiabilidad en tareas robóticas.
- Sin benchmarks ni validación externa: 1 descarga y 0 likes indican ausencia de uso comunitario verificable.
- Fecha de actualización futura (2026-12-20): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/Alfaxad/act-pnp50
- Licencia MITNC-1.0 (referenciada en el repo): https://huggingface.co/Alfaxad/act-pnp50/blob/main/LICENSE-MITNC-1.0
- Términos de pesos preentrenados de TorchVision: https://github.com/pytorch/vision#pre-trained-model-license
- LeRobot (framework referenciado en la configuración): https://github.com/huggingface/lerobot
