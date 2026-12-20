# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw es una cuantización EXL3 de 3,02 bits por peso (bpw) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario abliter8-ai. El modelo base es un Mixture-of-Experts (MoE) de Mistral 5 con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token, ventana de contexto de 1 millón de tokens y entrada multimodal de texto e imagen. La cuantización EXL3 reduce el peso del repositorio a 41,0 GB, lo que facilita su despliegue en GPUs de gama alta y entornos con VRAM limitada frente a los 61,25 GB del checkpoint BF16/MXFP4 original.

La relevancia de esta ficha radica en que combina dos tendencias actuales: por un lado, arquitecturas híbridas con atención lineal (Gated DeltaProduct) y MoE disperso de gran escala; por otro, técnicas de compresión agresivas (EXL3 a ~3 bpw) que permiten ejecutar modelos de casi 100B parámetros en hardware más asequible. El modelo está pensado para desarrolladores e investigadores que necesitan evaluar rápidamente el equilibrio entre calidad, tamaño y coste de inferencia de un modelo multimodal de última generación.

Al tratarse de una cuantización comunitaria de un modelo en fase Preview, la información disponible sobre benchmarks y detalles de entrenamiento es escasa; esta ficha refleja únicamente los datos verificables de la model card y de la información de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaProduct (GDP) y atención dispersa NoPE Sparse MQA con DSA Lightning Indexer |
| Parámetros totales | 95,2B (modelo base) |
| Parámetros activos | 6,7B (modelo base, MoE con 512 expertos enrutados, top-10 + 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | EXL3 a 3,02 bpw (esta versión); MXFP4 empaquetado en el checkpoint original; GGUF disponible en repositorio separado |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (14 shards, 1.444 tensores, 41,0 GB en este repo) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina atención lineal y atención dispersa. Incluye conexiones residuales de tres flujos (3-stream Wide Residual) con logits de lectura, escritura y retención aprendidos; atención lineal Gated DeltaProduct (GDP) con `num_householder=3`, convolución causal 1D y normalización RMS por cabeza al estilo Mamba2, con inferencia recurrente en caché; y atención NoPE Sparse MQA con un DSA Lightning Indexer que selecciona `topk=2048`. La capa MoE es de tipo Latent Shortcut con 512 expertos enrutados, top-10 más un experto compartido, activación Clamped ReLU² y deserialización MXFP4 al vuelo de los expertos activos. Para la parte multimodal incorpora un codificador de visión Pixtral, un `PatchMerger` channel-major y un `VisionLanguageAdapter`.

El tokenizador es un BPE rápido de Hugging Face convertido desde Mistral Tekken v15 (vocabulario de 262.144 tokens), con paridad verificada al 100 % en IDs de token y en la plantilla de chat Jinja de Mistral v15, que admite el parámetro `reasoning_effort` con valores `"low"`, `"high"` y `"max"`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta versión EXL3 omite los sidecars FP32 `.qscale_weight` no usados y los pesos de la cabeza de decodificación especulativa `mtp_*`.

## Capacidades

- Generación de texto conversacional multilingüe en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `high`, `max`).
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`), con codificador de visión Pixtral.
- Ventana de contexto de hasta 1 millón de tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Capacidad de razonamiento multi-paso y modo de pensamiento controlable por plantilla de chat.
- Soporte de inferencia recurrente en caché para la atención lineal GDP, útil en generación de secuencias largas.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de interacciones sin truncar y respondiendo en diez idiomas.
- Análisis de documentos extensos con imágenes: gracias a la ventana de 1M tokens y a la entrada multimodal, permite resumir informes, contratos o artículos con figuras y tablas incrustadas en una sola pasada.
- Generación y revisión de código en pipelines de desarrollo: el modelo base está orientado a conversación y razonamiento; puede integrarse vía `transformers` con `trust_remote_code=True` para asistencia de código en repositorios con contexto muy largo.
- Investigación en arquitecturas híbridas: la implementación pura en PyTorch de GDP, atención dispersa y MoE Latent Shortcut sirve como referencia para estudiar atención lineal y enrutamiento disperso en producción.
- Evaluación de cuantización EXL3: esta versión a 3,02 bpw permite comparar la degradación de calidad frente al checkpoint MXFP4/BF16 original en tareas de razonamiento y visión.
- Despliegue en hardware de una sola GPU: con 41 GB de pesos, cabe en una H100 de 80 GB o una H200 de 141 GB, lo que facilita servir el modelo en entornos de investigación con recursos limitados.
- Procesamiento de imágenes y texto en aplicaciones de accesibilidad o documentación técnica: el codificador Pixtral permite describir, resumir o extraer información de capturas y diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 41,0 GB de pesos en EXL3 a 3,02 bpw; el checkpoint BF16/MXFP4 original ocupa 61,25 GB (verificado en H200 con 61,25 GB asignados y carga en ~12,6 s).
- GPU recomendadas: 1× H100 (80 GB) o 1× H200 (141 GB) para el modelo original; esta versión EXL3 de 41 GB debería caber en GPUs de 48 GB o superiores, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no disponible; con 41 GB de pesos no cabe en RTX 4090 (24 GB) sin cuantización adicional.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (implementación pura en PyTorch, sin kernels CUDA personalizados); GGUF disponible en `mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF`; fork de `llama.cpp` en la rama `nemochonk` de `fakerybakery/llama.cpp`; vLLM, TGI y Ollama no confirmados en la información disponible.
- Latencia y throughput: no disponible; solo se reporta un tiempo de carga de ~12,6 s en H200 para el checkpoint original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (esta cuantización EXL3) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, 41,0 GB |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, 61,25 GB |
| NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | Hugging Face (mrfakename) |
| Alternativas de ~100B MoE (p. ej. Mixtral 8x22B) | ~141B totales / ~39B activos | 64K tokens | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoría es limitada porque la información disponible solo menciona el hermano Flash de 422B y el checkpoint original. No se dispone de datos de benchmarks para comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo conversacional, existe riesgo, especialmente en contextos largos de 1M tokens.
- Limitaciones de contexto o idioma: aunque soporta diez idiomas, no se especifica el nivel de calidad por idioma; el contexto de 1M tokens puede degradar la recuperación de información en el centro de la ventana.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` no es de código abierto estándar; es necesario revisar el archivo `LICENSE.md` para conocer las condiciones de uso comercial.
- Caveats para producción: el modelo está en fase Preview y esta cuantización es comunitaria (0 descargas, 0 likes en el momento de la ficha); requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio. La cuantización EXL3 a 3,02 bpw puede degradar la calidad respecto al checkpoint original. Se omiten los pesos de la cabeza de decodificación especulativa `mtp_*`, por lo que no se puede usar decodificación especulativa nativa.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF cuantizado: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Fork de llama.cpp (rama nemochonk): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano Flash 422B: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Conversión HF del modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
