# haiping/FG-CLIP2-Base-velox

## Resumen

FG-CLIP2-Base-velox es una conversión del checkpoint qihoo360/fg-clip2-base a un contenedor `.vi` propietario del motor de inferencia velox, orientado a servir recuperación imagen-texto dentro de una API compatible con el endpoint `POST /v1/image-relevance`. Lo publica el usuario haiping y no introduce ningún entrenamiento nuevo: es una recompresión y poda del modelo original de Qihoo 360, con cuantización mixta FP8 E4M3 y BF16 sobre una base de arquitectura CLIP de dos torres (encoder visual y encoder de texto) de tamaño base.

El interés práctico está en el formato de despliegue: reduce el checkpoint a 618.587.728 bytes (unos 590 MiB) y elimina las cabezas que no se usan en producción (cabeza de texto corto, cabeza de cajas y cabeza de rasgos densos), conservando solo la ruta de texto largo (`walk_type="long"`), la cabeza de pooling y el tokenizer embebido en el contenedor. La fidelidad frente al modelo original en float32 es alta: los ids de token coinciden exactamente, el coseno de los embeddings de texto es ≥ 0,998 y el de imagen se sitúa entre 0,97 y 0,996 sobre imágenes de ruido sintético.

Es relevante para quien necesite un servicio de relevancia imagen-texto de baja huella de memoria y acoplado a un modelo de chat dentro de velox, pero no es un modelo de propósito general: no genera texto ni razona, solo produce embeddings alineados para búsqueda y filtrado multimodal. La licencia Apache-2.0 se hereda del checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (encoder visual + encoder de texto), variante FG-CLIP 2 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 E4M3 (capas q/k/v, output, fc1, fc2) con escala BF16 por fila (`amax / 448`); BF16 para patch embedding, cabeza de pooling, cabeza de texto largo y token embedding; float32 para proyección de query del pooling, embeddings posicionales, norms y biases |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | contenedor `.vi` de velox (`fgclip2_base_fp8.vi`, 618.587.728 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es qihoo360/fg-clip2-base, un CLIP de dos torres en configuración base. No se ha realizado entrenamiento adicional en esta publicación: la model card describe únicamente un proceso de conversión con `velox import-fgclip2 --fp8 all`, aplicado sobre la revisión `430fbc8a912c86fd4de601381b6245a0edab22f0` del checkpoint original. Por tanto, los datos de entrenamiento, el número de tokens vistos y la composición del dataset corresponden al modelo de Qihoo 360 y no se detallan en la información disponible.

La innovación técnica está en la compresión y el recorte: las capas pesadas del encoder visual y del encoder de texto pasan de float32 a FP8 E4M3 con una escala BF16 por fila calculada como `amax / 448`; el patch embedding, la cabeza de pooling (key/value, output y MLP), la cabeza de texto largo y el token embedding pasan a BF16; y se mantienen en float32 la proyección de query del pooling, los embeddings posicionales, las norms y los biases, que son los puntos más sensibles a la cuantización. Además se podan las cabezas no necesarias para la ruta de texto largo y para las características de imagen. El tokenizer (`tokenizer.json`) queda almacenado dentro del propio contenedor.

## Capacidades

- Extracción de embeddings de imagen y de texto alineados en un espacio común, para recuperación imagen-texto.
- Puntuación de relevancia imagen-texto servida a través de `POST /v1/image-relevance` cuando velox se arranca con `--clip-artifact fgclip2_base_fp8.vi`.
- Ruta de texto largo (`walk_type="long"`), pensada para descripciones extensas frente a la ruta de texto corto, que ha sido eliminada.
- Coincidencia exacta de ids de token respecto al modelo en float32, lo que permite sustituir el checkpoint original sin recalibrar el tokenizador.
- Fidelidad de embeddings alta: coseno ≥ 0,998 en texto y 0,97–0,996 en imagen sobre ruido sintético (≥ 0,9998 si se conservan las capas en BF16).
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión generativa ni audio; es exclusivamente un modelo de representación.

## Casos de uso

- Búsqueda y filtrado de imágenes por descripción textual: se indexan los embeddings de imagen del catálogo y se consulta con el embedding de texto de la consulta, usando el coseno como puntuación de relevancia dentro del endpoint de velox.
- Moderación y verificación de pares imagen-texto: se puntúa la relevancia entre el pie de foto declarado y la imagen subida, con umbral configurable, aprovechando la fidelidad de embeddings frente al modelo float32.
- Enriquecimiento de pipelines RAG multimodales: se generan embeddings de las figuras y capturas de un corpus documental para recuperarlas junto a fragmentos de texto, sirviendo el modelo junto a un modelo de chat en el mismo proceso velox.
- Deduplicación y clustering de imágenes: los embeddings de imagen permiten agrupar near-duplicates en un catálogo mediante similitud coseno, sin necesidad de un segundo modelo.
- Búsqueda en bibliotecas de activos creativos: recuperación de material gráfico por descripciones largas de campaña, apoyada en la ruta de texto largo que conserva esta conversión.
- Prefiltrado en sistemas de anotación automática: selección de las imágenes candidatas más relevantes para una etiqueta antes de pasarlas a un modelo generativo o a revisión humana, reduciendo coste por inferencia.
- Servicio de bajo consumo en CPU o GPU modesta: el contenedor de unos 590 MiB y la cuantización FP8 permiten desplegar el endpoint de relevancia en paralelo a un modelo de chat sin agotar la memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la conversión frente al modelo float32:

| Métrica | Resultado |
|---|---|
| Coincidencia de ids de token | exacta |
| Coseno de embeddings de texto (vs. float32) | ≥ 0,998 |
| Coseno de embeddings de imagen (vs. float32, ruido sintético) | 0,97–0,996 |
| Coseno de embeddings de imagen (capas en BF16) | ≥ 0,9998 |

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 618.587.728 bytes (unos 590 MiB), por lo que la huella en memoria es del orden de 1 GB o menos, incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU con soporte de FP8 E4M3 (H100, H200, B200) para aprovechar la ruta rápida; en GPUs sin FP8 nativo (A100, RTX 4090, RTX 3090) la ejecución dependerá de la ruta de fallback que implemente velox, no documentada en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño; la viabilidad en RTX 4090, RTX 3090 o RTX 4060 Ti depende del soporte de FP8 del motor.
- Opciones de despliegue: exclusivamente velox, con `velox serve --clip-artifact fgclip2_base_fp8.vi`; no se publican pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FG-CLIP2-Base-velox | CLIP dos torres, FP8/BF16 | no disponible | `.vi` (velox) | Apache-2.0 | Hugging Face, 0 descargas |
| qihoo360/fg-clip2-base | CLIP dos torres, float32 | no disponible | safetensors (presumiblemente) | Apache-2.0 | Hugging Face, modelo original |
| CLIP ViT-B/32 (OpenAI) | CLIP dos torres | 77 tokens de texto | safetensors, GGUF, ONNX | MIT | Amplia, múltiples runtimes |
| SigLIP base | ViT + encoder de texto con sigmoid loss | no disponible | safetensors | Apache-2.0 | Hugging Face, transformers |

La comparación con CLIP ViT-B/32 y SigLIP base se ofrece como referencia de categoría; no se dispone de métricas comparativas de recuperación entre ellos y FG-CLIP2 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; cualquier uso conversacional requiere emparejarlo con un modelo de chat.
- La poda de cabezas elimina la ruta de texto corto, la cabeza de cajas y la cabeza de rasgos densos; funciones de detección o segmentación del checkpoint original quedan fuera de esta conversión.
- La validación de fidelidad se hizo sobre imágenes de ruido sintético, no sobre un conjunto real de evaluación; el comportamiento en dominios concretos (documentos escaneados, imágenes médicas, capturas de pantalla) no está medido.
- El formato `.vi` es propietario de velox y no es portable a otros runtimes; migrar a transformers, vLLM u ONNX exige volver al checkpoint original.
- Dependencia de una única herramienta de serving: no hay garantía de mantenimiento, versionado ni compatibilidad futura del contenedor.
- Idiomas soportados no documentados; el comportamiento multilingüe del encoder de texto no se puede afirmar sin evaluación.
- Riesgo de sesgo heredado del dataset de entrenamiento original de FG-CLIP 2, no auditado en esta publicación.
- La licencia Apache-2.0 se hereda del modelo base, pero la model card advierte de que los términos de los datasets y checkpoints sobre los que se construye el original también aplican.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/FG-CLIP2-Base-velox
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-base
- Revisión del checkpoint original: `430fbc8a912c86fd4de601381b6245a0edab22f0`
