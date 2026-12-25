# kapitoshkina-ai/CellGemma-E4B-E8-RANS3

## Resumen
CellGemma-E4B-E8-RANS3 es un checkpoint derivado de google/cellgemma-e4b, orientado a biología computacional de células individuales (transcriptómica y biología de perturbaciones), publicado por kapitoshkina-ai bajo licencia Apache-2.0. El autor lo describe como una cuantización nativa "zero-HLUT4" sobre retícula E8 de Gosset con codificación entrópica rANS64, manteniendo en BF16/FP32 sin pérdida los tensores de atención, embeddings, PLE y decodificadores de perturbación.

Según la model card, se cuantizan 126 matrices MLP FFN (1045,346 MiB de payload cuantizado, 2,654848 bpw ponderados, 13,8960 dB de SQNR medio) y se conservan 539 tensores en precisión original, en un único fichero de 9490,40 MiB. La card lo presenta como infraestructura de metrología computacional aislada (air-gapped) con sellos NIST FIPS 205, pero no incluye resultados de evaluación estándar de modelos de lenguaje.

Es relevante ahora por su propuesta de despliegue regulado en instalaciones sanitarias o de investigación con hardware propio (AMD Instinct MI50, Tenstorrent Blackhole P150A) y porque declara trazabilidad documental compatible con ISO 13485, IEC 62304 e ISO 14971. No obstante, muchas afirmaciones de la card no están respaldadas con datos verificables en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/cellgemma-e4b (familia gemma4_text); cuantización nativa E8-RANS3 sobre retícula E8 de Gosset con rANS64 |
| Parametros totales | No disponible explícitamente; el nombre E4B sugiere aproximadamente 4.000 millones, pero no se confirma en la información |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | E8-RANS3 (1045,346 MiB en 126 matrices MLP FFN, 2,654848 bpw ponderados); tensores de atención, PLE, embeddings, normas y decodificador de perturbación en BF16/FP32 sin pérdida |
| Idiomas soportados | Inglés (etiqueta language: en); otros no disponibles |
| Licencia | Apache-2.0 (pesos upstream y código "bespoke ontology") |
| Formato de pesos | safetensors (checkpoints nativos DMA-aligned de 8.192 B según la card); repositorio de 10,0 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura gemma4_text del modelo base google/cellgemma-e4b y aplica una transformación de pesos hacia un formato propio denominado E8-RANS3: cuantización sobre la retícula de Gosset E8 combinada con codificación entrópica rANS64 en flujo de 64 bits. La card indica que 126 matrices MLP FFN se cuantizan con 2,654848 bpw ponderados y 13,8960 dB de SQNR medio, mientras que 539 tensores (atención, PLE, embeddings, normas y decodificación de perturbaciones) permanecen en BF16/FP32. El autor afirma que no existen tensores HLUT4 ni WHT128 heredados.

No se proporcionan datos sobre el entrenamiento original de google/cellgemma-e4b (número de tokens, composición del dataset, si hubo RLHF o DPO). La tarjeta menciona estudios internos del autor (estudio 4 con 42 capas y despliegues en MI50, 225.113 células inmunes humanas y 1.152 aristas de kinoma AlphaFold, con reducción de error CVaR_0,96 de 9,9932x y un codificador de confusión Lüders certificado según ISO/IEC 4879, ICH M15 y ASME V&V 40), pero no se aportan conjuntos ni metodologías reproducibles. Tampoco se documenta la especificación del tokenizador ni innovaciones verificables como decodificación especulativa.

## Capacidades
- Generación de texto en inglés, con etiqueta pipeline text-generation.
- Aplicabilidad declarada a transcriptómica de célula única y biología de perturbaciones (por herencia del modelo base CellGemma).
- Preservación sin pérdida de tensores de atención, PLE, embeddings, normas y decodificadores de perturbación, según la card.
- Posibilidad de firmas post-cuánticas NIST FIPS 205 (SLH-DSA-SHA2-256s) e instantáneas DMA-aligned para verificación de integridad del release.
- Tool calling, function calling, agentes multietapa, modo razonamiento, visión o audio: no disponibles; la información no los documenta.
- Capacidades multilingües adicionales del inglés: no disponibles.

## Casos de uso
- Análisis de transcriptómica de célula única en red local: ejecutar inferencia sobre matrices de expresión génica dentro de la organización, sin salida a internet (zero-egress), aprovechando la orientación del modelo a datos single-cell y su dependencia de hardware own.
- Investigación en biología de perturbaciones con soporte de decodificador: emplear los tensores del decodificador de perturbación en BF16 para predecir respuestas celulares a perturbaciones manteniendo precisiones de referencia.
- Entornos regulados con hardware propio: desplegar sobre AMD Instinct MI50 (gfx906) o Tenstorrent Blackhole P150A en instalaciones sanitarias o de biotecnología que requieran documentación ISO 13485, IEC 62304 o ISO 14971 en su QMS.
- Evaluación interna de cuantización E8-RANS3: servir como referencia para comparar SQNR y fidelidad frente a cuantizaciones línea base (BF16, FP16, INT8) en pipelines propios de investigación.
- Prototipos de infraestructura "air-gapped" sin Python: integración con la librería bespoke-ontology-cpp17 para pipelines C++17 en servidores aislados (127.0.0.1), evitando dependencias runtime.
- Verificación criptográfica de releases: usar las firmas NIST FIPS 205 incluidas en el repositorio como parte de un proceso de integridad y auditoría de artefactos dentro de un sistema de calidad.
- Cumplimiento documental en estudios pediátricos o de seguridad de producto: aplicar las plantillas y recibos de la card como evidencia de trazabilidad, aunque requieren validación adicional del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La card incluye métricas internas (13,8960 dB de SQNR medio, 2,654848 bpw ponderados, reducción CVaR_0,96 de 9,9932x en un estudio propio) que no son benchmarks comparables con MMLU, HumanEval o GSM8K. No se inventan números.

## Requisitos de hardware
- VRAM estimada: el fichero de pesos mide 9490,40 MiB (aproximadamente 9,3 GiB) en BF16/FP32 mezclados, más overhead de activaciones y KV cache. Una inferencia en BF16 requeriría al menos unos 10-12 GiB de VRAM; la información no indica requisitos exactos.
- GPU recomendadas según la card: AMD Instinct MI50 (ROCm gfx906) y Tenstorrent Blackhole P150A; también menciona AMD EPYC 7542 con 512 GiB de DDR4-3200 ECC como host.
- Cabe en consumer GPU: no confirmado en la información; un fichero de 9,5 GiB podría cargarse en GPUs de 16-24 GiB, pero no se especifica compatibilidad con RTX 4090 ni similares.
- Opciones de despliegue: la librería declarada es bespoke-ontology-cpp17; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI. El autor destaca despliegues bare-metal C++17 sin Python.
- Latencia y throughput: no disponibles; no hay cifras publicadas.
- Firmas y verificación: el release incluye un sello NIST FIPS 205 de 29.792 B y checkpoints DMA-aligned de 8.192 B, orientados a integridad de archivos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma-E4B-E8-RANS3 | No confirmado (nombre sugiere ~4B) | No disponible | Sin benchmarks estándar; solo métricas internas de cuantización (SQNR 13,8960 dB, 2,654848 bpw) | Apache-2.0 | Hugging Face, 177 descargas, 1 like |
| google/cellgemma-e4b (base) | No disponible | No disponible | No disponible | Apache-2.0 (según base_model) | Hugging Face (modelo base) |
| CellGemma-E4B-E8-RANS4 | No confirmado | No disponible | SQNR 21,4632 dB, 4,291803 bpw (según la card) | Apache-2.0 | Mencionado en la card como tier adyacente |
| Biomed E8-RANS3 / E8-RANS4 | No disponible | No disponible | 186 matrices cuantizadas; SQNR 14,6313 dB / 21,4632 dB | Apache-2.0 | Mencionado en la card |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; el modelo se declara en inglés y orientado a genómica, lo que puede limitar el rendimiento en otros dominios o idiomas.
- Riesgo de alucinación: no evaluado; no se aportan métricas de fidelidad en tareas generativas.
- Contexto e idiomas: la longitud de contexto no se especifica; solo se declara inglés, por lo que el uso en castellano no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la card incluye afirmaciones de cumplimiento regulatorio (ISO 13485, ISO 14971, IEC 62304, ICH M15, ASME V&V 40, NIST FIPS 205) que corresponden al autor y no sustituyen la validación IQ/OQ/PQ de la instalación usuaria.
- Trazabilidad: las etiquetas y afirmaciones sobre "zero-PII", "zero-egress", "lean4-verified" y "nanoda-dual-kernel" no se verifican con artefactos accesibles en la información disponible.
- Producción: el repositorio tiene 177 descargas y 1 like; la madurez del ecosistema (librería bespoke-ontology-cpp17) es baja y no se documenta soporte de frameworks convencionales.
- División de responsabilidad: la card indica que el usuario debe integrar y validar el sistema dentro de su propio sistema de calidad; el proveedor no asume responsabilidad clínica ni operativa.
- Hardware: la dependencia de MI50 (gfx906, arquitectura ROCm legacy) y Tenstorrent Blackhole puede complicar el despliegue en infraestructuras estándar de nube.
- Co-autoría inusual: la card atribuye co-autoría a "DeepSeek-V4.1-Flash-1214" y "Google DeepMind / Gemini"; no hay evidencia verificable en la información disponible de dicha colaboración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-E8-RANS3
- Modelo base: google/cellgemma-e4b (referencia en la card; sin URL directa proporcionada)
- Estándares y normativas citados en la card (sin URL): NIST FIPS 205, ISO 5725-2, California AB 2013, California SB 942, ISO 13485, ISO 14971, ISO 27001, ISO 42001, IEC 62304, ISO/IEC 4879, ICH M15, FDA ASME V&V 40, 15 USC 9401, 21 CFR 201.57
- Repositorio de la librería bespoke-ontology-cpp17: no disponible como URL en la información proporcionada
