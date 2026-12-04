# aegisofpaean/Qwen3-Embedding-0.6B-GGUF-loom

## Resumen

Qwen3-Embedding-0.6B-GGUF-loom es un paquete de inferencia para el modelo de embeddings Qwen3-Embedding-0.6B de Qwen, empaquetado por el usuario aegisofpaean para su ejecución nativa en GPUs AMD mediante el runtime Loom (hrx-loom 0.3.0). No se trata de un modelo nuevo ni de un fine-tune de pesos: los pesos son el checkpoint oficial Qwen3-Embedding-0.6B en cuantización Q8_0, cargados sin modificar desde Hugging Face, y lo que aporta este repositorio son los kernels y programas Loom compilados para arquitecturas RDNA3 (gfx11) y RDNA4 (gfx12).

El modelo base resuelve el problema de generar representaciones vectoriales densas para búsqueda semántica, recuperación de información y clustering, con una ventana de hasta 4.096 tokens por cohorte y soporte de dimensiones Matryoshka (1–1024). La relevancia de este paquete concreto es que ofrece una alternativa a llama.cpp ROCm en hardware AMD consumer y profesional, con mejoras medidas de throughput de entre 1,11x y 1,67x según la carga, y una fidelidad numérica frente a PyTorch F32 ligeramente superior.

El modelo base tiene 0,6 mil millones de parámetros y está orientado exclusivamente a extracción de características (feature-extraction), no a generación de texto. Este repositorio es, por tanto, una vía de despliegue especializada para AMD, no un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (modelo base Qwen3-Embedding-0.6B); runtime Loom con kernels WMMA Q8_0 GEMM y Flash Attention tileada para RDNA3/RDNA4 |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por cohorte (hasta 1–64 secuencias, 4.096 tokens totales) |
| Tipos de cuantizacion | Q8_0 (unico checkpoint soportado por el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos, tokenizer y kernels Loom) |
| Formato de pesos | GGUF (Qwen3-Embedding-0.6B-Q8_0.gguf) + tokenizer.json; programas Loom IR en `program/` |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-0.6B es un transformer encoder de 0,6 mil millones de parámetros especializado en producir embeddings de texto, con pooling de último token y normalización L2. Soporta dimensiones Matryoshka, lo que permite truncar el vector de salida a cualquier tamaño entre 1 y 1.024 sin reentrenar. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación de este repositorio no está en el entrenamiento sino en el runtime: Loom compila programas IR (`prepare.loom`, `control.loom`, `weights.loom`, `embed_gpu.loom`) a kernels nativos para RDNA4 (16×16×16 WMMA Q8_0 GEMM y Flash Attention tileada) con variantes gemelas para RDNA3 incluidas automáticamente. Incorpora seis buckets de etapa dinámicos (64, 256, 640, 1024, 2048, 4096 tokens), omisión de padding en GEMM por filas vivas, pooling de último token y normalización L2 de prefijo Matryoshka. El arranque en frío hasta estado listo es de 0,60 s frente a 1,25 s de llama.cpp ROCm.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Pooling de último token con normalización L2 (norma unitaria, error máximo medido de 4,47e-08).
- Dimensiones Matryoshka truncables entre 1 y 1.024 con error absoluto máximo de 2,78e-08 en el prefijo de 64 dimensiones.
- Procesamiento por cohortes de 1 a 64 secuencias y hasta 4.096 tokens totales.
- API compatible con OpenAI (`/v1/embeddings`) servida mediante `loom-serve`.
- Ejecución nativa en GPUs AMD RDNA4 (gfx12) y RDNA3 (gfx11).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de hasta 4.096 tokens con Q8_0 y consultar mediante la API `/v1/embeddings`, aprovechando el throughput de 44.696 tok/s en documentos largos medido en R9700.
- RAG sobre bases de conocimiento internas: generar embeddings de chunks y almacenarlos en una base vectorial; el soporte de dimensiones Matryoshka permite reducir el almacenamiento truncando a 256 o 512 dimensiones con pérdida mínima.
- Deduplicación y clustering de corpus: procesar lotes de 32 secuencias de 64 tokens a 697 seq/s para agrupar documentos similares en pipelines de limpieza de datos.
- Clasificación zero-shot por similitud: comparar embeddings de textos contra descripciones de categorías predefinidas, útil en triaje de tickets o moderación de contenido.
- Recomendación basada en contenido: vectorizar catálogos de productos o artículos y calcular similitud coseno para sugerencias en tiempo real con latencias de 4,22 ms por consulta corta.
- Despliegue en estaciones de trabajo AMD: servir embeddings en GPUs Radeon RX 9000 o Radeon AI PRO R9700 sin depender de CUDA, con arranque en 0,60 s y workers paralelos configurables.
- Evaluación de similitud semántica en investigación: comparar representaciones frente a PyTorch F32 con coseno de 0,9998 como referencia de fidelidad numérica.

## Benchmarks y rendimiento

Datos medidos en AMD Radeon AI PRO R9700 (gfx1201, 32 GB) frente a llama.cpp ROCm b1397 con configuración `-c 4096 -np 32 -kvu -cb -b 4096 -ub 4096 -fa on -t 8`.

| Prueba de correctitud | Loom 0.3.0 | llama.cpp ROCm b1397 | Umbral |
|---|---|---|---|
| Coseno vs PyTorch eager F32 (3 casos) | 0,999837 / 0,999618 / 0,999460 | 0,999684 / 0,999257 / 0,998895 | ≥ 0,995 |
| Coseno directo Loom vs llama.cpp | 0,99954–0,99984 | — | — |
| Error máximo norma L2 unitaria | 4,47e-08 | 3,63e-08 | ≤ 2e-6 |
| Error máximo prefijo Matryoshka (dim=64) | 2,78e-08 | — | ≤ 2e-6 |
| Arranque en frío hasta listo | 0,60 s | 1,25 s | — |

| Carga de trabajo | Tokens | llama.cpp | Loom | Aceleración |
|---|---:|---:|---:|---:|
| Consulta corta individual | 9 | 5,23 ms (191,3 req/s) | 4,22 ms (236,9 req/s) | 1,24x |
| 4 concurrentes cortas (100 req) | 900 | 392,2 req/s | 450,5 req/s | 1,15x |
| Documento medio individual | 129 | 8,07 ms (15.976 tok/s) | 6,99 ms (18.450 tok/s) | 1,15x |
| Documento de 512 tokens | 513 | 16,34 ms (31.404 tok/s) | 12,03 ms (42.643 tok/s) | 1,36x |
| Documento de 1.800 tokens | 1.801 | 56,62 ms (31.811 tok/s) | 40,29 ms (44.696 tok/s) | 1,41x |
| Documento de 2.500 tokens | 2.497 | 84,62 ms (29.507 tok/s) | 76,02 ms (32.845 tok/s) | 1,11x |
| Documento de 4.000 tokens | 4.001 | 174,44 ms (22.936 tok/s) | 104,28 ms (38.368 tok/s) | 1,67x |
| Lote 16 × 64 tokens | 1.024 | 33,87 ms (472,5 seq/s) | 23,73 ms (674,1 seq/s) | 1,43x |
| Lote 32 × 64 tokens | 2.048 | 68,87 ms (464,7 seq/s) | 45,91 ms (697,0 seq/s) | 1,50x |

No se han publicado resultados de benchmarks estándar de recuperación (MTEB, BEIR) en la información disponible; los datos anteriores miden rendimiento de inferencia y fidelidad numérica, no calidad de los embeddings.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q8_0 de 0,6 B ocupa aproximadamente 0,6–0,7 GB; con buffers de atención y pool fijo se estima un consumo de 1–2 GB, aunque no se especifica en la información disponible.
- GPU objetivo: AMD RDNA4 (gfx12, Radeon AI PRO R9700, RX 9000) y RDNA3 (gfx11). No hay soporte documentado para CUDA ni para GPUs AMD anteriores a RDNA3.
- Cabe holgadamente en GPUs consumer AMD de gama media-alta con 8 GB o más; los benchmarks se realizaron en una R9700 de 32 GB.
- Despliegue mediante `hrx-loom >= 0.3.0` con `loom-fetch` para descargar el paquete y `loom-serve` para servir la API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Throughput medido: hasta 44.696 tok/s en documentos largos, 697 seq/s en lotes de 32 × 64 tokens y 236,9 req/s en consultas cortas individuales.
- Latencia medida: 4,22 ms para consultas cortas y 104,28 ms para documentos de 4.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue AMD | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-GGUF-loom (este) | 0,6 B | 4.096 tokens | Apache-2.0 | Nativo RDNA3/RDNA4 | Paquete Loom con kernels WMMA |
| Qwen3-Embedding-0.6B (GGUF vía llama.cpp ROCm) | 0,6 B | 4.096 tokens | Apache-2.0 | ROCm | Referencia de comparación en benchmarks |
| Qwen3-Embedding-0.6B (PyTorch F32) | 0,6 B | 4.096 tokens | Apache-2.0 | ROCm/CUDA | Referencia de fidelidad numérica |
| Otros modelos de embeddings de 0,5–1 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El paquete solo soporta cuantización Q8_0; no hay variantes Q4, Q5 ni F16 en este repositorio.
- Requiere hardware AMD RDNA3 o RDNA4 y el runtime propietario de facto `hrx-loom >= 0.3.0`; no funciona en CUDA ni en GPUs AMD anteriores.
- Es un modelo de embeddings, no de generación: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La ventana de 4.096 tokens es menor que la del Qwen3-Embedding-0.6B original en otras configuraciones; documentos más largos deben fragmentarse.
- Los benchmarks se limitan a una única GPU (R9700) y a una comparación con llama.cpp ROCm; no hay datos de calidad de recuperación (MTEB, BEIR) que permitan evaluar la utilidad semántica.
- Riesgo de sesgo y alucinación inherente al modelo base Qwen3-Embedding-0.6B, cuyos detalles de entrenamiento y composición del dataset no están disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-04); no hay evidencia de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-Embedding-0.6B por separado, ya que el paquete la hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aegisofpaean/Qwen3-Embedding-0.6B-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Runtime Loom: https://github.com/ROCm/hrx-system
- Informe de benchmarks: `REPORT.md` dentro del repositorio
