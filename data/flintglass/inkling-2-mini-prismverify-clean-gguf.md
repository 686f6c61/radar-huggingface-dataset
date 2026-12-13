# flintglass/Inkling-2-Mini-PrismVerify-Clean-GGUF

## Resumen

Inkling-2-Mini-PrismVerify-Clean-GGUF es la distribucion en formato GGUF del modelo flintglass/Inkling-2-Mini-PrismVerify-Clean, un ajuste fino de thinkingmachines/Inkling-2-Mini orientado especificamente a la deteccion de alucinaciones y a la verificacion de fidelidad (faithfulness) en pipelines de generacion aumentada por recuperacion (RAG). El modelo base es un transformer multimodal de aproximadamente 26.070 millones de parametros, y este ajuste se entrena sobre el corpus propietario flintglass/PrismVerify-Clean-Corpus, declarado libre de los conjuntos RAGTruth y HaluEval.

La relevancia de esta publicacion radica en su enfoque de evaluacion: el checkpoint se selecciona unicamente sobre validacion y se compara contra el modelo base sin entrenar bajo decodificacion greedy identica, reportando mejoras de +56,60 puntos en precision por pares y una reduccion del 65,1% en tokens generados. El autor publica cuantizaciones Q4_K_M, Q6_K y Q8_0 junto con el proyector multimodal mmproj en BF16, lo que permite desplegar el modelo con llama.cpp en hardware de consumo.

El modelo esta pensado para equipos que necesitan un verificador ligero y desplegable localmente que evalue si una respuesta generada esta respaldada por el contexto recuperado, especialmente en dominios financieros y numericos donde la tasa de falsos positivos es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base thinkingmachines/Inkling-2-Mini); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); pesos BF16 en el repositorio base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors/BF16 (modelo base); incluye mmproj-Inkling-2-Mini-BF16.gguf para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer multimodal de 26,07 mil millones de parametros con proyector visual (mmproj). Sobre esa base, Flintglass Labs realiza un ajuste fino supervisado orientado a una tarea de verificacion: dado un contexto y una respuesta candidata, el modelo debe determinar si la respuesta es fiel al contexto. El entrenamiento utiliza el corpus flintglass/PrismVerify-Clean-Corpus, que el autor declara construido sin emplear RAGTruth ni HaluEval, presumiblemente para evitar contaminacion con benchmarks publicos de alucinacion. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

El proceso de seleccion de checkpoint es destacable metodologicamente: el paso 40 se elige estrictamente sobre el conjunto de validacion (400 pares / 800 filas, con una precision por pares del 98,25%), y la evaluacion final se realiza una sola vez sobre test (500 pares / 1.000 filas en cuatro dominios disjuntos, incluidos 209 pares de QA financiero y numerico). Tanto el modelo base como el ajustado se evaluan con decodificacion greedy identica (temperature=0,0, max_tokens=512, reasoning_effort=0,0). No se especifica si se emplearon tecnicas de RLHF, DPO o RLVR en el ajuste, aunque la nomenclatura del autor menciona "RLVR-trained" para el modelo ajustado.

## Capacidades

- Verificacion de fidelidad: clasifica si una respuesta esta respaldada por el contexto proporcionado, con una precision por pares del 98,60% en el conjunto de test reportado.
- Deteccion de alucinaciones: F1 de 99,30% y tasa de falsos positivos del 1,40% en la evaluacion del autor.
- Clasificacion de tres clases: distingue entre respaldado, no respaldado y parcialmente respaldado (98,60% de precision reportada).
- Razonamiento numerico y financiero: 98,09% de precision por pares en el subconjunto FinQA, con un 1,91% de falsos positivos.
- Procesamiento multimodal: el repositorio incluye el proyector mmproj en BF16, lo que sugiere capacidad de entrada visual heredada del modelo base, aunque la model card no detalla tareas de vision.
- Generacion de texto conversacional: etiquetado como conversational y text-generation.
- Integracion con llama.cpp: compatible con llama-cli y el ecosistema GGUF.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de respuestas en RAG: el modelo se situa como un paso posterior al generador, recibiendo el contexto recuperado y la respuesta candidata para emitir un veredicto de fidelidad. Su FPR del 1,40% lo hace adecuado para filtrar respuestas antes de mostrarlas al usuario.
- Auditoria de QA financiero: con un 98,09% de precision por pares en FinQA, puede emplearse para validar respuestas numericas sobre estados financieros, donde un falso positivo (aceptar una cifra erronea) tiene coste elevado.
- Moderacion de contenido generado en produccion: al ser un modelo de 26 mil millones de parametros cuantizable a Q4_K_M, puede desplegarse como verificador en linea con llama.cpp, anadiendo una capa de control sobre las salidas de un LLM mayor.
- Evaluacion de pipelines de recuperacion: midiendo la tasa de respuestas no respaldadas se puede diagnosticar si el retriever esta aportando contexto relevante o si el generador esta ignorando el contexto.
- Investigacion en alucinacion: el corpus PrismVerify-Clean-Corpus y la metodologia de pares contrafactuales en dominios disjuntos permiten reproducir experimentos de fidelidad sin contaminacion de RAGTruth ni HaluEval.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache-2.0 y ejecutable localmente, encaja en organizaciones que no pueden enviar contexto sensible a APIs externas.
- Generacion de conjuntos de datos de preferencia: las etiquetas de fidelidad pueden usarse para construir datos de entrenamiento por refuerzo o DPO para otros modelos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el modelo sin cuantizar, con decodificacion greedy identica (temperature=0,0, max_tokens=512, reasoning_effort=0,0) y n=500 pares (1.000 filas) en test:

| Modelo | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares | FPR FinQA | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 42,00% | 54,09% | 33,80% | 57,90% | 50,24% | 13,40% | 437,9 |
| flintglass/Inkling-2-Mini-PrismVerify-Clean | 98,60% | 99,30% | 1,40% | 98,60% | 98,09% | 1,91% | 152,7 |
| Delta vs base | +56,60 pts | +45,21 pts | -32,40 pts | +40,70 pts | +47,85 pts | -11,49 pts | -285,2 (-65,1%) |

Lineas base de referencia guardadas por el autor en OpenRouter (medidas con max_tokens=384, no directamente comparables):

| Modelo de referencia | Precision por pares | F1 alucinacion | FPR | Precision 3 clases | FinQA por pares |
|---|---:|---:|---:|---:|---:|
| openai/gpt-oss-120b | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% |
| qwen/qwen3.6-35b-a3b | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% |
| google/gemma-4-31b-it | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% |
| qwen/qwen3.8-27b | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% |
| deepseek/deepseek-v3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 14-16 GB para los pesos del modelo, mas overhead de contexto KV; el repositorio completo ocupa 69,4 GB.
- VRAM estimada en Q8_0: aproximadamente 27-29 GB.
- VRAM estimada en BF16: aproximadamente 52 GB (26,07 mil millones de parametros a 2 bytes por parametro), mas el proyector mmproj.
- GPU recomendadas: A100 40/80 GB o H100 para BF16; RTX 4090 (24 GB) para Q4_K_M y Q8_0 con contexto moderado; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 con GPUs de 24 GB o superiores; en Q4_K_M tambien es viable en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta una reduccion del 65,1% en tokens generados frente al modelo base, lo que implica menor coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision por pares (test autor) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Inkling-2-Mini-PrismVerify-Clean | 26,07 mil M | no disponible | 98,60% | Apache-2.0 | Hugging Face (GGUF + BF16) |
| openai/gpt-oss-120b | 120 mil M (aprox.) | no disponible | 98,40% | no disponible | OpenRouter (referencia) |
| qwen/qwen3.6-35b-a3b | 35 mil M (MoE, 3B activos) | no disponible | 97,20% | no disponible | OpenRouter (referencia) |
| google/gemma-4-31b-it | 31 mil M | no disponible | 97,00% | no disponible | OpenRouter (referencia) |

La comparacion debe interpretarse con cautela: las lineas base se midieron con max_tokens=384 frente a los 512 del modelo evaluado, y son modelos generalistas, no ajustados especificamente para verificacion de fidelidad. No se dispone de comparaciones con otros verificadores especializados de alucinacion en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo en ingles, el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: el modelo es un verificador, pero sus propios veredictos pueden ser erroneos; el FPR del 1,40% implica que aceptara como fieles aproximadamente 1 de cada 70 respuestas no respaldadas.
- Limitacion de idioma: solo se declara soporte de ingles (en); no se garantiza comportamiento en castellano ni en otros idiomas.
- Contaminacion de benchmarks: el autor declara que el corpus excluye RAGTruth y HaluEval, pero la evaluacion se realiza sobre un conjunto de test propio, no sobre benchmarks publicos estandar, lo que limita la comparabilidad externa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se especifican restricciones adicionales.
- Caveat de produccion: los resultados reportados corresponden al modelo sin cuantizar; solo se confirma que Q4_K_M paso una prueba de humo con llama-cli, sin metricas de calidad tras la cuantizacion.
- Dependencia del contexto: el modelo asume que se le proporciona el contexto recuperado; si el retriever falla, el verificador puede rechazar respuestas correctas por falta de evidencia.
- Metadatos incompletos: no se detallan longitud de contexto, composicion del corpus ni tecnicas de alineacion, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify-Clean-GGUF
- Modelo base ajustado (BF16): https://huggingface.co/flintglass/Inkling-2-Mini-PrismVerify-Clean
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
