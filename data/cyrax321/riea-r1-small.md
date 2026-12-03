# Cyrax321/riea-r1-small

## Resumen

riea-r1-small es un modelo de embeddings semanticos multilingue, orientado a recuperacion de informacion (retrieval) y disenado para inferencia en CPU. Lo desarrolla Cyrax321 y se inicializa a partir de `jhu-clsp/mmBERT-small`, un encoder de la familia mmBERT de JHU CLSP. Su proposito es producir representaciones densas de consultas y documentos para busqueda semantica, con soporte de dimensiones anidadas (Matryoshka), cuantizacion INT8 y binaria, y una cabeza lexica dispersa que permite recuperacion hibrida.

El modelo incorpora varias innovaciones tecnicas poco habituales en embeddings pequenos: compresion adaptativa de tokens en capas intermedias (tras la capa 6) mediante puntuacion de saliencia y sorpresa local, pooling ponderado por saliencia a multiples escalas, y destilacion de conocimiento con geometria dual. Todo ello sobre un encoder de aproximadamente 140,8 millones de parametros, lo que lo situa en la gama de modelos de retrieval ligeros aptos para despliegue en hardware modesto.

Su relevancia actual radica en la combinacion de licencia AGPL-3.0, entrenamiento exclusivo con datos permisivos (sin MS MARCO ni mMARCO) y variantes ONNX optimizadas para CPU. No obstante, se trata de un modelo con muy poca traccion publica (0 descargas, 1 like en el momento de la consulta) y con evaluacion limitada a un conjunto propio de benchmarks, sin cobertura completa de MTEB o MIRACL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (inicializado desde jhu-clsp/mmBERT-small) con compresion adaptativa de tokens, pooling MS-SWP y cabeza lexica dispersa |
| Parametros totales | 140.839.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona atencion deslizante con indices comprimidos y contexto largo, pero no especifica una cifra) |
| Tipos de cuantizacion | FP32, FP16, INT8 (absmax por vector con STE), binaria 1-bit (Binary-STE) |
| Idiomas soportados | multilingue (sin listado de idiomas concreto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo parte de un encoder mmBERT-small y anade un mecanismo de compresion adaptativa de tokens en capas intermedias (ATRR + SMRA): tras la capa 6, las secuencias se comprimen mediante puntuacion aprendida de saliencia y sorpresa local, con una operacion de Soft-Merge Residual Absorption de coste lineal en la longitud de secuencia y el tamano de bloque. La atencion posterior emplea RoPE desacoplado mediante `position_ids` y atencion deslizante sobre indices comprimidos contiguos. El pooling combina media y atencion aprendida (MS-SWP) y se complementa con una cabeza lexica `ReLU(Linear)` entrenada con `LexicalInfoNCELoss`, lo que habilita recuperacion hibrida densa + lexica.

El entrenamiento sigue un curriculo de cuatro etapas: alineamiento inicial, contrastivo con componente lexica, contexto largo con compresion asimetrica, y finalmente Matryoshka con cuantizacion consciente del entrenamiento (MRL-STE-QAT) y destilacion auto-supervisada de cuantizacion (SDQC) con decorrelacion de bits. Las dimensiones anidadas son `[384, 256, 128]`, entrenadas en FP32. Los datos de entrenamiento son exclusivamente permisivos (apache-2.0, mit, bsd-*, cc-by-*, cc-by-sa-*, cc0-1.0, odc-by), excluyendo explicitamente MS MARCO y mMARCO y deduplicados contra los 13 subconjuntos de NanoBEIR-en con solapamiento cero. El entrenamiento se realizo en una unica GPU NVIDIA T4 de 16 GB en ejecuciones piloto por etapas.

## Capacidades

- Generacion de embeddings densos de consultas y documentos para busqueda semantica y recuperacion de informacion.
- Dimensiones de salida anidadas (Matryoshka): 384, 256 y 128 dimensiones, con degradacion controlada del rendimiento.
- Recuperacion hibrida: cabeza lexica dispersa combinada con embeddings densos (variante `hybrid`).
- Compresion de secuencias en inferencia mediante `compression_ratio` configurable (por ejemplo, 0.5).
- Cuantizacion en inferencia: FP32, FP16, INT8 y binaria 1-bit, con variantes ONNX.
- Capacidades multilingues declaradas (sin detalle de cobertura por idioma).
- Inferencia en CPU, Apple Silicon y GPU CUDA.
- No disponible: soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido (no es un modelo generativo).

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos con embeddings de 128 o 256 dimensiones para reducir el coste de almacenamiento y acelerar la busqueda por similitud coseno en un indice vectorial.
- Recuperacion hibrida en bases de conocimiento internas: combinar la cabeza lexica con los embeddings densos para consultas con terminos exactos (nombres de API, identificadores) y consultas parafraseadas.
- Despliegue en entornos sin GPU: las variantes ONNX INT8 (135 MB, 44 ms p50 en CPU) permiten ejecutar un servicio de retrieval en servidores de bajo coste o en el borde.
- Deduplicacion y agrupamiento de documentos multilingues: usar los embeddings de 384 dimensiones para detectar near-duplicates en corpus grandes mediante similitud coseno.
- Filtrado previo en pipelines RAG: actuar como retriever de primera etapa con dimensiones reducidas (128d) y baja latencia, dejando el re-ranking a un cross-encoder mas pesado.
- Clasificacion y clustering de tickets de soporte: generar embeddings de tickets y agruparlos por tematica para enrutamiento automatico, aprovechando la naturaleza multilingue del modelo.
- Indexacion con restricciones de almacenamiento: la cuantizacion binaria reduce el tamano por vector a 48 bytes en 384 dimensiones, adecuada para busqueda aproximada a gran escala con perdida de recall asumible.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de evaluacion propio, sin especificar nombre ni tamano):

| Variante | recall@1 | recall@5 | recall@10 | ndcg@10 | mrr@10 | map@10 | precision@10 |
|---|---|---|---|---|---|---|---|
| fp32 (384d, rho=1.0) | 0.3566 | 0.5965 | 0.6862 | 0.5552 | 0.5521 | 0.4869 | 0.1104 |
| int8 (384d, rho=1.0) | 0.3566 | 0.5972 | 0.6865 | 0.5552 | 0.5521 | 0.4868 | 0.1106 |
| binary (384d, rho=1.0) | 0.3212 | 0.5313 | 0.6566 | 0.5143 | 0.5075 | 0.4446 | 0.1041 |
| fp32 (128d, rho=1.0) | 0.3329 | 0.5845 | 0.6637 | 0.5311 | 0.5228 | 0.4638 | 0.1050 |
| int8 (128d, rho=1.0) | 0.3412 | 0.5837 | 0.6637 | 0.5339 | 0.5265 | 0.4678 | 0.1050 |
| binary (128d, rho=1.0) | 0.2425 | 0.5054 | 0.6077 | 0.4461 | 0.4263 | 0.3713 | 0.0966 |
| fp32 (384d, rho=0.5) | 0.3542 | 0.5776 | 0.6563 | 0.5354 | 0.5321 | 0.4708 | 0.1050 |
| fp32 (128d, rho=0.5) | 0.3379 | 0.5630 | 0.6615 | 0.5265 | 0.5189 | 0.4581 | 0.1056 |
| hybrid (384d) | 0.4030 | 0.6823 | 0.7714 | 0.6327 | 0.6245 | 0.5612 | 0.1251 |

Eficiencia y variantes:

| Variante | Tamano (MB) | CPU p50 (ms) | Coseno vs. FP32 | Finito |
|---|---|---|---|---|
| fp32 | 570.051 | 95.87 | 1.0 | True |
| fp16 | 268.648 | 144.967 | 1.0 | True |
| int8 | 415.763 | 61.613 | 0.839186 | True |
| onnx-fp32 | 537.037 | 63.101 | 1.0 | True |
| onnx-int8 | 135.028 | 44.004 | 0.1253 | True |

Metricas globales de eficiencia: `mean_p50_ms_per_doc` = 1118.70 ms y `max_peak_rss_mb` = 1448.76 MB. No se han publicado resultados en MTEB, MIRACL ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: inferior a 1 GB en FP32 (570 MB de pesos) y aproximadamente 135 MB en ONNX INT8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el entrenamiento se realizo en una NVIDIA T4 de 16 GB. Para produccion de alto throughput, A10, L4 o A100 son opciones razonables, aunque el modelo esta optimizado para CPU.
- CPU: es el objetivo principal de despliegue; las variantes ONNX (FP32 e INT8) estan pensadas para servidores CPU. Pico de RSS medido de 1448.76 MB.
- Apple Silicon: soportado segun la model card.
- Opciones de despliegue: libreria `ria` (API `RIAEmbedder`), ONNX Runtime para las variantes ONNX. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia: p50 por documento de 95.87 ms en FP32, 61.61 ms en INT8 y 44.00 ms en ONNX INT8 en CPU. El valor `mean_p50_ms_per_doc` de 1118.70 ms sugiere una medicion agregada distinta (posiblemente con contexto largo o compresion activada); la model card no aclara la diferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Notas |
|---|---|---|---|---|---|
| riea-r1-small | 140.8 M | no disponible | 384/256/128 (Matryoshka) | AGPL-3.0 | CPU-first, ONNX, hibrido denso+lexico |
| jhu-clsp/mmBERT-small | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base del que se inicializa |
| Alternativas de retrieval ligeras | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros que permitan una comparacion cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- Evaluacion limitada: los benchmarks publicados usan un conjunto propio no identificado; no hay resultados en MTEB, MIRACL ni NanoBEIR, por lo que el rendimiento real en dominios externos es incierto.
- Entrenamiento en una sola T4 con ejecuciones piloto por etapas: la cobertura multilingue completa depende de la etapa de entrenamiento publicada.
- La cuantizacion ONNX INT8 muestra una similitud coseno de solo 0.1253 frente a FP32, lo que indica una perdida de calidad severa en esa variante pese a ser finita; no es equivalente a la INT8 nativa (coseno 0.839).
- La cuantizacion binaria degrada notablemente el recall (0.3212 frente a 0.3566 en recall@1 a 384d; 0.2425 frente a 0.3329 a 128d).
- Licencia AGPL-3.0: impone obligaciones de liberacion del codigo fuente para servicios en red que usen el modelo, lo que puede ser incompatible con productos propietarios.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de recuperaciones irrelevantes o falsos positivos en busqueda.
- Sin datos sobre sesgos por idioma o dominio; la cobertura multilingue no esta cuantificada.
- Traccion publica practicamente nula (0 descargas, 1 like): ausencia de validacion independiente y de soporte comunitario.
- La model card no especifica la longitud de contexto maxima ni la lista de idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyrax321/riea-r1-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
