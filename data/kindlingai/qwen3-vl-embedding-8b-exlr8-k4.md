# kindlingai/Qwen3-VL-Embedding-8B-exlr8-k4

## Resumen

Qwen3-VL-Embedding-8B-exlr8-k4 es una cuantización de 4 bits calibrada del modelo de embeddings multimodales Qwen/Qwen3-VL-Embedding-8B, publicada por kindlingai bajo licencia Apache 2.0. El modelo base, desarrollado por el equipo Qwen de Alibaba, transforma texto e imágenes en representaciones vectoriales densas de hasta 4096 dimensiones, con soporte de Matryoshka Representation Learning (MRL) que permite truncar el embedding a dimensiones de 64 a 4096 sin reentrenar. Esta versión reduce el peso en disco de 16,29 GB en BF16 a 4,66 GB, un factor de 3,50 veces, manteniendo una puntuación media en 15 tareas que difiere solo en -0,0010 respecto al original.

La relevancia actual del modelo reside en que hace viable desplegar un embedder multimodal de 8.144 millones de parámetros en hardware de gama más modesta, con una latencia p50 de 46,72 ms por elemento en un DGX Spark GB10 y un arranque en frío de 2,28 segundos. Está pensado para pipelines de recuperación (RAG), búsqueda semántica multimodales y clustering de documentos con imágenes, donde el coste de memoria y el tiempo de carga son críticos.

La ficha se basa únicamente en la información disponible en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto de 36 capas + torre de visión de 27 bloques) con inyección DeepStack y pooling del último token |
| Parámetros totales | 8.144.793.840 (749 tensores) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | exlr8-v2 4 bits (trellis K4), int4_g32, FP8_ROW y BF16 copiado para tensores no 2D |
| Idiomas soportados | no disponible (calibración con inglés y 14 idiomas multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (65 ficheros alineados a 64 KiB) |

## Arquitectura y entrenamiento

El modelo base es un embedder multimodal con dos torres. La torre de texto consta de 36 capas con hidden_size 4096, intermediate_size 12288, 32 cabezas de consulta y 8 de clave-valor, head_dim 128, QK-norm y RoPE 3D intercalado con dimensiones [24, 20, 20]. La torre de visión tiene 27 bloques con hidden_size 1152, intermediate_size 4304, 16 cabezas y patch_size 16 con merge_size 2; las salidas de los bloques ViT 8, 16 y 24 se inyectan mediante DeepStack en las capas 0, 1 y 2 del LLM. El pooling se realiza sobre el último token no de relleno y se aplica normalización L2, con dimensiones Matryoshka de 64 a 4096. El preprocesado de imagen admite entre 4096 y 1.310.720 píxeles, lo que equivale a entre 4 y 1280 tokens visuales fusionados de 32×32 por imagen.

La cuantización exlr8-v2 se aplica sobre el checkpoint Qwen3-VL-Embedding-8B en el commit 2c4565515e0f265c6511776e7193b22c0968ddc7. De los 749 tensores, 310 usan trellis K4 (códigos trellis 16×16 con redondeo de codebook FP8 E4M3 dentro de la búsqueda de Viterbi y resolución LDLQ contra Hessianos de calibración multimodal real), 4 usan int4_g32 (escogidos automáticamente por menor error de Hessiano en capas concretas: capa de texto 1 gate_proj, capa 2 down_proj, capa 2 gate_proj y capa 3 gate_proj), 54 usan FP8_ROW para las matrices MLP del ViT, 1 usa FP8_ROW para el embedding de vocabulario y 379 tensores no 2D se copian en BF16. Los Hessianos se recogieron con FP64 y TF32 desactivado sobre 43 conjuntos de datos públicos: 10.237 filas de calibración y 4,47 millones de tokens, con un 85 % de tareas ChatML y un 15 % de texto sin prefijo, además de 660 filas de validación estrictamente disjuntas.

## Capacidades

- Generación de embeddings de texto e imagen en un mismo espacio vectorial.
- Embeddings multimodales conjuntos de imagen más texto.
- Dimensiones Matryoshka truncables de 64 a 4096 para ajustar coste y precisión.
- Recuperación semántica de documentos, incluyendo documentos con contenido visual.
- Búsqueda multimodal (texto a imagen, imagen a imagen, imagen más texto a documento).
- Clustering y deduplicación de contenido multimodal.
- Soporte de 14 idiomas multilingües en la calibración (no se detalla la lista).
- No soporta tool calling ni razonamiento agéntico: es un modelo de extracción de características, no generativo.

## Casos de uso

- RAG multimodal: indexar documentos escaneados, capturas de interfaz y páginas web con imágenes en una única colección vectorial, y recuperar por consulta de texto o por imagen de referencia; el soporte de dimensiones MRL permite reducir el índice a 256 o 512 dimensiones para ahorrar memoria en el almacén vectorial.
- Búsqueda semántica empresarial: generar embeddings de correos, PDF y presentaciones con gráficos, y desplegar el servicio con una latencia p50 de 46,72 ms por elemento en hardware de gama media como el DGX Spark GB10.
- Moderación y deduplicación de contenido: calcular similitud coseno entre imágenes y textos para detectar duplicados o contenido casi idéntico; el modelo conserva una superposición Top-10 del 91,1 % respecto a BF16 en la prueba de coseno de 660 filas.
- Recomendación de productos: representar fichas de producto con foto y descripción en un mismo vector y recuperar por similitud visual y textual combinadas.
- Clasificación zero-shot de documentos: usar el embedding como característica de entrada a un clasificador ligero (regresión logística o k-NN) en lugar de un modelo generativo, reduciendo coste de inferencia.
- Análisis de imágenes médicas o industriales con texto asociado: agrupar estudios por similitud visual y semántica para triaje o control de calidad.
- Construcción de datasets de evaluación: comparar la representación cuantizada con la de referencia BF16 usando la superposición Top-10 como métrica de fidelidad.

## Benchmarks y rendimiento

Resultados publicados en la model card para la comparación con BF16 (15 tareas de recuperación de texto, multilingüe, código, STS y recuperación documental multimodal). La tabla se muestra parcialmente en la información disponible; se recogen las filas completas y se indica lo no disponible.

| Métrica | BF16 | exlr8 K4 calibrado | Delta |
|---|---:|---:|---:|
| Media de 15 tareas | 0,0000 (referencia) | -0,0010 | 91,6 % de superposición Top-10 |
| Coseno en 660 filas reservadas (d4096) | 1,0000 | 0,9918 | texto 0,9942; imagen 0,9832; imagen+texto 0,9828 |
| SciFact (nDCG@10) | 0,7882 | 0,7902 | +0,0020 |
| Tamaño en disco | 16,29 GB | 4,66 GB | 3,50× menor |
| Bitrate efectivo | 16,00 bpw | 4,58 bpw | — |
| Memoria GPU nativa gr8 (DGX Spark GB10) | 15,17 GiB solo pesos | 6,73 GiB (4,23 + 2,13 de workspace) | 3,58× menor |
| Arranque en frío a /health | 176,1 s (vLLM BF16 2B) | 2,28 s | 17,6×–19,3× más rápido |
| Latencia p50 por elemento | 60,54 ms (vLLM BF16 2B) | 46,72 ms | 1,30×–1,77× más rápido |

No se han publicado en la información disponible el resto de filas de la tabla de 15 tareas (categorías multilingüe, código, STS y recuperación documental multimodal), ni resultados de MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,23 GiB de pesos más 2,13 GiB de workspace en el motor nativo gr8, es decir, unos 6,73 GiB en total.
- GPU recomendadas: DGX Spark GB10 (medición publicada); cualquier GPU con al menos 8 GB de VRAM debería poder alojar el modelo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, por debajo de 8 GB de VRAM según el tamaño de pesos; no se han publicado cifras para RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: el autor publica el motor nativo gr8; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato exlr8-v2.
- Latencia y throughput: p50 de 46,72 ms por elemento (31,77 ms en consulta, 29,80 ms en texto sin procesar) y arranque en frío de 2,28 s en DGX Spark GB10; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen3-VL-Embedding-8B (BF16) | 8.144 M | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; 16,29 GB en disco |
| Qwen3-VL-Embedding-8B-exlr8-k4 | 8.144 M | no disponible | Apache 2.0 | Hugging Face | 4,66 GB; -0,0010 de media en 15 tareas |
| Alternativas de embeddings multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo de extracción de características: no genera texto, no hace tool calling ni razonamiento multi-paso.
- La cuantización introduce una pérdida medible: -0,0010 de media en 15 tareas y coseno de 0,9918 frente a BF16; en aplicaciones sensibles a la recuperación de cola larga conviene validar con el conjunto propio.
- El calibrado se realizó con 14 idiomas multilingües, pero la lista no se publica; el rendimiento fuera de esos idiomas no está garantizado.
- No se publica la longitud de contexto del modelo base; no debe asumirse una ventana concreta sin consultar la model card original de Qwen.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en recuperación por similitud cuando las consultas son ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-VL-Embedding-8B por si hubiera condiciones adicionales.
- El formato exlr8-v2 requiere el motor gr8 del autor; no hay soporte documentado en vLLM, llama.cpp u otros runners, lo que limita la portabilidad.
- No se han publicado sesgos conocidos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen3-VL-Embedding-8B-exlr8-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Commit del modelo base: 2c4565515e0f265c6511776e7193b22c0968ddc7
- Paper, blog, repositorio o demo del autor: no disponible en la información proporcionada.
