# KaLM-Embedding/KaLM-Reranker-V1-Large-R2

## Resumen

KaLM-Reranker-V1-Large-R2 es un modelo de reranking (text-ranking) desarrollado por el equipo KaLM-Embedding, pensado para la segunda fase de pipelines de recuperación de información y RAG: reordenar documentos candidatos recuperados por un retriever inicial. Se construye sobre el checkpoint google/t5gemma-2-4b-4b, un modelo encoder-decoder de la familia T5Gemma 2, y se distribuye con licencia Apache 2.0 y pesos en safetensors. Con 7.508.928.880 parámetros totales, es la variante "Large" de una familia de tres tamanos (Nano, Small, Large).

La innovacion central es la arquitectura FBNL (fast but not late interaction): en lugar de puntuar pares consulta-documento con cross-encoding completo (costoso) o de usar late interaction tipo ColBERT (que multiplica el almacenamiento por token), el modelo comprime las representaciones de los documentos y realiza la interaccion sobre versiones comprimidas. Esto permite ajustar el coste computacional en tiempo de inferencia mediante el ratio de compresion, con soporte de Matryoshka embedding pooling (MEP) validado de 1x a 128x.

La version R2 es una mejora sustancial del checkpoint original: amplia el rango de compresion validado de 32x a 128x, mejora el ranking multilingue en los 18 idiomas de MIRACL (+4,85 puntos de nDCG@10 medio para la variante Large) y mantiene al menos el 92% del rendimiento a 2x incluso con compresion 128x. Su relevancia actual radica en que ofrece un mecanismo practical de escalado de computo en test-time para reranking en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5Gemma 2 (base google/t5gemma-2-4b-4b) con interaccion FBNL |
| Parametros totales | 7.508.928.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (evaluado en los 18 idiomas de MIRACL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/t5gemma-2-4b-4b, un transformer encoder-decoder de la familia T5Gemma 2, y lo adapta a tareas de ranking mediante la arquitectura FBNL. En lugar de un cross-encoder clasico que procesa el par completo, FBNL comprime las representaciones de los documentos y realiza la interaccion consulta-documento sobre esas versiones comprimidas, lo que reduce el coste de atencion y permite precalcular representaciones de documentos. El pooling Matryoshka (MEP) permite truncar las representaciones a distintos ratios (1x, 2x, 4x, 8x, 16x, 32x, 64x, 128x) sin reentrenar, de modo que un mismo checkpoint puede operar en distintos regimenes de coste-calidad.

El entrenamiento de R2 sigue una receta de tres etapas: (1) supervised fine-tuning (SFT) sobre datos de ranking; (2) destilacion con etiquetas suaves (soft-label distillation), que produce dos checkpoints con configuraciones r64-a32 y r96-a48; y (3) model soup, que combina ambos checkpoints para generar el modelo final R2. Los datos de entrenamiento provienen de KaLM-reranker-training-data, KaLM-embedding-finetuning-data y Shitao/bge-m3-data. La innovacion destacable es la capacidad de escalado de computo en test-time: un mismo checkpoint permite desde un cribado barato con alta compresion hasta un refinamiento costoso con baja compresion, e incluso una cascada coarse-to-fine.

## Capacidades

- Reranking de documentos para recuperacion de informacion y RAG, con puntuacion de relevancia consulta-documento.
- Compresion ajustable de representaciones de documento de 1x a 128x mediante Matryoshka embedding pooling.
- Escalado de computo en tiempo de inferencia: cambiar el ratio de compresion para intercambiar calidad por coste.
- Cascada coarse-to-fine: cribar candidatos con representaciones muy comprimidas y refinar solo los mas prometedores.
- Ranking multilingue en los 18 idiomas cubiertos por MIRACL.
- Ranking multi-dominio (evaluado en BEIR).
- Integracion con sentence-transformers y transformers (pipeline text-ranking).
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio; el modelo esta especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras la recuperacion inicial con un retriever denso o BM25, el modelo reordena los candidatos antes de pasarlos al LLM generador, reduciendo contexto irrelevante y coste de tokens.
- Busqueda empresarial multi-dominio: al mejorar en BEIR, es adecuado para indices heterogeneos (documentacion tecnica, articulos, FAQs) donde un unico reranker debe cubrir dominios distintos.
- Busqueda multilingue: con mejora de +4,85 puntos de nDCG@10 en MIRACL para la variante Large, sirve para recuperar documentos en 18 idiomas y presentar resultados ordenados por relevancia real.
- Cribado a gran escala con bajo coste: usando ratios de compresion altos (64x o 128x) se pueden precalcular representaciones comprimidas de millones de documentos y filtrar candidatos antes de un refinamiento mas caro.
- Cascada de dos fases en produccion: primera fase con compresion agresiva sobre todos los candidatos y segunda fase con compresion baja solo sobre el top-k, optimizando latencia y calidad.
- Sistemas de soporte al cliente con base de conocimiento: reranking de articulos de ayuda recuperados para una consulta de usuario, garantizando que el articulo mas relevante aparezca primero.
- Evaluacion y ajuste de pipelines de retrieval: al permitir variar el ratio de compresion con un mismo checkpoint, facilita experimentos controlados de coste-calidad sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados de la model card para la variante Large (nDCG@10, ratio de compresion por defecto r=4):

| Benchmark | KaLM-Reranker-V1-Large | KaLM-Reranker-V1-Large-R2 | Delta |
|---|---:|---:|---:|
| BEIR (multi-dominio) | 62,87 | 63,53 | +0,66 |
| MIRACL (multilingue, media 18 idiomas) | 70,07 | 74,92 | +4,85 |

Robustez a la compresion en BEIR (modelo Nano, como referencia de la familia):

| Modelo | 2x | 4x | 8x | 16x | 32x | 64x | 128x |
|---|---:|---:|---:|---:|---:|---:|---:|
| KaLM-Reranker-V1-Nano | 57,69 | 57,41 | 56,46 | 55,19 | 52,88 | no disponible | no disponible |

La model card indica que, incluso a 128x, las tres variantes conservan al menos el 92% de su nDCG@10 medio a 2x en BEIR y MIRACL. No se han publicado en la informacion disponible resultados de benchmarks de la variante Large desglosados por dataset individual ni comparaciones con rerankers de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15 GB solo para pesos, mas memoria para activaciones y el lote de documentos; se recomienda al menos 24 GB para margen operativo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para fp16 con lotes moderados.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en fp16 con lotes pequenos; en GPUs de 16 GB requeriria cuantizacion, si bien la model card no documenta formatos de cuantizacion soportados.
- Opciones de despliegue: sentence-transformers y transformers (pipeline text-ranking); el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible. Existe un playground en Replicate.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del ratio de compresion elegido y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaLM-Reranker-V1-Large-R2 | 7.508.928.880 | no disponible | Encoder-decoder T5Gemma 2 con FBNL y MEP 1x-128x | Apache 2.0 | Hugging Face, Replicate |
| KaLM-Reranker-V1-Large (version original) | no disponible | no disponible | FBNL con MEP 1x-32x | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Small-R2 | no disponible | no disponible | FBNL, misma familia | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Nano-R2 | no disponible | no disponible | FBNL, misma familia | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con rerankers de otros autores (por ejemplo, cross-encoders de la familia BGE o Cohere Rerank), por lo que la comparativa se limita a la propia familia KaLM-Reranker-V1.

## Limitaciones y advertencias

- Modelo especializado en ranking: no genera texto libre ni soporta tool calling, agentes, vision o audio; su uso fuera de tareas de reranking no esta documentado.
- La longitud de contexto no esta publicada en la informacion disponible; conviene validar el comportamiento con documentos largos antes de desplegarlo en produccion.
- La robustez a compresion se valida en BEIR y MIRACL; el rendimiento en dominios muy alejados de esos conjuntos (por ejemplo, codigo o datos tabulares) no esta documentado.
- Riesgo de sesgo heredado de los datos de entrenamiento (KaLM-reranker-training-data, KaLM-embedding-finetuning-data y Shitao/bge-m3-data), no cuantificado en la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir ordenaciones erroneas en consultas ambiguas o con vocabulario fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento de terceros citados.
- El checkpoint base google/t5gemma-2-4b-4b puede imponer restricciones adicionales que conviene verificar.
- La model card no documenta cuantizaciones oficiales ni requisitos de hardware, por lo que el despliegue en entornos con VRAM limitada requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large-R2
- Paper (arXiv 2606.22807): https://arxiv.org/abs/2606.22807
- Paper adicional citado (arXiv 2506.20923): https://arxiv.org/abs/2506.20923
- Paper adicional citado (arXiv 2501.01028): https://arxiv.org/abs/2501.01028
- Repositorio GitHub (Lychee-Reranker): https://github.com/HITsz-TMG/Lychee-Reranker
- Playground en Replicate: https://replicate.com/itsukifujii/kalm-reranker-v1-large-r2
- Coleccion de Hugging Face: https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker-and-jev
- Modelo base: https://huggingface.co/google/t5gemma-2-4b-4b
- Checkpoint Stage 1: https://huggingface.co/Yuki131/KaLM-Reranker-V1-Large-R2-Stage1
- Checkpoint Stage 2 (r64-a32): https://huggingface.co/Yuki131/KaLM-Reranker-V1-Large-R2-Stage2-r64-a32
- Checkpoint Stage 2 (r96-a48): https://huggingface.co/Yuki131/KaLM-Reranker-V1-Large-R2-Stage2-r96-a48
- Variante Nano: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano-R2
- Variante Small: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Small-R2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
