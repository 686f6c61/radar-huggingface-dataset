# mahiyama/Sazanami-AGC-310m

## Resumen

Sazanami-AGC-310m es un modelo de recuperación de información (retrieval) en japonés desarrollado por el usuario mahiyama, entrenado a partir de `sbintuitions/modernbert-ja-310m`. Su particularidad es que combina recuperación por late interaction (estilo ColBERT) con compresión de índice basada en atención: cada documento se representa con un máximo de 32 vectores de 128 dimensiones, mientras que la consulta conserva una representación a nivel de token. La similitud se calcula mediante MaxSim, igual que en ColBERT.

El problema que aborda es el coste de almacenamiento y de cómputo de los índices multi-vector. Frente a Sazanami-ColBERT-310m, que conserva un vector por cada token del documento, este modelo reduce el volumen de vectores almacenados en aproximadamente 1/23 y el tiempo de cálculo de similitud en aproximadamente 1/11. El precio a pagar es una pérdida de precisión en escenarios de búsqueda de documentos largos entre muchos candidatos, según indica el propio autor.

El modelo tiene unos 314,6 millones de parámetros, una dimensión de vector de 128, licencia MIT y está pensado exclusivamente para japonés. Se integra con sentence-transformers 6.0.0 o superior a través de `MultiVectorEncoder` y es compatible con text-embeddings-inference y endpoints. Es relevante para quienes despliegan búsqueda semántica en japonés a escala y necesitan equilibrar calidad y coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT) con agregación, proyección lineal a nivel de token (768 → 128, sin bias) y normalización L2 |
| Parametros totales | 314.611.968 (aprox. 315M; 24.576 para tokens de estimación de importancia, 98.304 en la capa de proyección) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra explícita; longitud de entrada recomendada: 256 tokens para consultas, 1.024 tokens para documentos más 32 tokens de estimación de importancia |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-310m`, un transformer encoder de la familia ModernBERT adaptado al japonés, y le añade una cabeza de proyección lineal de 768 a 128 dimensiones sin bias, seguida de normalización L2. La consulta se codifica a nivel de token (un vector por token no de padding), mientras que el documento se comprime a un máximo de 32 vectores. La puntuación se obtiene con MaxSim: para cada token de la consulta se toma la similitud máxima con cualquier vector del documento y se suman esos máximos.

La compresión se basa en AGC (Attention-Guided Compression), método descrito en el artículo "Multi-Vector Index Compression in Any Modality" (arXiv:2602.21202). Se anteponen 32 tokens dedicados de estimación de importancia al documento; en la última capa se leen los pesos de atención que esos tokens dirigen a cada token del texto principal y se promedian para obtener la importancia por token. Los 32 tokens más importantes se eligen como centros de clúster, el resto se asigna al centro más cercano y se agrega mediante media ponderada por importancia. Después se aplica proyección y normalización L2. El entrenamiento se realizó con precisión mixta bf16 sobre un conjunto de datasets japoneses de recuperación y QA (auto-wiki-qa, mqa-ja, mmarco-ja, miracl-retrieval, mrtydi, amagasaki-qna, quiz-works, quiz-no-mori, anlp-meeting-retrieval y kosodate-faq-pairs-ja). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Recuperación de información en japonés mediante late interaction multi-vector con scoring MaxSim.
- Codificación de consultas a nivel de token y de documentos comprimidos a un máximo de 32 vectores de 128 dimensiones.
- Compresión de índice guiada por atención (AGC) con 32 tokens de estimación de importancia entrenables.
- Extracción de features (pipeline `feature-extraction`) para pipelines de búsqueda y ranking.
- Integración con sentence-transformers 6.0.0 o superior mediante `MultiVectorEncoder`.
- Compatibilidad con text-embeddings-inference y endpoints.
- Prefijos específicos: `検索クエリ: ` para consultas y 32 tokens de estimación de importancia más `検索文書: ` para documentos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de representación para retrieval.

## Casos de uso

- Búsqueda semántica en corpus japoneses de tamaño medio con restricciones de almacenamiento: al limitar cada documento a 32 vectores de 128 dimensiones, el índice ocupa aproximadamente 1/23 del de un ColBERT completo, lo que permite desplegar búsqueda multi-vector en infraestructura modesta.
- Preguntas y respuestas sobre documentación interna (FAQ, manuales): el modelo está entrenado con datasets de QA y FAQ japoneses (kosodate-faq-pairs-ja, amagasaki-qna) y admite consultas de hasta 256 tokens, adecuado para preguntas de usuario reales.
- Recuperación en dominios administrativos y gubernamentales: el uso de JaGovFaqs-22k en la validación de la compresión sugiere buen comportamiento en corpus de FAQs públicas japonesas.
- Ranking de segunda fase en pipelines de búsqueda: la consulta se codifica a nivel de token y el scoring MaxSim permite reordenar candidatos recuperados por un retriever léxico o denso de primera fase con mayor fidelidad que un modelo de vector único.
- Búsqueda sobre transcripciones de reuniones: el dataset anlp-meeting-retrieval indica entrenamiento orientado a este tipo de contenido, útil para asistentes de actas y recuperación de decisiones.
- Despliegue en producción con text-embeddings-inference: la compatibilidad declarada con TEI y endpoints facilita el servicio como API de embeddings multi-vector.
- Sistemas de recuperación con latencia ajustada: el autor estima un tiempo de cálculo de similitud de aproximadamente 1/11 respecto a Sazanami-ColBERT-310m, lo que favorece escenarios interactivos donde el coste de scoring importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones relativas frente a Sazanami-ColBERT-310m: aproximadamente 1/23 del volumen de vectores almacenados, aproximadamente 1/11 del tiempo de cálculo de similitud y una caída de precisión mínima en tareas de documentos cortos, con degradación en la búsqueda de documentos largos entre muchos candidatos. También indica un promedio de 30,31 vectores por documento en JaGovFaqs-22k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 314,6M de parámetros, en fp16 el modelo ocupa aproximadamente 0,63 GB de pesos; en fp32, aproximadamente 1,26 GB. El repo completo pesa 1,3 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM libre debería poder ejecutar la inferencia en fp16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU consumer modernas, dado el tamaño del modelo.
- Opciones de despliegue: sentence-transformers 6.0.0 o superior con `MultiVectorEncoder`, text-embeddings-inference (declarado compatible) y endpoints. No se mencionan vLLM, llama.cpp ni Ollama, que no son adecuados para un encoder de retrieval multi-vector.
- Latencia y throughput estimados: no disponibles. Solo se conoce la comparación relativa de tiempo de similitud (aproximadamente 1/11 frente a Sazanami-ColBERT-310m).

## Comparativa con modelos similares

| Modelo | Vectores por documento | Dimension | Contexto recomendado | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| Sazanami-AGC-310m | Hasta 32 | 128 | 256 / 1.024 tokens | MIT | Reducir almacenamiento |
| Sazanami-ColBERT-310m | Igual al número de tokens no padding | No disponible | No disponible | No disponible en la información | Máxima precisión en documentos largos entre muchos candidatos |
| Sazanami-MetaEmbed-310m | Hasta 64 (reducible) | No disponible | No disponible | No disponible en la información | Cálculo de similitud más rápido |
| Sazanami-Embed-310m | 1 (768 dimensiones) | 768 | No disponible | No disponible en la información | Vector único, mínimo almacenamiento y coste |

Los cuatro modelos se entrenaron desde `sbintuitions/modernbert-ja-310m` sobre los mismos datos; la diferencia es el número de vectores por documento. No se dispone de benchmarks numéricos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión en la búsqueda de documentos largos entre muchos candidatos, según reconoce el autor; la idoneidad depende claramente del caso de uso.
- Modelo exclusivamente japonés: no soporta otros idiomas.
- Requiere sentence-transformers 6.0.0 o superior y la clase `MultiVectorEncoder`; no es un modelo de generación y no debe usarse para tareas de texto generativo.
- Es necesario respetar los prefijos de consulta y documento y el formato de 32 tokens de estimación de importancia; un uso incorrecto degrada la calidad.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica generación), pero al tratarse de un modelo entrenado con datasets japoneses puede heredar sesgos de esas fuentes.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento y del modelo base `sbintuitions/modernbert-ja-310m` antes de un despliegue en producción.
- No se dispone de información sobre cuantización ni sobre rendimiento medido en benchmarks estándar (MMLU, HumanEval, etc.), que no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/Sazanami-AGC-310m
- README en japonés: https://huggingface.co/mahiyama/Sazanami-AGC-310m/blob/main/README_ja.md
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Sazanami-ColBERT-310m: https://huggingface.co/mahiyama/Sazanami-ColBERT-310m
- Sazanami-MetaEmbed-310m: https://huggingface.co/mahiyama/Sazanami-MetaEmbed-310m
- Sazanami-Embed-310m: https://huggingface.co/mahiyama/Sazanami-Embed-310m
- Paper ColBERT (Khattab y Zaharia, 2020): https://arxiv.org/abs/2004.12832
- Paper ColBERTv2 (Santhanam et al., 2022): https://arxiv.org/abs/2112.01488
- Paper AGC (Multi-Vector Index Compression in Any Modality): https://arxiv.org/html/2602.21202
- Documentación de MultiVectorEncoder: https://sbert.net/docs/package_reference/multi_vector_encoder/model.html
