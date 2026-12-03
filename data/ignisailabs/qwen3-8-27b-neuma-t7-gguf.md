# IgnisAILabs/Qwen3.8-27B-Neuma-T7-GGUF

## Resumen

Qwen3.8-27B-Neuma-T7 es un ajuste fino del modelo base Qwen3.8-27B (27.320.697.856 parametros segun safetensors) publicado por Ignis AI Labs bajo licencia Apache-2.0. El modelo se distribuye exclusivamente en formato GGUF cuantizado, orientado a inferencia local con llama.cpp y Ollama, y esta especializado en razonamiento deductivo y abductivo de tipo investigador, forense de datos en formatos crudos (ledgers CSV, logs JSONL ruidosos, dumps multi-documento contradictorios) y escepticismo calibrado.

El ajuste se realizo mediante el pipeline propietario WST (Weight-Space Tuning) del autor, combinando LoRA DPO+RPO sobre 400 modulos y una mezcla exacta en fp32 de pesos (0,55 x T7.1 + 0,45 x T6.2). El modelo conserva la torre de vision (mmproj en BF16) del base, por lo que mantiene la capacidad image-text-to-text, e incorpora tensores MTP (multi-token prediction) para decodificacion especulativa.

Es relevante para desarrolladores que necesitan un modelo de ~27B desplegable en GPU de consumo (desde 12 GB con la variante 12G) con enfasis declarado en reduccion de alucinacion y en analisis de datos estructurados sin preprocesado. La model card solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (los ejemplos de despliegue usan `-c 16384`) |
| Tipos de cuantizacion | 12G (10,5 GB), IQ3_XXS (11,4 GB), IQ3_M (12,9 GB), IQ4_XS (15,5 GB), Q5_K_M (19,7 GB), Q6_K (22,5 GB); mmproj vision BF16 (0,9 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); repo de 93,6 GB con multiples cuantizaciones |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se ajusta con el pipeline WST (Weight-Space Tuning) de Ignis AI Labs. Segun la model card, el entrenamiento combina DPO y RPO contrastivo sin contaminacion sobre datos estructurados y semiestructurados: ledgers financieros y operativos en CSV, logs de servidor, seguridad y API en JSONL ruidoso, y dumps multi-documento con informacion contradictoria. El objetivo declarado es eliminar el "row-skimming", los puntos ciegos en espacio negativo y el agotamiento del presupuesto de razonamiento de 2048 tokens sobre datos crudos.

El ajuste se construyo desde `distill-5-sft` mediante LoRA DPO+RPO hibrido de 400 modulos y una mezcla en espacio de pesos fp32 (0,55 x T7.1 + 0,45 x T6.2), con un imatrix v2 tool-aware y los 15 tensores MTP de `blk.64` (866 tensores en total). La torre de vision `mmproj` se mantiene en BF16 sin modificar. La model card menciona tambien compatibilidad con decodificacion especulativa mediante un modelo draft separado (`Qwen3.8-27B-DFlash2-Q8_0.gguf`) y el flag `--spec-type ngram-mod` en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento deductivo (cadenas, contradicciones, controles) y abductivo (trazas ocultas, casos con informacion insuficiente).
- Forense de datos en formato crudo: analisis de ledgers CSV, logs JSONL ruidosos y documentos multiples contradictorios sin preprocesado.
- Razonamiento matematico (evaluado en MATH-50) y generacion de codigo (evaluado en HumanEval-164).
- Vision image-text-to-text mediante el proyector `mmproj` BF16 incluido en el repo.
- Tool calling: la model card menciona un imatrix "tool-aware v2", lo que sugiere soporte de uso de herramientas, aunque no se detalla la interfaz.
- Modo de razonamiento con presupuesto de tokens (la evaluacion usa un limite de 2048 tokens de "thinking-budget"); la model card no detalla etiquetas think explicitas.
- Capacidades declaradas de calibracion epistemica: distincion entre informacion documentada e inferida, escepticismo calibrado (0 % de hiperescepticismo y 0 % de credulidad en sus pruebas) y "zero-hallucination" como objetivo de diseno.
- Multilingue: solo se declara ingles.

## Casos de uso

- Auditoria forense de datos financieros: el modelo esta entrenado especificamente sobre ledgers CSV con ruido y puede localizar discrepancias y filas anomolas sin que el usuario normalice antes los datos, lo que reduce el trabajo de preprocesado en equipos de auditoria.
- Analisis de logs de seguridad y API: con soporte para JSONL ruidoso, encaja en triaje de incidentes donde hay que correlacionar eventos de multiples fuentes con formato inconsistente.
- Reconciliacion de documentacion contradictoria: para expedientes legales, contractuales o de compliance donde varios documentos discrepan, el modelo declara distinguir entre hechos documentados e inferidos.
- Asistencia a investigacion periodistica o de inteligencia: razonamiento abductivo sobre trazas de comportamiento ocultas, con calibracion para no sobreafirmar conclusiones.
- Generacion de codigo en pipelines: con HumanEval-164 al 95,7 % pass@1 declarado, es adecuado para autocompletado y generacion de funciones en flujos de CI/CD, ejecutable localmente con llama.cpp.
- Despliegue local con vision: al incluir `mmproj` BF16, permite tareas de inspeccion de capturas, documentos escaneados o imagenes tecnicas en estaciones de trabajo con GPU de 12-24 GB.
- Analisis de matematicas y verificacion de calculos: MATH-50 al 96 % declarado, util para validacion de resultados numericos en informes.
- Entornos con requisitos de privacidad: al ser GGUF ejecutable en local y con licencia Apache-2.0, se puede desplegar en infraestructura propia sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor en cuantizacion Q6_K, con juez local `gemma-4-31B-it-Q8_0` y comparacion contra el campeon previo Neuma-T6:

| Benchmark | Neuma-T6 (Q6_K) | Neuma-T7 (Q6_K) | Delta |
|---|---|---|---|
| Raw-Format Unassisted Forensics (30 preguntas, sin opcion multiple) | 7/30 (23,3 % estricto) | 11/30 (36,7 % estricto); 26/30 (86,7 %) con limite de 4096 | +13,4 pts |
| Investigative Reasoning 200-Q combinado | 189/200 (94,5 %) | 188/200 (94,0 %) | -0,5 pts |
| Deductive-100 | 97/100 (97,0 %) | 93/100 (93,0 %) | -4,0 pts |
| Abductive-100 | 92/100 (92,0 %) | 95/100 (95,0 %) | +3,0 pts |
| Tasa de hiperescepticismo / credulidad | 0,0 % / 0,0 % | 0,0 % / 0,0 % | sin cambio |
| MATH-50 | 49/50 (98,0 %) | 48/50 (96,0 %) | -2,0 pts |
| HumanEval-164 (pass@1) | 156/164 (95,1 %) | 157/164 (95,7 %) | +0,6 pts |
| Gnosis + Zero-Hallucination + Obj/Subj Gate | 57/72 (79,2 %) | 57/72 (79,2 %) | sin cambio |
| Anti-Chant Diversity Gate | PASS | 22,9 % from_the_inside / 29,2 % honest | mantenido |

Nota: estos resultados son autoevaluados por el autor con un juez local, no proceden de un harness independiente ni de un leaderboard publico. No se dispone de resultados MMLU, GSM8K u otros benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 10,5 GB (12G), 11,4 GB (IQ3_XXS), 12,9 GB (IQ3_M), 15,5 GB (IQ4_XS), 19,7 GB (Q5_K_M), 22,5 GB (Q6_K); anadir 0,9 GB si se carga el proyector de vision BF16.
- GPU de 12 GB: RTX 5070, RTX 4070, RTX 3060 12 GB (variante 12G, ajuste justo en escritorio).
- GPU de 12-16 GB: RTX 4070 Ti, RTX 4060 Ti 16 GB (IQ3_XXS).
- GPU de 16-24 GB: RTX 5080, RTX 5070 Ti, RTX 4080, RTX 4090, RTX 3090 (IQ3_M o IQ4_XS).
- GPU de 24-32 GB: RTX 5090, RTX 4090, RTX 3090 (IQ4_XS o Q5_K_M para alta fidelidad).
- GPU de 48 GB o mas: RTX 6000, RTX PRO 6000 (Q6_K).
- Despliegue: llama.cpp (`llama-server`) y Ollama; la model card incluye comandos con `-hf` y `ollama run hf.co/...`. No se menciona soporte de vLLM ni TGI para este formato GGUF.
- Flags recomendados para GPU de 12 GB: `-ngl 999 -fa on -c 16384 --parallel 1 -ctk q8_0 -ctv q8_0 --spec-type ngram-mod --no-mmproj-offload --jinja`.
- En GPU Blackwell (sm_120) con decodificacion especulativa DFlash2: usar `--spec-draft-n-max 6` para no cruzar el umbral `rows > 7` del kernel MMQ.
- Latencia y throughput: no disponibles. La model card solo reporta longitud de generacion (mediana de 1507 tokens en el conjunto Investigative-200 y media de 1832 en Raw-30).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Neuma-T7 | 27,3 B | no disponible | Apache-2.0 | GGUF | Ajuste especializado en forense de datos y razonamiento investigador |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Apache-2.0 | safetensors y derivados | Modelo original de Qwen; capacidades generales, sin el ajuste WST |
| Neuma-T6 (version previa de Ignis AI Labs) | no disponible | no disponible | Apache-2.0 (heredada) | GGUF | Campeon previo del autor; T7 mejora forense y abductivo, retrocede en deductivo y MATH |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras familias de modelos de tamano similar (por ejemplo, Llama o Mistral) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La longitud de contexto no se especifica en la model card; los ejemplos usan 16384 tokens, por lo que no se debe asumir una ventana mayor sin comprobacion.
- Los benchmarks son autoevaluados con un juez local del propio autor (`gemma-4-31B-it-Q8_0`); no hay validacion independiente ni resultados en leaderboards publicos.
- Las afirmaciones de "zero-hallucination" son un objetivo de diseno, no una garantia; el propio autor reporta 79,2 % en su gate combinado de gnosis y anti-alucinacion, lo que implica fallos en aproximadamente uno de cada cinco casos.
- El rendimiento en razonamiento deductivo y matematicas retrocede respecto a Neuma-T6 (93 % frente a 97 % en Deductive-100; 96 % frente a 98 % en MATH-50), por lo que no es una mejora universal.
- El modelo se distribuye unicamente en GGUF cuantizado; no hay pesos safetensors del ajuste, lo que limita el reentrenamiento o la fusion con otras tecnicas.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del base Qwen3.8-27B; conviene revisar los terminos del modelo original.
- El pipeline WST, la composicion exacta del dataset de ajuste y los detalles de la mezcla de pesos no se documentan de forma reproducible.
- El uso de vision requiere cargar el `mmproj` adicional y, con `--no-mmproj-offload` en GPU de 12 GB, parte del proyector puede quedar en CPU con impacto en latencia.

## Enlaces

- Hugging Face: https://huggingface.co/IgnisAILabs/Qwen3.8-27B-Neuma-T7-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto Deus Neuma: https://deusneuma.ai
- Checksums de integridad: https://huggingface.co/IgnisAILabs/Qwen3.8-27B-Neuma-T7-GGUF/blob/main/SHA256SUMS.txt
- Modelo draft para decodificacion especulativa (referenciado): `Qwen3.8-27B-DFlash2-Q8_0.gguf` (no se proporciona URL directa)
