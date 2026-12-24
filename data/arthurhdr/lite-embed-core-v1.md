# arthurhdr/lite-embed-core-v1

## Resumen
lite-embed-core-v1 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por el usuario arthurhdr como parte de la suite lite-embedding-agent. No entrena un modelo nuevo: convierte el modelo base a ONNX con cuantización INT4 e INT8 y empaqueta todo el pipeline (Transformer, masked mean pooling, dos capas densas y normalización L2) en un único grafo, pensado para inferencia offline en contenedores Rust con poca memoria.

La propuesta de valor es la eficiencia: la variante INT4 ocupa 240,4 MiB en disco y 356,3 MiB de RAM pico, frente a 1.210,8 MiB y 1.639,5 MiB del base en PyTorch FP32, conservando un 98,59 % de calidad compuesta y un 99,62 % de Mean Recall@5. Soporta dimensiones Matryoshka (vectores de 256 dimensiones, 256 B en INT8) y está orientado a búsqueda semántica y similitud de frases en inglés y portugués. Es relevante para despliegues en entornos con restricciones de memoria (512 MB sin swap) y para pipelines de recuperación de información locales o embebidos.

El repositorio mide 0,6 GB y no registra descargas ni likes en el momento de la consulta, creado y actualizado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de embeddinggemma-300m), con pipeline ONNX completo: pooling con máscara y media, 2_Dense, 3_Dense y normalización L2 |
| Parametros totales | No detallado; el modelo base declara 300 M en su nombre (embeddinggemma-300m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 e INT8 con datos externos y mmap; el modelo base en FP32 como referencia |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX; variantes en carpetas int4/ e int8/; también se referencia un formato frontier/safetensors en los tags (pt) |
| Dimension de embedding | Matryoshka; 256 dimensiones usadas en los benchmarks (base: 768 dimensiones) |
| Libreria / runtime | ONNX; runtime Rust core-rs incluido en el repositorio lite-embedding-agent |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del encoder google/embeddinggemma-300m, un transformer entrenado para sentence similarity. La novedad de lite-embed-core-v1 no está en el entrenamiento sino en la exportación: el grafo ONNX incluye el encoder completo, la capa de masked mean pooling, dos capas densas (2_Dense y 3_Dense) y la normalización L2 final, de modo que la salida es directamente un vector unitario listo para búsqueda por similitud coseno.

La cuantización usa datos externos con mmap, lo que permite cargar segmentos del grafo bajo demanda y mantener un pico de RAM controlado. Las variantes INT4 (240,4 MiB en disco) e INT8 (335,2 MiB) se midieron con paridad exacta entre Python ORT y Rust core-rs: coseno medio de 1,00000000, coseno mínimo de 0,99999995 y cero diferencias de bits en 25.600 comprobaciones INT8 sobre 100 consultas. Se activa mediante Matryoshka, lo que permite reducir la dimensión de 768 a 256 a costa de una pérdida mínima de recall.

## Capacidades
- Generación de embeddings de frases para tareas de similitud semántica y búsqueda de similitud (pipeline sentence-similarity).
- Codificación de consultas y documentos en vectores de 768 dimensiones, reducibles a 256 con Matryoshka.
- Inferencia puramente offline dentro de un contenedor Rust de 512 MB sin swap.
- Dos niveles de cuantización intercambiables: INT4 para memoria (240,4 MiB) o INT8 para velocidad (59,6 ms p50).
- Bilingüe: inglés y portugués.
- Ejecución concurrente SSE/BS=1 con paralelismo de hilos configurable (benchmarks con 1 hilo).
- No dispone de tool calling, agentes, ventanas largas ni capacidad generativa: es un modelo de recuperación.

## Casos de uso
- Búsqueda semántica local en aplicaciones de escritorio: el modelo puede indexar y recuperar documentos en inglés y portugués en un entorno sin conexión, gracias a un pico de 356 MB de RAM y una latencia de 59,6 ms en modo INT8.
- Recuperación en contenedores con cgroups estrictos de 512 MB: la variante INT4 deja margen para el proceso HTTP y el índice de vectores, algo imposible con el modelo base en FP32 (1.639,5 MiB).
- RAG en dispositivos de borde: al usar vectores de 256 B por documento (INT8), el almacenamiento de un índice de 1 millón de fragmentos se reduce 12 veces frente a los 3.072 B por vector del modelo base.
- Deduplicación y agrupación de tickets de soporte: la alta retención de Recall@5 (99,83 % en INT8) permite agrupar reclamaciones semánticamente equivalentes sin GPU.
- Desarrollo de plugins en Rust: la paridad exacta entre ONNX Runtime y core-rs permite usar la librería nativa lite-embed sin la pila de Python en producción.
- Clasificación de documentos por similitud de prototipos: los embeddings normalizados permiten asignar categorías comparando el vector del documento con vectores de referencia, con coste de inferencia de milisegundos.
- Filtrado rápido de resultados antes de un re-ranking más costoso: el modelo actúa como primera fase de recuperación dentro de pipelines de búsqueda.

## Benchmarks y rendimiento
Los benchmarks aportados por el autor son propios y miden calidad y recursos, no tareas estándar (MMLU, HumanEval, etc.):

| Variante | Disco | RAM pico (Rust) | p50 en caliente (1 hilo) | Bytes/vector (256d INT8) | Retención compuesta | Mean R@5 |
|---|---|---|---|---|---|---|
| BASE-00 (PyTorch FP32, 768d) | 1.210,8 MiB | 1.639,5 MiB (Py) | 128,3 ms | 3.072 B | 100,0 % | 100,0 % |
| T1-RS-I4-256 (memoria) | 240,4 MiB | 356,3 MiB | 90,9 ms | 256 B | 98,59 % | 99,62 % |
| T1-RS-I8-256 (velocidad) | 335,2 MiB | 356,1 MiB | 59,6 ms | 256 B | 98,50 % | 99,83 % |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB u otros) en la información disponible.

## Requisitos de hardware
- VRAM/RAM: 356,3 MiB de RAM pico en la variante INT4 y 356,1 MiB en INT8, medidos en un contenedor Rust de 512 MB sin swap; el modelo base en PyTorch exige 1.639,5 MiB.
- Disco: 240,4 MiB para int4/ y 335,2 MiB para int8/; el repositorio completo ocupa 0,6 GB.
- GPU: funciona en CPU; no se reportan requisitos ni benchmarks de GPU. Cualquier GPU consumer compatible con ONNX Runtime basta, sin datos concretos disponibles.
- Cabe en GPU de gama de entrada y en Raspberry Pi / SoC ARM con ONNX Runtime, si bien no hay mediciones publicadas.
- Despliegue: ONNX Runtime (Python ORT) y runtime Rust core-rs (crate lite-embed), con mmap de datos externos; la descarga se hace con `hf download arthurhdr/lite-embed-core-v1 --include "int4/*"`.
- Latencia: p50 de 90,9 ms (INT4) y 59,6 ms (INT8) en caliente, con 1 hilo y batch size 1. El throughput con más hilos o lotes no está documentado.
- Para requisitos más ajustados (64 MB de RAM y arranque en frío inferior a 100 ms) el autor remite a la variante Tier 2 arthurhdr/lite-embed-edge-v1 (17,2 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lite-embed-core-v1 (INT4) | ~300 M (base) | No disponible | 98,59 % retención compuesta, R@5 99,62 % | Gemma | HF, ONNX, Rust |
| google/embeddinggemma-300m (FP32) | ~300 M | No disponible | 100 % referencia | Gemma | HF, PyTorch |
| arthurhdr/lite-embed-edge-v1 (Tier 2) | no disponible | No disponible | No detallado (17,2 MiB) | Gemma (derivado) | HF |

Otras alternativas de embeddings ligeros de la misma categoría no tienen datos en la información proporcionada; no disponible.

## Limitaciones y advertencias
- Solo cubre inglés y portugués; el resto de idiomas no está garantizado.
- No es un modelo generativo: no admite diálogo, tool calling ni razonamiento multi-paso.
- La longitud máxima de contexto y el comportamiento en textos largos no están documentados.
- Herencia de sesgos y riesgos de alucinación en recuperación: los embeddings pueden devolver similitudes engañosas en documentos ambiguos; conviene validar con un re-ranking.
- Licencia Gemma con restricciones adicionales: el uso comercial y algunos fines están sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy; revisar NOTICE y MODEL_LICENSE_NOTICE.md del repositorio.
- Los benchmarks son del autor, con 1 hilo y BS=1, y no se han contrastado con pruebas independientes; no hay resultados en MTEB.
- La cuantización INT4 introduce una pérdida de calidad medible (98,59 % frente a 100 %), aceptable para búsqueda pero a evaluar en tareas sensibles.
- El repositorio es nuevo (0 descargas, 0 likes), sin historial de mantenimiento ni comunidad.
- La búsqueda web solo devolvió un dominio irrelevante (LiveFoot); no hay documentación externa adicional verificable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arthurhdr/lite-embed-core-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Suite lite-embedding-agent: https://github.com/arthurhdr/lite-embedding-agent
- Variante Tier 2: https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
