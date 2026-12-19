# frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13

## Resumen

`frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13` es un conjunto de checkpoints de investigación publicados por el usuario frankmorales2020 que aplica el método `gov_mask` (y su variante sin identidad de tarea, `gov_mask_tf5`) sobre el modelo base Qwen/Qwen3.5-4B. El objetivo es el aprendizaje continuo en una secuencia de 13 tareas de clasificación de texto con 126 clases en total, midiendo la retención de conocimiento previo (olvido catastrófico) tras entrenar tareas sucesivas.

El paquete incluye tres semillas (123, 124 y 125) y demuestra que, cuando se proporciona la identidad de la tarea, el olvido medido es exactamente 0 en las 13 tareas, mientras que la variante sin identidad de tarea (`tf5`) mantiene un olvido medio de 6,40 y una precisión media de 75,42. Es relevante porque valida el método sobre un segundo modelo base distinto del usado en el manuscrito original (Qwen2.5-0.5B), aportando evidencia de generalización del enfoque.

No se trata de un modelo listo para producción: los ficheros publicados (`state.pt`) contienen únicamente la propiedad de unidades, los cambios en las unidades SwiGLU apropiadas y las cabezas de tarea; el modelo base no se incluye y debe cargarse aparte desde Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con capas gobernadas (6 capas: 26 a 31) y cabezas de tarea |
| Parametros totales | ~4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en `state.pt`, no en formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que aplican la licencia del modelo base y las de los 13 datasets) |
| Formato de pesos | `state.pt` (PyTorch) por semilla; requiere cargar el modelo base Qwen/Qwen3.5-4B por separado |

## Arquitectura y entrenamiento

El método `gov_mask` opera sobre el modelo base Qwen/Qwen3.5-4B interviniendo en 6 capas gobernadas (capas 26 a 31). En lugar de reentrenar el modelo completo, se aprende la propiedad de unidades (unit ownership) y se actualizan únicamente las filas de gate/up y las columnas de down de las unidades SwiGLU que pertenecen a cada tarea, junto con las cabezas de clasificación específicas. Esta restricción de actualización es la que permite retener el rendimiento en tareas anteriores sin olvido.

El entrenamiento se realizó sobre una secuencia de 13 tareas de clasificación de texto (126 clases en total), con 1000 textos de entrenamiento por tarea, 3 épocas y tres semillas (123, 124 y 125) que fijan la partición train/validation y la aleatoriedad del entrenamiento; el conjunto de test es fijo. La variante `gov_mask_tf5` elimina la necesidad de identidad de tarea en inferencia mediante un enrutamiento sin tarea (task-free routing) basado en puntuaciones guardadas (`tf5_scores.pt`). El autor advierte que este montaje es más pequeño que el del manuscrito original (que usa Qwen2.5-0.5B con 5 semillas), por lo que las desviaciones estándar son mayores y no constituye una reproducción numérica exacta.

## Capacidades

- Clasificación de texto en 13 tareas y 126 clases mediante cabezas de tarea específicas.
- Aprendizaje continuo con retención de tareas previas: olvido medido de 0,00 con identidad de tarea.
- Enrutamiento sin identidad de tarea (`gov_mask_tf5`) para seleccionar la tarea en inferencia.
- Evaluación de olvido catastrófico (FGT) y precisión en la última tarea (last task) como métricas de certificación.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión ni audio para estos checkpoints.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje continuo: reproducir y auditar el comportamiento de `gov_mask` sobre un modelo base de 4B distinto del del manuscrito, comparando olvido y precisión entre semillas.
- Validación de métodos anti-olvido: usar los tres checkpoints como referencia para medir si un método alternativo mantiene FGT bajo en la misma secuencia de 13 tareas.
- Estudio de enrutamiento sin tarea: analizar `tf5_scores.pt` y los resultados de `gov_mask_tf5` para entender en qué tareas el enrutamiento automático confunde clases (señalado el caso de las tareas de sentimiento).
- Benchmarking de clasificación multi-tarea: emplear las cabezas de tarea como línea base para clasificación de texto en 126 clases cuando se dispone de la identidad de tarea.
- Docencia y formación: ilustrar con un caso real y reproducible el concepto de olvido catastrófico y las estrategias de congelación selectiva de parámetros.
- Auditoría de reproducibilidad: los ficheros `results_validation.json` y `code/` permiten recomprobar los números desde cero, útil para revisión por pares o validación interna.

## Benchmarks y rendimiento

Resultados en test publicados por el autor (certificación CERT: última tarea >= 85 y FGT <= 10):

| Metrica | seed 123 | seed 124 | seed 125 | media ± SD muestral | CERT |
|---|---|---|---|---|---|
| Con identidad de tarea: ACC | 88,55 | 87,92 | 87,25 | 87,91 ± 0,65 | True |
| Con identidad de tarea: última tarea | 92,20 | 89,70 | 92,50 | 91,47 ± 1,54 | True |
| Con identidad de tarea: FGT | 0,00 | 0,00 | 0,00 | 0,00 ± 0,00 | True |
| Sin tarea (`gov_mask_tf5`): ACC | 76,28 | 75,11 | 74,87 | 75,42 ± 0,76 | True |
| Sin tarea: FGT | 6,51 | 6,16 | 6,53 | 6,40 ± 0,21 | True |
| Sin tarea: última tarea | 88,40 | 85,50 | 87,60 | 87,17 ± 1,50 | True |

El olvido con identidad de tarea es exactamente 0 medido en 13 de 13 tareas en cada semilla. La variante sin tarea queda certificada en 3 de 3 semillas. Cada checkpoint se recargó y se recalcularon todos los números antes de la subida (`results_validation.json`: PASSED).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al requerir el modelo base Qwen3.5-4B (~4B parámetros) más los estados de `gov_mask` y las cabezas de tarea, se espera del orden de 8-10 GB en fp16 para el base, más el overhead de los checkpoints (repo de 0,8 GB).
- GPU recomendadas: no especificadas por el autor; por tamaño del base, GPUs con >= 16 GB (RTX 4090, A100 40GB, H100) son suficientes para inferencia en fp16.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y en GPUs de 16 GB; no confirmado por el autor.
- Opciones de despliegue: no documentadas para estos checkpoints; el formato `state.pt` requiere carga manual con PyTorch y el modelo base Qwen/Qwen3.5-4B. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-tf5-qwen3p5-4b-text13 | ~4B (base Qwen3.5-4B) | no disponible | ACC 87,91 (con tarea) / 75,42 (sin tarea); FGT 0,00 / 6,40 | no disponible (aplican base y datasets) | Hugging Face, repo 0,8 GB |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen2.5-0.5B (setup del manuscrito) | ~0,5B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría (métodos de aprendizaje continuo sobre modelos de ~4B) queda como no disponible.

## Limitaciones y advertencias

- Los checkpoints no incluyen el modelo base: es obligatorio cargar Qwen/Qwen3.5-4B por separado y aplicar `state.pt`; no son modelos autónomos.
- El código incluido (`code/`) espera la caché de 13 tareas de texto de los experimentos, que no se distribuye; la reproducibilidad completa requiere reconstruir esa caché.
- El montaje es más pequeño que el del manuscrito (1000 textos por tarea, 3 épocas, 3 semillas frente a 5 semillas en Qwen2.5-0.5B), por lo que las desviaciones estándar son mayores y no es una reproducción numérica.
- Puntos débiles señalados por el autor: las tareas de sentimiento (SST-2, Rotten Tomatoes, Subjectivity, IMDB), que el enrutamiento sin tarea confunde.
- La variante sin tarea reduce la precisión media a 75,42 frente a 87,91 con identidad de tarea, con un olvido no nulo (6,40).
- Licencia del modelo no disponible explícitamente; aplican la licencia del modelo base y las de los 13 datasets, lo que puede restringir el uso comercial según cada conjunto de datos.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática; al ser un artefacto de investigación enfocado a clasificación, no debe asumirse comportamiento de chat o generación abierta.
- Descargas registradas: 0; likes: 2. El artefacto tiene muy poca validación externa más allá de la del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
