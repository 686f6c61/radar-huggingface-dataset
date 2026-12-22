# nativ-community/NemoChonk-Flash-422B-A24B-Preview-4bit

## Resumen

NemoChonk Flash 422B A24B Preview es un modelo multimodal de tipo imagen-texto a texto desarrollado por Mistral, publicado en formato cuantizado de 4 bits por la comunidad nativ-community para su ejecución en Apple Silicon mediante MLX-VLM. Se trata de un modelo de mezcla de expertos (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, lo que le permite mantener una huella de cómputo por paso propia de un modelo mucho menor mientras conserva la capacidad de representación de un modelo de gran escala.

Esta ficha cubre la conversión cuantizada de 4 bits, que aplica cuantización affine de 4 bits con grupos de 64 a 320 proyecciones del modelo de lenguaje (atención y capas feed-forward), mientras preserva los expertos enrutados en su formato MXFP4 original con grupos de 32, y mantiene el codificador visual, los embeddings, la cabeza de salida, los routers y las normalizaciones en precisión nativa. El checkpoint incluye además un drafter de predicción multi-token (MTP) que habilita decodificación especulativa en Apple Silicon.

Su relevancia actual radica en que permite ejecutar un modelo de 422B parámetros en hardware de consumo de Apple con un tamaño de pesos de 232,78 GB para los tensores objetivo más 6,52 GB del archivo MTP, algo inviable con el checkpoint original en precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia Mistral 5 |
| Parámetros totales | 422.000 millones (422B) |
| Parámetros activos | 24.000 millones (24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit affine (grupos de 64) en proyecciones del modelo de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precisión nativa en visión, embeddings, cabeza de salida, routers y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors (MLX), con archivo MTP adicional `mtp-native.safetensors` |
| Tamaño del repo | 239,3 GB |
| Tensores objetivo | 232,78 GB |
| Archivo MTP | 6,52 GB |
| Librería | mlx, mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 422B parámetros totales y 24B activos, perteneciente a la familia Mistral 5. La conversión cuantizada aplica 4-bit affine con grupos de 64 a 320 proyecciones del modelo de lenguaje, incluidas las capas de atención y feed-forward, mientras que los expertos enrutados conservan su formato MXFP4 original con grupos de 32. El codificador visual, los embeddings, la cabeza de salida, los routers y las capas de normalización se mantienen en la precisión nativa del modelo original, lo que preserva la calidad en los componentes más sensibles a la cuantización.

El checkpoint incluye un drafter de predicción multi-token (MTP) en el archivo `mtp-native.safetensors`, que contiene los tensores originales de Mistral, incluidos los expertos MXFP4. Este drafter habilita decodificación especulativa automática en Apple Silicon con la revisión de MLX-VLM `ff87dd13`, y puede desactivarse con `--no-mtp` para usar decodificación autoregresiva ordinaria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento configurable mediante `--reasoning-effort` (por ejemplo, `low`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): admite preguntas visuales pasando `--image` junto con el prompt.
- Decodificación especulativa mediante el drafter MTP incluido, con activación automática en MLX-VLM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está diseñado para ejecutarse en Mac mediante MLX-VLM, permitiendo usar un modelo de 422B parámetros en hardware de consumo de Apple con cuantización de 4 bits.
- Preguntas visuales (VQA): el modelo acepta una imagen junto con un prompt de texto, adecuado para tareas de descripción de imágenes, extracción de información visual y diálogo sobre contenido gráfico.
- Decodificación especulativa de baja latencia: el drafter MTP incluido acelera la generación en Apple Silicon sin requerir repositorios o código adicionales.
- Razonamiento con presupuesto de cómputo ajustable: el parámetro `--reasoning-effort` permite controlar el esfuerzo de razonamiento según la tarea, útil para equilibrar latencia y calidad.
- Evaluación de modelos MoE de gran escala: útil para investigadores que necesitan probar modelos de 422B parámetros sin acceso a infraestructura de datacenter.
- Prototipado de aplicaciones multimodales: integración en pipelines de MLX-VLM para experimentar con entrada de imagen y texto en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores objetivo ocupan 232,78 GB y el archivo MTP añade 6,52 GB; la memoria en tiempo de ejecución depende además de la longitud de contexto y la configuración de caché.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para alojar el checkpoint (el tamaño del repo es de 239,3 GB).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada adecuada; no está orientado a GPU NVIDIA consumer.
- Opciones de despliegue: MLX-VLM (revisión `ff87dd13` o superior para MTP automático; en versiones anteriores, `--draft-model` apuntando al mismo repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview (4-bit, nativ-community) | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| NemoChonk Flash 422B A24B Preview (original, Mistral) | 422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, checkpoint original |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits en las proyecciones del modelo de lenguaje puede introducir degradación de calidad frente al checkpoint original; los expertos enrutados conservan MXFP4 y los componentes sensibles permanecen en precisión nativa para mitigarlo.
- El tamaño del repo (239,3 GB) exige hardware Apple Silicon con memoria unificada muy elevada; la memoria en tiempo de ejecución crece con la longitud de contexto y la caché.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar los términos del archivo `LICENSE.md` antes de cualquier uso comercial.
- El modelo está etiquetado como "Preview", lo que implica que puede cambiar o no representar la versión final.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni resultados de benchmarks.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- La ejecución con MTP automático requiere la revisión específica de MLX-VLM (`ff87dd13`); en versiones anteriores es necesario pasar `--draft-model`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-4bit
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión concreta del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Colección de formatos de cuantización: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revisión con MTP): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
