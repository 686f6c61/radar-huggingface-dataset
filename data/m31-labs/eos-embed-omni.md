# M31-Labs/eos-embed-omni

## Resumen

M31-Labs/eos-embed-omni es una familia de modelos de embeddings de recuperación (retrieval) diseñada para integrarse con el ecosistema Eos, la cuantización TurboQuant y la base de datos vectorial CorkscrewDB. Resuelve el problema de la búsqueda semántica de bajísimo coste computacional: sus artefactos se empaquetan como ficheros únicos `.mll` (formatos `XPBT` y `XSTE`) que se ejecutan sin runtime de Python, sin ONNX y sin CGO, con kernels GEMV en ensamblador AVX2/NEON para CPU y aceleración opcional en CUDA, Metal y Vulkan.

La versión 2.0.0 publica dos artefactos: una variante estática de 7,85 MiB (basada en Model2Vec con vocabulario WordPiece de 30.522 tokens, SVD y SIF, sin capas transformer) con dimensión nativa 256, y una variante neuronal de 3 capas de 18,39 MiB (BERT de 3 capas con pooling `masked_mean`) con dimensión nativa 384. Ambos soportan truncamiento Matryoshka a 64, 128 y 256 dimensiones (y 384 en el caso neuronal) y cuantización Q8 con entrenamiento consciente de cuantización TQ4 de 4 bits.

El modelo es relevante porque demuestra que un embedder de recuperación competitivo en BEIR puede ocupar menos de 20 MiB y ejecutarse en CPU sin dependencias, lo que habilita búsqueda híbrida BM25 + vectorial en dispositivos con recursos muy limitados. Está orientado a inglés y código, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos variantes: `XSTE` estática (Model2Vec: WordPiece + SVD + SIF, sin capas transformer) y `XPBT` neuronal (BERT de 3 capas con pooling `masked_mean`) |
| Parámetros totales | No disponible (los artefactos se miden por tamaño: 7,85 MiB y 18,39 MiB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8 con entrenamiento consciente de cuantización TQ4 de 4 bits (Block-FWHT); Matryoshka a 64, 128, 256 y 384 dimensiones |
| Idiomas soportados | Inglés (`en`) y código |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mll` (paquetes sellados `XPBT` / `XSTE`), sin ONNX ni runtime de Python |

## Arquitectura y entrenamiento

La variante estática `eos-embed-omni-static-256-q8` sigue el enfoque Model2Vec: parte del vocabulario WordPiece de `BAAI/bge-small-en-v1.5` (30.522 tokens) y genera embeddings de token mediante reducción SVD, combinados con ponderación SIF, sin ninguna capa transformer. La variante neuronal `eos-embed-omni-mini-3l-q8` es un BERT de 3 capas inicializado en caliente desde `TaylorAI/bge-micro-v2`, con pooling `masked_mean` y dimensión nativa 384. Ambas incorporan proyección Matryoshka para permitir truncar el vector a 64, 128 o 256 dimensiones (y 384 en la neuronal) con pérdida controlada de calidad.

El entrenamiento utilizó un corpus multi-dominio de 80.000 pares con filtrado estricto de fuga de datos de BEIR y destilación listwise por divergencia KL desde `BAAI/bge-reranker-v2-m3` como profesor. La cuantización TQ4 (4 bits, Block-FWHT) se aplica con entrenamiento consciente de cuantización y patrones de bloque `4/4/2` (estática) y `4/4/2/2` (neuronal). El resultado se sella en un único fichero `.mll` que incluye pesos y metadatos, ejecutable con `CGO_ENABLED=0` en CPU mediante kernels GEMV en ensamblador AVX2/NEON, con aceleración GPU en CUDA, Apple Silicon Metal y Vulkan.

## Capacidades

- Generación de embeddings de texto para recuperación semántica densa (dense retrieval) en inglés y código.
- Búsqueda híbrida: combinación de BM25 con vectores TurboQuant TQ4 para ranking final.
- Truncamiento Matryoshka: un mismo modelo produce vectores de 64, 128, 256 y 384 dimensiones según necesidades de almacenamiento y latencia.
- Cuantización Q8 y TQ4 con retención de calidad medida (98,4 %–99,9 % en varias combinaciones dataset/dimensión).
- Ejecución sin dependencias: sin Python, sin ONNX, sin CGO; binario único `.mll` con kernels AVX2/NEON en CPU.
- Aceleración GPU opcional en CUDA, Apple Silicon Metal y Vulkan.
- Integración nativa con CorkscrewDB (Go SDK) y con la CLI `eos`.
- Soporte de código como dominio de recuperación (tag `code`), útil para búsqueda en repositorios y documentación técnica.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el artefacto estático de 7,85 MiB cabe en memoria de un microcontrolador o móvil y permite recuperación densa sin conexión, usando la variante `static-256-q8` con truncamiento a 64 dimensiones.
- Búsqueda híbrida en bases de datos documentales: combinar BM25 con los vectores TQ4 del modelo neuronal de 3 capas para obtener nDCG@10 de 0,6597 en SciFact, adecuado para motores de búsqueda internos con corpus científicos o técnicos.
- Indexación de código en repositorios: el tag `code` y la variante neuronal permiten construir un índice vectorial de funciones y ficheros para asistentes de desarrollo, con vectores de 128 dimensiones que reducen el almacenamiento a la mitad.
- RAG de bajo coste en producción: el modelo estático sustituye a embedders de cientos de MiB en pipelines RAG donde el presupuesto de VRAM/RAM es mínimo, manteniendo retención TQ4 del 94,1 %–98,4 %.
- Deduplicación y clustering de documentos: los embeddings Matryoshka permiten un pipeline en dos fases (clustering rápido a 64 dimensiones, refinamiento a 256) sobre corpus de noticias o tickets de soporte.
- Búsqueda en aplicaciones Go nativas: mediante el SDK de CorkscrewDB (`OpenEosOmniMini3LProvider`) se integra un embedder sin cadenas de Python en servicios backend escritos en Go, simplificando el despliegue en contenedores.
- Filtrado previo en sistemas de recomendación: usar la variante estática como primera etapa de recuperación de candidatos y un reranker (por ejemplo, el propio `bge-reranker-v2-m3`) como segunda etapa.

## Benchmarks y rendimiento

Resultados BEIR (nDCG@10) publicados en la model card, evaluados en el harness Eos + TurboQuant.

Variante estática `eos-embed-omni-static-256-q8` (7,85 MiB):

| Dataset | Dense | TQ4 | Retención TQ4 | Híbrido (BM25 + TQ4) | Referencia `potion-8m-q8` (Dense / TQ4 / Híbrido) |
|---|---:|---:|---:|---:|---|
| SciFact | 0,5117 | 0,5034 | 98,4 % | 0,6597 | 0,5039 / 0,4886 / 0,6496 |
| NFCorpus | 0,2435 | 0,2397 | 98,4 % | 0,3147 | 0,2440 / 0,2427 / 0,3154 |
| FiQA | 0,1407 | 0,1324 | 94,1 % | 0,2240 | 0,1655 / 0,1550 / 0,2454 |

Variante neuronal `eos-embed-omni-mini-3l-q8` (18,39 MiB):

| Dataset | Dim | Dense | TQ4 | Retención TQ4 | Recall@100 TQ4 | Referencia 6L `arctic-xs-q8` (Dense / TQ4) |
|---|---:|---:|---:|---:|---:|---|
| SciFact | 384 | 0,6235 | 0,6175 | 99,0 % | 0,8827 | 0,6479 / 0,6162 (95,1 %) |
| SciFact | 128 | 0,5735 | 0,5523 | 96,3 % | 0,8510 | no disponible (sin MRL) |
| NFCorpus | 384 | 0,2908 | 0,2906 | 99,9 % | 0,2920 | 0,3087 / 0,3008 (R@100 0,2665) |
| NFCorpus | 128 | 0,2509 | 0,2403 | 95,8 % | 0,2476 | no disponible (sin MRL) |
| FiQA | 384 | 0,2105 | 0,2048 | 97,3 % | 0,5221 | no disponible |
| FiQA | 128 | 0,1802 | 0,1620 | 89,9 % | 0,4418 | no disponible |

## Requisitos de hardware

- VRAM/RAM: los artefactos ocupan 7,85 MiB (estático) y 18,39 MiB (neuronal); la inferencia en CPU requiere únicamente esos pesos más el espacio de trabajo de los kernels GEMV.
- GPU recomendadas: no se especifican modelos concretos; la model card indica aceleración en CUDA, Apple Silicon Metal y Vulkan, por lo que cabe en cualquier GPU compatible con esos backends (incluidas consumer como RTX 4090 o Apple M-series).
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de los pesos.
- Opciones de despliegue: CLI `eos` (`eos pull`, `eos embed`), SDK de CorkscrewDB en Go (`OpenEosOmniMini3LProvider`) y ejecución directa del fichero `.mll` sin runtime de Python ni ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Dimensión | Contexto | SciFact nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `eos-embed-omni-static-256-q8` | 7,85 MiB, 0 capas | 256 (MRL 64/128/256) | no disponible | 0,5117 dense / 0,5034 TQ4 | Apache-2.0 | Hugging Face (`.mll`) |
| `eos-embed-omni-mini-3l-q8` | 18,39 MiB, 3 capas | 384 (MRL 64/128/256/384) | no disponible | 0,6235 dense / 0,6175 TQ4 | Apache-2.0 | Hugging Face (`.mll`) |
| `minishlab/potion-8m` | ~8M parámetros | 256 | no disponible | 0,5039 dense / 0,4886 TQ4 | MIT | Hugging Face (Model2Vec) |
| `Snowflake/snowflake-arctic-embed-xs` | 6 capas, ~22M | 384 | no disponible | 0,6479 dense / 0,6162 TQ4 | Apache-2.0 | Hugging Face (safetensors) |
| `BAAI/bge-small-en-v1.5` | 6 capas, ~33M | 384 | 512 | no disponible en esta ficha | MIT | Hugging Face (safetensors) |

## Limitaciones y advertencias

- Idiomas: solo inglés y código; no hay soporte multilingüe declarado.
- Longitud de contexto: no documentada en la model card; conviene validar el comportamiento en documentos largos antes de usarlo en producción.
- La variante estática (sin capas transformer) tiene calidad notablemente inferior en FiQA (0,1407 dense), por debajo de la referencia `potion-8m-q8` (0,1655); no es adecuada para dominios financieros o de opinión sin reranking.
- La retención TQ4 cae al 89,9 % en FiQA a 128 dimensiones, lo que puede degradar la recuperación si se combina truncamiento Matryoshka agresivo con cuantización de 4 bits.
- Riesgo de alucinación: no aplica directamente (es un embedder, no un generador), pero los vectores pueden producir falsos positivos en recuperación semántica; se recomienda reranking.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con 80.000 pares multi-dominio y destilar de `bge-reranker-v2-m3`, hereda los sesgos del profesor y del corpus.
- Licencia Apache-2.0 permite uso comercial, pero se deben preservar los avisos de las dependencias upstream (`bge-small-en-v1.5` MIT, `bge-micro-v2` MIT, `bge-reranker-v2-m3` Apache-2.0).
- El formato `.mll` y el ecosistema Eos/CorkscrewDB son propietarios de este proyecto; la portabilidad a otros frameworks (por ejemplo, sentence-transformers) no está documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario aún por validar.
- Los tiers mayores (base-6l, pro-12l, large-24l, qwen3-0.6b) aún no están publicados; sus resultados BEIR están pendientes.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/eos-embed-omni
- Modelo upstream del vocabulario y inicialización estática: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo upstream del backbone de 3 capas: https://huggingface.co/TaylorAI/bge-micro-v2
- Profesor de destilación listwise: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Referencia comparativa estática: https://huggingface.co/minishlab/potion-8m
- Referencia comparativa neuronal: https://huggingface.co/Snowflake/snowflake-arctic-embed-xs
- Benchmark BEIR: https://github.com/beir-cellar/beir
