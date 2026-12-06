# mahiyama/sae-splade-ja-310m

## Resumen

sae-splade-ja-310m es un modelo de recuperación dispersa aprendida (learned sparse retrieval) para japonés, desarrollado por mahiyama y publicado en Hugging Face. Se construye sobre el modelo base sbintuitions/modernbert-ja-310m y sustituye el cabezal de masked language modeling (MLM) típico de SPLADE por un codificador de autoencoder disperso (SAE) preentrenado, con lo que cada dimensión de la salida ya no corresponde a un token del vocabulario sino a una de las 65.536 características aprendidas por el SAE.

El modelo resuelve el problema de la recuperación de información en japonés con un enfoque disperso que combina la eficiencia de los índices invertidos con la expresividad semántica de un transformer. Frente a SPLADE clásico, el uso de un SAE congelado durante el entrenamiento de recuperación (inspirado en SAE-SPLADE y SPLARE) permite obtener vectores interpretables por características y reducir el coste computacional manteniendo una calidad competitiva.

Es relevante ahora porque ofrece una alternativa práctica para pipelines de búsqueda en japonés con requisitos de latencia y coste bajos, y porque su enfoque de interpretabilidad por características abre la puerta a depuración y análisis de rankings. El modelo tiene 314.611.968 parámetros en safetensors (unos 365M según la model card, incluyendo el SAE), soporta entradas de hasta 8.192 tokens y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT) + SAETopKPooling (codificación Top-K del SAE y max pooling) |
| Parametros totales | 314.611.968 (safetensors); ~365M según model card (base ~315M + SAE ~50M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada (entrenado con consultas de hasta 256 tokens y documentos de hasta 1.024 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-310m, un transformer encoder de tipo ModernBERT adaptado al japonés. Sobre la representación de la última capa se aplica un SAE Top-K preentrenado que descompone los estados ocultos en 65.536 características, de las cuales solo se conservan las 16 con mayor valor por token; después se aplica un max pooling sobre todo el texto para obtener un vector disperso de 65.536 dimensiones. La similitud se calcula por producto escalar entre el vector de consulta y el de documento.

El entrenamiento para recuperación mantiene congelados los pesos del SAE, siguiendo el enfoque de SPLARE, mientras se ajusta el encoder para la tarea de ranking. Los datos de entrenamiento provienen de un conjunto amplio de datasets japoneses de recuperación y QA (auto-wiki-qa, mqa-ja, mmarco-ja, miracl-retrieval, mrtydi, quiz-works, quiz-no-mori, amagasaki-qna, kosodate-faq-pairs-ja, anlp-meeting-retrieval, JMTEB, mintaka y Wikipedia). No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo de recuperación, el ajuste se orienta a la función de ranking y no a preferencias humanas.

La innovación principal es el uso de características del SAE como dimensiones de salida en lugar de tokens del vocabulario, lo que produce vectores interpretables (cada dimensión responde a temas, expresiones o formas sintácticas) y permite aplicar límites Top-K diferenciados para consulta (40 dimensiones) y documento (400 dimensiones), reduciendo el coste de recuperación con una pérdida mínima de calidad.

## Capacidades

- Codificación de texto en vectores dispersos de 65.536 dimensiones para recuperación de información en japonés.
- Recuperación de documentos mediante producto escalar entre vectores de consulta y documento.
- Codificación diferenciada de consultas (encode_query) y documentos (encode_document) con límites Top-K ajustables (40 y 400 por defecto).
- Interpretabilidad por características: cada dimensión del SAE responde a contenidos, expresiones o formas sintácticas concretas, analizado en interpretability.md.
- Soporte de entradas largas de hasta 8.192 tokens para documentos.
- Integración con sentence-transformers mediante la clase SparseEncoder (probado con 6.2.0).
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento; es un modelo exclusivamente de extracción de características para recuperación.

## Casos de uso

- Búsqueda empresarial en japonés: indexar documentación interna, wikis o bases de conocimiento con un índice invertido sobre las dimensiones del SAE y recuperar mediante producto escalar, aprovechando el bajo número de dimensiones no nulas para reducir latencia.
- Atención al cliente automatizada: usar el modelo como recuperador en un pipeline RAG para localizar respuestas en FAQs y manuales japoneses (por ejemplo, los datasets kosodate-faq-pairs-ja o amagasaki-qna) antes de pasar el contexto a un LLM generador.
- Motor de búsqueda académica: indexar títulos y resúmenes de artículos científicos en japonés, donde el modelo alcanza nDCG@10 cercano a 99 en tareas de emparejamiento título-resumen de JMTEB.
- Recuperación en dominios gubernamentales: consultar bases de preguntas frecuentes oficiales (JaGovFaqsRetrieval) con un modelo ligero de 310M parámetros que cabe en infraestructura modesta.
- Búsqueda multilingüe dentro de corpus japoneses: aunque el modelo es monolingüe japonés, puede integrarse en pipelines donde las consultas se traduzcan al japonés antes de la recuperación.
- Análisis e interpretabilidad de rankings: inspeccionar qué características del SAE activan los documentos mejor clasificados para depurar sesgos o entender por qué un documento aparece en los primeros puestos.
- Recuperación en conversaciones y reuniones: usar el modelo sobre transcripciones o actas (dataset anlp-meeting-retrieval) para localizar fragmentos relevantes en contextos largos de hasta 8.192 tokens.

## Benchmarks y rendimiento

Resultados de nDCG@10 en las 11 tareas de recuperación de JMTEB v2 lite (JMTEB-lite(v1) en MTEB), con documentos codificados hasta 8.192 tokens y consultas sin truncar:

| Tarea | Top-k limitado (consulta 40, documento 400) | Sin límite |
|---|---:|---:|
| JaqketRetrievalLite | 79,72 | 81,63 |
| MrTyDiJaRetrievalLite | 55,66 | 57,17 |
| JaGovFaqsRetrieval | 76,49 | 76,39 |
| NLPJournalTitleAbsRetrieval.V2 | 97,58 | 97,67 |
| NLPJournalTitleIntroRetrieval.V2 | 97,48 | 97,69 |
| NLPJournalAbsIntroRetrieval.V2 | 99,25 | 99,29 |
| NLPJournalAbsArticleRetrieval.V2 | 99,66 | 99,59 |
| JaCWIRRetrieval | no disponible (tabla truncada en la información) | no disponible |

Comparativa de configuraciones de inferencia:

| Configuración | nDCG@10 medio | FLOPs | Dimensiones no nulas medias (consulta / documento) |
|---|---:|---:|---|
| Top-k limitado (40 / 400) | 75,35 | 12,1 | 40,0 / 301,1 |
| Sin límite | 75,96 | 45,1 | 92,4 / 395,5 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo no está orientado a generación sino a recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~315M parámetros, en fp16 requiere aproximadamente 0,6-0,7 GB de pesos; con overhead de activaciones para secuencias de 8.192 tokens conviene reservar 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; A100, H100 y RTX 4090 ofrecen margen amplio para lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: sentence-transformers (SparseEncoder), text-embeddings-inference, endpoints compatibles; no se menciona soporte explícito de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste de recuperación con índice invertido se estima mediante FLOPs (12,1 con Top-K limitado frente a 45,1 sin límite), lo que indica una reducción de aproximadamente 3,7 veces en el coste de scoring.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sae-splade-ja-310m | ~315M (safetensors) | 8.192 tokens | Sparse encoder con SAE | MIT | Hugging Face |
| SPLADE clásico (variantes japonesas) | no disponible | no disponible | Sparse encoder con dimensiones de vocabulario | variable | Hugging Face |
| sbintuitions/modernbert-ja-310m | ~315M | no disponible | Encoder denso (base) | no disponible | Hugging Face |
| Modelos densos de recuperación japoneses (p. ej. basados en BERT japonés) | variable | variable | Dense retrieval | variable | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos directos con alternativas en las mismas tareas de JMTEB, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Modelo monolingüe japonés: no está diseñado para consultas o documentos en otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Los vectores de salida no son legibles como listas de palabras; las dimensiones corresponden a características del SAE, lo que complica la depuración manual frente a SPLADE clásico.
- El límite Top-K por defecto (40 consulta / 400 documento) reduce la calidad media de nDCG@10 de 75,96 a 75,35; si la precisión es prioritaria, debe desactivarse y asumir mayor coste.
- Riesgo de sesgos presente en los datos de entrenamiento (Wikipedia, QA y corpus japoneses), no cuantificado en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un recuperador, pero puede devolver documentos irrelevantes con puntuaciones altas en dominios alejados de los datos de entrenamiento.
- Aunque la licencia es MIT, conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo en productos comerciales.
- El rendimiento en tareas fuera de JMTEB (por ejemplo, dominios muy técnicos o jerga) no está validado en la información disponible.
- La model card está parcialmente truncada en la información proporcionada; algunas métricas de tareas adicionales no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/sae-splade-ja-310m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- README en japonés: https://huggingface.co/mahiyama/sae-splade-ja-310m/blob/main/README_ja.md
- Análisis de interpretabilidad: https://huggingface.co/mahiyama/sae-splade-ja-310m/blob/main/interpretability.md
- Paper SAE-SPLADE (Zong et al., 2026): https://arxiv.org/abs/2604.21511
- Paper SPLARE (Formal et al., 2026): https://arxiv.org/abs/2603.13277
- Paper ModernBERT: https://arxiv.org/abs/2406.04093
- Paper SPLADE original: https://arxiv.org/abs/2004.05665
- Dataset JMTEB: https://huggingface.co/datasets/sbintuitions/JMTEB
