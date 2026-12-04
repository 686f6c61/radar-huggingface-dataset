# diarizeapp/multilingual-e5-small-onnx

## Resumen

`diarizeapp/multilingual-e5-small-onnx` es una exportación a ONNX puro del modelo de embeddings `intfloat/multilingual-e5-small`, publicada por el desarrollador diarizeapp para su producto Diarize Director's Studio. No es un modelo nuevo: es una versión optimizada para inferencia del encoder BERT multilingüe de E5, orientada a tareas de similitud semántica y recuperación cross-lingüe en más de 100 idiomas. Su relevancia radica en que elimina la dependencia de PyTorch en producción, manteniendo una fidelidad numérica prácticamente exacta respecto al original.

El modelo original de Microsoft Research (intfloat) está diseñado específicamente para embeddings de frases y textos cortos, con el prefijo `query:` / `passage:` como convención de uso. Esta exportación conserva esa semántica pero la empaqueta en un grafo ONNX que incluye el pooling de media enmascarado y la normalización L2 fusionados, de modo que la salida es directamente un vector unitario listo para similitud coseno.

El tamaño del repositorio es de 0,3 GB y la arquitectura subyacente es un transformer BERT de tipo "small" (12 capas, dimensión oculta 384), con un contexto de 512 tokens. La licencia MIT permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), exportado a ONNX |
| Parámetros totales | no disponible (modelo base E5-small: ~118 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | FP16 (tablas de embeddings separadas en FP16); el grafo ONNX se distribuye en precisión dinámica |
| Idiomas soportados | más de 100 (según la model card del autor, heredado de E5 multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`) + tablas `.npy` en FP16 (`embeddings_fp16.npy`, `position_embeddings_fp16.npy`, `token_type_embeddings_fp16.npy`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar de 12 capas con atención multi-cabeza bidireccional, dimensión oculta 384 y 512 posiciones de contexto. Sobre él se aplica un pooling de media enmascarado (masked mean-pooling) seguido de normalización L2, ambos fusionados dentro del grafo ONNX `encoder.onnx`. Las tablas de embeddings (token, posición y tipo de token) se han separado en ficheros `.npy` en FP16 para reducir el peso y permitir una carga más eficiente en memoria.

El entrenamiento original de E5-small multilingüe no se detalla en la información disponible de esta exportación; se sabe que el modelo base de intfloat se entrenó con objetivos de contrastive learning sobre pares de textos multilingües, pero no se proporcionan cifras de tokens, composición del dataset ni detalles de RLHF/DPO en la model card de esta exportación. La innovación técnica destacable de esta versión es la fidelidad de la exportación: la similitud coseno entre la salida PyTorch y la salida ONNX dinámica es de 0,999999 tanto en mínimo como en media, lo que indica una equivalencia numérica prácticamente exacta.

## Capacidades

- Generación de embeddings de frases y textos cortos para similitud semántica.
- Recuperación cross-lingüe: permite comparar textos en distintos idiomas en un mismo espacio vectorial.
- Búsqueda semántica multilingüe en más de 100 idiomas (según la model card del autor).
- Soporte de la convención de prefijos `query:` y `passage:` del modelo E5 original para tareas de retrieval.
- Pooling y normalización L2 integrados en el grafo, de modo que la salida es directamente un vector unitario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un encoder de embeddings.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Búsqueda semántica cross-lingüe: indexar documentos en varios idiomas y recuperar los más relevantes ante una consulta en otro idioma, usando la similitud coseno sobre los embeddings normalizados que produce el grafo ONNX.
- Deduplicación y clustering de textos: agrupar capítulos, artículos o fragmentos similares calculando distancias entre embeddings; el pooling integrado simplifica el pipeline.
- Ranking de highlights virales (según el caso de uso declarado por el autor): puntuar fragmentos de contenido por similitud semántica con una consulta o con un conjunto de referencia.
- Neural Chapters: segmentación temática de contenido largo agrupando fragmentos por similitud de embeddings.
- Sistemas de recomendación basados en contenido: comparar la representación vectorial de ítems y perfiles de usuario para sugerir contenido afín.
- Moderación y filtrado semántico: detectar duplicados o contenido semánticamente próximo a patrones conocidos sin necesidad de coincidencia exacta de cadenas.
- Integración en aplicaciones ONNX Runtime en producción: al no requerir PyTorch, se puede desplegar en entornos con dependencias mínimas (servicios en C++, Rust, Java o Node.js con ONNX Runtime).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la fidelidad de la exportación: similitud coseno mínima y media de 0,999999 entre la salida PyTorch y la salida ONNX dinámica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (modelo de ~118 M de parámetros); el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT, OpenVINO; no se distribuye en formato GGUF ni está pensado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| diarizeapp/multilingual-e5-small-onnx | ~118 M (no confirmado) | 512 | más de 100 | MIT | ONNX + NPY |
| intfloat/multilingual-e5-small | ~118 M | 512 | más de 100 | MIT | safetensors / PyTorch |
| intfloat/multilingual-e5-base | ~278 M | 512 | más de 100 | MIT | safetensors / PyTorch |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 | más de 50 | Apache 2.0 | safetensors / PyTorch |

La comparativa se limita a datos de arquitectura y licencia; no se dispone de resultados de benchmarks en la información proporcionada para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling.
- Contexto limitado a 512 tokens: textos más largos deben truncarse o dividirse en fragmentos.
- Riesgo de sesgos heredados del corpus de entrenamiento multilingüe original; no se documentan en esta exportación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir similitudes engañosas en dominios muy especializados o con vocabulario fuera de distribución.
- La calidad en idiomas de bajos recursos puede ser inferior a la de idiomas mayoritarios; no se especifica el rendimiento por idioma.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base original (intfloat/multilingual-e5-small), que también es MIT.
- El uso de prefijos `query:` / `passage:` es necesario para reproducir el comportamiento esperado del modelo E5 original; omitirlos puede degradar la calidad de recuperación.
- El repositorio tiene muy pocas descargas (21) y ningún "like", lo que sugiere poca validación comunitaria; conviene probarlo en el caso de uso concreto antes de adoptarlo en producción.

## Enlaces

- [Hugging Face: diarizeapp/multilingual-e5-small-onnx](https://huggingface.co/diarizeapp/multilingual-e5-small-onnx)
- [Modelo base: intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small)
