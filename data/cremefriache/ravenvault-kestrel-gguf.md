# cremefriache/ravenvault-kestrel-gguf

## Resumen
RavenVault Kestrel GGUF es un paquete de pesos cuantizados en formato GGUF del modelo de embeddings `microsoft/harrier-oss-v1-270m`, un backbone causal decoder-only de tipo Gemma 3 con 268,1 millones de parámetros que produce vectores densos de 640 dimensiones para más de 100 idiomas. Lo publica el usuario `cremefriache` bajo licencia MIT, orientado al motor de embeddings local RavenVault Kestrel (llama.cpp/ggml compilado a `wasm32-simd`) y a `llama.cpp` estándar (`llama-embedding` y `llama-server --embeddings`).

El valor diferencial no está en un nuevo entrenamiento, sino en una conversión corregida: la conversión por defecto con `convert_hf_to_gguf.py` clasifica el checkpoint como `gemma-embedding` bidireccional y degrada la similitud coseno frente a la referencia PyTorch a 0,519–0,672. Estos GGUF declaran la arquitectura causal `gemma3` con `pooling_type = LAST` y logran una paridad coseno de 0,999996–0,999998 en BF16 y 0,999672–0,999843 en Q8_0.

La relevancia inmediata es la eficiencia: con cuantización Q8_0 el fichero ocupa unos 287 MiB y el motor puede ejecutarse sin VRAM dedicada en entornos WASM y CPU; la variante mixta IQ4_NL_Q8_0 baja a unos 207 MiB manteniendo la velocidad de Q8_0. La ventana máxima declarada es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal Gemma 3 (18 capas, atención global, 640 dimensiones de salida) |
| Parametros totales | 268.098.176 (~268,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, IQ4_NL_Q8_0 (embeddings IQ4_NL + bloques Q8_0), BF16 |
| Idiomas soportados | Multilingüe, más de 100 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (también safetensors en el modelo base original) |
| Modelo base | microsoft/harrier-oss-v1-270m (commit 31de22b673913c7d658c0f03f792d77c2dcf8ebd) |
| Tarea | Feature extraction / embeddings (sentence-transformers, MTEB) |
| Pooling | Último token (`LAST`) + normalización L2 |
| Vocabulario | 262.144 tokens, SentencePiece-BPE con 514.906 merges, tokenizador tipo gemma4 |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento
El modelo base es un backbone de texto Gemma 3 causal, decoder-only, con 18 capas y atención global completa en todas ellas (`use_bidirectional_attention: false`). Produce embeddings de 640 dimensiones mediante pooling del último token (`last_token_pool`) seguido de normalización L2. La matriz de embeddings `token_embd.weight` tiene forma `[640, 262144]` y concentra el 62,6 % de los parámetros totales del modelo, dato determinante para las decisiones de cuantización.

Los GGUF de este repositorio no implican entrenamiento nuevo: son conversiones del checkpoint de Microsoft. La conversión corrige dos problemas del script estándar. Primero, emite `general.architecture = "gemma3"`, `gemma3.attention.causal = true` y `gemma3.pooling_type = 3` (LAST), en lugar de la clasificación errónea como `gemma-embedding` bidireccional. Segundo, el vocabulario se convierte mediante `gguf.LlamaHfVocab` con `tokenizer.ggml.model = "gemma4"`, `add_bos_token = true` y `add_eos_token = true`, truncando a `vocab_size = 262144` para evitar fallos del conversor provocados por la entrada `<image_soft_token>` en el ID 262144.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni sobre si hubo RLHF, DPO u otras etapas de alineación. La cuantización mixta IQ4_NL_Q8_0 responde a una razón de ingeniería: `hidden_size = 640` es divisible por 32 pero no por `QK_K = 256`, por lo que Q5_K_M y Q4_K_M pierden las rutas rápidas de `tinyBLAS_Q0_WASM` y resultan aproximadamente el doble de lentas en WASM. Cuantizar solo `token_embd` a IQ4_NL (bloques de 32, que solo ejecutan `GET_ROWS`) y mantener el resto en Q8_0 reduce el fichero unos 80 MiB sin penalizar la velocidad.

## Capacidades
- Generación de embeddings de texto densos de 640 dimensiones, normalizados L2, para búsqueda semántica y recuperación.
- Recuperación y similitud multilingüe en más de 100 idiomas con un único modelo, sin traducción intermedia.
- Procesamiento de consultas cortas y de pasajes largos de hasta 923 tokens en las pruebas de paridad, dentro de una ventana máxima declarada de 32.768 tokens.
- Pooling causal del último token, adecuado para consultas y documentos de longitud variable.
- Integración con el ecosistema sentence-transformers y con las herramientas de embeddings de llama.cpp (`llama-embedding`, `llama-server --embeddings`).
- Ejecución en el motor RavenVault Kestrel con módulos `wasm32-simd` + `-pthread`, sin VRAM dedicada.
- No es un modelo generativo: no hace chat, razonamiento, código, matemáticas, tool calling, agentes ni visión en esta conversión, aunque el tokenizador herede una entrada de imagen del checkpoint original.

## Casos de uso
- Búsqueda semántica local en navegador: el GGUF Q8_0 (287 MiB) o IQ4_NL_Q8_0 (207 MiB) puede cargarse con Kestrel en WASM y ejecutarse en CPU del cliente, permitiendo índice y consulta sin servidor y sin subir datos.
- Recuperación aumentada (RAG) sobre documentación técnica multilingüe: los embeddings de 640 dimensiones con ventana de 32.768 tokens permiten indexar fragmentos largos y consultar en varios idiomas sin pasos de traducción.
- Indexación de bases de conocimiento internas con `llama-server --embeddings`: el servidor expone un endpoint de embeddings compatible con pipelines existentes, con latencia propia de un modelo de 268 M en CPU o en una GPU pequeña.
- Deduplicación y agrupación de documentos: al ser un modelo compacto y multilingüe, se pueden calcular similitudes coseno sobre corpus de cientos de miles de entradas con coste de cómputo reducido.
- Moderación y clasificación de contenido por similitud: comparación de textos contra prototipos precalculados mediante coseno, con umbrales afinados y sin necesidad de fine-tuning.
- Filtrado de candidatos previo a un reranker: fase de recuperación rápida con este modelo y segunda fase con un reranker de mayor tamaño, reduciendo el coste total del pipeline.
- Sistemas embebidos y aplicaciones de escritorio: los ficheros de 207–287 MiB caben en imágenes de contenedor o instaladores ligeros y funcionan en máquinas sin GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MTEB u otros) sobre este modelo en la información disponible. Los únicos datos cuantitativos publicados son pruebas de paridad de embeddings frente a la referencia PyTorch FP32/BF16, sobre cuatro prompts de entre 27 y 923 tokens (consulta/pasaje de MS-MARCO y pasaje largo de 923 tokens):

| Build | Coseno mínimo | Coseno máximo | Referencia | MS-MARCO q·d × 100 (PyTorch: 64,57) | Documento largo q·d × 100 (PyTorch: 71,30) |
|---|---|---|---|---|---|
| `gemma-embedding` de serie (con el fallo) | 0,518913 | 0,672245 | PyTorch FP32 | no disponible | no disponible |
| `harrier-oss-v1-270m-BF16.gguf` | 0,999996 | 0,999998 | PyTorch FP32 | 64,57 | 71,30 |
| `harrier-oss-v1-270m-Q8_0.gguf` | 0,999672 | 0,999843 | PyTorch FP32 | 64,60 | 71,54 |
| `harrier-oss-v1-270m-IQ4_NL_Q8_0.gguf` | 0,998591 | 0,999430 | BF16 GGUF | 64,80 | 71,28 |

La variante IQ4_NL_Q8_0 se validó además con un barrido de 34 prompts multilingües y de contexto largo, con coseno mínimo de 0,9951 y media de 0,9983 frente al GGUF BF16.

## Requisitos de hardware
- VRAM: no disponible de forma explícita; el autor afirma ejecución con 0 MB de VRAM en Kestrel (WASM/CPU). El tamaño de los pesos (207 MiB en IQ4_NL_Q8_0, 287 MiB en Q8_0, 527 MiB en BF16) sitúa el requisito de memoria en el orden del fichero más el estado de ejecución.
- GPU recomendadas: no se especifican. Por tamaño, cabe en cualquier GPU consumer con más de 1 GB de memoria libre (por ejemplo, GTX 1650 4 GB, RTX 3050 8 GB, RTX 4090 24 GB) o en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- GPU consumer: sí, en la práctica totalidad de las tarjetas actuales e incluso en CPU con AVX2/WASM-SIMD.
- Opciones de despliegue: llama.cpp (`llama-embedding`, `llama-server --embeddings`), motor RavenVault Kestrel (wasm32-simd + -pthread), y carga vía sentence-transformers con los pesos safetensors del modelo base; vLLM, TGI y Ollama no están documentados para esta conversión.
- Latencia y throughput: no se publican cifras absolutas. Sí se indica que el patrón Q8_0 es aproximadamente 2× más rápido que un Q5_K_M del mismo tamaño en WASM, porque `hidden_size = 640` no es divisible por `QK_K = 256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RavenVault Kestrel GGUF (este) | 268,1 M | 32.768 | Más de 100 | MIT | GGUF | Conversión corregida de `microsoft/harrier-oss-v1-270m`; paridad coseno 0,9997–0,9998 (Q8_0) frente a PyTorch FP32 |
| `microsoft/harrier-oss-v1-270m` | 268,1 M | 32.768 | Más de 100 | MIT | safetensors | Modelo base original; requiere PyTorch y no incluye los ficheros GGUF optimizados para llama.cpp |
| `gemma-embedding` (conversión estándar) | no disponible | no disponible | no disponible | no disponible | GGUF | Conversión con el fallo documentado; coseno de 0,519–0,672 frente a PyTorch FP32 |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables alternativos |

## Limitaciones y advertencias
- Sesgos: no se documenta el origen de los datos de entrenamiento ni análisis de sesgos; al cubrir más de 100 idiomas con 268 M de parámetros, es esperable un rendimiento desigual entre idiomas con pocos recursos, aunque no se aportan mediciones.
- Alucinación: el modelo solo produce embeddings, no texto, por lo que no alucina contenido; el riesgo se traslada a la calidad de la recuperación construida sobre él.
- Contexto: la ventana máxima declarada es de 32.768 tokens, pero las pruebas de paridad publicadas solo cubren hasta 923 tokens; no hay validación reportada sobre ventanas cercanas al máximo.
- Licencia: MIT en el modelo base y en el paquete, lo que permite uso comercial, con obligación de conservar el aviso de copyright y la licencia. Debe verificarse igualmente el cumplimiento de las condiciones del modelo base de Microsoft.
- Calidad de conversión: con la configuración de conversión estándar el modelo se degrada gravemente (coseno ~0,52–0,67); cualquier paso posterior de conversión debe mantener la arquitectura causal `gemma3` y `pooling_type = LAST`.
- Tokenizador: el checkpoint original no incluye `tokenizer.model` y contiene una entrada extra en `added_tokens`; la conversión trunca el vocabulario a 262.144 tokens. Tokenizar con un encoder distinto puede alterar los resultados.
- Despliegue: las cifras de latencia y throughput no están publicadas fuera de la comparación relativa en WASM; deben medirse antes de comprometer SLA de producción.
- Corpus de procedencia: las pruebas publicadas se limitan a cuatro prompts de paridad y a un barrido de 34 prompts; no sustituyen una evaluación MTEB completa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cremefriache/ravenvault-kestrel-gguf
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Repositorio RavenVault: https://github.com/cremefriache/RavenVault
