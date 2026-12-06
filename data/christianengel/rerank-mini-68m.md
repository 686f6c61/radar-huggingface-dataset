# christianengel/rerank-mini-68m

## Resumen

rerank-mini-68m es un cross-encoder de reranking para recuperacion de informacion, desarrollado por el usuario christianengel. Con 68,4 millones de parametros, se presenta como el miembro insignia de la familia Rerank Mini (17M / 32M / 68M), destilada en tres etapas de contexto (512, 4.096 y 6.144 tokens) sobre 3,94 millones de pares consulta-documento. Su proposito es reordenar los resultados de un recuperador inicial (tipicamente BM25 o un modelo denso) en pipelines RAG, mejorando la precision del top-k final.

El modelo se construye sobre jhu-clsp/ettin-encoder-68m, un encoder de arquitectura ModernBERT con RoPE nativo para ventanas de 8.192 tokens y sin necesidad de trust_remote_code. La relevancia actual reside en su relacion calidad-tamano: segun el autor, supera al modelo Alibaba-NLP/gte-reranker-modernbert-base (149,6M de parametros) en el benchmark BEIR completo de 2.321 consultas (0,4807 frente a 0,4736 de NDCG@10 medio) con aproximadamente 2,6 veces mas velocidad en GPU.

Se distribuye bajo licencia Apache 2.0 en multiples formatos (safetensors, ONNX FP32/FP16/W8A32 y GGUF F16/Q8_0), lo que facilita su despliegue tanto en servidores con GPU como en entornos CPU o edge mediante llama.cpp y transformers.js. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder para ranking) |
| Parametros totales | 68.407.809 (68,4M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | FP32, FP16, W8A32 (ONNX); F16, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura ModernBERT del encoder Ettin de 68M, que incorpora atencion con RoPE para soportar de forma nativa contextos de hasta 8.192 tokens. A diferencia de los bi-encoders, procesa conjuntamente la consulta y el documento para producir una puntuacion de relevancia, lo que incrementa la precision a costa de mayor coste computacional por par evaluado.

El entrenamiento consistio en una destilacion en tres etapas de contexto creciente (512, 4.096 y 6.144 tokens) sobre 3,94 millones de pares consulta-documento. La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de una tarea de ranking supervisado, lo habitual seria entrenamiento con perdida de ranking o destilacion de puntuaciones de un profesor de mayor tamano, pero este extremo no se especifica en la informacion disponible. Los artefactos ONNX y GGUF publicados estan verificados en paridad contra PyTorch FP32, con diferencias absolutas maximas declaradas de hasta 0,171 en la variante GGUF Q8_0 y correlacion de Pearson de 0,999963.

## Capacidades

- Reranking de pares consulta-documento: produce una puntuacion de relevancia para reordenar candidatos recuperados por un sistema de primera fase.
- Manejo de contexto largo: ventana nativa de 8.192 tokens, adecuada para documentos extensos o pasajes multiples.
- Rendimiento en dominios cientificos y biomedicos: resultados destacados en SciFact (0,7526 NDCG@10) y TREC-COVID (0,7554).
- Reranking de codigo: metrica media de 0,6492 NDCG@10 en el conjunto Code de la suite del autor.
- Recuperacion en contexto largo (4K-8K): 0,7255 NDCG@10 medio, con resultados notables en LongEmbed-2WikiMQA (0,9705).
- Integracion con pipelines RAG y motores de busqueda como segunda fase de ranking.
- Compatibilidad con sentence-transformers, text-embeddings-inference, llama.cpp (con flag de reranking) y transformers.js.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo exclusivamente de clasificacion/ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con BM25 o embeddings densos, el modelo reordena los 50-100 candidatos para que el LLM generador reciba los pasajes mas relevantes, mejorando la fidelidad de las respuestas.
- Busqueda documental empresarial: reordenar resultados de un indice interno de documentos con pasajes de hasta 8.192 tokens, cubriendo informes y contratos extensos sin truncar.
- Recuperacion cientifica y biomedica: el alto rendimiento en SciFact y TREC-COVID lo hace adecuado para motores de busqueda sobre literatura medica y articulos academicos.
- Busqueda de codigo en repositorios: con 0,6492 NDCG@10 en el conjunto Code, sirve para reordenar fragmentos de codigo recuperados en asistentes de desarrollo o documentacion tecnica.
- Despliegue en edge o CPU: la variante GGUF Q8_0 de 71,1 MB permite ejecutar reranking en llama.cpp sin Python ni GPU, util para aplicaciones de escritorio o entornos con recursos limitados.
- Servicio de ranking de baja latencia en GPU: la variante ONNX FP16 alcanza 2.518 pares por segundo en una RTX 3090 (39,7 ms por 100 pares), apropiada para APIs de busqueda con alto trafico.
- Filtrado de candidatos en sistemas de recomendacion de contenido textual: reordenar articulos o entradas de FAQ segun su relevancia respecto a la consulta del usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el BEIR estandar completo, 5 tareas y 2.321 consultas con top-100 de BM25:

| Modelo | Parametros | SciFact | NFCorpus | FiQA2018 | TREC-COVID | SCIDOCS | Mean NDCG@10 |
|---|---|---|---|---|---|---|---|
| BM25 (baseline) | — | 0,6646 | 0,3116 | 0,2322 | 0,5662 | 0,1521 | 0,3853 |
| ms-marco-MiniLM-L6-v2 | 22,7M | 0,6784 | 0,3430 | 0,3375 | 0,6865 | 0,1648 | 0,4420 |
| mxbai-rerank-xsmall-v1 | 70,8M | 0,6650 | 0,3205 | 0,3320 | 0,7793 | 0,1698 | 0,4533 |
| ettin-reranker-32m-v1 | 31,9M | 0,7248 | 0,3271 | 0,3716 | 0,7171 | 0,1571 | 0,4595 |
| gte-reranker-modernbert-base | 149,6M | 0,7119 | 0,2906 | 0,4037 | 0,7711 | 0,1908 | 0,4736 |
| rerank-mini-68m | 68,4M | 0,7526 | 0,3433 | 0,3654 | 0,7554 | 0,1870 | 0,4807 |

Suite bloqueada de 13 conjuntos del autor (NanoBEIR, Code y contexto largo), evaluada en BF16 sobre RTX 3090:

| Modelo | Parametros | Contexto | NanoBEIR (7) | Code (3) | Long-Ctx (3) | Overall Macro | Latencia (ms/100 pares) |
|---|---|---|---|---|---|---|---|
| mxbai-rerank-xsmall-v1 | 70,8M | 512 | 0,5634 | 0,4290 | 0,5221 | 0,5048 | 50,8 |
| ms-marco-MiniLM-L6-v2 | 22,7M | 512 | 0,5914 | 0,5055 | 0,5392 | 0,5453 | 15,1 |
| bge-reranker-v2-m3 | 568M | 8.192 | 0,6189 | 0,5267 | 0,7094 | 0,6183 | 130,1 |
| rerank-mini-32m | 32,0M | 8.192 | 0,6093 | 0,6477 | 0,7200 | 0,6590 | 46,5 |
| rerank-mini-68m | 68,4M | 8.192 | 0,6123 | 0,6492 | 0,7255 | 0,6623 | 67,0 (39,7 ONNX FP16) |
| gte-reranker-modernbert-base | 149,6M | 8.192 | 0,6257 | 0,6515 | 0,7275 | 0,6682 | 175,9 |

Desglose de contexto largo: MLDR-en 0,7973; LongEmbed-2WikiMQA 0,9705; LongEmbed-Needle 0,4088.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP16 (131,2 MB de pesos ONNX FP16 mas activaciones); el modelo completo en safetensors ocupa 261 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor reporta mediciones en RTX 3090 (BF16: 67,0 ms por 100 pares; ONNX FP16: 39,7 ms, 2.518 pares/s). A100 y H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3090, RTX 3060, e incluso GPUs integradas para las variantes ONNX y GGUF.
- Despliegue: llama.cpp / llama-server (flag de reranking, pooling rank), sentence-transformers, text-embeddings-inference, transformers.js (ONNX) y ONNX Runtime.
- CPU: ONNX FP32 tarda 2,17 s por 100 pares cortos; la variante W8A32, 2,23 s. La GGUF Q8_0 de 71,1 MB es la opcion mas ligera para entornos sin GPU.
- Latencia: en GPU, decenas de milisegundos por centenar de pares; en CPU, del orden de segundos, adecuado para cargas de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR Mean NDCG@10 | Overall Macro (13 conjuntos) | Licencia | Formatos |
|---|---|---|---|---|---|---|
| rerank-mini-68m | 68,4M | 8.192 | 0,4807 | 0,6623 | Apache 2.0 | safetensors, ONNX, GGUF |
| gte-reranker-modernbert-base | 149,6M | 8.192 | 0,4736 | 0,6682 | Apache 2.0 | safetensors |
| bge-reranker-v2-m3 | 568M | 8.192 | no disponible | 0,6183 | MIT (segun el autor, no verificado aqui) | safetensors |
| mxbai-rerank-xsmall-v1 | 70,8M | 512 | 0,4533 | 0,5048 | Apache 2.0 (segun el autor, no verificado aqui) | safetensors |

Frente a gte-reranker-modernbert-base, rerank-mini-68m ofrece mejor media en BEIR con menos de la mitad de parametros y menor latencia (67,0 frente a 175,9 ms por 100 pares), aunque queda ligeramente por debajo en la suite macro de 13 conjuntos (0,6623 frente a 0,6682). Frente a bge-reranker-v2-m3, es mucho mas ligero y rapido, con mejor rendimiento macro en la suite del autor.

## Limitaciones y advertencias

- Solo ingles: la model card declara exclusivamente el idioma en; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera inferior.
- Riesgo de alucinacion no aplica en sentido generativo, pero las puntuaciones de relevancia pueden ser erroneas en dominios alejados de los datos de entrenamiento (por ejemplo, jerga muy especializada o consultas ambiguas).
- Sesgos: no se documenta analisis de sesgos; al derivar de un encoder entrenado con datos web y academicos, puede heredar sesgos de esos corpus.
- Resultados no verificados: todos los benchmarks proceden del autor (verified: false en el model-index) y la suite de 13 conjuntos es de diseno propio, lo que limita la comparabilidad directa con otras evaluaciones publicas.
- LongEmbed-Needle con 0,4088 es claramente el punto debil del conjunto de contexto largo: el modelo puede fallar al localizar informacion puntual enterrada en documentos muy extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del modelo base (jhu-clsp/ettin-encoder-68m) por si impusieran condiciones adicionales.
- El flag de reranking en llama.cpp y el pooling rank requieren versiones recientes de la herramienta; versiones antiguas pueden no soportarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/rerank-mini-68m
- Repositorio de codigo y harness de evaluacion: https://github.com/protortyp/rerank-mini
- Coleccion de la familia Rerank Mini: https://huggingface.co/collections/christianengel/rerank-mini-32m-6b14c1852b3f8d00f40447b0
- Modelo hermano de 17M: https://huggingface.co/christianengel/rerank-mini-17m
- Modelo hermano de 32M: https://huggingface.co/christianengel/rerank-mini-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
