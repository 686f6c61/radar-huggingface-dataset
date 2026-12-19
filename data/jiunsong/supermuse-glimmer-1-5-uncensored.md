# Jiunsong/SuperMuse-Glimmer-1.5-Uncensored

## Resumen

SuperMuse-Glimmer-1.5-Uncensored es un ajuste fino de post-entrenamiento del modelo multimodal Meta Muse Glimmer 1.5 30B, desarrollado por Jiunsong y entrenado en una única NVIDIA DGX Spark. El modelo conserva la arquitectura del modelo base (un transformer multimodal de 29.776 millones de parámetros con torre de visión, proyector y decodificador de texto) y añade capacidades orientadas a resolución general de problemas en inglés, programación en Python, transformación de datos y uso de herramientas.

El modelo se distribuye en 12 shards de safetensors en BF16 (75 GB en el repositorio) y también en builds GGUF. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No requiere LoRA en tiempo de ejecución porque los adaptadores se fusionaron en los pesos BF16.

Es relevante porque demuestra un ciclo completo de post-entrenamiento (SFT con LoRA rank-16 y RL con group-relative policy gradient) ejecutado en hardware de consumo profesional, y porque el autor publica mediciones detalladas de desarrollo y comparativas contra el modelo padre. El nombre "Uncensored" es una etiqueta de publicación, no una afirmación verificada de comportamiento: el autor indica explícitamente que el entrenamiento no tuvo como objetivo eliminar rechazos y que el comportamiento de rechazo no fue evaluado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de visión + proyector), tipo muse_glimmer |
| Parámetros totales | 29.776.626.688 (~29,8 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (safetensors), GGUF (builds Q4_K_M y Q8_0 mencionados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del padre Meta Muse Glimmer 1.5 30B: un transformer multimodal con torre de visión, proyector y decodificador de texto. El checkpoint fusionado conserva los 1.436 nombres y formas de parámetros esperados en Transformers 5.27.1 (PyTorch 2.14.0+cu132). La codificación de posición de visión es la de Glimmer 1.5, por lo que requiere un motor que la soporte.

El post-entrenamiento se realizó en dos fases sobre los pesos BF16 originales, sin abliteración ni cambios en la plantilla de sistema:

- SFT: 147 pasos de AdamW sobre 1.260 prompts distintos, con LoRA rank-16 (alpha 32) en las proyecciones Q, V, O y MLP up/down de las capas de texto 44-51. Embedding, cabeza de salida, normas y pila de visión quedaron congelados. Learning rate máximo 0,00006 con warmup de 10 pasos y decaimiento coseno. La pérdida supervisada se promedió por ejemplo sobre los tokens de respuesta y EOT, incluyendo el marcado de herramientas. Los datos incluyeron 256 soluciones de entrenamiento de GSM8K, 87 ejemplos de MBPP sanitizado con tests de referencia, 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instrucción, salida de código, herramientas y datos.
- RL: group-relative policy gradient desde el checkpoint SFT. Se muestrearon seis continuaciones cortas del vocabulario completo a temperatura 1,22 por prompt, condicionadas a la cabecera de respuesta final. Los 480 prompts cubrieron razonamiento numérico, trazado de código, lógica y operaciones de tabla; 320 pedían dos enteros. El límite de generación fue de ocho tokens. 337 grupos tuvieron variación de recompensa y contribuyeron a 40 actualizaciones. AdamW a 0,000006, batches de 12 prompts, weight decay 0,005 y clipping de norma de gradiente a 0,25. El checkpoint liberado usa las primeras 20 actualizaciones de RL (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos).

Se entrenaron 10.452.992 parámetros; tras la fusión, 40 de 1.436 tensores cambiaron, todos en el decodificador de texto, y los otros 1.396 se verificaron contra el padre. Las semillas de entrenamiento fueron 1515 (SFT) y 1516 (RL), y la semilla de mezcla de SFT fue 3407.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Programación en Python y transformaciones de datos.
- Uso de herramientas (tool calling) con marcado de herramientas en las respuestas supervisadas.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Resolución de problemas numéricos, trazado de código, lógica y operaciones de tabla (cubiertos en el conjunto de RL).
- Razonamiento multi-paso limitado: el RL se entrenó con un límite de ocho tokens por respuesta, por lo que no entrena trazas de razonamiento largas.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Resolución de problemas numéricos y matemáticos de respuesta corta: el modelo fue entrenado con soluciones de GSM8K reformateadas y RL sobre problemas numéricos, por lo que es adecuado para tareas donde la respuesta final es un número o un par de enteros y se necesita precisión exacta.
- Generación y corrección de código Python: los 87 ejemplos de MBPP sanitizado con tests de referencia y los 498 ejemplos de código y salida lo orientan a tareas de programación verificable, integrándose en pipelines donde la salida se valida con tests.
- Transformación y manipulación de datos estructurados: los ejemplos procedimentales y las operaciones de tabla del RL lo hacen útil para reescribir, filtrar o agregar datos en formato tabular o JSON.
- Uso de herramientas en asistentes: el entrenamiento incluye marcado de herramientas y el modelo conserva la plantilla de chat del padre, por lo que puede integrarse en flujos de function calling con un motor compatible.
- Análisis de imágenes con preguntas en inglés: la torre de visión y el proyector se conservan del padre, y el pipeline image-text-to-text permite describir o responder preguntas sobre imágenes.
- Evaluación comparativa de post-entrenamiento: el autor publica validation.json y un manifiesto SHA-256, lo que permite reproducir y auditar el ciclo SFT+RL en un entorno de investigación.
- Prototipado en hardware de una sola GPU: al haberse entrenado en una DGX Spark y distribuirse en GGUF, es viable para experimentación local con cuantización Q4_K_M o Q8_0.

## Benchmarks y rendimiento

El autor publica una comparativa de desarrollo sobre 244 prompts (MMLU 32%, ARC 23%, problemas cortos 30% y media de exp(-NLL medio de respuesta) para JSON y herramientas 15%):

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Marcado de herramientas /8 | Compuesto |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0,72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0,74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0,76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0,76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0,76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0,76527 |
| route17 | 54 | 48 | 36 | 28 | 8 | 0,76204 |

Resultados adicionales declarados por el autor:
- Test de elección restringida: el modelo sintonizado empató con el padre en 285/320.
- Generación real con los límites indicados: el padre pasó 145/159 y el BF16 sintonizado 143/159; las dos pérdidas fueron respuestas truncadas.
- Conjunto compartido más pequeño: las cuatro builds pasaron los mismos 33/35 ítems.

## Requisitos de hardware

- VRAM estimada: en BF16, el checkpoint de ~29,8 mil millones de parámetros ocupa aproximadamente 60 GB de pesos, más overhead de activaciones y KV cache; se necesita una GPU de 80 GB (A100/H100) o varias GPUs para inferencia BF16 cómoda.
- En cuantización GGUF Q4_K_M, el peso ronda los 17-18 GB, lo que permite ejecución en GPUs consumer de 24 GB (RTX 4090, RTX 3090) con contexto moderado.
- Q8_0 ocupa aproximadamente 30 GB y requiere GPU de 40-48 GB o descarga parcial a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090/3090 24 GB para Q4_K_M; DGX Spark (entorno de entrenamiento del autor).
- Opciones de despliegue: llama.cpp (el autor probó el proyector GGUF en llama.cpp), Transformers 5.27.1 con soporte de Glimmer 1.5, y motores compatibles con endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-Uncensored | 29,8 B | No disponible | Apache 2.0 | HF (safetensors + GGUF) | Post-entrenamiento SFT+RL sobre Muse Glimmer 1.5 30B |
| Meta Muse Glimmer 1.5 30B (padre) | 29,8 B | No disponible | No disponible en la información | HF | Modelo base; el ajuste empató en elección restringida y perdió 2/159 en generación real |
| Alternativas de ~30 B multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El nombre "Uncensored" no implica ausencia verificada de rechazos: el autor declara que el entrenamiento no apuntó a eliminar rechazos y que este comportamiento no se evaluó.
- Es un checkpoint experimental, no una mejora general demostrada: el compuesto de desarrollo mejoró, pero en generación real el modelo sintonizado obtuvo 143/159 frente a 145/159 del padre, con dos respuestas truncadas.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- El RL se entrenó con un límite de ocho tokens por respuesta, por lo que no entrena trazas de razonamiento largas y puede truncar respuestas extensas.
- Riesgo de alucinación: no se han publicado evaluaciones de calibración ni de tasa de alucinación.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: no disponible; debe consultarse la documentación del modelo padre.
- Requiere un motor que soporte la codificación de posición de visión de Glimmer 1.5; motores sin ese soporte pueden fallar en tareas de imagen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets tienen sus propias condiciones (MBPP se cita como CC BY 4.0).
- La verificación de duplicados solo comprueba coincidencias exactas tras normalizar; plantillas y operaciones similares aparecen en varios splits, lo que puede inflar métricas de desarrollo.

## Enlaces

- Hugging Face (BF16 safetensors): https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Builds GGUF: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Mediciones detalladas: validation.json (en el repositorio del modelo)
- Manifiesto SHA-256: SHA256SUMS (en el repositorio del modelo)
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Notas de compatibilidad del padre: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/GETTING_STARTED.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
