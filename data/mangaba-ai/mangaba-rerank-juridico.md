# mangaba-ai/Mangaba-Rerank-Juridico

## Resumen

Mangaba-Rerank-Juridico es un modelo de reranking (cross-encoder) desarrollado por Mangaba AI, afinado a partir de BAAI/bge-reranker-v2-m3, para ordenar fragmentos de legislación brasileña según su relevancia respecto a una consulta en portugués. Se emplea como segunda etapa de un pipeline de recuperación híbrida (BM25 + búsqueda densa) en los especialistas jurídicos de la propia Mangaba AI.

El modelo resuelve el problema de precisión en la recuperación de normativa: tras recuperar candidatos con un buscador híbrido, reordena los pasajes para que el artículo legal correcto quede en las primeras posiciones. Con 567.755.777 parámetros y una longitud máxima de entrada de 512 tokens configurada en el ejemplo de uso, está pensado para entornos RAG jurídicos en producción.

Su relevancia radica en el dominio específico: fue entrenado con 10.854 preguntas realistas de ocho áreas del derecho brasileño, con negativos difíciles extraídos de la propia búsqueda, lo que eleva la precisión en el top-6 del 93,5% al 99,0% de media según los datos publicados por el autor. La licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (fine-tuning de BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el ejemplo de uso del autor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de la familia XLM-RoBERTa, obtenido mediante fine-tuning de BAAI/bge-reranker-v2-m3. En un cross-encoder, la consulta y el pasaje se procesan conjuntamente y el modelo produce una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Esto lo hace adecuado como etapa de reranking sobre un conjunto acotado de candidatos.

El entrenamiento se realizó con 10.854 preguntas realistas procedentes de ocho áreas del derecho brasileño (tributario, telecomunicaciones, salud suplementaria, jurídico general con CF, CC, CPC y CDC, laboral, financiero, licitaciones y agro). Cada pregunta se acompañó del fragmento de ley correcto y de tres fragmentos similares devueltos por la propia búsqueda como negativos difíciles. Se entrenó durante 1 época en una GPU L40S en Brasil, con una duración de 19 minutos. Las preguntas de test se excluyeron del conjunto de entrenamiento.

## Capacidades

- Reranking de pasajes legales en portugués brasileño: puntúa pares (consulta, fragmento) y ordena candidatos por relevancia.
- Integración con pipelines RAG y búsqueda híbrida (BM25 + densa) como etapa de refinamiento.
- Uso mediante la librería sentence-transformers con la clase CrossEncoder.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- Especialización en legislación brasileña en ocho áreas del derecho.
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad: es un modelo de ranking.

## Casos de uso

- Asistente jurídico RAG en producción: el modelo reordena los fragmentos recuperados por un buscador híbrido y coloca el artículo de ley relevante en el top-6, con una precisión media del 99,0% según los datos del autor. Es adecuado porque el reranking sobre candidatos acotados corrige los errores de ordenación del recuperador inicial.
- Búsqueda normativa interna para despachos y departamentos legales: permite a abogados localizar el artículo aplicable a una consulta en lenguaje natural, reduciendo el tiempo de revisión manual de resultados.
- Atención al cliente regulada en banca, seguros o telecomunicaciones: los equipos de cumplimiento pueden construir respuestas fundamentadas citando la normativa exacta, usando el modelo para seleccionar el pasaje correcto antes de la generación.
- Sistemas de compliance y auditoría: verificación de que una decisión o política interna se apoya en la disposición legal pertinente, mediante la puntuación de relevancia entre consulta y corpus normativo.
- Plataformas de licitaciones públicas: recuperación de cláusulas y requisitos legales aplicables a un pliego, con el reranker priorizando los artículos que regulan la materia consultada.
- Herramientas de investigación académica o periodística sobre legislación brasileña: ordenación de fragmentos de códigos y leyes para localizar referencias concretas en corpus extensos.
- Evaluación y mejora de pipelines de recuperación existentes: el modelo puede medirse frente a un recuperador base para cuantificar la ganancia del reranking, como hace el propio autor comparando antes y después.

## Benchmarks y rendimiento

El autor publica resultados de precisión sobre 60 preguntas de test por área, fuera del conjunto de entrenamiento. La métrica indica que el artículo correcto aparece entre los 6 fragmentos finales tras el reranking y entre los 30 candidatos de la búsqueda híbrida.

| Área | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97% | 100% | 98% | 100% |
| Telecom | 93% | 97% | 98% | 98% |
| Salud suplementaria | 93% | 100% | 98% | 100% |
| Jurídico (CF, CC, CPC, CDC) | 87% | 98% | 88% | 100% |
| Laboral | 97% | 100% | 98% | 100% |
| Financiero | 93% | 98% | 97% | 100% |
| Licitaciones | 97% | 100% | 98% | 100% |
| Agro | 92% | 98% | 95% | 98% |
| Media | 93,5% | 99,0% | 96,4% | 99,6% |

Según el autor, solo el embedding afinado lleva la media de los 6 finales al 95,2%, y solo el reranker al 96,0%; la combinación de ambos alcanza el 99,0%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,3 GB de pesos, más overhead de activaciones; el tamaño del repositorio es de 2,3 GB.
- En fp16/bf16 la huella de pesos ronda 1,1-1,2 GB, aunque no se especifican cuantizaciones oficiales.
- GPU recomendadas: el autor entrenó en una NVIDIA L40S; para inferencia son adecuadas GPUs con al menos 4-8 GB de VRAM, como RTX 3060, RTX 4090, A10, L4, A100 o H100 según el volumen de peticiones.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en fp16, siempre que el lote de pares (consulta, fragmento) sea moderado.
- Opciones de despliegue: sentence-transformers (CrossEncoder), Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio. No se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. La longitud máxima de 512 tokens por par condiciona el coste por consulta cuando se reordena un conjunto de 30 candidatos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Rerank-Juridico | 567.755.777 | 512 tokens (configurado en el ejemplo) | Legislación brasileña, portugués | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | No disponible en la información | No disponible en la información | Multilingüe general | Apache-2.0 | Hugging Face |
| Otros rerankers jurídicos en portugués | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base BAAI/bge-reranker-v2-m3 es la referencia directa: Mangaba-Rerank-Juridico es un fine-tuning del mismo con especialización en derecho brasileño. No se dispone de datos comparativos frente a otros rerankers jurídicos en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: está afinado para legislación brasileña en ocho áreas del derecho; su rendimiento fuera de ese dominio o en otros países no está documentado.
- Idioma: solo portugués (pt, pt-br); no se garantiza comportamiento en castellano u otros idiomas.
- Longitud de contexto: el ejemplo de uso fija max_length=512 tokens, lo que limita el tamaño de los fragmentos legales que pueden puntuarse en una sola pasada.
- Riesgo de alucinación: como modelo de ranking no genera texto, pero una puntuación errónea puede llevar a citar normativa incorrecta si el pipeline no verifica la fuente.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el corpus de entrenamiento procede de preguntas realistas de ocho áreas, lo que puede infrarrepresentar otras ramas del derecho.
- Licencia: Apache-2.0 permite uso comercial, pero el autor declara propiedad intelectual sobre el ajuste, los pesos resultantes y la model card; conviene revisar los términos de uso en producción.
- Métricas: los resultados publicados (99,0% en top-6) provienen de 60 preguntas de test por área del propio autor; no hay validación independiente.
- Adopción limitada: 42 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio de Mangaba AI: https://mangaba.ia.br
- Sitio alternativo: https://www.mangaba.ia.br
