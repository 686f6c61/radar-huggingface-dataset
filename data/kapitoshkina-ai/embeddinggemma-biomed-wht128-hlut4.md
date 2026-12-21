# kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4

## Resumen
EmbeddingGemma-Biomed-WHT128-HLUT4 es una variante cuantizada a 4 bits del modelo de embeddings biomédicos google/embeddinggemma-biomed, publicada por el usuario kapitoshkina-ai. El modelo base es un encoder de la familia EmbeddingGemma orientado a extracción de características (feature-extraction) para texto biomédico, con soporte declarado de multimodalidad (visión) y datos de genómica de célula única (single-cell / transcriptómica), ventana de contexto de 8192 tokens y embeddings Matryoshka (dimensiones truncables).

La variante aplica una cuantización específica denominada WHT128-HLUT4: transformada de Walsh-Hadamard de 128 puntos con signos Rademacher, cuantización escalar tipo Lloyd-Max con tablas de búsqueda de 4 bits (HLUT4), acumulador en FP32 y sin activaciones en FP16. Se distribuye con un runtime propio en C++17 (librería bespoke-ontology-cpp17) orientado a inferencia determinista, builds reproducibles, ejecución air-gapped y cumplimiento de marcos regulatorios sanitarios (ISO 13485, IEC 62304, ISO/IEC 42001, NIST FIPS 205).

Es relevante porque propone un enfoque poco habitual: cuantización extrema con garantías de estabilidad numérica y trazabilidad regulatoria para embeddings clínicos, con despliegue en hardware heterogéneo (Tenstorrent Blackhole, AMD MI50 gfx906, TPU v6e, NVIDIA Blackwell). El repositorio ocupa 1,1 GB y registra 48 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia EmbeddingGemma) con cuantización WHT128-HLUT4; detalles de capas no disponibles |
| Parametros totales | No disponible (la model card menciona "440M Active" en el título, sin desglose de totales) |
| Parametros activos | No disponible (no se declara explícitamente como MoE) |
| Longitud de contexto | 8192 tokens (según etiqueta 8192-context) |
| Tipos de cuantizacion | 4 bits con WHT128 + HLUT4 (Lloyd-Max), referencia a HLUT6 y Q8 en etiquetas; acumulador FP32; sin activaciones FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (licencia "other" de Google) |
| Formato de pesos | No disponible explícitamente; runtime C++17 propio (bespoke-ontology-cpp17); repo de 1,1 GB |

## Arquitectura y entrenamiento
El modelo es una cuantización del checkpoint google/embeddinggemma-biomed (relación declarada: quantized). La técnica de compresión combina una transformada ortogonal de Walsh-Hadamard de 128 puntos con vectores de signo Rademacher (WHT128), seguida de cuantización escalar con niveles Lloyd-Max y tablas de búsqueda de 4 bits (HLUT4). La model card declara acumulación en FP32, capa L1 en BF16 y ausencia de activaciones FP16, lo que apunta a un diseño orientado a estabilidad numérica hacia atrás (backward stability) y reproducibilidad bit a bit.

El entrenamiento del modelo base no se detalla en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO. La model card describe procesos de auditoría y remediación (6-Gate Kolmogorov-Dumitrescu, auditoría de 225.113 células y 1.180 millones de tokens) y métricas de metrología matricial (Cholesky-LDLQ, rango SVD de Mirsky, Cramér-Kolmogorov), pero no especifica el procedimiento de entrenamiento del encoder subyacente. El runtime se presenta como binario C++17 con RELRO completo, PIE, sin Python, con SBOM CycloneDX 1.5 y firmas hash sin estado NIST FIPS 205 (SLH-DSA-SHA2-256s).

## Capacidades
- Extracción de embeddings de texto biomédico (pipeline feature-extraction).
- Embeddings Matryoshka: dimensiones truncables para ajustar coste y precisión.
- Ventana de contexto de 8192 tokens.
- Multimodalidad declarada con soporte de visión (etiquetas multimodal y vision).
- Representación de datos de célula única y transcriptómica (etiquetas single-cell-genomics, transcriptomics).
- Inferencia determinista y builds reproducibles (deterministic-inference, reproducible-builds).
- Ejecución air-gapped con cero egress de red y cero PII (zero-egress, zero-pii).
- No se declara soporte de tool calling, function calling ni agentes multi-paso.
- No se declara modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso
- Búsqueda semántica en literatura clínica: indexar resúmenes y artículos biomédicos en inglés con embeddings de 8192 tokens de contexto y recuperar pasajes por similitud coseno en un sistema RAG interno.
- Deduplicación y agrupación de registros de pacientes seudonimizados: generar embeddings de notas clínicas para detectar duplicados y agrupar cohortes sin salida de datos de la infraestructura (zero-egress).
- Análisis de transcriptómica de célula única: representar perfiles de expresión y agrupar tipos celulares mediante embeddings Matryoshka truncados a dimensiones menores para reducir memoria.
- Sistemas de soporte a la decisión clínica en entorno regulado: desplegar el runtime C++17 en infraestructura air-gapped con trazabilidad IEC 62304 e ISO 13485 para clasificación de documentos.
- Recuperación multimodal en informes: combinar texto y hallazgos de imagen (visión) para búsqueda cruzada en archivos radiológicos y notas asociadas.
- Pipelines de metrología y validación: usar la inferencia determinista y las firmas NIST FIPS 205 para verificar reproducibilidad de resultados en auditorías regulatorias.
- Indexación de historiales a gran escala en hardware heterogéneo: ejecutar en Tenstorrent Blackhole, AMD MI50 o TPU v6e según disponibilidad, manteniendo paridad numérica en FP32.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona auditorías internas (225.113 células, 1.180 millones de tokens, 6 puertas de remediación Kolmogorov-Dumitrescu) y dossiers de re-adjudicación, pero no incluye métricas estándar como MMLU, MTEB o recuperación@k con valores numéricos comparables.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Un backbone de ~440M parámetros en 4 bits requiere del orden de 0,25-0,3 GB para pesos, más overhead de activaciones y tablas HLUT; el repo completo ocupa 1,1 GB.
- GPU recomendadas: la model card cita explícitamente AMD MI50 (gfx906, ROCm), NVIDIA Blackwell (sm120/sm121a, CUDA 13.0, DGX Spark GB10), Google Cloud TPU v6e (Trillium, v6e-1/v6e-8) y TPU v5e-1, además de Colab con JAX/Pallas.
- Aceleradores específicos: Tenstorrent Blackhole P150A con tt-metalium y 3 nodos en anillo FABRIC_1D_RING (4,8 Tbps, K=3, num_links=4), con pesos en L1 SRAM on-die (0 B en GDDR6).
- CPU: AVX2 soportado; binario C++17 bare-metal sin Python.
- Consumer GPU: no se confirma compatibilidad con GPUs de consumo; el runtime declara soporte ROCm gfx906 y CUDA sm120/sm121a.
- Opciones de despliegue: runtime propio bespoke-ontology-cpp17; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EmbeddingGemma-Biomed-WHT128-HLUT4 | ~440M activos (total no disponible) | 8192 | health-ai-developer-foundations | Hugging Face (48 descargas) |
| google/embeddinggemma-biomed | No disponible en la información | No disponible en la información | health-ai-developer-foundations | Hugging Face (modelo base) |
| EmbeddingGemma (familia Google) | No disponible en la información | No disponible en la información | Gemma terms | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia y disponibilidad.

## Limitaciones y advertencias
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La cuantización a 4 bits con HLUT4 puede degradar la precisión de los embeddings frente al modelo base; no se publican métricas de degradación.
- No hay benchmarks públicos que permitan validar las afirmaciones de paridad FP32 o de estabilidad numérica.
- La licencia health-ai-developer-foundations impone términos específicos de Google para uso sanitario; es necesario revisar el enlace de licencia antes de uso comercial.
- La model card contiene numerosas afirmaciones regulatorias y de auditoría (ISO, FDA, NIST) sin verificación independiente en la información disponible; deben tratarse como declaraciones del autor.
- El runtime bespoke-ontology-cpp17 es una librería no estándar; la integración con ecosistemas habituales (transformers, sentence-transformers) no está documentada.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la calibración de similitudes tras la cuantización.
- El repositorio es reciente (creado en diciembre de 2026 según metadatos) y con muy pocas descargas, lo que limita la evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Auditoría v1.0.2: iso-audit-pack/V102_TP3_RING_ISO_AUDIT_REPORT.md (ruta relativa en el repo)
- Dossier de cierre ronda 2: docs/embeddinggemma_biomed_edition_a1_round2_closure_and_readjudication_dossier.pdf
- Dossier de revisión adversarial: docs/embeddinggemma_biomed_edition_a1_csw_adversarial_peer_review_dossier.pdf
- Monografía de estudio: docs/embeddinggemma_biomed_kolmogorov_matryoshka_study_monograph.pdf
