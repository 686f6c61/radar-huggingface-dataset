# Hazqeel/MedEnc-Arah-148M-ZeroTrain-v1

## Resumen
MedEnc-Arah-148M-ZeroTrain-v1 es un codificador denso de recuperación (dense retrieval) especializado en dominio biomédico y clínico, publicado por el autor Hazqeel bajo licencia Apache 2.0. Se construye a partir de `dmis-lab/UltraBERT-Embed-150M` y su rasgo distintivo es que no emplea retropropagación ni optimizador de gradiente en ninguna fase del entrenamiento: todas las modificaciones del backbone y los ajustes de cabeza se resuelven de forma analítica mediante la herramienta Arah v1.2.0. El resultado es un modelo de 148.379.393 parámetros (294,3 MiB) que ocupa un 2,65 M menos que su backbone original y consume el 92,6 % de los FLOPs por documento de UltraBERT a 512 tokens.

El modelo resuelve el problema de la recuperación de información biomédica (búsqueda de pasajes relevantes para consultas clínicas y científicas) sin necesidad de un ciclo de entrenamiento convencional, lo que abarata y acelera su construcción y auditoría. Hereda la configuración de atención RoPE alterna local/global de UltraBERT con una ventana teórica de 32.768 tokens, aunque la validación empírica se ha realizado hasta 2.048 tokens. Su pipeline en Hugging Face es `feature-extraction` y está pensado para integrarse en stacks de `sentence-transformers` y motores de búsqueda vectorial.

La relevancia actual del modelo reside en dos frentes: por un lado, demuestra que es posible destilar comportamiento de recuperación clínica desde modelos generadores grandes (`google/medgemma-2-E4B-it`) y desde embeddings de referencia (`Qwen3-Embedding-4B`, `MedEmbed-large-v0.1`, `MedCPT`) sin actualizar pesos del backbone; por otro, incluye recibos de procedencia auditables (CycloneDX 1.7 ML-BOM, in-toto v1, Claim Graph) que facilitan la trazabilidad en entornos regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de UltraBERT-Embed-150M) con atencion RoPE alterna local/global y cabeza `[CLS]`; modificaciones tipo MLA con blanqueado de activaciones |
| Parametros totales | 148.379.393 (294,3 MiB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens segun configuracion heredada; validado empiricamente hasta 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el quickstart usa bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo parte de `dmis-lab/UltraBERT-Embed-150M` y aplica una cadena de transformaciones analiticas: tallado de subcapas (sublayer carving), MLA con blanqueado de activaciones (activation-whitened MLA) e impresión de trayectorias en espacio nulo (null-space trajectory imprinting). Las cabezas se ajustan mediante regresión ridge multivida con ecualización SVD, un bloque residual no lineal amortiguado por LOO y un enrutador consulta-documento RLDA. La destilación final desde un juez clínico se realiza con tres pasos alternos de Gauss-Newton sobre dos mapas lineales de salida, usando el gradiente analítico de una pérdida ListNet KL. En todo el proceso no hay llamadas a `backward()` de autograd, ni pasos de SGD/Adam, ni actualizaciones de pesos del backbone.

El entrenamiento destila comportamiento de recuperación clínica desde `google/medgemma-2-E4B-it` junto con `Qwen3-Embedding-4B`, `MedEmbed-large-v0.1` y `MedCPT`. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de destilación. El modelo no requiere dependencias de runtime más allá de `torch >= 2.1` y `transformers`, y se ha verificado en subproceso aislado con los módulos `arah` y `medenc` bloqueados, lo que confirma que la inferencia es independiente del stack de construcción. Incluye certificados de procedencia en `provenance/` (CycloneDX 1.7 ML-BOM, in-toto v1, Claim Graph, auditoría de margen BF16 y resumen `ReportGuard`).

## Capacidades
- Generación de embeddings densos para recuperación de información biomédica y clínica (pipeline `feature-extraction`).
- Búsqueda semántica consulta-documento en corpus médicos y científicos (PubMedQA, TREC-COVID, SciFact, NFCorpus, CUREv1, SciDOCS).
- Soporte de consultas con prefijo instructivo (`Instruct: Given a web search query...\nQuery:`) para alinearse con el formato de entrenamiento.
- Manejo de secuencias largas: configuración heredada de 32.768 tokens, con validación empírica hasta 2.048 tokens.
- Compatibilidad con `sentence-transformers` y con `AutoModel`/`AutoTokenizer` de `transformers` mediante `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un codificador de recuperación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Motor de búsqueda clínica interna: indexar guías de práctica clínica y notas clínicas en un almacén vectorial y usar MedEnc-Arah para recuperar pasajes relevantes ante consultas de facultativos, aprovechando su especialización biomédica y su ventana de contexto validada de 2.048 tokens.
- Recuperación de evidencia científica: construir un RAG sobre PubMed o SciFact para responder preguntas de investigación; el modelo obtiene 0,7787 de nDCG@10 en SciFact y 0,7665 en TREC-COVID, lo que lo hace adecuado para tareas de evidencia factual.
- Asistente de soporte a codificación médica (ICD/SNOMED): recuperar descripciones de códigos y definiciones a partir de texto libre de informes clínicos, usando el enrutador consulta-documento RLDA para desambiguar entre términos coloquiales y terminología formal.
- Deduplicación y clustering de literatura biomédica: generar embeddings de abstracts y agrupar por similitud coseno para revisiones sistemáticas, con la ventaja de que el modelo es un 2,65 M más pequeño que su backbone y mantiene el 92,6 % de los FLOPs.
- Búsqueda en portales de pacientes: indexar FAQs y material divulgativo sanitario y ofrecer recuperación semántica en inglés, con la advertencia de que el modelo no está entrenado para diálogo multi-turno ni para generar respuestas.
- Filtrado previo en pipelines de anotación clínica: usar los embeddings como primera etapa de recuperación antes de un re-ranking con un cross-encoder o un LLM, reduciendo el coste computacional gracias a la latencia indicativa de 4,84 ms/doc a 512 tokens en RTX 3090.
- Auditoría y reproducibilidad en entornos regulados: el bundle `provenance/` (CycloneDX, in-toto, Claim Graph) permite trazar el proceso de construcción del modelo, lo que encaja en flujos de validación de software médico.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Medical-8 Pooled (n=1.794 consultas) | Macro nDCG@10 | 0,6473 |
| Medical-8 Pooled | Micro nDCG@10 | 0,6505 |
| All-9 Pooled (incl. SciDOCS) | Macro nDCG@10 | 0,6000 |
| NFCorpus Test | nDCG@10 | 0,3934 |
| SciFact Test | nDCG@10 | 0,7787 |
| PubMedQA Holdout | nDCG@10 | 0,9922 |
| TREC-COVID Test | nDCG@10 | 0,7665 |
| CUREv1 Genetics Holdout | nDCG@10 | 0,5915 |
| CUREv1 Gastroenterology (First-Look) | nDCG@10 | 0,5542 |
| CUREv1 Neurology (First-Look) | nDCG@10 | 0,4905 |
| CUREv1 Dermatology (First-Look) | nDCG@10 | 0,6113 |
| SciDOCS Test | nDCG@10 | 0,2215 |

Comparativas declaradas por el autor:
- Frente a `MedCPT`: supera en 9/9 benchmarks (8/9 certificados individualmente con e-BH FDR ≤ 0,05; pooled Medical-8 `e = 1,99e43`, All-9 `e = 8,29e75`).
- Frente a `UltraBERT-150M`: supera en pooled Medical-8 (0,6473 vs 0,6351 Macro; 0,6505 vs 0,6411 Micro; GRAPA pareado `e = 2.893,8`) y en All-9 (0,6000 vs 0,5893 Macro; `e = 248,3`). Solo SciFact certifica individualmente (0,7787 vs 0,7452; `e = 252,7`).
- En los tres holdouts clínicos first-look de CUREv1 (Neurology, Gastroenterology, Dermatology): empata o queda ligeramente por detrás (0,5520 vs 0,5542 Macro; recibo `HoldoutGuard` = fail, sin re-tuning).

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16 solo para pesos; con overhead de activaciones y tokenizador, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3090 (referencia de latencia del autor: 4,84 ms/doc a 512 tokens y 22,04 ms/doc a 2.048 tokens), RTX 4090, A100, H100; también válido en GPUs de gama media tipo RTX 3060 o T4.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; incluso es viable en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True` (soporte nativo de PyTorch SDPA), integración con `sentence-transformers`, y exportación a GGUF para llama.cpp u Ollama si se desea (no documentada en la información disponible).
- Latencia y throughput: 4,84 ms/doc a 512 tokens y 22,04 ms/doc a 2.048 tokens en RTX 3090 (cifras indicativas del autor); no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 Medical-8 (Macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedEnc-Arah-148M-ZeroTrain-v1 | 148,4 M | 32.768 (validado 2.048) | 0,6473 | Apache 2.0 | Hugging Face |
| UltraBERT-Embed-150M (base) | 151,0 M | 32.768 | 0,6351 | No disponible | Hugging Face |
| MedCPT | 219,0 M (dos encoders de ~109,5 M) | No disponible (mas corto que MedEnc-Arah) | Inferior en 9/9 segun el autor | No disponible | Hugging Face |

## Limitaciones y advertencias
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como indicativos hasta su replicación independiente.
- En los tres holdouts clínicos first-look de CUREv1 el modelo no supera a UltraBERT (0,5520 vs 0,5542 Macro) y el recibo `HoldoutGuard` falla, sin que se haya realizado re-tuning.
- Rendimiento bajo en SciDOCS (0,2215 nDCG@10) y en NFCorpus (0,3934), lo que sugiere limitaciones en dominios de literatura científica general y en recuperación de frases cortas.
- Modelo exclusivamente en inglés; no soporta consultas ni documentos en castellano.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su uso está restringido a embeddings y recuperación.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditar el código antes de desplegarlo en producción.
- Riesgo de sesgo heredado del backbone UltraBERT y de los modelos docentes (`medgemma-2-E4B-it`, `Qwen3-Embedding-4B`, `MedEmbed-large-v0.1`, `MedCPT`); no se documenta una evaluación de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero los recibos de procedencia son auto-checksumados y no están firmados, por lo que no constituyen una certificación formal de terceros.
- La ventana de 32.768 tokens es heredada de la configuración, pero solo se ha validado empíricamente hasta 2.048 tokens; no se garantiza el rendimiento más allá de esa longitud.

## Enlaces
- Hugging Face: https://huggingface.co/Hazqeel/MedEnc-Arah-148M-ZeroTrain-v1
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-Embed-150M
- Documentación de Arah v1.2.0: https://kucinglabs.com/docs
- Modelo docente MedGemma: https://huggingface.co/google/medgemma-2-E4B-it
- Modelo docente Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo docente MedEmbed-large-v0.1: https://huggingface.co/abhinand/MedEmbed-large-v0.1
- Modelo comparado MedCPT: https://huggingface.co/ncbi/MedCPT-Query-Encoder
