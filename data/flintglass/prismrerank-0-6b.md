# flintglass/PrismRerank-0.6B

## Resumen

PrismRerank-0.6B es un modelo de reranking (text-ranking) desarrollado por flintglass, construido a partir de Qwen/Qwen3-Reranker-0.6B mediante destilación de conocimiento desde un modelo maestro 6,7 veces mayor, Qwen/Qwen3-Reranker-4B. Su funcion es puntuar pares consulta-documento para reordenar los resultados de un sistema de recuperacion (retrieval), un paso critico en pipelines RAG (Retrieval-Augmented Generation) donde la busqueda vectorial inicial devuelve candidatos que deben refinarse por relevancia real.

El modelo es un transformer causal de 595,7 millones de parametros con una ventana de contexto de 32K tokens, disenado para manejar documentos largos y escenarios multilingues (mas de 100 idiomas segun el autor). Su propuesta diferencial es que se entrena exclusivamente con fuentes permisivas, sin MS MARCO ni datos con licencias restrictivas, lo que lo hace comercialmente seguro bajo licencia Apache-2.0.

Su relevancia actual radica en que iguala o supera al modelo base del que deriva en los siete benchmarks zero-shot evaluados, y en promedio supera ligeramente al maestro de 4B (69,24% frente a 69,15% NDCG@10), manteniendo un tamano reducido que permite despliegue economico en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3), puntuacion yes/no por log-odds |
| Parametros totales | 595.776.512 (aproximadamente 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (evaluado con max_length=4096) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (en repo GGUF separado) |
| Idiomas soportados | Ingles y multilingue (mas de 100 idiomas segun el autor, evaluado en 11 idiomas via Mr.TyDi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo flintglass/PrismRerank-0.6B-GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-Reranker-0.6B, un transformer causal que puntua la relevancia de un documento respecto a una consulta calculando la diferencia de logits entre los tokens "yes" y "no" en la ultima posicion, aplicando despues una sigmoide para obtener una probabilidad calibrada en [0, 1]. El prompt sigue la plantilla de Qwen3 con etiquetas de chat, instruccion del sistema, consulta y documento, incluyendo etiquetas think vacias antes de la respuesta.

El entrenamiento consistio en destilacion desde Qwen/Qwen3-Reranker-4B sobre un corpus de 105.558 grupos (844.464 pares consulta-documento) construido exclusivamente con fuentes permisivas, sin MS MARCO ni datos CC-BY-NC ni etiquetas de APIs propietarias. El objetivo combina tres terminos: destilacion KL listwise del maestro (temperatura T=1,5), entropia cruzada listwise sobre positivos dorados y soft-BCE puntual calibrado, que preserva la interpretacion probabilistica de la salida sigmoide.

## Capacidades

- Reranking de pares consulta-documento con puntuacion calibrada en [0, 1].
- Manejo de contexto largo: hasta 32K tokens, con rendimiento destacado en documentos de 8K (LongDoc-8K: 97,64% NDCG@10).
- Soporte multilingue: evaluado en 11 idiomas mediante Mr.TyDi (98,22% NDCG@10).
- Integracion con pipelines RAG y busqueda semantica como etapa de reordenacion.
- Compatibilidad drop-in con transformers, vLLM, TEI (Text Embeddings Inference) y llama.cpp con flag --reranking.
- Puntuacion por log-odds yes/no, apta para umbrales de corte calibrados.
- No es un modelo generativo de proposito general: su funcion es la clasificacion de relevancia.

## Casos de uso

- Reranking en pipelines RAG: tras la busqueda vectorial inicial, el modelo reordena los candidatos por relevancia real, mejorando la calidad del contexto entregado al LLM generador. Su ventana de 32K permite incluir pasajes largos sin truncar.
- Busqueda documental empresarial: reordenar resultados de motores de busqueda interna sobre corpus multilingues, aprovechando el rendimiento en 11 idiomas (Mr.TyDi 98,22%).
- Atencion al cliente con base de conocimiento: seleccionar los articulos de ayuda mas relevantes para cada consulta antes de que un LLM redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Recuperacion legal o cientifica de documentos largos: el rendimiento en LongDoc-8K (97,64%) lo hace adecuado para reordenar fragmentos extensos de normativa, papers o informes tecnicos.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar la afinidad entre una consulta de usuario y articulos o productos descritos en texto.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,6B con cuantizaciones GGUF (Q4_K_M), puede ejecutarse en CPU o GPU de consumo para reranking de bajo coste en produccion.
- Evaluacion de calidad de recuperacion: usar las probabilidades calibradas como metrica de relevancia para auditar y ajustar sistemas de busqueda existentes.

## Benchmarks y rendimiento

Resultados zero-shot verificados en NDCG@10 (%), evaluados con scoring yes/no oficial de Qwen3-Reranker y max_length=4096:

| Modelo | Parametros | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 Avg | Mr.TyDi (11L) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 Baseline | — | 67,89 | 32,51 | 23,61 | 39,70 | 65,59 | 45,86 | 42,10 | 45,20 | 45,23 |
| BAAI/bge-reranker-v2-m3 | 568M | 71,88 | 36,73 | 37,98 | 37,14 | 79,40 | 52,63 | 96,45 | 85,11 | 63,53 |
| Qwen/Qwen3-Reranker-0.6B (Base) | 600M | 75,05 | 41,12 | 35,49 | 49,07 | 82,88 | 56,72 | 97,99 | 91,72 | 67,62 |
| Qwen/Qwen3-Reranker-4B (Base) | 4,0B | 76,26 | 41,39 | 38,75 | 51,28 | 84,12 | 58,36 | 98,57 | 93,22 | 69,15 |
| PrismRerank-0.6B | 600M | 76,27 | 41,31 | 37,48 | 49,21 | 84,56 | 57,77 | 98,22 | 97,64 | 69,24 |
| PrismRerank-4B (Flagship) | 4,0B | 76,75 | 42,14 | 39,76 | 52,01 | 84,05 | 58,94 | 99,06 | 99,17 | 70,42 |

El modelo supera al base de 0,6B en los siete benchmarks simultaneamente (+1,62 puntos en la media All-7) y supera ligeramente al maestro de 4B en la media All-7 (69,24% frente a 69,15%), con una mejora especialmente marcada en LongDoc-8K (+5,92 puntos sobre el base).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 (pesos de 0,6B), alrededor de 0,6 GB en Q8_0 y 0,4 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; A100, H100 o RTX 4090 sobredimensionadas para este tamano, utiles solo por throughput agregado.
- Cabe en GPU de consumo: si, en GTX 1060 6GB, RTX 3060, RTX 4060 y superiores; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: transformers, vLLM, TEI (Text Embeddings Inference) y llama.cpp con --reranking usando los GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-7 NDCG@10 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismRerank-0.6B | 600M | 32K | 69,24 | Apache-2.0 | Hugging Face (transformers, GGUF) |
| Qwen/Qwen3-Reranker-0.6B | 600M | 32K | 67,62 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-4B | 4,0B | 32K | 69,15 | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | 568M | 8K | 63,53 | Apache-2.0 | Hugging Face |

Frente a bge-reranker-v2-m3, PrismRerank-0.6B ofrece mayor contexto (32K frente a 8K) y mejor media All-7 (+5,71 puntos), aunque bge-reranker-v2-m3 mantiene ventaja en FiQA y ArguAna. Frente al base de Qwen3-Reranker-0.6B, mejora en todos los benchmarks evaluados con el mismo coste computacional.

## Limitaciones y advertencias

- Modelo especializado en reranking: no debe usarse como generador de texto de proposito general.
- Riesgo de alucinacion bajo en su tarea, pero la puntuacion puede ser poco fiable en dominios muy alejados de los datos de entrenamiento.
- El rendimiento multilingue se ha validado en 11 idiomas (Mr.TyDi); la afirmacion de mas de 100 idiomas no esta respaldada por benchmarks publicados en la informacion disponible.
- Los benchmarks se evaluaron con max_length=4096, aunque el modelo soporta 32K; el rendimiento a contextos superiores a 8K no esta documentado mas alla de LongDoc-8K.
- El modelo tiene solo 34 descargas y 0 likes en el momento de la ficha, por lo que la validacion por la comunidad es practicamente nula.
- Licencia Apache-2.0: uso comercial permitido, pero conviene verificar la procedencia de los datos de entrenamiento si se requiere garantia legal estricta.
- La calibracion de probabilidades depende de usar el prompt y el scoring yes/no exactos documentados; desviarse de ellos puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-0.6B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismRerank-0.6B-GGUF
- Modelo flagship 4B: https://huggingface.co/flintglass/PrismRerank-4B
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo maestro: https://huggingface.co/Qwen/Qwen3-Reranker-4B
