# ichorid/embeddinggemma-2-mini-ru-en-nl-ONNX

## Resumen

EmbeddingGemma-2 mini ru-en-nl ONNX es una derivada no oficial del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario ichorid. Se trata de una versión solo texto, con el vocabulario recortado de 262.144 a 111.522 tokens y orientada a inferencia en navegador (transformers.js sobre WASM) y en servidores CPU pequeños mediante onnxruntime sin PyTorch.

El modelo no ha sido reentrenado: los pesos originales se han recortado (slicing) y se conserva la cuantización del export de `onnx-community/embeddinggemma-2-ONNX`. Se ofrecen variantes en int8 (bloque 32, 215 MB) y q4 (bloque 32, 119 MB), además de grafos `*_acc4.onnx` con `MatMulNBits accuracy_level=4` para cómputo int8 en CPU, que según el autor son unas 4 veces más rápidos con pesos int8.

Es relevante porque permite ejecutar un modelo de embeddings multilingüe (ruso, inglés y neerlandés) en entornos sin GPU y sin WebGPU, algo que el export original no permitía en WASM al depender de `GatherBlockQuantized`. La salida es un vector de 768 dimensiones, con mean pooling y normalización L2, y soporta truncamiento Matryoshka a 512/256/128 (no evaluado en esta derivada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (familia EmbeddingGemma-2), exportado a ONNX; solo grafo de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento configurado en el ejemplo de uso) |
| Tipos de cuantizacion | int8 bloque 32 (q8), 4-bit bloque 32 (q4); variantes `_acc4` con `MatMulNBits accuracy_level=4` |
| Idiomas soportados | ruso (ru), ingles (en), neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_q4.onnx` + `model_q4.onnx_data`, `model_quantized.onnx` + `model_quantized.onnx_data`, `*_acc4.onnx`) y `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/embeddinggemma-2`, un modelo de embeddings basado en transformer. Esta derivada elimina los codificadores de visión y audio del export original, de modo que `config.json` ya no incluye `vision_config` ni `audio_config`, y solo se conserva el grafo de texto. No hubo reentrenamiento: los pesos se recortaron y se mantuvo la cuantización del export de `onnx-community/embeddinggemma-2-ONNX`.

Los cambios técnicos principales son tres. Primero, el vocabulario se reduce de 262.144 a 111.522 tokens conservando tokens especiales y de byte-fallback, todos los caracteres de latín, cirílico, puntuación, símbolos y emoji, los tokens que aparecen al menos 20 veces en una muestra de unos 150 MB de texto web por idioma (FineWeb-2 `rus_Cyrl`, `nld_Latn`; FineWeb `sample/10BT` para inglés) y las fusiones BPE intermedias necesarias; las palabras raras se dividen en piezas menores y el byte-fallback mantiene cualquier entrada válida. Segundo, la búsqueda de embeddings cuantizados se reimplementa con operaciones ONNX estándar (gather de filas, escalas y puntos cero, y dequantización solo de esas filas) para sustituir `GatherBlockQuantized`, no soportado por onnxruntime-web en WASM; el autor indica que la salida es bit-idéntica a la del nodo original, verificado con onnxruntime. Tercero, se añaden grafos `*_acc4.onnx` con `MatMulNBits accuracy_level=4` para cómputo int8 en CPU, que comparten los ficheros de pesos.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (`feature-extraction`, `sentence-similarity`).
- Salida de 768 dimensiones, con mean pooling y normalización L2 (`sentence_embedding`).
- Truncamiento Matryoshka a 512, 256 y 128 dimensiones soportado por el modelo base (truncar y renormalizar); no evaluado en esta derivada.
- Soporte de prefijos de tarea del modelo base, por ejemplo `task: search result | query: ` para consultas y `title: none | text: ` para documentos.
- Multilingüe en ruso, inglés y neerlandés, incluyendo consultas mixtas entre idiomas.
- Ejecución en navegador con transformers.js (≥ 4.3) sobre WASM de un solo hilo, y en servidores CPU con onnxruntime sin PyTorch.
- No incluye visión ni audio: son capacidades eliminadas respecto al modelo base.
- No dispone de tool calling, modo de razonamiento ni generación de texto; es exclusivamente un codificador de embeddings.

## Casos de uso

- Búsqueda semántica en navegador: el modelo puede indexar y consultar documentos directamente en el cliente con transformers.js y WASM, sin backend, usando la variante q4 (119 MB) para minimizar la descarga y el uso de memoria (unos 385 MB adicionales en la pestaña según las mediciones del autor).
- Recuperación multilingüe ruso-inglés-neerlandés: con los prefijos `task: search result | query: ` y `title: none | text: `, permite que una consulta en ruso recupere documentos en neerlandés o inglés, algo útil en catálogos o bases de conocimiento con contenido en varios idiomas.
- Servidores CPU sin GPU: mediante onnxruntime con los grafos `_acc4.onnx`, el autor reporta latencias de 65-95 ms por consulta (q8) y 90-112 ms (q4) con un hilo, y unos 410 MB o 305 MB de RSS respectivamente, adecuado para microservicios de embeddings en hardware modesto.
- Deduplicación y agrupación de textos: la similitud por coseno sobre los vectores de 768 dimensiones permite detectar duplicados o agrupar tickets, reseñas o artículos en pipelines de datos sin dependencias de PyTorch.
- Reranking ligero en aplicaciones de soporte: combinado con un índice vectorial, puede puntuar candidatos recuperados por un buscador léxico en conversaciones de atención al cliente en ruso, inglés o neerlandés.
- Extensiones de navegador y aplicaciones offline: el formato ONNX con tokenizer incluido (6,9 MB) permite empaquetar la búsqueda semántica dentro de una extensión o PWA sin conexión a servidores externos.
- Clasificación zero-shot por prototipos: comparando el embedding de un texto con embeddings de etiquetas descriptivas se pueden construir clasificadores sencillos de intención o tema en los tres idiomas soportados.

## Benchmarks y rendimiento

El autor publica mediciones sobre un benchmark interno sintético de recuperación (220 personas ficticias, 1.335 declaraciones breves de capacidades, 160 peticiones evaluadas en ruso, inglés, neerlandés y mixto; nDCG@10 a nivel de persona). El propio autor advierte que es pequeño, que las etiquetas se generaron con un LLM y que diferencias de ±0,01 deben tratarse como ruido.

| Variante | nDCG@10 | Solapamiento top-10 con fp32 completo | RSS servidor, 1 hilo | Latencia servidor, 1 hilo | Pestaña navegador, WASM 1 hilo |
|---|---|---|---|---|---|
| Export fp32 completo (referencia) | 0,610 | 100% | 841 MB | 150 ms | no carga (q4/q8 requieren WebGPU) |
| Esta derivada, q8 (`model_quantized_acc4`) | 0,610 | 96% | ~410 MB | 65-95 ms | +481 MB, ~0,65 s |
| Esta derivada, q4 | 0,593 | 84% | ~305 MB | 90-112 ms | +385 MB, ~0,8 s |

Servidor medido con onnxruntime 1.32 en Linux x86-64 (memoria residente del proceso Python tras la primera consulta); navegador con Chrome headless, transformers.js 4.3.2 y WASM de un solo hilo.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU y navegador. En GPU sería posible con onnxruntime, pero no hay mediciones publicadas.
- Memoria en CPU: unos 410 MB de RSS con q8 y unos 305 MB con q4 (proceso Python completo, onnxruntime, 1 hilo).
- Memoria en navegador: incremento de unos 481 MB (q8) o 385 MB (q4) en la pestaña con WASM de un solo hilo.
- GPU recomendadas: no disponibles; el export original cuantizado requiere WebGPU en navegador, pero esta derivada está pensada para WASM y CPU.
- Cabe en cualquier equipo de consumo: el fichero q4 ocupa 119 MB y el q8 215 MB; el repositorio completo son 0,4 GB.
- Opciones de despliegue: transformers.js ≥ 4.3 (navegador o Node, `dtype: "q4"` o `"q8"`), onnxruntime en Python con `tokenizers` y `huggingface_hub` sin PyTorch; los grafos `_acc4.onnx` para CPU.
- Latencia y throughput: 65-95 ms (q8 acc4) y 90-112 ms (q4 acc4) por consulta en servidor con 1 hilo; ~0,65 s (q8) y ~0,8 s (q4) en navegador WASM de 1 hilo. El autor indica que los grafos `_acc4` con pesos int8 son unas 4 veces más rápidos en CPU que el grafo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta derivada (ichorid/embeddinggemma-2-mini-ru-en-nl-ONNX) | no disponible | 512 tokens (truncamiento) | ru, en, nl | Apache 2.0 | ONNX cuantizado q4/q8, solo texto, WASM y CPU |
| google/embeddinggemma-2 (base) | no disponible | no disponible en la informacion proporcionada | multilingue (segun modelo base) | no disponible en la informacion proporcionada | modelo original de Google, multimodal (texto, vision, audio) |
| onnx-community/embeddinggemma-2-ONNX | no disponible | no disponible en la informacion proporcionada | multilingue (segun modelo base) | no disponible en la informacion proporcionada | export ONNX con grafos cuantizados que en WASM requieren WebGPU |

No se dispone de datos de benchmarks comparativos frente a otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Es una derivada no oficial: no está hecha, respaldada ni soportada por Google ni por los mantenedores de la comunidad ONNX.
- Solo texto: no incluye visión ni audio, por lo que no puede procesar imágenes ni audio como el modelo base.
- Vocabulario recortado: las palabras raras fuera del conjunto conservado se dividen en piezas menores, lo que puede afectar ligeramente a la tokenización respecto al original; el byte-fallback mantiene cualquier entrada válida.
- Cobertura lingüística limitada a ruso, inglés y neerlandés; el rendimiento en otros idiomas no está evaluado y puede degradarse.
- El benchmark publicado es interno y sintético (220 personas ficticias, 160 peticiones), con etiquetas generadas por un LLM; diferencias de ±0,01 en nDCG@10 deben considerarse ruido.
- El truncamiento Matryoshka a 512/256/128 está soportado por el modelo base, pero no se ha evaluado en esta derivada.
- En navegador, la variante q4 pierde algo de calidad (nDCG@10 0,593 frente a 0,610 del fp32) y el solapamiento top-10 con el fp32 completo baja al 84%.
- La longitud de contexto efectiva en los ejemplos de uso es de 512 tokens; textos más largos se truncan.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2`, no incluidas en la información proporcionada.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichorid/embeddinggemma-2-mini-ru-en-nl-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Export ONNX de referencia: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
