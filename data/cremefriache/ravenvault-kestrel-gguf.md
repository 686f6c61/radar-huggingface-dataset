# cremefriache/ravenvault-kestrel-gguf

## Resumen

RavenVault Kestrel GGUF es una conversión verificada a formato GGUF del modelo de embeddings `microsoft/harrier-oss-v1-270m`, publicado por el usuario `cremefriache` para su uso en el motor de embeddings local Kestrel de RavenVault (basado en llama.cpp/ggml) y en cualquier flujo estándar de llama.cpp. El modelo produce embeddings densos de 640 dimensiones en más de 100 idiomas y deriva de un backbone Gemma 3 causal de 268 millones de parámetros con pooling de último token y normalización L2.

Es relevante porque corrige dos errores del convertidor estándar `convert_hf_to_gguf.py` de llama.cpp que degradaban la similitud coseno frente a la referencia PyTorch FP32 hasta valores de 0,519-0,672: etiquetaba el checkpoint como `gemma-embedding` bidireccional en lugar de `gemma3` causal, y truncaba de forma incorrecta un vocabulario BPE de 262.144 tokens. Con la conversión corregida se alcanza una paridad coseno de 0,999996-0,999998 en BF16 y de 0,999672-0,999843 en Q8_0.

Su tamaño reducido (unos 287 MiB en Q8_0) y su licencia MIT lo hacen adecuado para búsqueda semántica y RAG en entornos con recursos limitados, incluyendo despliegues sin VRAM dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Gemma 3), 18 capas con atención global, pooling `LAST` y normalización L2 |
| Parámetros totales | 268.098.176 (≈268 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q8_0, BF16 |
| Idiomas soportados | Multilingüe, más de 100 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0 y BF16); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base `microsoft/harrier-oss-v1-270m` (commit `31de22b673913c7d658c0f03f792d77c2dcf8ebd`) es un backbone de texto Gemma 3 causal de tipo decoder-only con 18 capas de atención global completa, dimensión de salida de 640 y vocabulario BPE SentencePiece de 262.144 tokens con 514.906 merges. Para generar embeddings utiliza `last_token_pool` seguido de normalización L2, con `use_bidirectional_attention: false`, es decir, atención estrictamente causal. La conversión a GGUF emite `general.architecture = "gemma3"`, `gemma3.attention.causal = true` y `gemma3.pooling_type = 3` (`LAST`), y el tokenizador se etiqueta como `tokenizer.ggml.model = "gemma4"` con `add_bos_token` y `add_eos_token` activados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La capa de entrenamiento de instrucciones se refleja en el sufijo de consulta documentado (`Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: ...`), que debe aplicarse a las consultas pero no a los documentos.

## Capacidades

- Generación de embeddings densos de 640 dimensiones con normalización L2, orientados a búsqueda semántica y recuperación de información.
- Extracción de características (`feature-extraction`) para similitud coseno o producto escalar entre consultas y pasajes.
- Soporte multilingüe en más de 100 idiomas, incluyendo castellano, catalán, euskera y gallego.
- Procesamiento de contextos largos de hasta 32.768 tokens.
- Uso como modelo de embeddings con la librería `sentence-transformers` y con el pipeline de `llama.cpp` (`llama-embedding` y `llama-server --embeddings`).
- Integración automatizada en el motor Kestrel de RavenVault, que descarga el Q8_0 y verifica su checksum SHA-256.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar manuales y código en castellano o en otros idiomas con embeddings de 640 dimensiones y consultar por significado; el contexto de 32.768 tokens permite indexar fragmentos largos sin trocear en exceso.
- Recuperación aumentada (RAG) en entornos sin GPU: el Q8_0 ocupa unos 287 MiB y puede ejecutarse con llama.cpp en CPU, lo que lo hace viable para pipelines RAG embebidos o en servidores modestos.
- Indexación local en la aplicación de escritorio RavenVault: el motor Kestrel lo descarga, valida y ejecuta en `wasm32-simd` con hilos, sin necesidad de recursos dedicados de GPU.
- Deduplicación y agrupación de contenido multilingüe: calcular similitud coseno entre artículos o tickets en distintos idiomas para detectar duplicados o clasificar por temas.
- Sistemas de recomendación de contenido basados en texto: representar artículos, notas o registros y recuperar los más cercanos a la preferencia del usuario mediante vecinos más próximos.
- Detección de similitud en corpus de compliance o contratos: comparar cláusulas y pasajes en varios idiomas usando el prefijo de instrucción en las consultas y pasajes brutos como documentos.
- Filtrado previo en motores de búsqueda híbridos: combinar BM25 con recuperación densa empleando este modelo como re-ranker ligero o primera etapa de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, etc.) en la información disponible. La model card sí aporta métricas de paridad empírica frente a la referencia PyTorch FP32 del modelo base, evaluadas sobre 4 prompts de entre 27 y 923 tokens:

| Build | Coseno mínimo vs. PyTorch FP32 | Coseno máximo vs. PyTorch FP32 | MS-MARCO `q·d × 100` (referencia PyTorch: 64,57) | Documento largo `q·d × 100` (referencia PyTorch: 71,30) |
|---|---|---|---|---|
| Stock `gemma-embedding` (con error) | 0,518913 | 0,672245 | No disponible | No disponible |
| BF16 GGUF | 0,999996 | 0,999998 | 64,57 | 71,30 |
| Q8_0 GGUF | 0,999672 | 0,999843 | 64,60 | 71,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 287 MiB en Q8_0 y unos 527 MiB en BF16; con overhead de contexto y buffers de llama.cpp, el consumo real será algo superior, pero sigue por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM libre es suficiente; no requiere A100, H100 ni tarjetas de gama alta. Funciona igualmente en CPU.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, GPUs integradas con memoria compartida e incluso en Raspberry Pi mediante llama.cpp.
- Opciones de despliegue: `llama.cpp` (`llama-embedding`, `llama-server --embeddings`), motor Kestrel de RavenVault en `wasm32-simd` con `-pthread`, y carga directa con `sentence-transformers` si se usa el modelo base en safetensors.
- Latencia y throughput estimados: no disponible. La ventana de contexto máxima es de 32.768 tokens, aunque los ejemplos de uso documentados emplean `-c 2048` en llama-embedding.
- El repo completo pesa 0,9 GB, incluyendo ambos ficheros GGUF, `manifest.json` y `SHA256SUMS.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RavenVault Kestrel GGUF (harrier-oss-v1-270m Q8_0/BF16) | 268 M | 32.768 | 640 | MIT | GGUF en Hugging Face, integrado en RavenVault |
| microsoft/harrier-oss-v1-270m (original) | 268 M | 32.768 | 640 | MIT | Safetensors en Hugging Face |
| gemma-embedding (conversión errónea vía convertidor estándar) | 268 M | 32.768 | 640 | MIT | GGUF con paridad coseno degradada (0,519-0,672) |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings de tamaño similar (por ejemplo, familia E5, BGE o Multilingual-E5) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no sirve para chat, resúmenes ni generación de texto.
- La arquitectura es causal con pooling del último token; el uso debe respetar el prefijo de instrucción en las consultas (`Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: ...`) y no aplicarlo a los documentos, o la calidad de recuperación se degrada.
- Las conversiones realizadas con el convertidor estándar `gemma-embedding` producen embeddings con una similitud coseno sustancialmente peor frente a la referencia; es necesario usar los ficheros Q8_0 o BF16 publicados por `cremefriache` con los checksums indicados.
- La cuantización Q8_0 introduce una pequeña desviación frente a PyTorch FP32 (coseno mínimo 0,999672); para aplicaciones sensibles a la precisión puede preferirse BF16.
- Riesgo de alucinación no aplica a la tarea de extracción de características, pero la calidad de recuperación depende de la distribución de entrenamiento del modelo original, sobre la que no se ha publicado información.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, con atribución y aviso de licencia según los términos de MIT.
- La model card no documenta sesgos conocidos ni comportamiento por debajo de los idiomas listados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; la trazabilidad se apoya en los SHA-256 publicados en el README, `manifest.json` y `SHA256SUMS.txt`.

## Enlaces

- Modelo GGUF: https://huggingface.co/cremefriache/ravenvault-kestrel-gguf
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Repositorio RavenVault: https://github.com/cremefriache/RavenVault
