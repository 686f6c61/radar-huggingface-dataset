# IteraCompute/gemma-4-E4B-MXFP4

## Resumen

IteraCompute/gemma-4-E4B-MXFP4 es una cuantización en formato OCP MXFP4 del modelo multimodal google/gemma-4-E4B, desarrollada por IteraCompute. El modelo base es un Gemma4ForConditionalGeneration de tipo any-to-any, capaz de procesar texto, imagen y audio, y la versión cuantizada reduce el peso en disco de 14,89 GiB (BF16) a 9,50 GiB, un 36,2 % menos, manteniendo en BF16 nativo los codificadores de visión y audio, las proyecciones PLE y las normalizaciones.

La relevancia de esta ficha radica en que ofrece una alternativa portable para desplegar un modelo multimodal de gran tamaño en una única GPU de 12 GB, con compatibilidad con aceleradores Blackwell, ROCm y CPU moderna con soporte para formatos de microscale. La licencia Apache 2.0 heredada del modelo original facilita el uso comercial y la integración en productos propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con torres de visión y audio |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | OCP MXFP4 (E2M1 + E8M0, group size 32, W4A16) para 294 matrices lineales del backbone; torres y capas críticas en BF16 |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B sigue la arquitectura Gemma4ForConditionalGeneration, que integra un backbone de lenguaje tipo transformer con un codificador de visión y un codificador de audio, permitiendo entradas y salidas multimodales (any-to-any). La versión MXFP4 cuantiza únicamente las 294 matrices lineales del backbone lingüístico (1,95 GiB empaquetados), mientras que el resto del modelo (7,54 GiB) permanece en BF16 nativo: torres de visión y audio, embeddings, proyecciones PLE (per-layer embeddings) y capas de normalización. Esto preserva la precisión en las partes más sensibles del modelo.

La cuantización emplea el estándar OCP MX v1.0 con formato E2M1 (4 bits) y escala compartida E8M0 por grupo de 32 elementos. La reconstrucción de pesos medida contra el modelo original tiene una SQNR media de 18,872 dB (mínima 17,79 dB, equivalente a un RMSE del 11,39 %), evaluada sobre 2.424 tensores de salida. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto, imagen y audio.
- Procesamiento de visión: interpretación de imágenes, descripción y respuesta a preguntas visuales.
- Procesamiento de audio: transcripción y comprensión de contenido sonoro.
- Capacidad multilingüe, con foco en inglés y chino y soporte para otros idiomas.
- Despliegue compatible con vLLM ≥ 0.8.5 y transformers ≥ 4.51.0 mediante compressed-tensors.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes o decodificación especulativa.

## Casos de uso

- Asistente multimodal en atención al cliente: el modelo puede responder consultas que incluyan imágenes, como capturas de pantalla o fotos de productos, junto con texto, en un único flujo de conversación.
- Accesibilidad y transcripción: convertir audio en texto y generar resúmenes o respuestas contextuales, útil en aplicaciones de lectura de documentos o notas de voz.
- Análisis de documentos con contenido visual: extracción de información de facturas, tickets o formularios escaneados combinando la torre de visión con el razonamiento del backbone de texto.
- Prototipado rápido en GPUs de consumo: al reducir la huella a 9,50 GiB, el modelo se puede servir en una única GPU de 12 GB para pruebas locales de aplicaciones multimodales.
- Despliegue en entornos con ROCm o aceleradores Blackwell: la cuantización MXFP4 está pensada para portabilidad entre proveedores, facilitando su uso en clústeres con hardware no NVIDIA o de nueva generación.
- Investigación en cuantización de modelos multimodales: el artefacto permite reproducir y evaluar el impacto de MXFP4 sobre las torres de visión y audio en comparación con el modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index del autor contiene una entrada con lista de resultados vacía. Como única métrica de calidad de cuantización, el autor reporta una SQNR media de 18,872 dB sobre 2.424 tensores de salida.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 9,50 GiB (10,20 GB) en disco; en inferencia con BF16 para capas no cuantizadas y MXFP4 para el backbone, el autor indica una GPU mínima de 12 GB.
- GPU recomendadas: NVIDIA Blackwell (para MXFP4 nativo), GPUs AMD con ROCm (CDNA 3/4) y aceleradores compatibles con OCP Microscaling.
- GPU de consumo: cabe en GPUs de 12 GB como NVIDIA RTX 3060 12 GB o RTX 4070, según el autor.
- Opciones de despliegue: vLLM ≥ 0.8.5 con `compressed-tensors`, transformers ≥ 4.51.0; no se documentan otros backends como llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Idiomas | Licencia | Hardware mínimo |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-E4B-MXFP4 | OCP MXFP4 (W4A16) | 9,50 GiB | en, zh, multilingüe | Apache 2.0 | 12 GB |
| google/gemma-4-E4B (original) | BF16 | 14,89 GiB | no disponible | Apache 2.0 | 24 GB |
| IteraCompute/gemma-4-E4B-NVFP4 | NVFP4 (W4A16) | no disponible | igual al base | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La cuantización MXFP4 introduce un error de reconstrucción con SQNR medio de 18,872 dB y RMSE del 11,39 %; en tareas sensibles a la precisión puede haber degradación respecto al modelo BF16, aunque no se publican benchmarks comparativos.
- El modelo hereda los sesgos y riesgos de alucinación del modelo base google/gemma-4-E4B, que no se detallan en la documentación disponible.
- Los idiomas principales son inglés y chino; el rendimiento en otros idiomas (incluyendo castellano) no está documentado.
- Aunque la licencia Apache 2.0 permite uso comercial, debe verificarse la licencia del modelo base original para confirmar compatibilidad completa.
- La cuantización MXFP4 depende de soporte de runtime para compressed-tensors y microscaling; en backends sin soporte puede ser necesario convertir el modelo.
- Los parámetros totales y activos, el contexto máximo y los resultados de benchmarks no se incluyen en la documentación disponible; conviene verificar la ficha del modelo base.

## Enlaces

- Modelo cuantizado: https://huggingface.co/IteraCompute/gemma-4-E4B-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Edición NVFP4: https://huggingface.co/IteraCompute/gemma-4-E4B-NVFP4
- Colección de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/
- API de IteraCompute: https://iteracompute.com/models/
- Plataforma de IteraCompute: https://platform.iteracompute.com/subprocessors/
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/59_colab_gemma_4_e4b_nvfp4_mxfp4.ipynb
- Aplicación IteraBot: https://iteracompute.com/harness/
- Especificación OCP MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
