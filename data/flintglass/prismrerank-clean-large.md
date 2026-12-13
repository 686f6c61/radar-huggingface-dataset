# flintglass/PrismRerank-Clean-Large

## Resumen

PrismRerank-Clean-Large es un cross-encoder de reranking en ingles desarrollado por Flintglass Labs, afinado a partir de `answerdotai/ModernBERT-large`. Con 395,8 millones de parametros y una ventana de contexto de 8192 tokens, su funcion es reordenar un conjunto de candidatos recuperados por un motor de busqueda vectorial o lexico, asignando a cada par consulta-documento una puntuacion de relevancia. El modelo se distribuye con licencia Apache-2.0 y pesos en safetensors y ONNX, incluida una variante cuantizada a int8.

El aspecto mas destacado de esta ficha es la trazabilidad de los datos: el autor declara que el entrenamiento se ha realizado exclusivamente sobre corpus sinteticos propios (`PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), sin MS MARCO, sin destilacion de otros rerankers y sin inspeccion de los conjuntos de test de BEIR durante la seleccion de checkpoint. Esto lo convierte en un caso poco habitual dentro del ecosistema de rerankers, donde la mayoria de los modelos publicados arrastran procedencia de MS MARCO.

La relevancia practica del modelo esta en su equilibrio: alcanza resultados perfectos en los conjuntos de evaluacion in-distribution del autor y mantiene un rendimiento razonable en zero-shot sobre BEIR-3 (41,97 de media), aunque por debajo de `BAAI/bge-reranker-v2-m3` (49,82). Es, por tanto, un candidato interesante para pipelines de RAG en ingles donde se priorice una licencia limpia y se disponga de datos propios para validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT-large (transformer encoder bidireccional con atencion alterna local/global) |
| Parametros totales | 395.832.321 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | FP32, INT8 (QUInt8 per-channel, exportado en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8 cuantizado) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder clasico: recibe el par (consulta, documento) concatenado y produce una puntuacion escalar de relevancia. La base es ModernBERT-large, un encoder bidireccional con RoPE, atencion alterna local (128 tokens) y global, y preentrenamiento exclusivamente MLM. El autor subraya que la base no ha visto MS MARCO, lo que refuerza la limpieza de la procedencia.

El ajuste fino se realizo sobre 39.494 grupos de recuperacion extraidos de los tres corpus PrismRetrieve, combinando negativos duros topicales con negativos aleatorios faciles del propio corpus y `label_smoothing=0.05`. La funcion de perdida combina Listwise Cross-Entropy con BCE calibrada, sin destilacion de profesor. El checkpoint final (step 1233, epoca 1.0) se selecciono unicamente sobre 1.753 grupos de validacion (`val sel_score=0.9990`), sin consultar BEIR ni los conjuntos de test. La evaluacion comparativa se realizo a `max_length=4096` en Clean, `max_length=1024` en Hard y `max_length=512` sobre pools Top-20 generados con `bge-m3` en BEIR-3.

## Capacidades

- Reranking de pares consulta-documento en ingles con puntuacion calibrada.
- Manejo de documentos largos gracias a la ventana de 8192 tokens, util para pasajes extensos o concatenaciones multi-pasaje.
- Evaluacion zero-shot sobre dominios no vistos (BEIR) con rendimiento moderado.
- Exportacion ONNX lista para inferencia en CPU, con variante INT8 que mantiene paridad de ranking (Pearson 0,92332 frente a FP32).
- Integracion como segunda etapa en pipelines retrieve-then-rerank.
- No soporta tool calling, agentes, vision ni generacion de texto: es exclusivamente un modelo de ranking.

## Casos de uso

- RAG sobre documentacion tecnica en ingles: se recuperan 20-50 candidatos con un bi-encoder y se reordenan con PrismRerank-Clean-Large antes de pasarlos al generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial interna: reordenar resultados de un indice lexico o vectorial sobre corpus propios, validando previamente con una muestra del dominio para confirmar que el modelo generaliza.
- Filtrado de duplicados ynear-duplicates: usar la puntuacion del cross-encoder para descartar pasajes redundantes antes de la sintesis.
- Preguntas sobre documentos largos: la ventana de 8192 tokens permite puntuar secciones extensas sin trocear en exceso, reduciendo la perdida de contexto.
- Evaluacion de calidad de recuperacion: emplear el modelo como juez de relevancia en experimentos A/B de motores de busqueda.
- Despliegue en CPU con ONNX INT8: entornos sin GPU donde se necesita reranking en produccion; la latencia medida es de 319,81 ms por par de 256 tokens, adecuada para volumenes moderados.
- Anonimizacion de dependencias: sustitucion de `bge-reranker-v2-m3` en productos que requieran una cadena de procedencia Apache-2.0 sin MS MARCO.

## Benchmarks y rendimiento

Resultados publicados por el autor en `eval_suite_results.json`. Clean y Hard son conjuntos in-distribution; BEIR-3 es zero-shot sobre pools Top-20 de `bge-m3`.

| Modelo | Clean Top-1 | Clean Multi | Clean LongDoc | Hard Top-1 | Hard MRR | SciFact | NFCorpus | FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-reranker-v2-m3` | 96,99% | 97,03% | 96,94% | 98,50% | 99,25% | 71,86 | 33,82 | 43,77 | 49,82 |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 53,51% | 62,38% | 39,80% | 70,38% | 84,64% | 69,10 | 34,16 | 39,66 | 47,64 |
| `flintglass/PrismRerank-Clean-Small` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 61,11 | 27,55 | 27,98 | 38,88 |
| `flintglass/PrismRerank-Clean-Multilingual` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 56,23 | 26,35 | 25,94 | 36,17 |
| `flintglass/PrismRerank-Clean-Large` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 68,20 | 28,44 | 29,27 | 41,97 |

Rendimiento ONNX en CPU (256 tokens): FP32 331,59 ms por par; INT8 319,81 ms por par.

## Requisitos de hardware

- VRAM para FP32: aproximadamente 1,6 GB de pesos mas activaciones; con contexto de 8192 tokens y batch moderado, entre 4 y 8 GB en GPU.
- VRAM para INT8: alrededor de 1,3 GB de pesos; cabe holgadamente en GPUs consumer.
- GPUs recomendadas: RTX 3060 12 GB o superior para lotes grandes; A100/H100 solo si se necesita throughput muy alto con lotes de cientos de pares.
- Cabe en cualquier GPU consumer con 8 GB o mas; tambien en CPU via ONNX.
- Despliegue: ONNX Runtime (incluido en el repo), `optimum`, `sentence-transformers` con `CrossEncoder`, `vLLM` no aplica (no es generativo), `llama.cpp` no soporta esta arquitectura.
- Latencia: 319,81 ms por par de 256 tokens en CPU con INT8; en GPU el throughput escala con el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-3 Avg | Licencia | Procedencia MS MARCO |
|---|---:|---:|---:|---|---|
| `flintglass/PrismRerank-Clean-Large` | 395,8 M | 8192 | 41,97 | Apache-2.0 | No |
| `BAAI/bge-reranker-v2-m3` | ~568 M | 8192 | 49,82 | Apache-2.0 | Si |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22,7 M | 512 | 47,64 | Apache-2.0 | Si |

`bge-reranker-v2-m3` sigue siendo la referencia en zero-shot BEIR y en contexto largo. PrismRerank-Clean-Large compite en limpieza de procedencia y en resultados in-distribution, pero pierde entre 7 y 8 puntos de media en BEIR-3 frente a bge y algo mas de 5 frente al MiniLM pequeno.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Rendimiento zero-shot por debajo de `bge-reranker-v2-m3` en BEIR-3; no es un sustituto directo sin validacion en el dominio objetivo.
- Los resultados perfectos en Clean y Hard son in-distribution y no deben extrapolarse a produccion.
- Riesgo de sobreajuste a los corpus sinteticos PrismRetrieve; la generalizacion a dominios muy distintos (legal, medico, codigo) no esta demostrada.
- Sin datos publicados sobre sesgos; al ser un encoder de ranking, hereda los sesgos de ModernBERT-large y de los corpus sinteticos.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion independiente de la comunidad.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas fuera del ranking.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos de los corpus PrismRetrieve si se redistribuyen datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismRerank-Clean-Large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Reranker de referencia: https://huggingface.co/BAAI/bge-reranker-v2-m3
