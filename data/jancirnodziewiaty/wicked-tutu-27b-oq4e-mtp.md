# jancirnodziewiaty/Wicked-Tutu-27B-oQ4e-mtp

## Resumen

Wicked-Tutu-27B-oQ4e-mtp es una cuantización de precisión mixta del modelo ReadyArt/Wicked-Tutu-27B, publicada por el usuario jancirnodziewiaty. El checkpoint está empaquetado en formato MLX y emplea la herramienta oQ (oMLX v0.7.3) para aplicar cuantización afín con distintos anchos de bit según la importancia de cada tensor, logrando un promedio efectivo de 5,044 bits por peso sobre los 27.781 millones de parámetros totales del modelo.

El paquete incluye tres componentes diferenciados: el modelo de lenguaje (26.896B parámetros), un codificador visual (0.461B) y una cabeza MTP (multi-token prediction, 0.425B), lo que indica que el modelo base es multimodal y dispone de decodificación especulativa integrada. La arquitectura declarada en los tags es qwen3_5, si bien no se detalla en la model card la configuración interna de capas, atención ni dimensión oculta.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 27B con visión y MTP en hardware Apple Silicon con un peso en disco de 17,5 GB, un tamaño notablemente inferior al que requeriría una cuantización uniforme de 4 bits y muy por debajo del checkpoint BF16 original. No obstante, la información pública es muy escasa: no se documentan licencia, idiomas, benchmarks ni pipeline, por lo que las evaluaciones cualitativas deben hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag: qwen3_5); detalles de capas y atención no disponibles |
| Parametros totales | 27.781.427.952 (27.781B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afín mixta: 4-bit grupo 64 (69,807%), 5-bit grupo 64 (23,680%), 6-bit grupo 64 (4,615%), 8-bit grupo 64 (0,041%), BF16 (1,857%); media efectiva 5,044 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (library_name: mlx) |
| Tamano del repo | 17,5 GB (16,314 GiB de pesos) |
| Componentes | LM: 26,896B (15,155 GiB); Vision: 0,461B (0,858 GiB); MTP head: 0,425B (0,301 GiB) |
| Modelo base | ReadyArt/Wicked-Tutu-27B |
| Herramienta de cuantizacion | oQ / oMLX v0.7.3 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá del tag qwen3_5, que apunta a la familia Qwen 3.5. Los datos de pesos confirman una estructura multimodal con un codificador visual de 0,461B parámetros y una cabeza MTP de 0,425B parámetros, además del tronco lingüístico de 26,896B. La presencia de una cabeza MTP sugiere que el modelo base fue entrenado con objetivos de predicción multi-token, lo que habilita decodificación especulativa nativa y puede mejorar el throughput en inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otros ajustes de alineamiento. Tampoco se documentan innovaciones de atención (lineal, sliding window, etc.) ni la configuración de cabezas y capas. La única información técnica verificable es la distribución de cuantización: la herramienta oQ asigna 4 bits a la mayor parte de los pesos (69,8%), reserva 5 y 6 bits para aproximadamente el 28% de los parámetros presumiblemente más sensibles, y mantiene en BF16 un 1,86% (0,516B parámetros), una estrategia típica para preservar capas de normalización, embeddings o proyecciones críticas.

## Capacidades

- Generación de texto y razonamiento en el tronco lingüístico de 26,896B parámetros.
- Procesamiento de imágenes mediante el codificador visual de 0,461B parámetros (visión multimodal).
- Decodificación especulativa mediante cabeza MTP de 0,425B parámetros, orientada a reducir latencia por token.
- Ejecución nativa en el stack MLX de Apple (Apple Silicon), con soporte de cuantización afín por grupos de 64.
- Capacidades multilingües: no disponibles en la documentación.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado en la model card.
- Modo thinking explícito: no documentado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 17,5 GB cabe en equipos con 24-32 GB de memoria unificada, permitiendo ejecutar un modelo de 27B con visión sin GPU dedicada.
- Análisis de documentos con imágenes: al combinar el tronco lingüístico con el codificador visual, puede emplearse para extraer información de capturas, diagramas o páginas escaneadas en flujos locales de escritorio.
- Asistentes de escritorio offline: la licencia y el pipeline no están documentados, pero técnicamente el formato MLX permite integrarlo en aplicaciones macOS que requieran privacidad total sin llamadas a la nube.
- Prototipado de decodificación especulativa: la cabeza MTP incluida permite experimentar con técnicas de aceleración de inferencia y medir su impacto en latencia sobre hardware Apple.
- Evaluación comparativa de cuantización mixta: útil para investigadores que quieran medir la pérdida de calidad de una asignación 4/5/6/8-bit frente al modelo base ReadyArt/Wicked-Tutu-27B en BF16.
- Generación de texto creativo y divulgativo en local: el tamaño de 27B ofrece mayor capacidad que modelos de 7-13B para tareas de redacción larga, siempre que se valide empíricamente la calidad tras la cuantización.
- Investigación sobre modelos Qwen 3.5 en formato MLX: sirve como referencia para estudiar el comportamiento de la familia en hardware Apple antes de invertir en checkpoints de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 16,314 GiB; con overhead de contexto y caché KV, se recomienda un mínimo de 20-24 GB de memoria unificada para contexto corto y 32 GB o más para contexto largo.
- GPU recomendadas: Apple Silicon (series M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX. No es compatible de forma nativa con CUDA sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con 24 GB o más de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090, 24 GB) requeriría conversión del formato MLX a otro runtime, no documentada por el autor.
- Opciones de despliegue: MLX (mlx-lm) es el runtime previsto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere optimizaciones de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Wicked-Tutu-27B-oQ4e-mtp | 27,781B | No disponible | MLX safetensors (5,044 bits/peso) | No disponible | Visión + MTP, 17,5 GB |
| ReadyArt/Wicked-Tutu-27B (base) | 27,781B | No disponible | No disponible | No disponible | Checkpoint original sin cuantizar |
| Qwen2.5-VL-32B | ~32B | 128K (referencia pública) | safetensors, GGUF | Apache 2.0 (referencia pública) | Alternativa multimodal de tamaño similar |
| Gemma 3 27B | 27B | 128K (referencia pública) | safetensors, GGUF | Gemma license (referencia pública) | Alternativa multimodal de tamaño similar |

Nota: los datos de las filas de Qwen2.5-VL-32B y Gemma 3 27B corresponden a información pública general de esos modelos y no a la documentación de esta ficha; se incluyen solo como referencia de categoría. No se dispone de benchmarks comparativos del modelo Wicked-Tutu.

## Limitaciones y advertencias

- Licencia no especificada: no es posible determinar si se permite uso comercial; debe consultarse al autor del modelo base antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: se desconoce la cobertura multilingüe real y la calidad en castellano.
- Contexto máximo no disponible: no se puede planificar el uso en tareas de contexto largo sin medición empírica.
- Cuantización mixta agresiva: el 69,8% de los pesos está a 4 bits, lo que puede degradar tareas sensibles (matemáticas, código, razonamiento profundo) frente al checkpoint BF16.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no hay evidencia de mitigación.
- Sesgos: no documentados; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos de género, etnia o ideología.
- Compatibilidad limitada: el formato MLX restringe el despliegue a hardware Apple; no hay soporte documentado para CUDA, ROCm ni runtimes de servidor.
- Modelo de nicho con 55 descargas y 0 likes: no hay validación comunitaria ni reportes de calidad.
- Fecha de creación futura (2026-10-19): la metadata indica una fecha posterior a la actual, lo que sugiere posible error de registro o un checkpoint de un modelo base no publicado ampliamente; conviene verificar la procedencia.
- Sin pipeline declarado: la integración con librerías estándar (transformers, diffusers) no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Wicked-Tutu-27B-oQ4e-mtp
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Tutu-27B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
