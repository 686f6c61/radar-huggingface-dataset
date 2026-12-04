# enricollen/setaccio-reranker-base

## Resumen

Setaccio-reranker-base es un modelo de reranking (cross-encoder) monolingue para italiano, desarrollado por enricollen. Su funcion es reordenar los candidatos devueltos por un recuperador de primera etapa (BM25, embeddings densos o una fusion de ambos) en pipelines de busqueda y de generacion aumentada por recuperacion (RAG). El nombre "Setaccio" significa "criba" en italiano y resume su proposito: filtrar y ordenar pasajes candidatos por relevancia respecto a una consulta.

El modelo se construye sobre Italian-ModernBERT-base (135,5 millones de parametros) y se entrena exclusivamente con Nostrano, un conjunto de datos de recuperacion en italiano generado a partir de textos escritos originalmente en ese idioma (Wikipedia y legislacion nacional de Normattiva), no traducidos del ingles. Incorpora destilacion listwise a partir de un profesor de 8B (Nemotron-3.5-Rerank-8B), aprendiendo el orden completo de cada consulta sobre el pasaje positivo y 10 negativos duros.

Su relevancia actual reside en la relacion tamano-rendimiento: con 135M parametros iguala al mejor reranker multilingue de hasta unos 300M en benchmarks publicos en italiano y es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU. Destaca especialmente en texto legal y en preguntas de razonamiento, aunque no es estado del arte global frente a modelos 4-13 veces mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, clasificacion de pares consulta-pasaje) |
| Parametros totales | 135.499.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado y evaluado con truncamiento a 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se documenta uso en bf16 y float32) |
| Idiomas soportados | italiano (monolingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Setaccio es un cross-encoder basado en ModernBERT: recibe un par (consulta, pasaje) y produce una puntuacion de relevancia mediante una cabeza de clasificacion de secuencias. El modelo base, Italian-ModernBERT-base, aporta una arquitectura transformer moderna adaptada al italiano con capacidad nativa de 8.192 tokens, aunque el entrenamiento y la evaluacion de Setaccio se realizaron con pares truncados a 512 tokens.

El entrenamiento usa exclusivamente el dataset Nostrano, compuesto por textos originalmente en italiano (Wikipedia y legislacion de Normattiva). La innovacion principal es la destilacion listwise: el modelo aprende el ordenamiento completo que produce el profesor Nemotron-3.5-Rerank-8B sobre el pasaje positivo de cada consulta y 10 negativos duros, en lugar de una simple clasificacion binaria. No se menciona en la informacion disponible el uso de RLHF o DPO. La model card indica que en GPU bf16 ofrece la misma calidad que float32 (diferencia media de nDCG@10 de 0,001) y es aproximadamente 2,5 veces mas rapido.

## Capacidades

- Reranking de pasajes para busqueda y RAG: reordena candidatos de un recuperador de primera etapa (BM25, denso o fusion RRF).
- Puntuacion de relevancia consulta-pasaje mediante cross-encoder, con salida de logits o sigmoide segun la libreria.
- Buen rendimiento en texto legal italiano (legislacion de la UE y nacional).
- Buen rendimiento en preguntas de razonamiento sobre fuentes italianas.
- Entrada sin prefijo ni instruccion: pares (consulta, pasaje) directos.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al italiano.

## Casos de uso

- RAG sobre normativa italiana: el modelo reordena fragmentos legislativos recuperados por BM25 o embeddings, mejorando la precision de las respuestas generadas; su entrenamiento con legislacion de Normattiva lo hace especialmente adecuado para este dominio.
- Busqueda documental en Wikipedia italiana: reordena los candidatos de un recuperador denso para consultas generales, con un rendimiento competitivo en NanoBEIR-it.
- Asistencia legal practica: para preguntas del tipo "mi casero hizo X, que norma aplica", el modelo ordena los pasajes relevantes de casos practicos (evaluado en JuriFindIT).
- Filtrado de candidatos en pipelines de atencion al cliente: dado un corpus de FAQs o documentacion en italiano, reordena las respuestas candidatas antes de pasarlas al generador.
- Recuperacion sobre documentos largos: con truncamiento a 512 tokens, adecuado para pasajes de hasta unas 400 palabras en tareas de MLDR-it.
- Despliegue en CPU para entornos con recursos limitados: al ser 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU, sirve para servicios de busqueda de bajo coste en italiano.
- Segunda etapa en motores de busqueda empresarial: fusiona resultados de BM25 y bge-m3 con RRF y reordena los 50 mejores candidatos por consulta.

## Benchmarks y rendimiento

Resultados de la model card (nDCG@10 con relevancia binaria, mismos 50 candidatos por consulta, truncamiento a 512 tokens, bf16):

| Modelo | Parametros | NanoBEIR-it | NanoMuPLeR-it | JuriFindIT | MLDR-it | Media publica | Test A | Test B |
|---|---|---|---|---|---|---|---|---|
| Primera etapa (BM25 + bge-m3) | - | 0,565 | 0,893 | 0,564 | 0,619 | 0,660 | 0,933 | 0,692 |
| Nemotron-3.5-Rerank-1B | 1,6B | 0,651 | 0,983 | 0,712 | 0,584 | 0,733 | 0,980 | 0,914 |
| llama-nemotron-rerank-1b-v2 | 1,2B | 0,637 | 0,977 | 0,710 | 0,570 | 0,723 | 0,970 | 0,870 |
| zerank-1-small | 1,7B | 0,621 | 0,954 | 0,725 | 0,569 | 0,717 | 0,978 | 0,871 |
| bge-reranker-v2-m3 | 568M | 0,636 | 0,958 | 0,661 | 0,593 | 0,712 | 0,980 | 0,826 |
| bge-reranker-v2-m3-italian | 568M | 0,636 | 0,965 | 0,656 | 0,590 | 0,712 | 0,981 | 0,837 |
| jina-reranker-v3 | 597M | 0,625 | 0,939 | 0,680 | 0,581 | 0,706 | 0,978 | 0,864 |
| mxbai-rerank-large-v2 | 1,5B | 0,628 | 0,952 | 0,683 | 0,534 | 0,699 | 0,930 | no disponible |

Los resultados de Setaccio-reranker-base no aparecen completos en la informacion disponible: la tabla se corta antes de su fila. La model card afirma que con 135M parametros iguala al mejor reranker multilingue de hasta unos 300M en benchmarks publicos italianos, que en NanoMuPLeR-it esta a la par de la mayoria de rerankers de 0,6-1,7B (solo Nemotron-3.5-Rerank-1B es significativamente mejor) y que en su test de razonamiento empata con el mejor modelo evaluado. No se deben inferir cifras concretas no publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bf16 para los pesos (135M parametros); en float32, unos 0,55 GB. Con overhead de activaciones y lotes pequenos, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. El modelo es apto para CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers (CrossEncoder), transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag text-embeddings-inference y endpoints_compatible).
- Latencia y throughput: la model card indica que es 2,3 veces mas rapido que bge-reranker-v2-m3 en CPU; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media publica (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Setaccio-reranker-base | 135M | 8.192 (entrenado a 512) | no disponible en la informacion | apache-2.0 | Hugging Face |
| bge-reranker-v2-m3 | 568M | no disponible | 0,712 | no disponible | Hugging Face |
| jina-reranker-v3 | 597M | no disponible | 0,706 | no disponible | Hugging Face |
| Nemotron-3.5-Rerank-1B | 1,6B | no disponible | 0,733 | no disponible | Hugging Face |

Setaccio ofrece una media publica no publicada en el fragmento disponible, pero la model card lo situa a la par del mejor reranker de hasta 300M y por debajo de los modelos de 0,6-1,7B en la media publica. Su ventaja frente a bge-reranker-v2-m3 y jina-reranker-v3 es el tamano (4 veces menor) y la velocidad en CPU, con un rendimiento declarado equivalente en el rango de hasta 300M.

## Limitaciones y advertencias

- No es estado del arte global: rerankers 4-13 veces mayores siguen por delante, especialmente en benchmarks de dominio general (NanoBEIR-it) y en JuriFindIT.
- Monolingue: solo italiano; no apto para consultas o pasajes en otros idiomas.
- Contexto efectivo limitado: entrenado y evaluado con truncamiento a 512 tokens; aunque el modelo base acepta 8.192, las entradas mas largas no estan probadas.
- Puntuaciones no calibradas: no son probabilidades; no usar un umbral fijo entre consultas sin validarlo sobre los propios datos.
- Riesgo de alucinacion: como reranker no genera texto, pero puede ordenar mal pasajes ambiguos; su calidad depende de los candidatos de la primera etapa.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento con Wikipedia y legislacion puede infrarepresentar dominios coloquiales o regionales.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Italian-ModernBERT-base.
- Sin datos de benchmarks completos publicados para este modelo en la informacion disponible; las afirmaciones de rendimiento provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enricollen/setaccio-reranker-base
- Dataset Nostrano: https://huggingface.co/datasets/enricollen/nostrano
- Modelo base Italian-ModernBERT-base: https://huggingface.co/DeepMount00/Italian-ModernBERT-base
- Profesor Nemotron-3.5-Rerank-8B: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Recuperador denso bge-m3: https://huggingface.co/BAAI/bge-m3
