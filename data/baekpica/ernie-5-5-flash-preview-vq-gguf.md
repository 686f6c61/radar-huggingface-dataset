# Baekpica/ERNIE-5.5-Flash-Preview-VQ-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-VQ-GGUF es una cuantización experimental de bajos bits del checkpoint post-entrenado ERNIE-5.5-Flash-Preview de Baidu, un modelo de mezcla de expertos (MoE) con 280.000 millones de parámetros totales y 14.000 millones activos. La conversión, publicada por el usuario Baekpica, reduce el checkpoint FP8 original de 282 GB a 107 GB de partes GGUF mediante cuantización vectorial de 8 dimensiones sobre los expertos enrutados, aplicada en las 42 capas MoE con un esquema de 13 bits más una etapa residual de 8 bits (2,63 bits por peso). El objetivo declarado es que el modelo quepa y funcione en una única DGX Spark de 128 GB manteniendo el contexto completo de 1.048.576 tokens.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de compresión agresiva (hVQ, con codebooks ponderados por importancia y realimentación de error estilo GPTQ) aplicada a un modelo frontera de código abierto bajo licencia Apache-2.0. Por otro, sirve como referencia práctica de los límites actuales de la cuantización sub-4 bits en arquitecturas MoE con atención híbrida, ya que el autor publica métricas de fidelidad frente al original (KL 0,019 y 95,0% de coincidencia top-1 en posiciones generadas).

Es importante subrayar que esta ficha describe la cuantización, no el modelo base original: los datos de arquitectura, entrenamiento y capacidades provienen de la model card del conversor y de los metadatos del Hub, y en varios apartados la información disponible es parcial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 43 capas (capa 0 FFN densa SiTU-GLU; capas 1-42 MoE latente multi-router), atención híbrida HCA + MLA/DSA, cabeza MultiMax |
| Parámetros totales | 8.185.980.767 según metadatos del Hub para los pesos del repositorio; el modelo base se describe como 280B-A14B (280.000 millones totales, 14.000 millones activos) |
| Parámetros activos | 14.000 millones (aproximado, según descripción del modelo base) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | GGUF con cuerpo Q8_0, expertos enrutados en VQ de 8 dimensiones (13 bits + residual de 8 bits, 2,63 bits/peso), routers y proyecciones críticas en BF16, embeddings en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (partes separadas, incluida `layer-43…45-experts.gguf` para el drafter) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 43 capas. La capa 0 es un FFN denso SiTU-GLU; las capas 1 a 42 son MoE latentes con múltiples routers, 512 expertos enrutados con top-10 más un experto compartido, expertos SiTU-GLU de 2.048 a 2.048 en un latente de 2.048 dimensiones, dimensión oculta de 4.096 y vocabulario de 201.216 tokens. La atención es híbrida: 37 capas HCA (ventana de 128 tokens más una entrada comprimida por cada 128 tokens) y 6 capas MLA + DSA (capas 7, 14, 21, 28, 35 y 42) con un indexador lightning que selecciona 2.048 tokens junto a una ventana de 128. El checkpoint Preview incorpora post-entrenamiento (chat, modo thinking, tool calling) y sustituye la capa ECHO del modelo Base por un drafter DSpark: tres bloques MoE de atención de ventana con 512 expertos enrutados cada uno, una proyección de características sobre tres capas del backbone, una cabeza Markov de rango 256 y una cabeza de confianza.

La cuantización hVQ aplica cuantización vectorial de 8 dimensiones a los expertos enrutados: un codebook E4M3 por capa compartido por los 512 expertos y las matrices gate/up/down, con una ganancia F16 por fila. En las 42 capas MoE se usa un codebook de 13 bits (K = 8.192) más una etapa residual de 8 bits (K = 256), resultando en 2,63 bits por peso. Los codebooks se ajustan con Lloyd ponderado por calibración y los índices y ganancias con realimentación de error por bloques a través del segundo momento de entrada de cada experto. El cuerpo (proyecciones de atención, latentes, expertos compartidos, FFN densa y cabeza de salida) se guarda en Q8_0; routers, compresor, proyecciones del indexador y compuertas FlashIndexer en BF16. Los expertos del drafter DSpark (19.300 millones de pesos) usan el mismo formato R13+8.

## Capacidades

- Generación de texto en inglés y chino con modo chat y modo thinking (etiquetas think).
- Razonamiento multi-paso y tool calling, según el post-entrenamiento del checkpoint Preview.
- Decodificación especulativa nativa mediante la cabeza DSpark, que acelera la generación con bloques borrador propios.
- Contexto extremadamente largo: hasta 1.048.576 tokens en una sola secuencia.
- Gestión de caché KV por capas: solo 6 de las 43 capas mantienen caché a nivel de token, con contrato de caché residente para HCA, indexador DSA y latente MLA.
- Capacidades multilingües limitadas a inglés y chino; no se documentan otros idiomas.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin truncar, algo inviable en modelos de 32K-128K.
- Asistentes de código en producción: el soporte de tool calling y modo thinking permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y explicación de errores sobre repositorios grandes.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con historial extenso y llamadas a funciones para consultar pedidos o abrir incidencias.
- Investigación sobre cuantización: el repositorio publica métricas de fidelidad y un motor de inferencia propio (ds4-dfm-rs), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización sub-4 bits en MoE.
- Despliegue en hardware de borde o estación única: al caber en una DGX Spark de 128 GB, permite servir un modelo de 280B en una sola máquina sin clúster.
- Análisis de corpus y extracción de información: documentos jurídicos, técnicos o financieros largos con preguntas de detalle que requieren localizar pasajes dispersos.
- Generación aumentada por recuperación (RAG) con contexto masivo: reducir la dependencia de un recuperador externo al poder incluir muchos documentos candidatos directamente en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la conversión frente al checkpoint original, evaluadas con teacher forcing sobre un conjunto reservado:

| Métrica | Posiciones generadas (15.585) | Todas las posiciones (115.688) |
|---|---|---|
| KL divergencia | 0,019 | 0,263 |
| Coincidencia top-1 | 95,0% | 88,8% |

Como referencia, el mismo contenedor rellenado con VQ sin datos de calibración obtiene KL 0,026 y 94,6% en posiciones generadas. El autor también cita un plan de memoria nativo de 108,93 GiB con DSpark, fragmentos de 2.048 filas y un suelo de 2 GiB, y una caché de 1M tokens de 5,07 GiB en el presupuesto de conversión (5,295 GiB con fragmentos de 2.048 filas).

## Requisitos de hardware

- VRAM estimada: el autor dimensiona el release para una DGX Spark de 128 GB; el plan nativo de una sola banca ocupa 108,93 GiB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) como plataforma objetivo declarada; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo convencionales (24 GB o menos); el tamaño del repositorio es de 117,9 GB y el checkpoint convertido de 107 GB.
- Despliegue: el motor de referencia es ds4-dfm-rs (CLI, servidor y benchmark en Rust con CUDA); la model card no menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Caché KV: HCA comprimida en BF16 más ventana de 128 filas, claves del indexador DSA en FP8 (132 B por token) y latente MLA `fp8_ds_mla` (656 B por token), todo residente; el almacenamiento en disco guarda instantáneas de sesión.
- Embeddings: BF16 en una parte separada, residente en memoria de host por defecto (8.192 B por token).
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-VQ-GGUF (esta ficha) | 280B totales / 14B activos (base) | 1.048.576 | Apache-2.0 | GGUF, motor ds4-dfm-rs | Cuantización VQ de 2,63 bits/peso en expertos |
| baidu/ERNIE-5.5-Flash-Preview (FP8) | 280B totales / 14B activos | 1.048.576 | Apache-2.0 | Safetensors FP8, 282 GB | Checkpoint original; requiere hardware de mayor capacidad |
| baidu/ERNIE-5.5-Flash-Base | No disponible | No disponible | No disponible (el autor indica que su conversión VQ es privada por licencia) | No disponible | Modelo base previo al post-entrenamiento |
| DeepSeek-V4.1 (mencionado en la model card) | No disponible | No disponible | No disponible | No disponible | Referencia de formato: mantiene los expertos de sus torres borrador en el contenedor VQ de capas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Release experimental: los expertos enrutados están a 2,63 bits por peso, muy por debajo de los cuantizados GGUF de 4 bits habituales, con la consiguiente pérdida de fidelidad (KL 0,263 y 88,8% top-1 sobre todas las posiciones).
- Los archivos pueden cambiar: el autor recomienda descargar un commit fijado (`--revision <commit>`) para builds reproducibles.
- Idiomas limitados a inglés y chino; no se documenta calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva puede incrementarlo en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Restricciones de licencia: el release es Apache-2.0, pero el modelo base y su conversión previa (Base VQ) tienen condiciones propias; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Dependencia de un motor específico: el rendimiento medido corresponde a ds4-dfm-rs con CUDA; no hay garantías en otros runtimes.
- Requisito de hardware poco común (DGX Spark de 128 GB) que limita la portabilidad.
- La ficha describe la cuantización, no el modelo original; los datos de arquitectura y entrenamiento provienen de la model card del conversor y pueden ser incompletos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baekpica/ERNIE-5.5-Flash-Preview-VQ-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Edición FP8 del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8/tree/be26a1d08b6153aed72a047e8690e1df2d02843b
- Motor de inferencia ds4-dfm-rs: no disponible (enlace no incluido en la información proporcionada)
