# EricLHK/VLM2VLA_reproduced

## Resumen

EricLHK/VLM2VLA_reproduced es un repositorio de adaptadores LoRA independientes para `google/gemma-3-12b-it` que reproducen el método VLM2VLA descrito en el artículo "Actions as Language: Fine-Tuning VLMs into VLAs Without Catastrophic Forgetting" (arXiv:2509.22195). No son los pesos originales de los autores, sino checkpoints de un trabajo de curso que convierten un modelo de visión-lenguaje de 12.000 millones de parámetros en un modelo de visión-lenguaje-acción (VLA) para robótica, manteniendo intactas las capacidades VQA del modelo base.

Se publican tres variantes entrenadas de forma independiente sobre los mismos 1.295.640 ejemplos del conjunto `AasherH/vlm2vla-data` durante una época: `VLM4VLA-reproduced` (acciones en metros en coma flotante), `ours-CompactMM` (acciones enteras en milímetros) y `ours-CompactMM+Count` (acciones en milímetros más el número de pasos). Con rango LoRA 16 y BF16, cada adaptador ocupa 0,4 GB y se carga sobre Gemma 3 12B con PEFT, sin necesidad de redistribuir los pesos base.

Es relevante porque demuestra que es posible dotar a un VLM generalista de salida de acciones robóticas discretizadas como texto sin degradar significativamente las métricas de VQA: en los 11 benchmarks de la Tabla 1 del artículo, la media de las variantes reproducidas es 60,05–61,88 frente a 64,59 del modelo base oficial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Gemma 3) con adaptadores LoRA (PEFT) |
| Parametros totales | ~12.000 millones en el modelo base Gemma 3 12B IT; adaptador LoRA de 834 tensores, rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento usó un límite de secuencia de 1024 tokens |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia documentados en BF16) |
| Idiomas soportados | No disponible en el repositorio; hereda los idiomas del modelo base Gemma 3 12B IT |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptadores `adapter_model.safetensors` + `adapter_config.json` + `training_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `google/gemma-3-12b-it` (revisión `96b6f1eccf38110c56df3a15bffe176da04bfd80`). El adaptador aplica LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones q/k/v/o/up/down/gate. El entrenamiento se hizo en BF16 con SDPA, gradient checkpointing, DeepSpeed ZeRO-2 y límite de secuencia de 1024 tokens, usando AdamW con tasa de aprendizaje 5e-5 y decaimiento lineal sin warmup, sin weight decay y semilla 42. Se supervisan prompt y respuesta de texto enmascarando los tokens de imagen y de relleno, siguiendo la configuración de SFTTrainer de TRL.

Las tres variantes vieron la misma cantidad de datos: 1.295.640 ejemplos publicados en una época, partiendo del modelo base oficial con parámetros LoRA recién inicializados (ninguna se inicializó desde otra). `VLM4VLA-reproduced` y `ours-CompactMM` se entrenaron con batch global 16 en 16 GPU A100 de 40 GB y finalizaron en la actualización 80.978; `ours-CompactMM+Count` usó batch global 32 en 32 GPU A100 y terminó en la actualización 40.489, introduciendo un confusor de tamaño de batch respecto a las otras dos. Las tres mantienen sin cambios las preguntas, imágenes y texto de razonamiento, y modifica únicamente la representación de la acción de bajo nivel: metros en coma flotante en la primera, milímetros enteros en las otras dos, y el conteo de pasos en la tercera.

## Capacidades

- Conversión de observaciones visuales y texto en acciones robóticas secuenciales expresadas como lenguaje, en tres formatos: `[dx,dy,dz,gripper]` en metros, `[[dx,dy,dz,gripper], ...]` en milímetros enteros y `[N, [[dx,dy,dz,gripper], ...]]` con predicción del número de pasos.
- Respuesta a preguntas visuales (VQA) manteniendo la capacidad del VLM base.
- Comprensión de imagen y texto en entrada con salida de texto accionable (pipeline `image-text-to-text`).
- Generación de listas de acciones de longitud variable, con decodificador específico por variante.
- Mantenimiento de las preguntas, imágenes y razonamiento originales del modelo base Gemma 3 12B IT.
- Capacidades de razonamiento, código y multilingüe heredadas del modelo base, aunque no evaluadas específicamente en el repositorio.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- **Generación de trayectorias para manipulación robótica**: dado un prompt de tarea y una imagen del estado actual, el modelo devuelve una secuencia de deltas Cartesianos y apertura de pinza, en metros (variante `VLM4VLA-reproduced`) o en milímetros compactos (`ours-CompactMM`), que un controlador puede ejecutar paso a paso.
- **Planificación de horizonte variable**: la variante `ours-CompactMM+Count` predice primero el número de pasos y después la lista de acciones, adecuada cuando el horizonte no es fijo y debe validarse la consistencia entre `N` y la longitud real.
- **Investigación sobre destructividad catastrófica en VLA**: permite comparar tres espacios de acción distintos manteniendo fijo el dataset y el modelo base, para medir cuánto afecta la codificación de la acción a las métricas de VQA heredadas.
- **Base para fine-tuning adicional en simulación**: el autor indica que estos checkpoints deben seguirse afinando en simulador (los resultados de elevación de cubo del sitio web proceden de políticas adaptadas separadamente y no son zero-shot directo).
- **Prototipado en laboratorio con un solo adaptador**: el repositorio entrega `adapter_config.json` con la ruta base pública fijada y el manifiesto con SHA-256, lo que facilita la reproducibilidad en un entorno de curso o de investigación.
- **Validación de pipelines de evaluación multimodal**: permite comprobar cómo evolucionan 11 benchmarks porcentuales de VQA (MME reportado aparte) tras aplicar LoRA sobre Gemma 3 12B IT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Media de los 11 benchmarks VQA de la Tabla 1 (VLM4VLA-reproduced) | 60,05 |
| Media de los 11 benchmarks VQA de la Tabla 1 (ours-CompactMM) | 61,08 |
| Media de los 11 benchmarks VQA de la Tabla 1 (ours-CompactMM+Count) | 61,88 |
| Media de los 11 benchmarks VQA del articulo original | 59,62 |
| Media de los 11 benchmarks VQA del modelo base oficial evaluado por el autor | 64,59 |
| MME | Reportado por separado en `docs/results.json`; no disponible en el repositorio |

No se han publicado resultados desglosados por benchmark ni evaluaciones de política robótica reales en la información disponible. El diagnóstico de acciones de 270 ejemplos proviene de ejemplos de entrenamiento y no es una evaluación de política sobre conjunto reservado.

## Requisitos de hardware

- El adaptador pesa 0,4 GB para las tres variantes, pero requiere cargar el modelo base Gemma 3 12B IT en BF16, aproximadamente 24 GB de VRAM antes de cuantizar.
- GPU recomendadas: A100 40 GB (fue la GPU usada en entrenamiento), H100 o cualquier acelerador con más de 24 GB en BF16.
- En GPU de consumo, RTX 4090 de 24 GB permite carga en BF16 justa o cuantizada del modelo base; el adaptador añade un coste mínimo. GPUs de 16 GB requieren cuantización del modelo base, aunque el autor no documenta opciones de cuantización para el adaptador.
- Opciones de despliegue: `transformers` + `peft` con `AutoModelForImageTextToText` y `AutoProcessor`, tal como muestra el ejemplo del repositorio. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El autor recuerda que el acceso al modelo base debe obtenerse del editor y que el repositorio no redistribuye pesos base ni tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 11 benchmarks VQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 12B IT (base oficial) | ~12.000 millones | No disponible | 64,59 | Gemma | Publico |
| VLM2VLA original (articulo) | No disponible | No disponible | 59,62 | No disponible | No publicado por los autores en este repositorio |
| VLM4VLA-reproduced | ~12.000 millones (LoRA r=16) | No disponible | 60,05 | Gemma | Publico |
| ours-CompactMM | ~12.000 millones (LoRA r=16) | No disponible | 61,08 | Gemma | Publico |
| ours-CompactMM+Count | ~12.000 millones (LoRA r=16) | No disponible | 61,88 | Gemma | Publico |

## Limitaciones y advertencias

- No son los pesos publicados por los autores del artículo, sino una reproducción de curso; las comparaciones con el original no son exactas.
- Existe un único seed de entrenamiento por variante; medias similares no implican rendimiento equivalente por benchmark.
- `ours-CompactMM+Count` presenta un confusor de tamaño de batch (32 frente a 16) respecto a las otras dos variantes, que puede explicar parte de la diferencia en resultados.
- Los resultados de simulación del sitio web proceden de políticas adaptadas adicionalmente y no son rendimiento zero-shot de estos checkpoints.
- No se reprodujeron experimentos con robot físico.
- El diagnóstico de acciones de 270 ejemplos usa ejemplos de entrenamiento, no un conjunto reservado.
- El adaptador no incluye estado de optimizador, planificador, generador aleatorio ni cargador de datos; no sirve para reanudar entrenamiento.
- Es obligatorio usar el decodificador de acciones específico de la variante; no se debe truncar ni rellenar silenciosamente la lista generada para igualar `N` en `ours-CompactMM+Count`.
- La licencia Gemma impone las condiciones del editor del modelo base, incluida la política de uso prohibido; el uso comercial está sujeto a dicha licencia y al acuerdo de acceso al modelo base.
- Riesgo de alucinación en la predicción de acciones y de sesgos heredados del modelo base; no hay evaluación publicada sobre estos extremos.
- Idiomas e impacto de la cuantización no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/EricLHK/VLM2VLA_reproduced
- Articulo original: https://arxiv.org/abs/2509.22195
- Codigo y documentacion: https://github.com/Germany321/VLA-coursework
- Sitio web de resultados: https://vlm2vla-coursework-lhxk.appealingleaf4.chatgpt.site/
- Manifiesto de release: https://huggingface.co/EricLHK/VLM2VLA_reproduced/resolve/main/release_manifest.json
- Dataset: https://huggingface.co/datasets/AasherH/vlm2vla-data/tree/4d3e215c7ab07f3a21323de4cffc6f0386f7ec8b
- Codigo de los autores del articulo: https://github.com/irom-princeton/vlm2vla/tree/27da5ad142e9d92d027db84a2d2c520ceace91e2
- Resultados completos: https://github.com/Germany321/VLA-coursework/blob/main/docs/results.json
- Decodificador de acciones: https://github.com/Germany321/VLA-coursework/blob/main/action_codec.py
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
