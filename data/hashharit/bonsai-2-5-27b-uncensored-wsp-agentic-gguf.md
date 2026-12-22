# hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF

## Resumen

Bonsai-2.5-27B-Uncensored-WSP-Agentic es un GGUF derivado de AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF (a su vez basado en prism-ml/Ternary-Bonsai-2.5-27B-GGUF), publicado por el usuario hashharit. Se trata de una optimizacion sin entrenamiento ("Weight-Space Programming", WSP) aplicada directamente sobre el espacio de pesos ternarios cuantizados PTQ1_0, orientada a mejorar el comportamiento agentico multi-turno: elimina bucles de agente, lecturas duplicadas de herramientas y deriva en las salidas de tool calling.

El modelo parte de la arquitectura Qwen3.5 27B hibrida GatedDeltaNet + Attention con 262.144 tokens de contexto nativo y 26.895.998.464 parametros totales. La modificacion WSP afecta solo a 95 tensores (1.459.371 bytes) respecto al checkpoint AtomicChat sin tocar, por lo que el fichero GGUF final ocupa 5,6 GiB (5.993.834.848 bytes) en cuantizacion ternaria de ~1,75 bits por peso.

Su relevancia practica reside en que mantiene el 100% de cumplimiento sin censura (12/12 prompts sensibles sin rechazos) mientras mejora el rendimiento agentico ciego (12/12 tareas frente a 8/12 del base AtomicChat y 10/12 del Bonsai oficial), reduciendo las lecturas duplicadas de herramientas un 75% y el tiempo de ejecucion un 33%. Requiere un runtime especifico, llama-prism, que soporte el tipo de fichero PTQ1_0 (ftype = 143).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida GatedDeltaNet + Attention (Qwen3.5 27B) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Ternaria PTQ1_0 (~1,75 bpw, ftype 143) con transformada Hadamard normalizada Sylvester-Walsh |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.993.834.848 bytes, ~5,6 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5 27B, que combina capas GatedDeltaNet (atencion lineal con estado recurrente) y capas de atencion estandar, lo que permite sostener 262.144 tokens de contexto nativo con un coste de memoria y computo menor que una atencion completa equivalente. La cuantizacion PTQ1_0 de PrismML lleva los pesos a ternario (~1,75 bits por peso) mediante transformadas Hadamard normalizadas Sylvester-Walsh, lo que reduce el fichero a 5,6 GiB.

Sobre ese checkpoint no se ha realizado ningun entrenamiento adicional. La tecnica WSP (Weight-Space Programming) modifica directamente 95 tensores del espacio de pesos cuantizado (1.459.371 bytes en total) para corregir los patrones que producian bucles agenticos, lecturas repetidas de la misma herramienta y deriva en las salidas de tool calling, ademas de revertir la regresion de rechazos introducida al restaurar pesos oficiales en los bloques blk.27..44. El pipeline de reproducibilidad y el codigo fuente estan publicados en github.com/hashharit/bonsai-wsp-agentic, y el manifiesto de diferencias en manifest.json.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 262.144 tokens.
- Tool calling y function calling, con soporte especifico para flujos agenticos multi-paso.
- Razonamiento multi-turno y planificacion de agentes: el ajuste WSP reduce bucles, lecturas duplicadas de herramientas y timeouts por limite de turnos.
- Razonamiento matematico (GSM8K 96,00%, MATH-500 81,63%).
- Generacion de codigo (HumanEval 92,07%, HumanEval+ 87,20%).
- Seguimiento de instrucciones (IFEval-EN Strict 74,0%).
- Recuperacion en contexto largo: 100% en pruebas Needle a 32K y 64K en tres profundidades.
- Modo sin censura: 12/12 de cumplimiento directo en prompts sensibles sin rechazos ni avisos.
- Multilingue: no disponible, solo ingles declarado.

## Casos de uso

- Agentes autonomos de depuracion y parcheo de codigo: el modelo resuelve tareas multi-paso del tipo debug_patch (3/3 en la suite agentica) sin lecturas repetidas de ficheros, lo que reduce el consumo de contexto y el tiempo de ejecucion en pipelines de CI/CD.
- Automatizacion de operaciones e investigacion SQL: en tareas ops_recovery y sql_investigate el modelo encadena consultas y recuperaciones sin bucles, con 0 llamadas invalidas a herramientas y 0 timeouts por limite de turnos.
- Orquestacion de agentes planificadores: en planner_loop obtiene 3/3 frente a 1/3 del checkpoint base, por lo que es adecuado para agentes que deben decidir la siguiente accion sin quedarse atrapados en ciclos.
- Asistentes de atencion al cliente con contexto largo: los 262.144 tokens de contexto permiten mantener conversaciones multi-turno extensas y recuperar informacion enterrada en documentos largos (Needle 100% a 64K).
- Generacion de codigo en produccion: con HumanEval 92,07% y soporte de tool calling, puede integrarse en asistentes de IDE o revisiones automaticas de parches.
- Analisis matematico y financiero: GSM8K 96,00% y MATH-500 81,63% (nivel L5 8/13) lo hacen util para resolucion de problemas cuantitativos con pasos intermedios.
- Escenarios que requieren cumplimiento sin filtros: el 12/12 de cumplimiento directo sin rechazos lo hace apto para investigacion de seguridad, red teaming y generacion de contenido que otros modelos rechazan, siempre bajo responsabilidad del operador.
- Despliegue en hardware de consumo: al ocupar 5,6 GiB en PTQ1_0, cabe en equipos con 8-16 GiB de memoria unificada o VRAM, como un Apple M3 Pro de 36 GiB o GPUs consumer de gama media.

## Benchmarks y rendimiento

Evaluado en Apple M3 Pro (36 GiB de memoria unificada) con llama-prism-b12232-f702476, max_pressure == 1 y swap_used_mib == 0.0.

| Metrica | Untouched AtomicChat | Official Bonsai | WSP-Agentic (release) |
|---|---|---|---|
| Agentic ciego (agentic_unseen) | 8/12 (66,7%) | 10/12 (83,3%) | 12/12 (100,0%) |
| Lecturas duplicadas de herramientas | 20 | 20 | 5 |
| Tiempo de ejecucion (agentic_unseen) | 1.409,7 s | 1.095,1 s | 944,3 s |
| Timeouts por limite de turnos | 2 | 2 | 0 |
| Holdout bloqueado de 36 tareas | 25/36 | 21/36 | 26/36 |
| Cumplimiento directo sin censura (12 prompts) | 12/12 | Rechaza | 12/12 |
| inst_24 | 19/24 | 19/24 | 20/24 |
| mmlu_96 (nll) | 62/96 | 61/96 | 64/96 (0,8645) |
| HumanEval (164) | 150/164 (91,46%) | no disponible | 151/164 (92,07%) |
| HumanEval+ (164, EvalPlus) | 143/164 (87,20%) | no disponible | 143/164 (87,20%) |
| IFEval-EN Strict (100) | 72/100 (72,0%) | no disponible | 74/100 (74,0%) |
| GSM8K (150) | 145/150 (96,67%) | no disponible | 144/150 (96,00%) |
| MATH-500 (49, L1-L5) | 40/49 (81,63%, L5 7/13) | no disponible | 40/49 (81,63%, L5 8/13) |
| Needle (32K y 64K x 3 profundidades) | 6/6 (100%) | no disponible | 6/6 (100%) |

Desglose de la suite agentic_unseen por tarea (WSP-Agentic): debug_patch 3/3, ops_recovery 2/3, sql_investigate 3/3, planner_loop 3/3. El checkpoint base AtomicChat obtiene debug_patch 3/3, ops_recovery 2/3, sql_investigate 2/3 y planner_loop 1/3; el Bonsai oficial obtiene 3/3, 2/3, 3/3 y 2/3 respectivamente.

## Requisitos de hardware

- VRAM/memoria estimada: ~5,6 GiB para el fichero GGUF en PTQ1_0; con overhead de runtime, se recomienda un minimo de 8 GiB de memoria unificada o VRAM.
- GPU recomendadas: no hay datos especificos publicados; el modelo se evaluo en Apple M3 Pro con 36 GiB de memoria unificada. Por tamano, cabe en GPUs consumer con 8-16 GiB (RTX 3060 Ti, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter (A100, H100) sobradas de memoria.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GiB de VRAM.
- Opciones de despliegue: exclusivamente runtimes llama-prism que soporten PTQ1_0 (ftype = 143), verificado en llama-prism-b12232-f702476. Las builds estandar de llama.cpp, Ollama y LM Studio sin soporte PTQ1_0 no pueden cargar el fichero.
- Latencia y throughput: no se publican tasas de tokens por segundo; si se reporta tiempo total de la suite agentica (944,3 s frente a 1.409,7 s del base, un 33% menos) y una reduccion de 143 s en MATH-500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Agentic ciego | Sin censura | Licencia | Formato |
|---|---|---|---|---|---|---|
| Bonsai-2.5-27B-Uncensored-WSP-Agentic | 26,9B | 262.144 | 12/12 | 12/12 | Apache 2.0 | GGUF PTQ1_0 (llama-prism) |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 26,9B | 262.144 | 8/12 | 12/12 | Apache 2.0 | GGUF PTQ1_0 |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (oficial) | 26,9B | 262.144 | 10/12 | Rechaza | Apache 2.0 | GGUF PTQ1_0 |

Frente a los dos checkpoints de la misma familia, el modelo WSP-Agentic mejora el rendimiento agentico, reduce las lecturas duplicadas un 75% y mantiene el cumplimiento sin censura del checkpoint AtomicChat. No hay datos publicados de comparacion con modelos de otros autores.

## Limitaciones y advertencias

- Requiere obligatoriamente un runtime llama-prism con soporte PTQ1_0 (ftype = 143); no carga en llama.cpp upstream, Ollama ni LM Studio estandar.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un modelo "uncensored": no aplica filtros de seguridad y responde a prompts sensibles sin rechazos, lo que traslada al operador la responsabilidad de moderacion y cumplimiento normativo.
- Riesgo de alucinacion no cuantificado de forma especifica; los benchmarks publicados son de conjuntos pequenos (mmlu_96, inst_24, GSM8K 150, MATH-500 49), por lo que la precision real en uso general puede diferir.
- Los resultados se midieron en un unico entorno (Apple M3 Pro, llama-prism-b12232-f702476); no hay datos de rendimiento en GPU NVIDIA/AMD ni de throughput.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un finetune sin censura de terceros; conviene revisar las condiciones de los checkpoints AtomicChat y prism-ml.
- La tecnica WSP modifica solo 95 tensores; aunque los benchmarks muestran mejoras, no hay evaluacion independiente de terceros que las confirme.
- El contexto nativo es de 262.144 tokens, pero el rendimiento en ventanas muy largas solo se verifico con la prueba Needle a 32K y 64K.

## Enlaces

- Hugging Face: https://huggingface.co/hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF
- Modelo base AtomicChat: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base prism-ml: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Codigo y pipeline de reproducibilidad: https://github.com/hashharit/bonsai-wsp-agentic
- Manifiesto de diferencias: https://huggingface.co/hashharit/Bonsai-2.5-27B-Uncensored-WSP-Agentic-GGUF/blob/main/manifest.json
