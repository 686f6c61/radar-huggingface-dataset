# immanuelpeter/GLM-5.3-Flash-Vision

## Resumen

GLM-5.3-Flash-Vision es un repositorio que empaqueta, de forma aislada, el codificador visual nativo y el módulo de fusión (merger) aprendido del modelo multimodal GLM-5.3-Flash, desarrollado originalmente por Z.ai (zai-org). No se trata de un modelo de lenguaje completo, sino de un extractor de características visuales: recibe imágenes y devuelve representaciones vectoriales de 4096 dimensiones listas para alimentar un decoder o para tareas de recuperación y clasificación. El autor del empaquetado es el usuario immanuelpeter, que ha extraído los tensores `model.visual.*` del shard 62 del checkpoint original y los ha publicado con la misma licencia MIT.

El interés de este repositorio es práctico: permite reutilizar el tower visual de un modelo frontera sin cargar los cientos de miles de millones de parámetros del LLM asociado. Con 563,6 millones de parámetros y un repositorio de 1,1 GB en BF16, cabe en GPUs de consumo y se integra directamente con `transformers` mediante la arquitectura `glm5_next_vision`. Es relevante para investigadores que quieran hacer ablations sobre el encoder visual, construir pipelines de recuperación multimodal o comparar towers visuales sin depender del modelo completo.

La validación de paridad es un punto fuerte: los 347 tensores se comparan con el checkpoint padre mediante `torch.equal`, lo que garantiza que las características extraídas son idénticas a las del modelo original. No obstante, la información publicada no incluye detalles sobre el entrenamiento del tower, los datos utilizados ni evaluaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (GLM5NextVisionConfig) con patch embed Conv3d y merger aprendido |
| Parametros totales | 563.627.008 (347 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), config.json, preprocessor_config.json |

## Arquitectura y entrenamiento

El componente principal es un tower visual de 24 bloques con dimensión oculta 1024, 16 cabezas de atención, capa intermedia de 4096 y activación SiLU. El patch embedding usa una convolución 3D con tamaño de parche espacial 14 y tamaño temporal 2, sobre imágenes de 448×448 píxeles, lo que introduce capacidad de procesamiento de vídeo o secuencias de frames. La atención incorpora 2D-RoPE axial, una variante que codifica posiciones en ejes separados y que suele mejorar la generalización a resoluciones no vistas durante el entrenamiento.

Tras el tower, un módulo de compresión agrupa espacialmente los parches 2×2 de 1024 dimensiones en vectores de 4096, y un merger aprendido transforma esa representación: `Linear(4096, 4096)` sin bias, `LayerNorm(4096)`, GELU, una SwiGLU con `Linear(4096, 10240)` en gate y up, y `Linear(10240, 4096)` de bajada con SiLU y clamp a 10. El resultado son embeddings de 4096 dimensiones por grupo de parches. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de alineación; el repositorio solo documenta la extracción y la verificación de paridad, no el preentrenamiento.

## Capacidades

- Extracción de características visuales: genera embeddings de 4096 dimensiones a partir de imágenes de 448×448.
- Procesamiento de secuencias temporales: el Conv3d con parche temporal 2 permite tratar frames consecutivos como una dimensión adicional.
- Compresión espacial 2×2: reduce el número de tokens visuales a costa de resolución fina, adecuado para tareas de recuperación global.
- Integración con `transformers`: pipeline `image-feature-extraction` y carga directa mediante la clase de configuración `Glm5NextVisionConfig`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a través de la infraestructura de Hugging Face.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un encoder.
- No se documentan capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Recuperación de imágenes por similitud: los embeddings de 4096 dimensiones permiten indexar un corpus visual y buscar vecinos cercanos con FAISS o pgvector, sin necesidad de cargar el LLM completo.
- Clasificación y etiquetado visual: congelando el tower y entrenando una cabeza lineal sobre los embeddings se obtienen clasificadores ligeros para dominios específicos, reutilizando características de un modelo frontera.
- Deduplicación de datasets: comparar embeddings de imágenes para detectar duplicados o near-duplicates en corpus de entrenamiento antes de pasar por el pipeline de fine-tuning.
- Análisis de vídeo por frames: el parche temporal 2 permite agrupar pares de frames y obtener representaciones que capturan movimiento a corto plazo en tareas de detección de eventos.
- Evaluación comparativa de encoders: al ser un extractor aislado y con paridad verificada, sirve como baseline reproducible frente a CLIP, SigLIP o DINOv2 en benchmarks de feature extraction.
- Preprocesamiento en pipelines multimodales: generar cachés de embeddings visuales una sola vez y reutilizarlas en múltiples experimentos de alineación visión-lenguaje, reduciendo el coste de cómputo.
- Investigación de arquitecturas: modificar el merger o la compresión 2×2 y medir el impacto en tareas downstream sin reentrenar el tower.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta una comprobación de paridad tensorial (`torch.equal` sobre los 347 tensores) frente al checkpoint padre, no métricas de calidad de representación como ImageNet kNN, retrieval en COCO o linear probing.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB en BF16 para los pesos (563,6 M de parámetros), más memoria de activaciones según el tamaño del batch y la resolución; con batch pequeño cabe en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para inferencia cómoda; A100/H100 solo necesarias para batches grandes o extracción masiva.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; también en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: `transformers` (pipeline `image-feature-extraction`), endpoints de Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Vision | 563,6 M | 4096 | 448×448, parche 14, temporal 2 | MIT | Hugging Face |
| SigLIP (ViT-SO400M) | ~400 M | 1152 | 384×384 | Apache 2.0 | Hugging Face |
| DINOv2 (ViT-L/14) | ~300 M | 1024 | 518×518 | Apache 2.0 (variantes) | Hugging Face |
| CLIP ViT-L/14 | ~428 M | 768 | 224×224 | MIT | Hugging Face |

La comparación es aproximada: SigLIP, DINOv2 y CLIP son encoders visuales independientes con benchmarks públicos amplios, mientras que GLM-5.3-Flash-Vision es un componente extraído de un modelo multimodal y carece de evaluaciones publicadas. Su ventaja es la dimensión de embedding (4096) y el soporte temporal; su desventaja es la ausencia de métricas verificables y de documentación sobre el entrenamiento.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; cualquier uso conversacional requiere emparejarlo con un LLM.
- Ausencia de benchmarks: no hay evidencia publicada de calidad de representación frente a encoders establecidos.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos demográficos, culturales o de representación.
- Resolución fija: el preprocesamiento asume 448×448; imágenes de otra relación de aspecto se redimensionan y pueden perder detalle.
- Compresión 2×2: reduce la granularidad espacial, lo que puede perjudicar tareas que requieren localización fina (detección de objetos pequeños, OCR).
- Idiomas: al ser un encoder visual, el soporte lingüístico depende del modelo de texto con el que se combine; no hay información al respecto.
- Licencia MIT: permite uso comercial, pero conviene verificar que el checkpoint padre (zai-org/GLM-5.3-Flash) mantiene la misma licencia y que la extracción cumple sus términos.
- Mantenimiento: repositorio con 97 descargas y 0 likes, creado en septiembre de 2026; no hay garantía de actualizaciones ni de soporte del autor.
- Dependencia de la versión de `transformers`: requiere una versión que incluya `glm5_next_vision`; versiones anteriores no cargarán el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/immanuelpeter/GLM-5.3-Flash-Vision
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/glm5.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/glm5.py
- Repositorio de benchmarks: https://github.com/immanuel-peter/vision-tower-bench
- Ejemplo de inferencia: https://huggingface.co/immanuelpeter/GLM-5.3-Flash-Vision/blob/main/examples/inference.py
