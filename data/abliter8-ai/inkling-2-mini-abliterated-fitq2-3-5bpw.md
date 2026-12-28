# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw es una cuantización de 3,5 bits por peso (bpw) del modelo Inkling 2 Mini de Thinking Machines, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) con 26.390 millones de parámetros totales, 128 expertos enrutados por capa (8 seleccionados por token) y una ventana de contexto configurada de 1.048.576 tokens. El checkpoint parte de la versión abliterated (reducción de rechazos) de 3MPER0RR y ha sido cuantizado por abliter8-ai con el formato FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato abierto de pesos de Morrowmake.

El modelo acepta texto e imágenes como entrada (pipeline image-text-to-text) y está pensado para ejecutarse en GPUs de consumo mediante kernels CUDA nativos de ExLlamaV3 o mediante TensorFold en Apple Metal. La relevancia de esta revisión radica en que comprime un modelo de ~26 B parámetros a 11,49 GB de pesos con una pérdida de calidad mínima declarada por el autor: perplejidad de 5,4853 frente a la referencia BF16 de 5,5891, con una KLD media de 0,0394.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (inkling2_loop), 128 expertos enrutados por capa, 8 por token |
| Parametros totales | 26,39 mil millones (modelo base); 5.733.239.184 en el checkpoint cuantizado |
| Parametros activos | No disponible (8 de 128 expertos enrutados por token) |
| Longitud de contexto | 1.048.576 tokens configurados |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw; 9.360 matrices cuantizadas y 24 sin cuantizar; códigos fitq_t4 (2688), fitq_fq2 (2048), fitq_fq3 (1536) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards FITQ 2.0 canónicos); biblioteca exllamav3 |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, descrito como un MoE con bucle ("looped-MoE" en la model card) de 26,7 mil millones de parámetros en BF16 y 1M de contexto configurado. Cada capa de expertos contiene 128 expertos enrutados, de los que se seleccionan 8 por token. El procesamiento de entrada es multimodal (texto e imagen). El checkpoint aquí publicado es una cuantización de la versión abliterated de 3MPER0RR, es decir, una variante con los rechazos reducidos mediante una edición de pesos posterior al entrenamiento; el detalle del proceso de abliteration, datos de entrenamiento, volumen de tokens y uso de RLHF/DPO no está disponible en la información proporcionada.

FITQ 2.0 (Fewest-Instruction Trellis Quantisation) es un formato abierto de pesos y cuantizador desarrollado por Morrowmake. En esta revisión se aplica a 3,5 bpw sobre 9.360 matrices del modelo: la model card reporta perplejidad de 5,4853 frente a 5,5891 de la referencia BF16, KLD media de 0,0394, KLD mediana de 0,0173 y p90 de 0,0898. El checkpoint se entrega como fuente canónica para los paquetes de motor construidos mimo sobre él (por ejemplo, la variante -BASALT) y es compatible con kernels CUDA de ExLlamaV3, constructores nativos y runtimes de Apple Metal y NAX.

## Capacidades

- Generación de texto conversacional con contexto de hasta 1.048.576 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: la evaluación interna del autor menciona MATH con 10/10 y MMLU con 10/10 en su conjunto de pruebas de 40 casos.
- Generación de código: la evaluación interna menciona LiveCodeBench con 6/10.
- Seguimiento de instrucciones: IFEval con 9/10 en la misma batería de pruebas.
- Razonamiento de tipo agente y multi-paso, con instructivo AGENTS.md en el repositorio.
- Variante abliterated con rechazos reducidos: la prueba de Juez LLM reporta 0,0% de rechazo.
- Throughput optimizado para decodificación especulativa con DFlash2.

## Casos de uso

- Atención al cliente automatizada: con un contexto de 1.048.576 tokens, el modelo puede mantener sesiones multi-turno con historial largo y documentos o capturas del cliente adjuntos como imagen, y ejecutarse en una GPU de consumo de 16 GB con la cuantización de 3,5 bpw.
- Agentes autónomos en tareas de varias etapas: la arquitectura MoE de 26,39B con 8/128 expertos activos mantiene coste por token moderado y soporte de entrada de imágenes, adecuado para tareas que alternan texto e interfaz gráfica.
- Desarrollo de código asistido en local: la cuantización de 3,5 bpw permite sirver un modelo de escala 26B en RTX 5060 Ti o 5070 Ti de 16 GB con los kernels de ExLlamaV3, integrando el modelo en flujos de generación de código con revisión de imágenes o diagramas.
- Resolución de problemas matemáticos y consultas técnicas: la combinación de MMLU y MATH en la evaluación interna del autor y la ventana de 1M permiten procesar enunciados largos con anexos.
- Procesamiento y resumen de documentos largos: 1M de contexto permite ingerir informes o contratos extensos y generar resúmenes sin fragmentar, dentro de los límites de memoria del motor.
- Investigación sobre reducción de rechazos: la versión abliterated con 0,0% de negativas ante un juez LLM sirve como objeto de estudio comparativo de técnicas de edición de pesos frente a la versión BF16 original.
- Inferencia en Apple Silicon y AMD Strix Halo: el formato FITQ 2.0 incluye soporte de runtime mediante TensorFold (Metal) y paquetes HIP .faf/-STRATA para Strix Halo con 128 GB UMA, útil para prototipado en hardware no NVIDIA.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / nota |
|---|---|---|
| Perplejidad (FITQ 2.0 3,5 bpw) | 5,4853 | 5,5891 en BF16 |
| KLD media | 0,0394 | frente a BF16 |
| KLD mediana | 0,0173 | frente a BF16 |
| KLD p90 | 0,0898 | frente a BF16 |
| Uniform 4K & Judge Refusal | 87,5% (35/40) | 0,0% de rechazo del juez |
| LiveCodeBench | 6/10 | prueba interna del autor |
| MATH | 10/10 | prueba interna del autor |
| MMLU | 10/10 | prueba interna del autor |
| IFEval | 9/10 | prueba interna del autor |
| Throughput RTX 5070 Ti (s8) | 199,1 / 215,7 tok/s | B=8: 344,1 tok/s; NIAH 16K: 1.998 pp/s |
| Throughput RTX 5060 Ti (s8) | 128,2 / 134,6 tok/s | B=8: 198,3 tok/s |
| Throughput DGX Spark GB10 | 61,2 / 79,8 tok/s | C12: 201,8 tok/s |

No se han publicado resultados de benchmarks estándar externos (por ejemplo, MMLU completo, HumanEval) en la información disponible; las cifras anteriores proceden de la evaluación interna y del registro del autor de la model card.

## Requisitos de hardware

- Descarga: 10,77 GiB en 7 archivos grandes (11,49 GB de pesos; 11,57 GB en 22 archivos). No equivale a memoria de trabajo: hay que añadir la caché de contexto y los buffers del motor.
- GPU probadas por el autor: RTX 5070 Ti y RTX 5060 Ti de 16 GB (sm_120) con exllamav3_ext / opt2; DGX Spark GB10 (sm_121a) y RTX 3090 (sm_86) con kernels opt2 verificados (495,9 y 678,1 GB/s, paridad 18/18 sin derrames).
- Apple Silicon: TensorFold v1.4.10 Metal; descompresión binaria verificada offline, pero no hay pruebas de ejecución registradas. Metal 4 NAX declarado como capaz.
- AMD Strix Halo (128 GB UMA): paquetes .faf / -STRATA HIP; .faf con 95,0% (52,6/81,0 tok/s, B=16: 176,3) y STRATA con 85% / 82,5%. En RTX 5070 Ti la variante BASALT reporta 344,1 tok/s a B=8, y en 5060 Ti 198,3 tok/s a B=8.
- Cabe en GPU de consumo de 16 GB (5060 Ti, 5070 Ti) con los motores y kernels probados.
- Opciones de despliegue: ExLlamaV3 (CUDA), constructores nativos FITQ, TensorFold (Apple Metal), paquetes HIP .faf/-STRATA para Strix Halo. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: valores de la tabla de benchmarks, siempre procedentes de la model card y no re-medidos en esta revisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Nota |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw | 26,39B totales (8/128 expertos activos) | 1.048.576 | FITQ 2.0, 3,5 bpw | Apache 2.0 | Checkpoint padre para paquetes de motor; 10,77 GiB |
| Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,39B | 1.048.576 | BF16 | No disponible en la informacion proporcionada | Modelo base sin cuantizar; PPL de referencia 5,5891 |
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT | 26,39B | 1.048.576 | FITQ 2.0, 3,5 bpw | Apache 2.0 | Paquete de motor para mayor throughput en RTX 5070 Ti |

No se identifican en la información proporcionada otros modelos de la misma categoría (MoE de ~26 B con 1M de contexto) con datos comparables.

## Limitaciones y advertencias

- Indicaciones de seguridad: el modelo es una versión abliterated, con rechazos reducidos (0,0% ante juez LLM en la evaluación del autor), lo que implica una política de seguridad debilitada respecto al modelo original; no es adecuado para producción sin filtros externos.
- La model card advierte explícitamente de que no hay ejecuciones registradas de este repositorio en su registro; las cifras proceden de revisiones anteriores de la ficha y no han sido re-medidas para esta revisión.
- Riesgo de alucinación no cuantificado en la información disponible; hay que contemplarlo dado el tamaño y la tarea de la ficha de pruebas.
- La cuantización a 3,5 bpw introduce pérdida medible (KLD media 0,0394); en tareas sensibles conviene usar la versión BF16.
- Contexto de 1M tokens configurado, pero la memoria real depende del motor, los buffers de trabajo y la caché de contexto añadidos a los pesos; no se indican límites efectivos de memoria.
- No se dispone de datos sobre sesgos, cobertura idiomática ni composición del dataset de entrenamiento.
- Licencia Apache 2.0 para los pesos cuantizados, pero el estado de la licencia de los pesos base BF16 no consta en la información proporcionada; verificar antes de uso comercial.
- Compatibilidad de ejecución verificada solo en parte: Apple Metal sin pruebas registradas; Strix Halo con resultados medidos; sin soporte mencionado para llama.cpp, Ollama, vLLM o TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Modelo base abliterated: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Paquete de motor BASALT: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT
- Colección FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Repositorio del cuantizador FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Archivos en la revisión 23af37d66605: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw/tree/23af37d6660579b91f0fa2b184249ffaf83a5203
