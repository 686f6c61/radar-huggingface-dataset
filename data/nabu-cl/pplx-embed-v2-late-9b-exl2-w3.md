# Nabu-CL/pplx-embed-v2-late-9b-exl2-W3

## Resumen

pplx-embed-v2-late-9b-exl2-W3 es una cuantizacion de 3 bits en formato EXL2 del modelo de recuperacion de informacion `perplexity-ai/pplx-embed-v2-late-9b` de Perplexity AI. Lo publica el usuario Nabu-CL como "Standard EXL2 W3", pensado explicitamente como linea base de comparacion frente a su propia variante "Nabu W3". No es un modelo generativo: es un encoder de recuperacion por interaccion tardia (late interaction) con puntuacion MaxSim, orientado a busqueda semantica, RAG y descubrimiento de documentos.

El modelo base tiene aproximadamente 9.000 millones de parametros, de los cuales 6,9185 mil millones estan cuantizados a 3 bits fijos (grupo de 128) y 1,4747 mil millones se conservan en FP16 (torre de vision, cabeza de retrieval y otros residuos). El artefacto empaquetado ocupa 5,58 GB frente a los 16,81 GB de la referencia FP16, una reduccion de aproximadamente el 66,8 % en disco. La tasa efectiva empaquetada es de 3,037 bits por peso cuantizado.

Su relevancia es doble: por un lado ofrece una alternativa de almacenamiento reducido para despliegues de retrieval a gran escala; por otro, documenta con detalle su perdida de fidelidad frente a FP16 (92,13 % de fidelidad media en nDCG@10 sobre 13 tareas NanoBEIR), lo que lo convierte en una referencia util para equipos que evaluan metodos de cuantizacion. El formato es propietario y requiere un runtime CUDA especifico, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de interaccion tardia (late interaction) con puntuacion MaxSim; incluye torre de vision en FP16 |
| Parametros totales | ~9.000 millones (6,9185 mil millones cuantizados + 1,4747 mil millones en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL2 fijo a 3 bits, group size 128; tasa efectiva 3,037 bits por peso cuantizado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | EXL2 empaquetado propietario (`skq_pplx_exl2_text_w3_v1`), no safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base es un encoder de recuperacion por interaccion tardia: genera representaciones multivector por documento y consulta, y las compara mediante MaxSim (suma de similitudes maximas token a token). La cuantizacion afecta a 248 modulos lineales bajo `language_model.layers`, mientras que la torre de vision, la cabeza de retrieval de Sentence Transformers y el resto de componentes residuales permanecen en FP16. El artefacto incluye pesos empaquetados, residuos FP16 y metadatos.

La calibracion de la cuantizacion se realizo con 32 secuencias de texto del split de entrenamiento de `Salesforce/wikitext` (`wikitext-2-raw-v1`), muestreadas con semilla 42 y longitud maxima de 512 tokens. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La revision del modelo base empleada es `0f49a9977fe06b83377d598094c5c0204ce18ad9`.

## Capacidades

- Recuperacion de informacion por interaccion tardia con MaxSim para busqueda semantica y reranking.
- Generacion de embeddings multivector para consultas y documentos (feature-extraction).
- Soporte de RAG (retrieval-augmented generation) como componente de recuperacion.
- Descubrimiento de documentos y busqueda a escala sobre corpus textuales.
- Incluye torre de vision en FP16 en el modelo base, aunque la model card no documenta tareas multimodales especificas para esta variante.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Busqueda semantica a escala: el artefacto de 5,58 GB permite distribuir el indice de recuperacion con menos almacenamiento y ancho de banda que la referencia FP16, adecuado para equipos con restricciones de infraestructura.
- RAG en produccion con presupuesto de memoria ajustado: al reducir el peso en disco un 66,8 %, se puede desplegar el encoder junto al generador en nodos con VRAM limitada, aceptando una perdida de fidelidad de ranking de aproximadamente el 8 % frente a FP16.
- Linea base de evaluacion de cuantizacion: util para equipos que comparan metodos de compresion, ya que la model card publica fidelidad por tarea y tiempos de evaluacion medidos.
- Descubrimiento de documentos cientificos: los resultados en SciFact (nDCG@10 de 0,8014 en el split de 300 consultas) lo hacen viable para busqueda sobre literatura tecnica.
- Busqueda en dominios de preguntas y respuestas: los resultados en nq (0,8022) y quoraretrieval (0,9432) sugieren un uso razonable en recuperacion de respuestas factuales.
- Reranking de candidatos en pipelines de busqueda: la puntuacion MaxSim permite reordenar resultados de un primer recuperador lexical o denso.
- Evaluacion comparativa interna: sirve como referencia estandar W3 frente a la variante Nabu W3 del mismo autor en experimentos de cuantizacion.

## Benchmarks y rendimiento

Resultados sobre 13 tareas NanoBEIR con `MultiVectorNanoBEIREvaluator` de Sentence Transformers y puntuacion MaxSim (aproximadamente 50 consultas por subconjunto, medias equitativas):

| Variante | nDCG@10 medio | Fidelidad vs FP16 | Tamano del artefacto |
|---|---:|---:|---|
| Referencia FP16 | 0,6854 | 100 % | 16,81 GB (15,65 GiB) |
| Nabu W3 | 0,6870 | 98,56 % | 5,58 GB (5,19 GiB) |
| Standard EXL2 W3 | 0,6662 | 92,13 % | 5,58 GB (5,19 GiB) |

Desglose por tarea (nDCG@10):

| Tarea NanoBEIR | FP16 | Nabu W3 | Standard W3 |
|---|---:|---:|---:|
| arguana | 0,7269 | 0,7386 | 0,4929 |
| climatefever | 0,3596 | 0,3489 | 0,3770 |
| dbpedia | 0,7307 | 0,7311 | 0,7005 |
| fever | 0,9274 | 0,9267 | 0,8820 |
| fiqa2018 | 0,6687 | 0,6790 | 0,6342 |
| hotpotqa | 0,9123 | 0,9097 | 0,8856 |
| msmarco | 0,5964 | 0,6175 | 0,6365 |
| nfcorpus | 0,4393 | 0,4331 | 0,4129 |
| nq | 0,7982 | 0,7967 | 0,8022 |
| quoraretrieval | 0,9253 | 0,9419 | 0,9432 |
| scidocs | 0,4619 | 0,4505 | 0,4402 |
| scifact | 0,8548 | 0,8593 | 0,8207 |
| touche2020 | 0,5090 | 0,4975 | 0,6325 |

Evaluacion adicional sobre datos completos:

| Prueba | Resultado |
|---|---|
| SciFact, 300 consultas, Standard W3 | nDCG@10 = 0,8014 |
| SciFact, 300 consultas, Nabu W3 | nDCG@10 = 0,8154 |
| SciFact, 300 consultas, FP16 | nDCG@10 = 0,8112 |
| ArguAna, 1.349 consultas emparejadas, Nabu W3 vs Standard W3 | +0,0875 nDCG@10, IC 95 % [+0,0784, +0,0968] |
| Tiempo de evaluacion SciFact completa (A100 MIG 19,625 GiB), Standard W3 | ~5.177 s |
| Tiempo de evaluacion SciFact completa, FP16 | ~898 s |

La fidelidad se calcula como `100 × (1 − media_t(|score_t − FP16_t| / FP16_t))`. El intervalo de confianza bootstrap para Nabu W3 menos FP16 en SciFact fue [−0,0031, +0,0121], que incluye cero.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 5,58 GB en disco; en memoria, los pesos empaquetados mas los residuos FP16 requieren aproximadamente 6-7 GB, aunque el runtime puede añadir overhead. La evaluacion documentada se ejecuto en una asignacion MIG de A100 con 19,625 GiB visibles.
- GPU recomendadas: NVIDIA A100 (incluida MIG), H100; requiere CUDA y el runtime Nabu-Q.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU consumer, aunque el tamano del artefacto lo haria teoricamente viable en tarjetas con 8-12 GB. La dependencia de ExLlamaV2 y del loader `skq.pplx_embed_v2_exl2` limita la compatibilidad.
- Opciones de despliegue: exclusivamente el loader propietario `skq.pplx_embed_v2_exl2` con PyTorch CUDA, `sentence-transformers==6.0.0`, `transformers==5.4.0`, `safetensors>=0.4.5` y ExLlamaV2 en el commit `7dc12af3a81f34ac3f27cd7602ed539b638933ca`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican metricas por peticion. Los tiempos de evaluacion completa de SciFact (5.177 s para Standard W3 frente a 898 s para FP16) indican un coste de inferencia notablemente superior al de la referencia en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (NanoBEIR) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Standard EXL2 W3 (este) | ~9.000 M (3 bits) | No disponible | 0,6662 | MIT | HF, formato propietario |
| Nabu W3 | ~9.000 M (3 bits) | No disponible | 0,6870 | No disponible | HF |
| pplx-embed-v2-late-9b FP16 | ~9.000 M (FP16) | No disponible | 0,6854 | No disponible | HF |
| Otros encoders de retrieval de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Perdida de fidelidad de ranking: 92,13 % de fidelidad media frente a FP16, con degradacion severa en arguana (0,4929 frente a 0,7269, una caida de 0,234 puntos de nDCG@10).
- Formato propietario: requiere el runtime Nabu-Q y el loader `skq.pplx_embed_v2_exl2`; no es portable a stacks estandar de inferencia.
- Dependencia de versiones concretas de librerias (`transformers==5.4.0`, `sentence-transformers==6.0.0`, commit especifico de ExLlamaV2), lo que complica el mantenimiento en produccion.
- Calibracion limitada: solo 32 secuencias de wikitext-2 con longitud maxima de 512 tokens; puede no representar dominios especializados.
- Incompatibilidad funcional: no genera texto, no soporta tool calling ni agentes; su uso esta restringido a recuperacion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Coste de inferencia elevado: el tiempo de evaluacion de SciFact es aproximadamente 5,8 veces mayor que FP16 en el mismo entorno.
- Sin descargas ni validacion comunitaria (0 descargas, 1 like en el momento de la consulta); ausencia de soporte externo.
- Licencia MIT declarada, pero la licencia del modelo base no se especifica en la informacion disponible; conviene verificar antes de uso comercial.
- Riesgo de sesgos del corpus de entrenamiento original no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nabu-CL/pplx-embed-v2-late-9b-exl2-W3
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Referencia arXiv citada en los tags: arxiv:2610.29523
- ExLlamaV2 (commit requerido): https://github.com/turboderp-org/exllamav2/tree/7dc12af3a81f34ac3f27cd7602ed539b638933ca
- Dataset de calibracion: https://huggingface.co/datasets/Salesforce/wikitext
- BENCHMARKS.md: referenciado en la model card dentro del repositorio del modelo (no se proporciona URL directa).
