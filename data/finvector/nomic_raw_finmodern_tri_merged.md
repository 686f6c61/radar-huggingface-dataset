# finvector/nomic_raw_finmodern_tri_merged

## Resumen

`finvector/nomic_raw_finmodern_tri_merged` es un modelo de embeddings de frases (sentence-transformers) desarrollado por finvector, obtenido mediante ajuste fino del modelo base `nomic-ai/nomic-embed-text-v1.5`. Su propósito es la similitud semántica y la extracción de características vectoriales (feature extraction) de textos, con un enfoque declarado en el dominio financiero, a juzgar por los ejemplos de la model card (fragmentos de informes anuales, notas contables y memorias de resultados). Con 136,7 millones de parámetros, se sitúa en la gama de modelos de embeddings ligeros, adecuados para despliegues de bajo coste.

El modelo se ha entrenado con la pérdida `CachedMultipleNegativesRankingLoss` sobre un conjunto de datos de 11.687 ejemplos en formato de tripletas (ancla, positivo, negativo), lo que lo orienta a tareas de recuperación y comparación semántica. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y su compatibilidad con `text-embeddings-inference` y endpoints facilita la integración en infraestructuras de búsqueda vectorial.

Su relevancia actual radica en la especialización: frente a embeddings genéricos, este ajuste busca mejorar la discriminación entre fragmentos financieros con solapamiento léxico pero distinto significado contable. No obstante, el modelo es de reciente publicación y cuenta con un ecosistema muy reducido (99 descargas, 0 likes), por lo que su validación independiente es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nomic_bert (transformer encoder, base de nomic-embed-text-v1.5) |
| Parametros totales | 136.731.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite 8192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `nomic-ai/nomic-embed-text-v1.5`, un encoder transformer de tipo BERT con 136,7 millones de parámetros, diseñado originalmente para generar embeddings de frases y documentos. Sobre esta base, finvector ha aplicado un ajuste fino supervisado con la pérdida `CachedMultipleNegativesRankingLoss`, una variante de contrastive learning que utiliza múltiples negativos en caché para mejorar la separación entre pares positivos y negativos sin requerir un batch excesivamente grande.

El conjunto de entrenamiento consta de 11.687 ejemplos en formato de tripletas, presumiblemente extraídos de documentos financieros (informes anuales, notas al pie, memorias de resultados), aunque la model card no detalla la composición exacta ni el número de tokens de entrenamiento. No se menciona el uso de RLHF, DPO ni decodificación especulativa, lo cual es coherente con un modelo de embeddings y no generativo. La innovación principal es la especialización en el dominio financiero mediante un ajuste fino ligero sobre un modelo base ya competitivo en recuperación semántica.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Extracción de características vectoriales (feature extraction) para pipelines de búsqueda vectorial.
- Comparación de fragmentos textuales con solapamiento léxico pero distinto significado, especialmente en dominio financiero.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y multi-step reasoning: no disponible (no es un modelo generativo).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: ajuste específico para textos financieros (informes anuales, contabilidad, notas de resultados).

## Casos de uso

- Búsqueda semántica en informes financieros: el modelo puede indexar fragmentos de memorias anuales y notas contables, permitiendo recuperar pasajes relevantes por significado y no solo por coincidencia de palabras clave, gracias a su ajuste sobre tripletas del dominio.
- Deduplicación de documentos financieros: comparar embeddings de fragmentos de informes para detectar secciones repetidas o versiones casi idénticas de notas al pie y estados contables.
- Clasificación de riesgos y contingencias: agrupar pasajes que describen litigios, contingencias fiscales o reestructuraciones societarias mediante similitud vectorial, facilitando el etiquetado automático.
- Sistemas de preguntas y respuestas sobre documentación corporativa: usar el modelo como retriever en un pipeline RAG, donde el generador consume los fragmentos más similares a la consulta del analista.
- Monitorización de cambios regulatorios: comparar embeddings de textos normativos o de notas sobre reformas fiscales para detectar similitudes y divergencias entre ejercicios.
- Enriquecimiento de bases de datos de clientes: generar embeddings de descripciones de empresas o productos para búsquedas por similitud en CRM y herramientas de ventas.
- Filtrado de ruido en corpus financieros: descartar fragmentos irrelevantes (encabezados, avisos legales) comparando su embedding con el de un conjunto de referencia de pasajes útiles.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Triplet | triplet eval | Cosine Accuracy | 0,9932 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible. El valor de 0,9932 corresponde a una evaluación interna de tripletas declarada por el autor y no verificada de forma independiente (`verified: false`), por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 136,7 millones de parámetros, en FP32 requiere aproximadamente 0,55 GB solo para pesos; en FP16 unos 0,27 GB. Con overhead de activaciones y batch, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para cargas de alto throughput se recomiendan A100, H100 o L4.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: sentence-transformers (nativo), Text Embeddings Inference (TEI), vLLM con soporte de embeddings, Ollama (si se convierte a GGUF), y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| finvector/nomic_raw_finmodern_tri_merged | 136,7 M | no disponible | Apache 2.0 | Hugging Face | Ajuste financiero sobre nomic-embed-text-v1.5 |
| nomic-ai/nomic-embed-text-v1.5 | 136,7 M | 8192 tokens (segun modelo base) | Apache 2.0 | Hugging Face | Modelo base, propósito general |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | MIT | Hugging Face | Embedding ligero de propósito general |
| intfloat/e5-small-v2 | 33 M | 512 tokens | MIT | Hugging Face | Embedding ligero de propósito general |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parámetros, contexto declarado del modelo base, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre textos financieros en inglés, puede heredar sesgos de ese corpus (por ejemplo, terminología corporativa estadounidense).
- Riesgo de alucinación: no aplica directamente al no ser un modelo generativo, pero los embeddings pueden producir similitudes engañosas en textos con solapamiento léxico alto y significado distinto.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés; no se confirma la longitud de contexto efectiva tras el ajuste fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: el modelo tiene muy poca tracción (99 descargas, 0 likes) y una única métrica declarada por el autor, no verificada; se recomienda validación propia antes de desplegarlo en sistemas críticos. El conjunto de entrenamiento es pequeño (11.687 ejemplos), lo que puede limitar la generalización fuera del dominio financiero estadounidense.
- El resultado de 0,9932 en cosine accuracy sobre tripletas internas no es comparable con benchmarks estándar como MTEB y no debe usarse como indicador absoluto de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/nomic_raw_finmodern_tri_merged
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arxiv:2101.06983): https://arxiv.org/abs/2101.06983
