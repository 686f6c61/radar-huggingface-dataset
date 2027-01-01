# Horizon-Labs/multilingual-reranker-small

## Resumen

Horizon-Labs/multilingual-reranker-small es un modelo de reranking basado en un cross-encoder, disenado para reordenar pasajes candidatos en tareas de busqueda y RAG. Se ha destilado del Qwen3-Reranker-4B a un modelo aproximadamente 28 veces mas pequeno, con 140 millones de parametros y una longitud de contexto de hasta 8.192 tokens. Su funcion es recibir pares de consulta y pasaje y devolver un unico logit de relevancia por par, que al aplicarle la funcion sigmoide se convierte en una puntuacion entre 0 y 1.

El modelo esta construido sobre la arquitectura mmBERT-small de JHU-CLSP y soporta mas de 40 idiomas, lo que resulta relevante para sistemas de recuperacion de informacion multilingue en produccion. Incluye archivos ONNX para inferencia en CPU y navegador (transformers.js), asi como integracion directa con sentence-transformers, LangChain, LlamaIndex y Haystack 3. Siendo de licencia Apache-2.0, es adecuado para uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT-small (cross-encoder) |
| Parametros totales | 140.641.921 (~141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (512 recomendado para pasajes) |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 268 MB); disponibles safetensors fp32 en el repo |
| Idiomas soportados | Mas de 40: multilingue, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, sk, ro, bg, hr, sr, sl, sv, da, no, fi, et, lv, lt, hu, el, tr, ar, he, fa, ur, hi, mr, bn, ta, te, zh, ja, ko, vi, th, id, ms, tl, sw, yo, ca |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de tipo transformer encoder-only basado en mmBERT-small (JHU-CLSP). Se ha entrenado mediante destilacion de conocimiento desde Qwen3-Reranker-4B, reduciendo el tamano aproximadamente 28 veces respecto al modelo教师. Devuelve un unico logit por par (consulta, pasaje), de modo que la salida permite ordenar candidatos por relevancia.

Los datos de entrenamiento provienen de corpus de texto web con licencias abiertas: HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, junto con el conjunto de destilacion Horizon-Labs/multilingual-rerank-distill. Tambien se ha utilizado el split de entrenamiento de MIRACL (miracl/miracl) desde la version v1.1 y PaDaS-Lab/webfaq. Desde la version v1.3 el modelo tambien se ha entrenado con documentos completos, lo que permite reranking de paginas largas sin dividirlas, configurando max_length=8192. El modelo quantizado int8 en ONNX muestra diferencias medias de 0,001 en escala sigmoide respecto a fp32 sobre 1.240 pares de benchmark.

## Capacidades

- Reranking de pasajes candidatos para consultas de busqueda y RAG, devolviendo una puntuacion de relevancia por par consulta-pasaje.
- Capacidad multilingue con soporte para mas de 40 idiomas, incluyendo consultas y pasajes en idiomas distintos entre si.
- Manejo de documentos largos de hasta 8.192 tokens, lo que permite reranking sin fragmentacion.
- Compatibilidad con pipelines de recuperacion: sentence-transformers, LangChain, LlamaIndex y Haystack 3.
- Exportacion a ONNX para inferencia en CPU y en navegador mediante transformers.js.
- No es un modelo generativo: no produce texto ni tool calling; su salida es un score por par.

## Casos de uso

- Reranking en pipelines RAG: se utiliza como segunda etapa despues de la recuperacion vectorial o por palabras clave, reordenando los 20-100 candidatos iniciales y reteniendo los mas relevantes para el LLM generador.
- Busqueda empresarial multilingue: en organizaciones con contenido en varios idiomas, el modelo puntua pares consulta-pasaje aunque la consulta y el documento esten en idiomas diferentes.
- Atencion al cliente automatizada: mejora la precision de las respuestas en asistentes conversacionales al seleccionar los fragmentos de documentacion mas relevantes antes de pasarlos al modelo generativo.
- Reranking de documentos largos: con la capacidad de 8.192 tokens, se pueden puntuar paginas completas sin necesidad de dividirlas en fragmentos, util para bases de conocimiento o documentacion tecnica.
- Despliegue en navegador: con los archivos ONNX y transformers.js, el modelo puede ejecutarse en el cliente para busquedas locales o sistemas con requisitos de privacidad.
- Evaluacion y filtrado de datos de entrenamiento: dado que devuelve un score de relevancia por par, puede usarse para filtrar pares de calidad en conjuntos de datos de entrenamiento o validacion.

## Benchmarks y rendimiento

Resultados de nDCG@10 para reranking de listas candidatas en benchmarks publicos (MTEB). Cada modelo ve las mismas consultas y candidatos con el mismo script de evaluacion. MIRACL: 60 consultas por idioma con 100 candidatos. Wikipedia (WikipediaRerankingMultilingual): 60 consultas por idioma con 9 candidatos. "Other" agrupa ESCI (es, jp, us), RuBQ, T2Reranking, mMARCO-ja y AskUbuntu.

| Modelo | Licencia | MIRACL (18 idiomas) | Wikipedia (16 idiomas) | Otros (6 sets) | Media |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-reranker-small (141M) | Apache-2.0 | 0,775 | 0,967 | 0,787 | 0,843 |
| Horizon-Labs/multilingual-reranker-base (308M) | Apache-2.0 | 0,795 | 0,968 | 0,796 | 0,853 |
| cross-encoder/ms-marco-MiniLM-L6-v2 (22M) | Apache-2.0 | 0,322 | 0,842 | 0,648 | 0,604 |

Nota: la columna MIRACL es in-domain para este modelo (entrenado con el split de entrenamiento de MIRACL) y para bge-reranker-v2-m3. Los demas benchmarks solo se usaron para evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp32 ocupa aproximadamente 560 MB de pesos; en ONNX int8 unos 268 MB. Con batch pequeno cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; para cargas de alto throughput se puede usar A100 o H100, aunque el modelo es pequeno y no requiere GPU de datacenter.
- Cabe en consumer GPU: si, en practicamente todas las GPUs modernas, y tambien en CPU mediante los archivos ONNX.
- Opciones de despliegue: sentence-transformers, transformers, transformers.js (navegador), ONNX Runtime, text-embeddings-inference, y frameworks que envuelven CrossEncoder (LangChain, LlamaIndex, Haystack 3).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MIRACL | Wikipedia | Otros | Media | Licencia |
|---|---|---|---|---|---|---|---|
| multilingual-reranker-small | 141M | 8.192 | 0,775 | 0,967 | 0,787 | 0,843 | Apache-2.0 |
| multilingual-reranker-base | 308M | no disponible | 0,795 | 0,968 | 0,796 | 0,853 | Apache-2.0 |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22M | no disponible | 0,322 | 0,842 | 0,648 | 0,604 | Apache-2.0 |
| bge-reranker-v2-m3 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo small ofrece un equilibrio entre tamano y rendimiento: pierde 0,010 puntos de media respecto a la version base (308M) pero es aproximadamente 2,2 veces mas pequeno. Frente a ms-marco-MiniLM-L6-v2, la mejora en MIRACL multilingue es muy significativa (0,775 frente a 0,322).

## Limitaciones y advertencias

- El modelo es un cross-encoder de clasificacion y no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La puntuacion de MIRACL es in-domain, ya que el modelo se entreno con el split de entrenamiento de MIRACL; debe interpretarse con cautela como indicador de generalizacion.
- El rendimiento puede degradarse en dominios muy especializados (medicina, legal, codigo) que no esten representados en los datos de entrenamiento.
- Aunque la licencia es Apache-2.0 y permite uso comercial, los datos base provienen de corpus web que pueden contener sesgos y contenido no filtrado.
- Para pasajes cortos, la version base es mas precisa; la version small esta mas optimizada para un equilibrio entre velocidad y calidad.
- El contexto maximo de 8.192 tokens es una ventana limitada para documentos extremadamente largos.
- Al ser un modelo destilado de un reranker de 4B, puede perder matices en casos ambiguos o de baja senal lexica.

## Enlaces

- [Hugging Face: Horizon-Labs/multilingual-reranker-small](https://huggingface.co/Horizon-Labs/multilingual-reranker-small)
- [Modelo base: jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Modelo destilado: Qwen/Qwen3-Reranker-4B](https://huggingface.co/Qwen/Qwen3-Reranker-4B)
- [Version base: Horizon-Labs/multilingual-reranker-base](https://huggingface.co/Horizon-Labs/multilingual-reranker-base)
- [Demo en navegador](https://huggingface.co/spaces/Horizon-Labs/multilingual-reranker)
- [Dataset de destilacion: Horizon-Labs/multilingual-rerank-distill](https://huggingface.co/datasets/Horizon-Labs/multilingual-rerank-distill)
- [MIRACL](https://huggingface.co/datasets/miracl/miracl)
- [FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2)
- [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb)
- [WebFAQ](https://huggingface.co/datasets/PaDaS-Lab/webfaq)
