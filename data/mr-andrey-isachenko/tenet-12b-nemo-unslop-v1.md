# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino (fine-tune) de Mistral-Nemo-Instruct-2407, un modelo transformer denso de 12,25 mil millones de parámetros desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet-Lab. El modelo aplica un proceso de "de-refusal" y "de-slop" quirúrgico mediante el motor Lancet, seguido de un entrenamiento GRPO con compuertas (gated unslop) y una exportación en FP8 (E4M3) lista para proveedores de inferencia. El problema que aborda es reducir rechazos innecesarios y texto de relleno (slop) en respuestas conversacionales, manteniendo capacidades de instrucción, uso de herramientas y generación de código.

El modelo hereda la arquitectura y la ventana de contexto del modelo base Mistral-Nemo-Instruct-2407, con 12.247.782.400 parámetros totales y un tamaño de repositorio de 32,6 GB. Se distribuye con pesos en safetensors y cuantizaciones GGUF oficiales en un repositorio complementario, con licencia Apache-2.0. Es relevante para desarrolladores que necesitan un modelo de ~12B con comportamiento conversacional menos restrictivo y sin código personalizado (sin `trust_remote_code` ni `auto_map`), desplegable directamente en vLLM, OpenRouter, llama.cpp, Ollama y MLX.

El autor declara soporte para inglés, chino y ruso, y publica resultados propios en IFEval, GSM8K y EQ-Bench Creative Writing & Slop generados con Tenet OpenEvals sobre vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF oficial con escalera IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repositorio complementario |
| Idiomas soportados | Ingles, chino y ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer denso de 12,25B parámetros. Sobre esa base, el autor aplica un proceso en varias fases: trabajo quirúrgico de de-refusal y de-slop mediante el motor Lancet, finalización con GRPO (Group Relative Policy Optimization) con compuertas para el modo unslop, y exportación a FP8 (E4M3). El autor menciona tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que sugieren entrenamiento contrastivo, evaluación/entrenamiento de estilo conversacional y refuerzo con recompensa verificable orientado a SQL e incidentes.

La model card indica que el repositorio no requiere código personalizado: no hay `trust_remote_code` ni `auto_map`, y el checkpoint se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. El autor advierte que las cuantizaciones automáticas de terceros (cuantizadores uniformes genéricos) pueden comprimir de forma uniforme las compuertas del router MoE y degradar la ortogonalidad del subespacio Lancet, por lo que recomienda usar la cuantización GGUF oficial protegida con CKA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional multi-turno con comportamiento orientado a reducir rechazos y texto de relleno.
- Razonamiento y matemáticas básicas: el autor reporta resultados en GSM8K (35% de coincidencia estricta, 77,5% con extracción flexible).
- Generación de código y uso de herramientas (tool calling / function calling), según las etiquetas `agentic`, `tool-use` y `coding`.
- Capacidades agénticas y razonamiento multi-paso, respaldadas por la etiqueta `agentic` y el entrenamiento GRPO.
- Soporte multilingüe declarado en inglés, chino y ruso.
- Seguimiento de instrucciones evaluado con IFEval (55% de precisión estricta a nivel de prompt y 65,08% a nivel de instrucción).
- Estilo conversacional "unslop" con tasa declarada de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Compatibilidad directa con vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX sin código personalizado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con menor tasa de rechazos y respuestas más directas, lo que reduce fricción en flujos de soporte; su formato estándar de chat y su compatibilidad con vLLM facilitan el despliegue en producción.
- Asistentes de código en pipelines de CI/CD: las etiquetas `coding` y `tool-use` indican soporte para generación de código y llamadas a funciones, integrable en herramientas de revisión o generación de parches mediante vLLM o llama.cpp.
- Agentes autónomos de múltiples pasos: el entrenamiento con GRPO y la etiqueta `agentic` lo orientan a tareas que requieren planificación y uso de herramientas encadenadas, como consultas a APIs o ejecución de comandos.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en tareas de diagnóstico y SQL, útil para asistentes de operaciones o generación de consultas en entornos de datos.
- Generación de contenido creativo sin relleno: la tasa declarada de 0,0 en slop y rechazo en EQ-Bench lo hace adecuado para redacción creativa o marketing donde se penaliza el texto genérico.
- Despliegue en hardware de consumo: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M, etc.) permiten ejecutarlo en GPUs de 8-16 GB o en Mac con MLX, útil para prototipado local y aplicaciones de escritorio.
- Evaluación comparativa de técnicas de de-refusal: investigadores pueden usar el modelo como referencia para estudiar el efecto del motor Lancet y GRPO sobre tasas de rechazo y calidad conversacional.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12,25B parámetros, en FP8 el peso ocupa aproximadamente 12,25 GB, y en GGUF Q4_K_M alrededor de 7-8 GB (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en A100 40GB, H100, L40S y RTX 4090 (24 GB) en FP8 o cuantizaciones GGUF.
- GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M o Q5_K_M en GPUs de 8-16 GB; el autor menciona un notebook de Colab para T4 en el repositorio tenet-lab.
- Opciones de despliegue: vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX; el autor proporciona comandos para Ollama (`ollama run hf.co/...:Q4_K_M`) y llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12,25B | No disponible | Apache-2.0 | Fine-tune de Mistral-Nemo con de-refusal y unslop; FP8 y GGUF oficiales |
| Mistral-Nemo-Instruct-2407 (base) | 12,25B | No disponible | Apache-2.0 | Modelo base sin el proceso Lancet/GRPO; comportamiento más conservador en rechazos |
| Mistral-7B-Instruct | ~7B | No disponible | Apache-2.0 | Alternativa más pequeña de la familia Mistral, menor capacidad pero menor huella de VRAM |
| Gemma-2-9B-Instruct | ~9B | No disponible | Licencia Gemma | Alternativa de tamaño similar con licencia más restrictiva para uso comercial |

La comparación se limita a datos de parámetros y licencia; no hay resultados de benchmarks comparativos publicados en la información disponible para estos modelos.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El proceso de de-refusal puede aumentar la probabilidad de respuestas a solicitudes sensibles; es necesario aplicar filtros y políticas de uso en producción.
- La tasa declarada de slop y rechazo de 0,0 en EQ-Bench no garantiza ausencia de alucinaciones ni de respuestas inapropiadas en otros dominios.
- La longitud de contexto no está documentada en la información proporcionada; debe verificarse contra el modelo base antes de usarlo en tareas de contexto largo.
- El soporte multilingüe se declara para inglés, chino y ruso; el rendimiento en español no está documentado.
- El autor advierte que las cuantizaciones automáticas de terceros pueden degradar el modelo; se recomienda usar la cuantización GGUF oficial protegida con CKA.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Mistral-Nemo-Instruct-2407 también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del modelo base.
- El modelo tiene 1 like y 4062 descargas en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
