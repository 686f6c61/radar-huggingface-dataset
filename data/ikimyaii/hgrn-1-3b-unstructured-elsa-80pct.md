# ikimyaii/HGRN-1.3B-unstructured-ELSA-80pct

## Resumen

HGRN-1.3B-unstructured-ELSA-80pct es un modelo de lenguaje derivado de fla-hub/hgrn-1.3B-100B al que se le ha aplicado una poda no estructurada del 80% mediante el metodo ELSA (paper arXiv:2510.01650). Lo publica el usuario ikimyaii como linea base para su propio metodo de poda, EHWS, y sirve para comparar estrategias de compresion sobre arquitecturas lineales recurrentes. El modelo conserva 1.364.396.032 parametros en disco, aunque el 80% de los pesos de las capas internas son ceros almacenados, no eliminados.

La relevancia es metodologica: no es un modelo pensado para produccion, sino un artefacto de investigacion que permite medir el coste en calidad de una poda agresiva no estructurada frente a alternativas semiestructuradas. La perplexity en WikiText-2 sube de 11,81 (denso) a 53,92, y la precision media zero-shot cae de 0,4376 a 0,3684 en siete tareas de lm-evaluation-harness.

La arquitectura base es HGRN (Hierarchically Gated Recurrent Network), una red recurrente con compuertas jerarquicas de la familia de los modelos lineales de flash-linear-attention, entrenada originalmente sobre 100B tokens. El contexto, los idiomas y la licencia no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (red recurrente con compuertas jerarquicas, familia flash-linear-attention) |
| Parametros totales | 1.364.396.032 (pesos con ceros incluidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/hgrn-1.3B-100B, un transformer recurrente lineal con compuertas jerarquicas entrenado sobre 100B tokens. Sobre esa base se aplico el codigo oficial de ELSA con proyeccion por capa (`--admm_comparison_group=layer`), usando un umbral de magnitud unico por capa, de modo que cada fila acaba con un numero distinto de valores no nulos. Embeddings y lm_head no se podan. Los ceros se almacenan fisicamente en los pesos, por lo que el ahorro de memoria en inferencia es nulo salvo que se aplique un formato disperso.

La configuracion del proceso de poda fue: learning rate 2e-4, lambda 1e-2, Adam con beta2 0.95, 4.096 pasos ADMM con z-step cada 32 pasos, batch 8 con acumulacion 1x8, precision bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0. El entrenamiento completo tardo 5,2 horas en una A100 de 40 GB. La dispersion medida es del 80,00% exacto, pero las filas no estan balanceadas: la fila mas densa tiene de media 3,31 veces mas valores no nulos que la media (peor capa: 4,90x), comprobado en las 168 capas.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base HGRN-1.3B.
- Razonamiento basico y respuesta a preguntas de opcion multiple, con degradacion notable respecto al denso.
- No hay evidencia de soporte de tool calling ni function calling en la informacion disponible.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues: no documentadas.
- No dispone de modo thinking, vision ni audio.
- El modelo esta pensado como artefacto de evaluacion de poda, no como asistente general.

## Casos de uso

- Investigacion sobre poda de redes: sirve como referencia reproducible de ELSA no estructurado al 80% sobre HGRN-1.3B, con hiperparametros y semilla documentados, para comparar contra metodos propios como EHWS.
- Estudio del desbalanceo de filas en poda no estructurada: permite analizar como un umbral por capa genera filas con hasta 4,90x mas no nulos que la media y su impacto en la calidad.
- Evaluacion de pipelines de perplexity: util para validar implementaciones de evaluacion en WikiText-2 y C4 contra cifras publicadas (53,92 y 36,93).
- Analisis de degradacion por tarea: las siete tareas zero-shot permiten estudiar que capacidades se pierden antes con dispersion alta (arc_easy cae de 0,5644 a 0,3822; rte apenas baja de 0,5379 a 0,5307).
- Reproduccion de experimentos ADMM: el detalle de pasos, lambda y batch permite replicar el proceso en una sola A100 de 40 GB en unas 5 horas.
- Comparacion de esquemas de poda: junto a las variantes semiestructuradas del mismo autor (EHWS y ELSA row-wise), forma un conjunto controlado para estudiar el compromiso entre dispersion estructurada y no estructurada.

## Benchmarks y rendimiento

Perplexity (fp16, conjuntos de test de WikiText-2 y C4 segun el protocolo ELSA):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| EHWS row-wise 80% | 40,31 | 29,82 |
| ELSA row-wise 80% | 58,79 | 40,30 |
| Este modelo (ELSA unstructured 80%) | 53,92 | 36,93 |

Precision zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,1894 |
| arc_easy | 0,5644 | 0,3822 |
| boolq | 0,5758 | 0,5318 |
| hellaswag | 0,3828 | 0,2907 |
| openbookqa | 0,2300 | 0,1500 |
| rte | 0,5379 | 0,5307 |
| winogrande | 0,5288 | 0,5043 |
| media | 0,4376 | 0,3684 |

Reevaluacion con el pipeline EHWS sobre los mismos pesos: WikiText-2 54,01 y C4 36,94, coherente con la cifra original.

## Requisitos de hardware

- VRAM estimada: al almacenarse los ceros en los pesos, el modelo ocupa como un denso de 1,3B; en bf16/fp16 ronda los 2,7 GB de pesos mas overhead de activaciones y cache.
- El repo ocupa 5,5 GB, lo que sugiere pesos en bf16 o fp16 con algun overhead adicional.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras.
- GPU de referencia usada en la poda: A100 40 GB (5,2 horas para el proceso ADMM).
- Despliegue: requiere el paquete `flash-linear-attention` y `trust_remote_code=True` con transformers. No hay evidencia de soporte en vLLM, llama.cpp u Ollama; al ser HGRN y no un transformer estandar, el soporte en esos motores es dudoso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dispersion | WikiText-2 | C4 | Media zero-shot | Licencia |
|---|---|---|---|---|---|---|
| Este modelo | 1,3B | 80% no estructurada | 53,92 | 36,93 | 0,3684 | no disponible |
| HGRN-1.3B-semi-structured-ELSA-80pct | 1,3B | 80% row-wise | 58,79 | 40,30 | no disponible | no disponible |
| HGRN-1.3B-semi-structured-EHWS-80pct | 1,3B | 80% row-wise | 40,31 | 29,82 | no disponible | no disponible |
| fla-hub/hgrn-1.3B-100B (denso) | 1,3B | 0% | 11,81 | 16,09 | 0,4376 | no disponible |

Frente a los esquemas row-wise, la poda no estructurada de ELSA queda por delante de la variante ELSA row-wise en perplexity pero muy por detras de EHWS row-wise. La comparacion con modelos de otra familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad muy degradada: la perplexity en WikiText-2 es 4,6 veces la del denso y la media zero-shot cae unos 7 puntos porcentuales.
- Los ceros se almacenan en los pesos, por lo que no hay reduccion real de memoria ni de computo en inferencia estandar; el beneficio solo aparece con kernels dispersos.
- Fuerte desbalanceo de filas (hasta 4,90x en la peor capa), lo que complica cualquier explotacion estructurada de la dispersion.
- Sin informacion sobre licencia: no se puede asumir uso comercial permitido.
- Sin informacion sobre idiomas, sesgos o datos de alineacion (RLHF/DPO) del modelo base.
- Riesgo alto de alucinacion y errores factuales dado el nivel de perplexity.
- Resultados de una sola ejecucion con semilla 0; no hay intervalos de confianza.
- No apto para produccion: es un artefacto de investigacion para comparar metodos de poda.
- Requiere `flash-linear-attention` y `trust_remote_code`, lo que anade dependencias fragiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-80pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Variante ELSA row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-80pct
- Variante EHWS row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-80pct
- Variante con lambda 1e-3: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-80pct-lam1e-3
- Paper ELSA: https://arxiv.org/abs/2510.01650
- Codigo EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
