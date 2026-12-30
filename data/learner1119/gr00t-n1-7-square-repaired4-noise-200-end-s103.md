# learner1119/gr00t-n1.7-square-repaired4-noise-200-end-s103

## Resumen

`learner1119/gr00t-n1.7-square-repaired4-noise-200-end-s103` es un ajuste fino (fine-tuning) del modelo de robótica generalista NVIDIA GR00T N1.7 de 3.000 millones de parámetros, publicado por el usuario `learner1119` en Hugging Face. El ajuste se ha realizado sobre la tarea Square de robomimic en simulación, con un brazo manipulador, utilizando 200 demostraciones generadas por script y añadiendo ruido a las acciones.

El modelo se entrenó con observaciones de dos cámaras (vista externa y de muñeca), la pose de la mano y la apertura de los dedos como estado, etiqueta de embodiment LIBERO_PANDA y 16 acciones a 20 Hz. El repositorio ocupa 12,6 GB y contiene pesos en formato safetensors, lo que permite su uso con el stack estándar de Hugging Face.

Su relevancia es acotada: no es un lanzamiento oficial ni está documentado con benchmarks, licencia o idiomas. Resulta útil como ejemplo reproducible de fine-tuning de un modelo de visión-lenguaje-acción (VLA) para una tarea concreta de manipulación, aunque la ausencia de métricas limita su evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de NVIDIA GR00T N1.7-3B, modelo de visión-lenguaje-acción) |
| Parámetros totales | ~3.000 millones (según la referencia a `nvidia/GR00T-N1.7-3B`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se indica safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Datos de entrenamiento declarados: 200 demostraciones, batch 64, tasa de aprendizaje 1e-4, 16 acciones por paso a 20 Hz, etiqueta de embodiment LIBERO_PANDA, dos cámaras (outside y wrist).

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de visión-lenguaje-acción de aproximadamente 3.000 millones de parámetros. No se detalla en la información disponible la arquitectura interna del tronco (transformer, MoE o híbrida), ni la composición del conjunto de preentrenamiento de la base. El fine-tuning se realizó sobre la tarea Square de robomimic, con un brazo en entorno simulado.

El conjunto de entrenamiento emplea 200 demostraciones de una versión 4 del código de recolección "repaired" con ruido añadido a las acciones. Cada paso de la demostración se usa como entrada y las acciones más allá del final repiten la última; la nota indica que el cargador público omite los últimos 15 pasos. La observación combina dos cámaras, la pose de la mano y la apertura de los dedos, con 16 acciones por paso a 20 Hz, batch 64 y tasa de aprendizaje 1e-4. No se indica uso de RLHF, DPO ni técnicas como decodificación especulativa.

## Capacidades

- Generación de acciones de manipulación para la tarea Square (un brazo, simulación) a partir de observaciones visuales y de estado.
- Consumo de entradas multimodales: dos vistas de cámara (outside y wrist), pose de la mano y apertura de los dedos.
- Etiquetado de embodiment LIBERO_PANDA para condicionar la generación.
- Salida de 16 acciones por paso a 20 Hz.
- No se dispone de información sobre tool calling, function calling, capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se documentan en la ficha).

## Casos de uso

- Replicación de fine-tuning de un modelo VLA: sirve como receta reproducible (200 demostraciones, batch 64, lr 1e-4) para adaptar GR00T N1.7 a una tarea de manipulación concreta en simulación.
- Evaluación de robustez al ruido en acciones: el modelo se entrenó con acciones ruidosas, lo que permite estudiar cómo afecta el ruido de etiquetas a la política aprendida en tareas Square de robomimic.
- Investigación en imitación en simulación: uso como política de referencia en robomimic Square para comparar con otras políticas entrenadas con las mismas demostraciones.
- Análisis de efecto del padding temporal: la diferencia entre usar todos los pasos y omitir los últimos 15 permite estudiar el impacto de la alineación temporal en el aprendizaje.
- Integración en pipelines de aprendizaje por imitación: los pesos en safetensors permiten cargarlos en frameworks de entrenamiento de políticas para continuar el ajuste.
- Pruebas de generalización del tag de embodiment LIBERO_PANDA: al fijar una etiqueta concreta, el modelo puede servir para experimentos sobre cómo se transfiere el conditioning entre tareas y brazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de aproximadamente 3.000 millones de parámetros, un modelo en fp16 ocuparía del orden de 6 GB solo en pesos, y el tamaño del repositorio (12,6 GB) sugiere almacenamiento en precisión mixta o fp32 además de safetensors. Las estimaciones concretas de VRAM no se detallan en la información facilitada.
- GPU recomendadas: no disponibles (no se especifican en la ficha).
- Cabida en GPU de consumo: no disponible; sin datos de despliegue no puede confirmarse.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; el único formato indicado es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-square-repaired4-noise-200-end-s103 | ~3.000 M (base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (base) | ~3.000 M | no disponible | no disponible | no disponible en esta información | Hugging Face |
| Otras políticas robomimic Square | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible porque no hay benchmarks ni datos de licencia para este modelo.

## Limitaciones y advertencias

- Modelo entrenado únicamente para la tarea Square de robomimic en simulación con un brazo; no se documenta transferencia a tareas reales ni a otros objetos.
- Las demostraciones son generadas por script y ruidosas, lo que puede introducir sesgos hacia comportamientos específicos del script y degradar la precisión en la tarea.
- No se indica número de épocas ni métricas de éxito, por lo que no puede verificarse el rendimiento.
- La omisión de los últimos 15 pasos en el cargador público frente al uso completo de los pasos en el entrenamiento introduce una discrepancia entre entrenamiento e inferencia que conviene revisar.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene consultar al autor y a la licencia del modelo base antes de producción.
- Idiomas no disponibles; no hay información sobre sesgos lingüísticos.
- Riesgo de alucinación no evaluado en el contexto de políticas de acción; sin benchmarks no puede cuantificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired4-noise-200-end-s103
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
