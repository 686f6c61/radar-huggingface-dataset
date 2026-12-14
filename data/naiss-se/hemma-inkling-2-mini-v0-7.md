# naiss-se/hemma-inkling-2-mini-v0.7

## Resumen

Hemma Inkling-2-Mini v0.7 es un ajuste fino con aprendizaje por refuerzo verificable (RLVR/GRPO) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) sobre el superordenador Berzelius con GPUs NVIDIA H200. El objetivo es especializar el modelo en sueco para tareas del sector público: derecho administrativo (förvaltningsrätt), estadística oficial cotejada (Kolada y SCB) y uso de herramientas con abstención controlada, manteniendo la pureza léxica del sueco mediante una puerta multiplicativa.

El modelo base cuenta con 26,4 mil millones de parámetros totales y unos 5,4 mil millones de parámetros activos efectivos gracias a una arquitectura de capas en bucle con tres pasadas (inkling2_loop). Esta versión se exporta en formato nativo NVFP4/MXFP8 de un solo shard, con un tamaño de repositorio de 19,6 GB, lo que permite servirla en vLLM y ejecutarla localmente en Macs con Apple Silicon de 32 GB o más.

La relevancia actual reside en su enfoque de entrenamiento: entornos RLVR verificables sobre derecho administrativo sueco, estadísticas municipales y nacionales, y tareas de abstención en tool-use con salida en sueco limpio. Los resultados publicados muestran mejoras en hechos suecos (MCC 25,55 a 37,05), gramática (MCC 50,08 a 60,68) y proxies estructurales (60,3% a 66,9%), con un tamaño que compite con checkpoints MoE de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle de 3 pasadas (inkling2_loop), MoE en tensores de expertos |
| Parametros totales | 26,4B |
| Parametros activos | ~5,4B (computo efectivo via capas en bucle) |
| Longitud de contexto | 32768 tokens (configuracion de servicio en vLLM) |
| Tipos de cuantizacion | NVFP4/MXFP8 nativo (expertos MoE congelados) + BF16 (pesos de atencion y LLM entrenados) |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Hereda la licencia upstream de thinkingmachines/Inkling-2-Mini (no especificada en la informacion disponible) |
| Formato de pesos | safetensors (shard unico NVFP4/MXFP8), transformers, compatible con vLLM y llama.cpp/Ollama, 8-bit, modelopt |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer con capas en bucle de tres pasadas que logra un computo efectivo de aproximadamente 5,4B parametros sobre un total de 26,4B. La exportacion conserva 176 tensores de expertos MoE congelados en NVFP4/MXFP8 y 1068 pesos entrenados en BF16 (atencion y LLM), junto con hf_quant_config.json, en un unico shard de unos 19,5 GB.

El entrenamiento continuo se realizo con GRPO on-policy desde el checkpoint hemma-inkling-2-mini-v0.6 (checkpoint-150, 10 horas en 1 GPU NVIDIA H200). Los entornos RLVR verificables incluyen derecho administrativo sueco (FL/KL/PBL/OSL y jurisprudencia HFD/RA), estadisticas cotejadas de Kolada v3 y SCB PxWebAPI 2.0, tareas de abstención en tool-use con JSON en ingles respondiendo en sueco limpio, y tareas curadas del sector publico sueco (naiss-se/svenska-rl), todo filtrado por una puerta multiplicativa de pureza lexica sueca. Los adaptadores LoRA (q_proj, k_proj, v_proj, o_proj) se fusionaron en BF16 y se reensamblaron de forma bit-exacta con los tensores MoE congelados.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento explicito (reasoning parser inkling en vLLM).
- Comprension lectora en sueco y respuesta a preguntas sobre textos largos (MultiWikiQA-sv).
- Reconocimiento de entidades nombradas en sueco (SUC3).
- Correccion gramatical y evaluacion linguistica en sueco (ScaLA-sv).
- Conocimiento factual sobre Suecia (Swedish-Facts).
- Razonamiento estructural y sintactico: analisis de dependencias (ADD) y ordenacion alfabetica sueca.
- Uso de herramientas (tool calling / function calling) con abstención controlada: responde en sueco limpio cuando no debe invocar una herramienta, con salida JSON en ingles.
- Recuperacion y calculo sobre estadisticas oficiales cotejadas (Kolada, SCB).
- Capacidad multilingue limitada a sueco e ingles.
- Capacidad de vision segun el pipeline image-text-to-text del modelo base (heredada, no validada en esta ficha).

## Casos de uso

- Atencion al ciudadano en administracion publica sueca: el modelo gestiona conversaciones multi-turno con 32k tokens de contexto y responde en sueco limpio sobre tramites, plazos y normativa administrativa, apoyandose en el entrenamiento RLVR sobre förvaltningsrätt.
- Consulta de estadisticas oficiales: dado un municipio o indicador, el modelo puede invocar herramientas contra Kolada v3 o SCB PxWebAPI 2.0 y devolver cifras cotejadas, gracias a las tareas RLVR de estadistica fundamentada.
- Asistencia en redaccion administrativa: generacion y revision de textos del sector publico con correccion gramatical (ScaLA-sv MCC 60,68) y control de pureza lexica sueca.
- Extraccion de entidades en documentos oficiales: uso del modelo para NER en sueco (SUC3 Micro-F1 67,90) en pipelines de digitalizacion de expedientes.
- Agentes con abstención controlada: integracion en flujos de tool-use donde el modelo debe decidir no invocar una herramienta y responder en sueco limpio, util en sistemas de triaje o derivacion.
- Despliegue local en estaciones de trabajo: ejecucion en Macs con Apple Silicon de 32 GB o mas mediante inkling2-mlx, llama.cpp u Ollama, adecuado para prototipado y entornos con requisitos de privacidad.
- Generacion de preguntas y respuestas sobre normativa: construccion de asistentes de consulta sobre derecho administrativo con verificacion humana posterior.

## Benchmarks y rendimiento

| Benchmark | Metrica | Inkling-2-Mini (Base) | hemma v0.5 | hemma v0.7 |
|---|---|---|---|---|
| MultiWikiQA-sv | F1 | 71,02 | 74,22 | 73,46 (EM 57,24) |
| SUC3 (NER) | Micro-F1 (sin misc) | 70,05 | 64,36 | 67,90 |
| ScaLA-sv (gramatica) | MCC | 50,08 | 61,76 | 60,68 (Macro-F1 80,30) |
| Swedish-Facts | MCC | 25,55 | 21,93 | 37,05 (Acc 53,12%) |
| StructProxy (15 sondas) | Compuesto | 60,3% | 63,4% | 66,9% (ADD 100%, Collat 100%) |
| Entropy-Flow KL | D_KL(P_gen || P_human) menor es mejor | 0,080 | 0,110 | 0,083 |
| sv-open-data (60 items) | Exact Match | no disponible (83,3% en 30 items) | no disponible (86,7% en 30 items) | 85,0% (51/60, 100% reasoning) |

Nota: los valores de EuroEval de v0.7 provienen de la suite reducida EuroEval-Quick-SV de 4 tareas con una iteracion, por lo que la varianza es mayor que las medias de 10 iteraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 19,5 GB en formato nativo NVFP4/MXFP8; el repositorio ocupa 19,6 GB.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 y H100 para servicio en vLLM; GPUs con suficiente memoria para el shard de 19,5 GB.
- Cabe en Apple Silicon con 32 GB o mas de memoria unificada mediante inkling2-mlx, llama.cpp u Ollama con soporte inkling2_loop.
- Opciones de despliegue: vLLM con --trust-remote-code --reasoning-parser inkling --max-model-len 32768 --gpu-memory-utilization 0.88; llama.cpp; Ollama; inkling2-mlx.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-inkling-2-mini-v0.7 | 26,4B totales / ~5,4B activos | 32768 | Swedish-Facts MCC 37,05; StructProxy 66,9% | Hereda upstream (no especificada) | Hugging Face, vLLM, llama.cpp, MLX |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~5,4B activos | no disponible | Swedish-Facts MCC 25,55; StructProxy 60,3% | Upstream | Hugging Face |
| hemma-inkling-2-mini-v0.5 | 26,4B totales / ~5,4B activos | no disponible | Swedish-Facts MCC 21,93; StructProxy 63,4% | Hereda upstream | Hugging Face |
| Checkpoints MoE de 35B (mencionados sin identificar) | ~35B | no disponible | Comparables en MultiWikiQA-sv y sv-open-data segun el autor | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito de evaluacion reducido: los numeros EuroEval de v0.7 proceden de una suite de 4 tareas con una sola iteracion, con mayor varianza que las medias de 10 iteraciones.
- Aritmetica introspectiva: falla en el calculo exacto de la formula de legibilidad LIX (LIX MAE = 50,0), igual que el modelo base.
- No es un asesor legal: aunque se entreno con verificadores de derecho administrativo y sector publico sueco, las salidas deben ser revisadas por profesionales cualificados antes de su uso operativo.
- Idiomas limitados a sueco e ingles; no hay soporte declarado para otras lenguas.
- Licencia: hereda los terminos de thinkingmachines/Inkling-2-Mini, que no se detallan en la informacion disponible; es necesario consultar el repositorio upstream antes de uso comercial.
- Riesgo de alucinacion en datos estadisticos y normativos pese al entrenamiento con verificadores; requiere validacion contra fuentes oficiales.
- Modelo con 0 descargas y 0 likes en el momento de la ficha, sin validacion externa de la comunidad.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.7
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio inkling2-mlx: https://github.com/thinking-machines-lab/inkling2-mlx
- Dataset naiss-se/svenska-rl: https://huggingface.co/datasets/naiss-se/svenska-rl
- NAISS: https://www.naiss.se
- Berzelius (NSC): https://www.nsc.liu.se/systems/berzelius
