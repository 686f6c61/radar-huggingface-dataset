# lenhanm1/zalo-legal-mminilm-distill

## Resumen

zalo-legal-mminilm-distill es un cross-encoder (reranker) de 118 millones de parametros especializado en texto legal vietnamita, desarrollado por el usuario lenhanm1 como trabajo de fin de curso (FA26AI48, RQ1). Se construye mediante destilacion de conocimiento desde el teacher `AITeamVN/Vietnamese_Reranker` (568M) sobre el modelo base `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, afinando el ranking de pasajes legales para tareas de recuperacion de informacion.

El modelo resuelve la segunda etapa de un pipeline de retrieval: dado un top-30 de articulos candidatos recuperados por un embedding, reordena los pasajes segun su relevancia respecto a una consulta legal en vietnamita. De este modo, sustituye al teacher (5,8 veces mas grande y mas lento) con una perdida acotada de precision.

Su relevancia actual radica en que demuestra que es posible destilar un reranker multilingue grande a un modelo de 118M con un envelope de latencia aproximadamente 6 veces inferior en GPU T4 (110 ms frente a 710 ms con ventana de 512 tokens), aunque el propio autor advierte que la equivalencia estadistica con el teacher no se ha demostrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (Transformer bidireccional), base `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` |
| Parametros totales | 118M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por par consulta-pasaje; extension mediante MaxP (ventanas solapadas al 50%) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun uso) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking |
| Libreria | sentence-transformers |
| Tamano del repo | 1.4 GB |
| Modelo base | `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (revision `1427fd652930e4ba29e8149678df786c240d8825`) |
| Dataset de entrenamiento | `GreenNode/zalo-ai-legal-text-retrieval-vn` (revision `12d76d4d`) |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder derivado de mMiniLMv2-L12-H384-v1, un modelo multilingue de 12 capas con dimension oculta 384. El cross-encoder procesa conjuntamente consulta y pasaje, devolviendo un unico logit de relevancia. No emplea pooling ni embeddings independientes; la salida debe interpretarse como score para ordenar candidatos, no como probabilidad.

El entrenamiento consistio en destilacion del teacher `AITeamVN/Vietnamese_Reranker` (568M) usando una funcion de perdida de entropia cruzada contra el softmax de los logits del teacher (temperatura 1) sobre el articulo gold y 7 negativos. Los negativos se muestrearon del top-30 del embedding `AITeamVN/Vietnamese_Embedding`, excluyendo el gold, copias textuales identicas del gold y los dos primeros rankings (skip-top 2). No se anadio perdida supervisada sobre etiquetas gold. Hiperparametros: learning rate 3e-5, batch 16, hasta 3 epocas, con seleccion de epoca por nDCG@10 en dev. Los hiperparametros se fijaron con seed 42 sobre dev antes de la ejecucion principal de test.

El corpus de entrenamiento incluye 61 425 articulos; los splits de dev (240 preguntas) y test (788 preguntas) no comparten articulos gold. Los pesos finales se publican en tres carpetas (`s42/`, `s43/`, `s44/`), una por seed, con nDCG@10 de 0,843, 0,836 y 0,841 respectivamente bajo MaxP. La estrategia MaxP (cortado en ventanas de 512 tokens con solapamiento del 50% y quedandose con el mejor score) permite manejar articulos legales largos sin reentrenar.

## Capacidades

- Ranking de pasajes legales vietnamitas dado un par (consulta, pasaje): el modelo devuelve un logit de relevancia util para reordenar candidatos.
- Re-ranking sobre resultados de un retriever de primera etapa: dise�ado para reordenar el top-30 (o top-K) producido por un embedding como `AITeamVN/Vietnamese_Embedding` o el modelo emparejado `EroEroz/zalo-legal-e5small-distill`.
- Manejo de pasajes largos mediante MaxP (ventanas de 512 tokens con solapamiento al 50% y agregacion por maximo).
- Salida en logits crudos con `torch.nn.Identity()` como funcion de activacion, adecuada para ordenar; no esta pensada como probabilidad calibrada.
- Soporte de tool calling, function calling, agentes multi-paso, vision, audio o thinking mode: no disponible (es un cross-encoder puro, no genera texto).
- Capacidades multilingues: restringido a vietnamita; no se declara soporte para otros idiomas.

## Casos de uso

- Busqueda juridica interna para despachos y asesorias en Vietnam: reordenar los articulos candidatos devueltos por un retriever vectorial (top-30) y priorizar los textos legales mas pertinentes a la consulta. El modelo reduce la tasa de articulos irrelevantes en la parte alta del ranking (hit@1 de 0,704 con MaxP frente a 0,708 del orden sin re-rank, en el test del autor).
- Asistentes de atencion legal en produccion: insertar el cross-encoder como segunda etapa tras un embedding para filtrar ruido antes de pasar el articulo a un LLM generativo, reduciendo coste de contexto en la etapa de generacion.
- Sistemas RAG sobre corpus normativo: usar el reranker como paso de reordenacion para mejorar la precision de los pasajes que se inyectan al LLM, especialmente cuando el corpus es grande (los autores reportan 61 425 articulos).
- Analisis de cumplimiento y compliance: dado un fragmento de texto legal y una descripcion de un caso, ordenar los articulos aplicables; util en revision documental masiva.
- Plataformas de e-learning juridico o preparacion de examenes: para preguntas en vietnamita, reordenar explicaciones y articulos de referencia antes de mostrarlos al estudiante.
- Sistemas de comunicacion regulatoria: dado un decreto nuevo, emparejar articulos con preguntas frecuentes de ciudadanos o profesionales en vietnamita, usando MaxP para articulos largos.
- Integracion en pipelines de evaluacion de retrievers: el modelo permite comparar el top-K de distintos embeddings reordenando los mismos candidatos con un coste de 110-225 ms por pregunta en T4.

## Benchmarks y rendimiento

Resultados en test (788 preguntas, reordenando el mismo top-30). Las filas entrenadas son media de 3 seeds. Latencia: mediana por pregunta en GPU Kaggle T4 (fp16), solo etapa de re-ranking.

| Reranker | nDCG@10 (512 / MaxP) | hit@1 (512 / MaxP) | ms/pregunta (512 / MaxP) |
|---|---:|---:|---:|
| Sin reranker (orden del embedding AITeamVN) | 0,832 | 0,708 | – |
| mMiniLM base | 0,704 / 0,753 | 0,529 / 0,567 | 108 / 217 |
| mMiniLM afinado con BCE por defecto | 0,723 / 0,812 | 0,582 / 0,670 | 108 / 226 |
| Este modelo (media 3 seeds) | 0,807 / 0,840 | 0,673 / 0,704 | 110 / 225 |
| Teacher (Vietnamese_Reranker) | 0,852 / 0,869 | 0,746 / 0,751 | 710 / 1258 |
| Teacher con 1024 tokens | 0,884 | 0,794 | 1555 |

Desglose por seed (MaxP, nDCG@10): s42 0,843; s43 0,836; s44 0,841.

## Requisitos de hardware

- VRAM estimada para inferencia: coherente con un modelo de 118M parametros; en fp16 se situa en el orden de 0,5 GB de pesos mas overhead de activaciones para batch y ventana 512, lo que cabe con holgura en GPUs consumer. No se publica una medicion especifica de VRAM.
- GPU recomendadas: el modelo se evaluo en una Kaggle T4 (fp16) con 110 ms por pregunta (512 tokens) y 225 ms con MaxP; funciona tambien en GPUs consumer tipo RTX 3060/4060/4090 sin problema por tamano.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM para inferencia fp16 por lotes moderados.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `huggingface_hub` para descarga por patron de seed (`allow_patterns=["s42/*"]`); despliegue con vLLM, llama.cpp, Ollama o TGI no disponible de forma nativa (no es un modelo generativo, sino un cross-encoder).
- Latencia y throughput estimados: mediana de 110 ms (512 tokens) y 225 ms (MaxP) por pregunta en T4 fp16, con batch no especificado (se reporta batch 16 en entrenamiento). Ajustar batch para throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (test) | Licencia | Disponible en |
|---|---:|---:|---:|---|---|
| `lenhanm1/zalo-legal-mminilm-distill` | 118M | 512 (MaxP para pasajes largos) | 0,840 (MaxP) | Apache-2.0 | HF |
| `AITeamVN/Vietnamese_Reranker` (teacher) | 568M | 1024 (hasta 512 en labels) | 0,869 (MaxP) / 0,884 (1024) | no disponible en la informacion | HF |
| `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (base) | 118M | 512 | 0,753 (MaxP) | no disponible en la informacion | HF |
| Orden de `AITeamVN/Vietnamese_Embedding` sin rerank | – | – | 0,832 | no disponible en la informacion | HF |

## Limitaciones y advertencias

- No iguala al teacher: el nDCG@10 con MaxP queda 0,026-0,033 por debajo del teacher con MaxP, y la equivalencia dentro de ±0,03 no se ha demostrado.
- La mejora sobre no aplicar rerank es marginal y no concluyente: +0,008 con MaxP, con intervalo de confianza al 95% por cluster de articulo de [-0,032, +0,056]. Con 512 tokens unicamente, el modelo queda por debajo del orden del embedding AITeamVN. Hay que validarlo sobre el retriever propio antes de usarlo en produccion.
- Los scores son logits crudos para ordenar; no son probabilidades calibradas. Aplicar sigmoid en fp16 puede saturar y producir empates.
- El teacher consumio solo 512 tokens al generar etiquetas, por lo que respuestas colocadas al final de articulos largos pueden haberse perdido durante el entrenamiento.
- La ventaja frente al fine-tuning con BCE refleja el conjunto de ajustes (funcion de perdida, learning rate y skip-top), no solo la funcion de perdida; la comparacion con BCE uso su configuracion por defecto.
- Entrenado y evaluado solo sobre texto legal vietnamita de un unico dataset; fuera de ese dominio o idioma el rendimiento no esta respaldado.
- No es asesoramiento legal.
- Advertencia de licencia: Apache-2.0 declarada siguiendo al base y al teacher; el dataset de GreenNode se publica bajo MIT. Si se redistribuye el modelo, conservar las atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/lenhanm1/zalo-legal-mminilm-distill
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Modelo emparejado (embedding, RQ1): https://huggingface.co/EroEroz/zalo-legal-e5small-distill
- Dataset: https://huggingface.co/datasets/GreenNode/zalo-ai-legal-text-retrieval-vn
- Teacher: https://huggingface.co/AITeamVN/Vietnamese_Reranker
- Embedding del retriever: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Notebook de reproduccion: https://www.kaggle.com/code/ltrngnhn/zalo-rq3-test?scriptVersionId=381923386
- Codigo y protocolo: https://github.com/Lenhan231/enterprise-knowledge-ai-agent/tree/dataset/trunglam-eval/artifacts/zalo-legal/rq3
