# BobClawblaw/NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned es una cuantizacion EXL3 a 3,0 bits por peso (codebook `mcg`) con poda de neuronas muertas del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario BobClawblaw. El modelo conserva la arquitectura MoE completa del original (422B parametros totales, 24B activos) pero elimina 22.140.113 neuronas de expertos enrutados identicamente muertas (16,76 % de los parametros enrutados, 68,01B), lo que reduce el checkpoint a 138,20 GiB en disco: un 23,4 % menos que la variante de 4,0 bpw y un 42,7 % menos que el MXFP4 upstream.

El objetivo declarado es ejecutar el modelo completo con contexto nativo de 1M tokens, vision Pixtral de 30 capas, decodificacion especulativa MTP y salida estructurada xgrammar en hardware de consumo y estaciones de trabajo: un par de NVIDIA DGX Spark (GB10, 2x128 GB unificados) o un Apple M5 Ultra de 512 GB. La cuantizacion preserva en BF16/F32 la torre de vision, el indexador DSA, router, proyecciones up/down, embeddings y LM head, aplicando EXL3 solo a los expertos enrutados (coseno 0,9906 en la comprobacion puntual).

Es relevante porque demuestra que un MoE de 422B puede caber en 82 GiB de VRAM agregada con 25-28 GiB libres por nodo, manteniendo recall exacto de aguja en 991.712 tokens y decodificacion especulativa de hasta 48,9 tok/s en DGX Spark y 96,5 tok/s en M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower Pixtral de 30 capas, indexador DSA y MTP para decodificacion especulativa |
| Parametros totales | 422B (tras poda de 68,01B de parametros enrutados muertos) |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (1M nativo, NoPE + DSA topk=2048) |
| Tipos de cuantizacion | EXL3 3,0 bpw con codebook `mcg`; variante hermana a 4,0 bpw disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | EXL3 (checkpoint de 138,20 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview` (commit `5941d164b2d55751022d52304750b9878eafac29`). La arquitectura subyacente es un transformer MoE con 512 expertos enrutados por capa, torre de vision Pixtral de 30 capas, indexador DSA para atencion dispersa y modulo MTP (multi-token prediction) para decodificacion especulativa bit-exacta. El contexto nativo es de 1.048.576 tokens mediante NoPE y DSA con `topk=2048`.

El proceso de cuantizacion combina dos tecnicas: poda de neuronas muertas (se eliminan 22.140.113 neuronas de expertos enrutados que nunca se activan, un 16,76 % de los parametros enrutados) y cuantizacion EXL3 a 3,0 bpw con codebook `mcg`. Las capas sensibles (torre de vision, indexador DSA, router, proyecciones up/down, embeddings y LM head) se mantienen en BF16/F32 sin cuantizar. La verificacion puntual sobre expertos enrutados reporta un coseno de 0,9906 frente al modelo original.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo Thinking On verificado (5/5 first-shot clean en la suite de demos WebGL2).
- Capacidades de vision: pipeline `image-text-to-text` con torre Pixtral de 30 capas, 6/6 en checks de vision.
- Generacion de codigo (54,7 tok/s en modo code con decodificacion especulativa en DGX Spark; 109,1 tok/s en M5 Ultra).
- Matematicas: 49/50 en GSM8K segun la cualificacion del autor.
- Tool calling y function calling: 5/5 en checks de herramientas.
- Salida estructurada mediante xgrammar (18/18 en checks estructurados, 62,2 tok/s en DGX Spark).
- Razonamiento agentico: `agentic-hermes` PASS en 29,9 s.
- Contexto largo real: 3/3 recall exacto de aguja en 991.712 tokens.
- Decodificacion especulativa MTP bit-exacta (4/4 EXACT).
- Prompt caching y soporte multilingue: no disponible.

## Casos de uso

- Analisis de repositorios y documentos extensos: con 1M de contexto nativo y recall verificado a 991.712 tokens, el modelo puede ingerir bases de codigo completas o expedientes legales largos sin troceado, manteniendo coherencia entre secciones distantes.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada xgrammar, lo que permite integrarlo en pipelines de CI/CD para generar parches, tests o migraciones con formato garantizado.
- Agentes autonomos multi-paso: el modo agentico (`agentic-hermes` PASS) y el razonamiento Thinking On lo hacen adecuado para tareas que requieren planificacion, uso de herramientas y verificacion intermedia.
- Atencion al cliente con vision: el pipeline `image-text-to-text` permite procesar capturas, facturas o documentos adjuntos en conversaciones multi-turno con contexto largo.
- Asistencia matematica y analisis cuantitativo: el 49/50 en GSM8K y el modo Thinking On lo habilitan para resolucion de problemas paso a paso en entornos educativos o financieros.
- Despliegue en estaciones de trabajo Apple Silicon: la variante para M5 Ultra de 512 GB alcanza 96,5 tok/s especulativos con 96 % de memoria libre en reposo, adecuada para prototipado local sin GPU dedicada.
- Inferencia distribuida en clústeres pequenos: en 2x DGX Spark sobre RoCE RDMA el modelo ocupa 81,94/78,88 GiB por nodo con 25-28 GiB libres, permitiendo co-alojar servicios auxiliares en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | 2x DGX Spark (CUDA SM12.1, RoCE) | 1x Apple M5 Ultra (512 GB, Metal 4 NAX) |
|---|---:|---:|
| VRAM / carga en frio | 81,94 / 78,88 GiB (25-28 GiB libres/nodo), 48,8 s | 138,2 GiB pesos + 32 GiB cache (96 % libre en reposo), 43,4 s |
| Decodificacion especulativa (cool / hot) | 48,9 / 41,2 tok/s (1,86x vs 26,3 plain; 62,2 estructurado; 54,7 codigo; 4/4 EXACT) | 96,5 tok/s (1,85x vs 52,3 plain; 112,1 estructurado; 109,1 codigo; 4/4 EXACT) |
| Prefill en frio (cool peak / hot 4,4K-35K) | 1.466 @ 30,8K / 1.362 @ 61,6K (991 / 1.089 / 1.125 / 1.246,5 hot quick) | 1.622 / 1.808 / 1.905 / 1.919,0 tok/s (35K en 18,24 s) |
| Recall de aguja en 1M (991.712 tok) | 3/3 (100,0 %) @ 561,6 tok/s (1.765,98 s, 18,2 tok/s decode a 992K, 24/45 MTP) | Contexto nativo 1M NoPE + DSA topk=2048 |
| TTFT prompt corto (warm / hello) | 98 ms / 99 ms | no disponible |
| Cualificacion | 10/10 logica off y on, 49/50 GSM8K, 48/57 MMLU, 6/6 vision, 18/18 estructurado, 5/5 tools, 9/9 sampling, agentic-hermes PASS en 29,9 s | 6/10 clean, 4/5 Thinking, 9/10 renderizado en suite WebGL2 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, etc.) mas alla de los checks de cualificacion del autor.

## Requisitos de hardware

- VRAM estimada: 138,20 GiB de pesos en disco; en 2x DGX Spark ocupa 81,94 GiB (Rank 0) y 78,88 GiB (Rank 1) con 25-28 GiB libres por nodo.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, 2x128 GB unificados) con 200 GbE RoCE RDMA; Apple M5 Ultra con 512 GB de memoria unificada y Metal 4 NAX.
- GPU de consumo: no cabe en GPUs consumer individuales (RTX 4090, etc.) por el tamano del checkpoint; requiere configuracion multi-nodo o memoria unificada de gran capacidad.
- Opciones de despliegue: motor TensorFold (`cantkow/TensorFold` @ `b3d747e9ee`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT de 98-99 ms en prompt corto; decodificacion especulativa de 48,9 tok/s (DGX Spark) y 96,5 tok/s (M5 Ultra); prefill de hasta 1.919 tok/s (M5 Ultra) y 1.466 tok/s (DGX Spark).
- Carga en frio: 48,8 s en DGX Spark, 43,4 s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned | 422B totales / 24B activos | 1M | EXL3 3,0 bpw, 138,20 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (BobClawblaw) |
| NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned | 422B totales / 24B activos | 1M | EXL3 4,0 bpw, 180,51 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (BobClawblaw) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | 1M | MXFP4 upstream, ~241 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral) |

La variante de 3,0 bpw reduce el tamano un 23,4 % frente a la de 4,0 bpw y un 42,7 % frente al MXFP4 upstream, a cambio de una perdida de precision en expertos enrutados (coseno 0,9906) y de la eliminacion de neuronas muertas. No se dispone de comparativas con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- La poda de neuronas muertas elimina un 16,76 % de los parametros enrutados; aunque se verifico que eran identicamente inactivos, puede afectar a dominios poco representados en las pruebas del autor.
- La cuantizacion EXL3 a 3,0 bpw introduce perdida de precision en expertos enrutados (coseno 0,9906), lo que puede degradar tareas sensibles a matices finos.
- Los benchmarks publicados son checks de cualificacion del autor, no evaluaciones estandar completas; el MMLU reportado es 48/57 y no debe interpretarse como MMLU completo.
- Riesgo de alusinacion no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones que deben revisarse antes de uso comercial.
- Requiere hardware especializado (2x DGX Spark o M5 Ultra de 512 GB); no es desplegable en GPUs consumer individuales.
- El motor de inferencia es TensorFold, un proyecto del autor; no hay soporte confirmado en vLLM, llama.cpp ni Ollama.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/NemoChonk-Flash-422B-A24B-EXL3-3bpw-Pruned
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante 4,0 bpw: https://huggingface.co/BobClawblaw/NemoChonk-Flash-422B-A24B-EXL3-4bpw-Pruned
- Motor TensorFold: https://github.com/cantkow/TensorFold
- Receta 2x DGX Spark (GitHub): https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks
- Receta M5 Ultra (GitHub): https://github.com/cantkow/nemochonk-flash-422b-exl3-3bpw-m5-ultra
- Dossier 2x Spark (quick): https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/20261222-023143-quick/
- Dossier 2x Spark (speculative): https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/20261222-113436-speculative/
- Galeria WebGL2 2x Spark: https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/20261222-025857-demo/
- Dossier M5 Ultra (quick): https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-3bpw-pruned-m5/20261222-023114-quick/
- Galeria WebGL2 M5 Ultra: https://recipes.c21r.com/target/nemochonk-flash-422b-exl3-3bpw-pruned-m5/20261222-024254-demo/
- Recipe Hub 2x Spark: https://recipes.c21r.com/recipe/nemochonk-flash-422b-exl3-3bpw-2x-dgx-sparks/
- Recipe Hub M5 Ultra: https://recipes.c21r.com/recipe/nemochonk-flash-422b-exl3-3bpw-m5-ultra/
- Logic Gate 2x Spark: https://recipes.c21r.com/logic/nemochonk-flash-422b-exl3-3bpw-pruned-2xspark/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/nemochonk-flash-422b-exl3-3bpw-pruned-m5/
