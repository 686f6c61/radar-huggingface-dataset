# klcharizardqwq/NemoChonk-Nano-95B-A7B-MXFP4-MXFP8-Vision-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-MXFP4-MXFP8-Vision-MTP-MLX es una conversión experimental de precisión mixta del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario klcharizardqwq para ejecución en Apple Silicon mediante MLX. El modelo combina el modelo de lenguaje, el codificador de visión Pixtral, el proyector multimodal y una cabeza nativa de predicción multi-token (MTP) en un único paquete de 1.711 tensores distribuidos en 35 shards, con 52,312 GiB de datos de tensor.

La propuesta es un empaquetado de cuantización MXFP4/MXFP8 orientado a oMLX 0.8.9 con soporte `mistral_large5`, pensado para desarrolladores que quieren ejecutar un modelo multimodal de gran tamaño en equipos Apple Silicon sin recalibración ni fine-tuning. El pipeline declarado es image-text-to-text y el modelo base es la versión Preview de Mistral.

Su relevancia es acotada y experimental: la model card advierte explícitamente de que la build no ha sido validada para inferencia, OCR, contexto largo, aceptación especulativa ni velocidad en Apple Silicon. Se trata de un artefacto de conversión de pesos, no de un modelo entrenado o evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabecera MTP (según model card; mapeo `mistral_large5` en oMLX) |
| Parametros totales | 95B (según nombre del modelo; no verificado) |
| Parametros activos | 7B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (grupos de 32), MXFP8 (grupos de 32), affine 8-bit (grupos de 64), BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX, 35 shards, 52,312 GiB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal con arquitectura de tipo Mixture of Experts según la nomenclatura A7B (aproximadamente 7B de parámetros activos sobre 95B totales). Incluye codificador de visión Pixtral, proyector multimodal y cabeza de predicción multi-token (MTP) nativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

La conversión de klcharizardqwq no aplica calibración ni fine-tuning: es una conversión directa de pesos que conserva los bytes MXFP4 empaquetados de los expertos enrutados (incluido MTP), usa MXFP4 en FFNs densas y compartidas, MXFP8 en proyecciones de atención y visión, adaptador multimodal, embeddings y proyecciones latentes de expertos, y affine 8-bit en matrices densas de MTP, proyecciones de query del indexer y LM head. Routers, normas, pesos de convolución y controles recurrentes permanecen en BF16 o FP32. Los grupos de cuantización son de 32 para MXFP4/MXFP8 y de 64 para affine 8-bit.

## Capacidades

- Generación de texto conversacional (pipeline declarado: conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante codificador Pixtral y proyector multimodal.
- Predicción multi-token (MTP) nativa, activable como "Lightning MTP" en oMLX.
- Capacidad de razonamiento, código, matemáticas y tool calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local multimodal en Mac con Apple Silicon: el paquete está diseñado para cargarse en oMLX 0.8.9 con soporte `mistral_large5`, permitiendo consultas sobre imágenes y texto sin salir del equipo. Adecuado por el empaquetado MLX y el tamaño de 52,312 GiB de tensor data, aunque requiere validación previa.
- Evaluación de cuantización MXFP4/MXFP8 en hardware Apple: sirve como banco de pruebas para medir el impacto de precisión mixta en calidad de generación y consumo de memoria frente a alternativas affine o BF16.
- Investigación sobre predicción multi-token: la inclusión de la cabecera MTP permite experimentar con decodificación especulativa en oMLX, siempre que se valide la tasa de aceptación (no verificada en esta build).
- Prototipado de asistentes de visión para documentos: el codificador Pixtral y el proyector multimodal habilitan tareas de descripción de imágenes y lectura de documentos, aunque la model card advierte que el OCR no está validado.
- Benchmarking de memoria en sistemas de 64 GB: la model card recomienda monitorizar la presión de memoria, lo que convierte este paquete en un caso de estudio para planificación de recursos en equipos con RAM unificada limitada.
- Integración en pipelines de conversación multi-turno: el pipeline conversational y la ventana de contexto (no disponible) permiten construir diálogos con historial, sujeto a la validación pendiente de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la build no ha sido validada para inferencia, OCR, contexto largo, aceptación especulativa ni velocidad en Apple Silicon.

## Requisitos de hardware

- VRAM/RAM estimada: 52,312 GiB de datos de tensor más cachés, procesamiento de imágenes y buffers de trabajo; la model card menciona presión de memoria especialmente en sistemas de 64 GB.
- GPU recomendadas: Apple Silicon con MLX y oMLX 0.8.9; no se especifican modelos concretos de chip.
- Cabe en consumer GPU: orientado a Apple Silicon; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.8.9 con soporte `mistral_large5`; vLLM, llama.cpp, Ollama y TGI no están indicados en la información disponible.
- Latencia y throughput: no disponible; la model card recomienda empezar con una petición, contexto corto y MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MXFP4-MXFP8-Vision-MTP-MLX | 95B totales / 7B activos (no verificado) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B (según nombre) | no disponible | licencia Mistral | Hugging Face (modelo base) |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B / 7B (según nombre) | no disponible | no disponible | Hugging Face (layout MLX de referencia) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Build experimental sin validación de inferencia: un chequeo de ficheros correcto no garantiza generaciones utilizables.
- No validada para OCR, contexto largo, aceptación especulativa ni velocidad en Apple Silicon.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia mistral-5-ecosystem-open-weight-license: revisar condiciones de uso comercial antes de desplegar.
- Conversión directa sin calibración ni fine-tuning: la calidad depende íntegramente de los pesos originales y de la fidelidad de la cuantización.
- Requiere oMLX 0.8.9 con soporte `mistral_large5`; otras herramientas de despliegue no están contempladas.
- Monitorizar presión de memoria en sistemas de 64 GB; empezar con MTP desactivado y contexto corto.

## Enlaces

- Hugging Face: https://huggingface.co/klcharizardqwq/NemoChonk-Nano-95B-A7B-MXFP4-MXFP8-Vision-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Layout MLX de referencia: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp/tree/61c1d01de54b593656b7120aadff1bf0b321c20f
- Implementación oMLX Mistral Large 5: https://github.com/jundot/omlx/tree/v0.8.9/omlx/patches/mistral_large5
