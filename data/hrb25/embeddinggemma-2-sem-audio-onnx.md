# HRB25/embeddinggemma-2-sem-audio-onnx

## Resumen

EmbeddingGemma 2 sem áudio en ONNX es una exportación a formato ONNX del encoder de texto (y, en un grafo separado, del encoder de imagen) del modelo multimodal de embeddings EmbeddingGemma 2 de Google DeepMind, publicada por el usuario HRB25. El objetivo es permitir la ejecución del modelo en CPU, navegador y dispositivos móviles sin necesidad de PyTorch, manteniendo el mismo espacio vectorial de 768 dimensiones que el modelo original. La exportación incluye cinco variantes de cuantización que van desde 1,09 GB en float32 sin pérdida hasta 158 MB en 4 bits, lo que la hace especialmente relevante para despliegues con recursos limitados.

El modelo base es un encoder de texto de 271 millones de parámetros con una ventana de contexto de 8.192 tokens y atención local de 512 tokens integrada en el grafo. La exportación no implica reentrenamiento ni ajuste fino: los pesos son idénticos a los del modelo original, solo convertidos y, en las variantes menores, cuantizados. La fidelidad medida contra el modelo PyTorch float32 original es alta, con un coseno medio de 0,9866 en la variante de 4 bits y de 0,9923 en la variante int8.

La relevancia actual de esta ficha radica en que ofrece una vía práctica para llevar embeddings multimodales (texto e imagen) a entornos de producción sin GPU, con latencias de entre 18 y 40 ms por frase de 20 tokens en CPU x86 con 4 hilos. El repositorio tiene 39 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (EmbeddingGemma 2), exportado a ONNX |
| Parametros totales | 271.002.624 (parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (atención local de 512 tokens embebida en el grafo) |
| Tipos de cuantizacion | float32, float16, int8 por canal, uint8 por tensor, 4 bits (bloque 32), 4 bits + float16 |
| Idiomas soportados | Multilingüe, con énfasis en portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18; variantes q4 con opset 21 y operadores `com.microsoft`) |

## Arquitectura y entrenamiento

El modelo base es un encoder de texto de tipo transformer con 271 millones de parámetros, diseñado para generar embeddings de frases en un espacio vectorial de 768 dimensiones. La exportación a ONNX integra en un único grafo el encoder, el pooling de media y la normalización L2, de modo que la salida `sentence_embedding` ya está normalizada y es directamente comparable con la del `SentenceTransformer` original. La atención local de 512 tokens está embebida en el grafo, lo que limita el coste computacional en secuencias largas aunque la ventana de contexto declarada sea de 8.192 tokens.

No se ha realizado entrenamiento ni ajuste fino en esta exportación: los pesos son los mismos que los del modelo original, solo convertidos y cuantizados. La model card no proporciona detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo RLHF o DPO. La innovación técnica destacable es la exportación a ONNX con soporte para ejecución en CPU, navegador y móvil, con variantes que usan operadores estándar de ONNX (para máxima compatibilidad con onnxruntime-web y transformers.js) y variantes que usan operadores específicos de onnxruntime (`MatMulNBits`, `GatherBlockQuantized`) para tamaños reducidos.

## Capacidades

- Generación de embeddings de texto en un espacio de 768 dimensiones, con pooling de media y normalización L2 integrados en el grafo.
- Generación de embeddings de imagen en el mismo espacio de 768 dimensiones mediante el grafo `onnx/image_int8.onnx`, lo que permite búsqueda cruzada texto-imagen sin etiquetas intermedias.
- Soporte de truncamiento Matryoshka (MRL): la dimensión de salida puede recortarse a 512, 256 o 128 y normalizarse de nuevo.
- Ejecución en CPU, navegador y dispositivos móviles gracias al formato ONNX y a las variantes cuantizadas.
- Soporte multilingüe con énfasis en portugués (pt, pt-br).
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se menciona modo thinking ni capacidades de audio (el nombre del repositorio indica "sem áudio", es decir, sin audio).

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: la variante `model_q4f16.onnx` (158 MB) puede ejecutarse en un teléfono mediante onnxruntime, permitiendo búsqueda por similitud de frases sin conexión a un servidor.
- Búsqueda cruzada texto-imagen en galerías locales: el grafo de imagen `onnx/image_int8.onnx` (379 MB) y el de texto comparten el mismo espacio de 768 dimensiones, de modo que una consulta de texto puede recuperar fotos directamente. La model card reporta que, en una galería de 114 fotos, 140 soft tokens encontraron las mismas fotos que 280 en la mitad del tiempo.
- Clasificación y agrupamiento de documentos en CPU: la variante `model_int8.onnx` (278 MB) ofrece un coseno medio de 0,9923 contra el modelo original y una latencia de 18 ms por frase de 20 tokens en CPU x86 con 4 hilos, adecuada para pipelines de procesamiento por lotes.
- Detección de duplicados y near-duplicates en corpus multilingües: el modelo soporta múltiples idiomas y permite comparar embeddings normalizados con similitud coseno para identificar textos casi idénticos.
- Sistemas de recomendación basados en contenido: los embeddings de texto e imagen pueden usarse para calcular similitud entre ítems y preferencias del usuario en un espacio común.
- Filtrado de contenido y moderación asistida: la comparación de embeddings contra un conjunto de referencia permite detectar textos o imágenes semejantes a casos previamente etiquetados.
- Despliegue en navegador con transformers.js: la variante `model_quantized.onnx` (276 MB) usa solo operadores estándar de ONNX, lo que garantiza compatibilidad con onnxruntime-web.

## Benchmarks y rendimiento

La model card proporciona medidas de fidelidad y latencia de las variantes, no benchmarks estándar como MMLU o HumanEval (no aplicables a un modelo de embeddings). Se reproducen a continuación los datos disponibles:

| Variante | Pesos | Tamaño | Coseno medio | Coseno mínimo | Texto largo | Latencia |
|---|---|---:|---:|---:|---:|---:|
| `model.onnx` | float32 | 1.090 MB | 1,0000 | 1,0000 | 1,0000 | 40 ms |
| `model_fp16.onnx` | float16 | 548 MB | 1,0000 | 1,0000 | 1,0000 | 35 ms |
| `model_int8.onnx` | int8 por canal | 278 MB | 0,9923 | 0,9904 | 0,9690 | 18 ms |
| `model_quantized.onnx` | uint8 por tensor | 276 MB | 0,9901 | 0,9875 | 0,9709 | 33 ms |
| `model_q4.onnx` | 4 bits (bloque 32) | 175 MB | 0,9866 | 0,9799 | 0,9803 | 29 ms |
| `model_q4f16.onnx` | 4 bits + float16 | 158 MB | 0,9864 | 0,9793 | 0,9801 | 24 ms |

Las medidas de coseno se tomaron contra el modelo PyTorch float32 original en cinco frases en portugués de Brasil y un texto de 1.129 tokens. La latencia corresponde a una frase de 20 tokens en CPU x86 con 4 hilos, onnxruntime 1.32, mediana de 20 ejecuciones.

Para el grafo de imagen `onnx/image_int8.onnx`, la model card reporta un coseno medio de 0,9995 (mínimo 0,9991) contra float32 en 20 fotos, con pesos int8 en bloques de 64.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, la variante float32 requiere aproximadamente 1,1 GB de VRAM y la variante q4f16 unos 158 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para la variante float32; las variantes cuantizadas pueden ejecutarse en GPUs de gama baja o en CPU.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas como RTX 3060, RTX 4060 o superiores; las variantes cuantizadas caben en GPUs integradas.
- Opciones de despliegue: onnxruntime (CPU y GPU), onnxruntime-web, transformers.js, y cualquier runtime compatible con ONNX (por ejemplo, Olive o DirectML).
- Latencia y throughput estimados: 18 ms por frase de 20 tokens con `model_int8.onnx` en CPU x86 con 4 hilos; 40 ms con float32. El throughput no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de salida | Licencia | Formato |
|---|---|---|---|---|---|
| HRB25/embeddinggemma-2-sem-audio-onnx | 271 M (texto) | 8.192 tokens | 768 (MRL a 512/256/128) | Apache 2.0 | ONNX |
| google/embeddinggemma-2 | No disponible | No disponible | No disponible | No disponible | PyTorch |
| HRB25/embeddinggemma-2-sem-audio | No disponible | No disponible | No disponible | Apache 2.0 | PyTorch |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la información proporcionada. Las alternativas de la misma categoría (por ejemplo, otros modelos de embeddings multilingües) no se detallan en la model card.

## Limitaciones y advertencias

- El repositorio corresponde únicamente a la exportación ONNX; no se ha entrenado ni ajustado el modelo, por lo que hereda los sesgos y limitaciones del modelo base `google/embeddinggemma-2`.
- La model card no documenta sesgos conocidos ni riesgos específicos de alucinación; al ser un modelo de embeddings, no genera texto libre, pero puede producir representaciones sesgadas según los datos de entrenamiento del modelo original.
- La ventana de contexto es de 8.192 tokens, pero la atención local de 512 tokens embebida en el grafo limita la interacción efectiva entre tokens distantes.
- El énfasis idiomático es el portugués (pt, pt-br); aunque se declara multilingüe, el rendimiento en otros idiomas no se documenta.
- Las variantes q4 y q4f16 usan operadores específicos de onnxruntime (`MatMulNBits`, `GatherBlockQuantized`), lo que puede limitar su compatibilidad con otros runtimes ONNX.
- La variante `model_quantized.onnx` usa solo operadores estándar de ONNX, pero su fidelidad es ligeramente inferior a la de `model_int8.onnx` (coseno medio 0,9901 frente a 0,9923).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El grafo de imagen requiere imágenes con lados múltiplos de 48 y un máximo de 140 soft tokens (1.260 patches de 16 px) para un rendimiento óptimo según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HRB25/embeddinggemma-2-sem-audio-onnx
- Modelo base en Hugging Face: https://huggingface.co/HRB25/embeddinggemma-2-sem-audio
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2
- Paper de referencia (arXiv): https://arxiv.org/abs/2610.37364
