# g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario g-oQ el 23 de diciembre de 2026. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con oQ, la herramienta de cuantización mixta del proyecto oMLX v0.8.9, con un promedio efectivo de 4,667 bits por peso sobre el checkpoint completo. El modelo base pertenece a la familia Mistral Large 5 y, por su nomenclatura (95B-A7B), se infiere una arquitectura Mixture-of-Experts con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, aunque el autor no publica la ficha técnica del base en este repositorio.

La relevancia de esta publicación es práctica: reduce un checkpoint de más de 100.000 millones de parámetros lógicos a 58,4 GB en disco (54,4 GiB), lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada de 64 GB o superior, algo inviable con pesos en BF16. Además, el checkpoint incluye una cabeza MTP (multi-token prediction) de 3,3B parámetros y un módulo de visión de 1,67B, lo que sugiere capacidades multimodales y decodificación especulativa.

Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y el recuento de parámetros no está verificado por Hugging Face. Es, por tanto, un artefacto experimental de un autor individual, no una publicación oficial de Mistral AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida de la nomenclatura 95B-A7B del modelo base; no confirmada en la model card) |
| Parámetros totales | 100,162B lógicos en el checkpoint cuantizado (95,192B LM + 1,670B visión + 3,300B cabeza MTP) |
| Parámetros activos | Aproximadamente 7B (inferido de "A7B" en el nombre; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta: MXFP4 grupo 32 (93,264% de los pesos, 4,25 bits/peso), Affine 8-bit grupo 64 (4,989%, 8,50 bits/peso), BF16 (1,747%, 16 bits/peso); promedio efectivo 4,667 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (library_name: mlx) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento; solo documenta el esquema de cuantización. Los metadatos de Hugging Face etiquetan el modelo con `mistral_large5`, lo que indica que deriva de la familia Mistral Large 5 de Mistral AI, y el sufijo `95B-A7B` apunta a un diseño Mixture-of-Experts con 95.000 millones de parámetros totales y 7.000 millones activos. El checkpoint añade dos componentes diferenciados: un módulo de visión de 1,67B parámetros (3,339 GB en disco) y una cabeza MTP de 3,3B parámetros (1,815 GB), esta última orientada a predicción multi-token, técnica habitual para acelerar la decodificación especulativa.

La cuantización se realizó con oQ (oMLX v0.8.9) en precisión mixta: el 93,26% de los pesos lógicos se almacena en MXFP4 con grupos de 32, el 4,99% en Affine 8-bit con grupos de 64 y el 1,75% restante se mantiene en BF16. Esta distribución asigna más bits a capas sensibles (típicamente embeddings, cabezas de atención o normas) y menos al grueso de las matrices, logrando 54,423 GiB de almacenamiento frente a los aproximadamente 200 GB que ocuparía el mismo modelo en BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades específicas no documentadas en la model card).
- Procesamiento de imágenes: el checkpoint incluye un módulo de visión de 1,67B parámetros, lo que indica soporte multimodal de entrada visual.
- Predicción multi-token (MTP): la cabeza dedicada de 3,3B parámetros permite decodificación especulativa para reducir la latencia de generación.
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de cuantización MXFP4 y Affine 8-bit.
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Studio o MacBook Pro con memoria unificada de 64 GB o más: el checkpoint de 54,4 GiB cabe en un equipo de sobremesa Apple Silicon, permitiendo ejecutar un modelo de escala 95B-A7B sin GPU dedicada ni conexión a la nube, útil para prototipado y evaluación offline.
- Decodificación acelerada con MTP: la cabeza de predicción multi-token puede aprovecharse para reducir la latencia por token en tareas de generación larga, como resúmenes de documentos o generación de código, siempre que el runtime MLX explote esta capacidad.
- Análisis de imágenes en本地: el módulo de visión de 1,67B parámetros permite tareas de descripción de imágenes, extracción de texto de capturas o clasificación visual sin enviar datos a servicios externos, relevante para flujos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: al ser un checkpoint oQ4e reproducible con oMLX v0.8.9, sirve como referencia para medir la degradación de calidad frente al modelo base en BF16 en tareas de razonamiento y generación.
- Investigación sobre cuantización mixta: la distribución documentada (MXFP4 + Affine 8-bit + BF16) permite estudiar el impacto de asignar precisión por componente en modelos MoE de gran escala.
- Prototipado de asistentes conversacionales en local: para desarrolladores que quieran validar prompts, herramientas y flujos de agente antes de desplegar en infraestructura con GPU, este checkpoint ofrece un entorno de pruebas sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la distribución de bits y el almacenamiento; no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 54,4 GiB solo para pesos; con overhead de KV cache y activaciones, se recomienda un mínimo de 64 GB de memoria unificada en Apple Silicon para contexto moderado, y 96 GB o más para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 64 GB o más). El formato MLX no está pensado para GPUs NVIDIA, aunque los pesos podrían reconvertirse a otros runtimes.
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe en su formato actual; requeriría cuantizaciones más agresivas (2-3 bits) o descarga a CPU, con degradación de rendimiento.
- Opciones de despliegue: MLX (runtime nativo, library_name: mlx) y mlx-lm. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B lógicos (cuantizado a 4,667 bits/peso) | No disponible | No disponible | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B-A7B (según nomenclatura) | No disponible | No disponible | Hugging Face |
| Otros modelos MoE de escala similar (p. ej., familias Mistral Large 5) | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la propia cuantización, ya que la información proporcionada no incluye datos de modelos alternativos de la misma categoría. No se dispone de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validación comunitaria del checkpoint.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview antes de cualquier despliegue en producción.
- Recuento de parámetros sin verificar por Hugging Face: los tamaños indicados proceden de la model card del autor y no han sido validados por la plataforma.
- La cuantización a 4,667 bits/peso promedio introduce degradación de calidad frente al modelo base en BF16; no hay benchmarks publicados que cuantifiquen esa pérdida.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en infraestructura NVIDIA sin reconversión.
- El módulo de visión y la cabeza MTP pueden no estar soportados por todos los runtimes MLX; su disponibilidad efectiva depende de la versión de mlx-lm.
- El autor advierte de que el checkpoint se recuantizó el 2026-12-23 con oMLX v0.8.9 y recomienda volver a descargarlo si se tenía una copia anterior; versiones previas pueden ser inconsistentes.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
