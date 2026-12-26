# mkurman/muse-glimmer-1.5-pruned-14336-text-only

## Resumen

Muse-Glimmer-1.5-Pruned-14336-Text-Only es un derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` publicado por `mkurman`, que aplica poda estructurada de la anchura MLP en las 52 capas del decodificador (de 19.968 a 14.336 neuronas intermedias, un -28,2 % de anchura FFN) y elimina el codificador de visión para dejar una variante solo texto. El resultado reduce el recuento de parámetros de unos 29,6B a 22,01B y el checkpoint en disco de 17,40 GB a 14,73 GB.

La relevancia del modelo está en su empaquetado de despliegue: combina cuantización mixta ModelOpt NVFP4 con embeddings en BF16 para que pueda cargarse directamente en vLLM sobre una única GPU de consumo de 24 GB (RTX 3090, 3090 Ti o 4090), con margen para caché KV en contextos de 32K tokens o superiores. Tras la poda, el autor aplica una restauración de calidad sin retropropagación, en una sola pasada de 11,5 segundos sobre una RTX 3090 Ti.

El modelo mantiene intacta la arquitectura de atención del original: 52 capas, dimensión oculta de 6.656, patrón alterno de atención local con ventana deslizante de 2.048 y atención global sin codificación posicional (NoPE), con GQA de 32 cabezas de consulta y 2 de clave/valor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida: `[Local (SWA-2048) x 3, Global NoPE] x 13`, GQA 32Q / 2KV |
| Parametros totales | 22,01B (texto; -25,7 % respecto a los ~29,6B del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración probada en vLLM; KV cache FP8 permitiría más de 100K tokens según el autor) |
| Tipos de cuantizacion | ModelOpt NVFP4 mixto con kernels Marlin; embeddings en BF16; cuantización declarada de 8 bits en los tags del repo |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4 mixto, embeddings BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Muse-Glimmer-1.5-30B-NVFP4`, del que hereda 52 capas de decodificador con dimensión oculta de 6.656 y un patrón de atención híbrido: por cada tres capas de atención local con ventana deslizante de 2.048 tokens hay una capa de atención global sin codificación posicional explícita (NoPE), repetido 13 veces. La atención usa GQA con 32 cabezas de consulta y 2 de clave/valor. La modificación sobre el original es la poda estructurada y uniforme de la dimensión intermedia SwiGLU de todas las capas, de 19.968 a 14.336 (-28,2 %), junto con la eliminación del codificador de visión (~1,8B de parámetros).

No se documenta en la información disponible el corpus de entrenamiento original (tokens, composición del dataset ni si hubo RLHF/DPO). Lo que sí describe el autor es el procedimiento posterior a la poda: una restauración de calidad de una sola pasada y sin retropropagación (sin descenso de gradiente, sin estados de optimizador ni bucle de LoRA/SFT), con un coste de cómputo de 11,5 segundos sobre una RTX 3090 Ti y 30,4 segundos de extremo a extremo incluyendo la exportación del checkpoint. El empaquetado final usa cuantización mixta NVFP4 de ModelOpt con embeddings en BF16 para compatibilidad directa con vLLM.

## Capacidades

- Generación de texto en inglés con perfil conversacional (`pipeline_tag: text-generation`).
- Razonamiento con presupuesto de pensamiento controlable mediante `chat_template_kwargs={"reasoning_effort": "low" | "medium" | "high" | "xhigh"}`, con valor por defecto `xhigh`.
- Llamada nativa a herramientas con el formato `<atem:invoke>` del modelo original: 81,25 % de AST en BFCL-24 y 100 % de abstención ante peticiones irrelevantes.
- Contexto largo: comportamiento preservado al 100 % en LongBench-v2 con contextos de hasta 28K tokens.
- Razonamiento abstracto evaluado en ARC-AGI v1 (25,00 % en la variante restaurada, frente al 37,50 % de la versión podada sin restaurar).
- Capacidades multimodales (imagen y vídeo): eliminadas en esta variante, que es solo texto.
- Conocimiento general y científico: MMLU, ARC-Challenge, MMLU-Pro y GPQA-Diamond en el rango de un modelo de 22B podado.

## Casos de uso

- Asistente conversacional en una sola GPU de consumo: el checkpoint de 14,73 GB cabe en una RTX 3090/3090 Ti/4090 de 24 GB con vLLM y deja VRAM libre para caché KV FP8, lo que permite sesiones multi-turno largas sin infraestructura de datacenter.
- Agentes con llamada a herramientas: el soporte nativo de `<atem:invoke>` y el 100 % de abstención en BFCL-24 lo hacen adecuado para orquestadores que deciden cuándo invocar herramientas y cuándo responder directamente.
- Procesamiento de documentos largos: los 32.768 tokens de contexto y la preservación íntegra en LongBench-v2 (hasta 28K) permiten resumir, extraer y responder preguntas sobre contratos, informes o artículos extensos en una única pasada.
- Control de instrucciones en pipelines automáticos: con IFEval-64 en 67,19 % (prompt strict) y 75,49 % (instruction strict), es utilizable para tareas con formatos y restricciones explícitas verificables por código.
- Evaluación y prototipado de investigación en GPUs individuales: el método de poda y restauración sin retropropagación (11,5 s) lo convierte en una referencia reproducible para estudiar compresión de modelos sin reentrenamiento.
- Inferencia de bajo presupuesto en servidores de una sola tarjeta: el ajuste `gpu-memory-utilization 0.85` y la decodificación voraz con `temperature=1.0`, `top_p=0.95`, `top_k=64` permiten servir un modelo de 22B en hardware de consumo con latencia controlada.
- Razonamiento científico asistido: GPQA-Diamond en 34,85 % (por encima del 33,33 % del modelo de 30B sin podar) lo hace viable para asistencia en preguntas de nivel postgrado dentro de un flujo con verificación humana.

## Benchmarks y rendimiento

Knowledge-4 (1.056 preguntas retenidas, respuesta directa):

| Benchmark | 30B-NVFP4 sin podar (17,40 GB) | 22B podado (14,31 GB) | 22B podado + restaurado (14,73 GB) | Retención vs. original |
|---|---:|---:|---:|---:|
| MMLU (285) | 71,93 % | 68,07 % | 68,42 % | 95,1 % |
| ARC-Challenge (293) | 87,03 % | 78,50 % | 79,52 % | 91,4 % |
| MMLU-Pro (280) | 47,50 % | 38,93 % | 38,21 % | 80,4 % |
| GPQA-Diamond (198) | 33,33 % | 31,82 % | 34,85 % | 104,6 % |
| Media macro Knowledge-4 | 59,95 % | 54,33 % | 55,25 % | 92,2 % |

Evaluación en vLLM 0.35.0 sobre 1x RTX 3090 Ti (`max_model_len=32768`, `kv_cache_dtype="fp8"`, decodificación voraz):

| Benchmark | 22B podado | 22B podado + restaurado | Delta |
|---|---:|---:|---:|
| IFEval-64 (prompt strict) | 62,50 % (40/64) | 67,19 % (43/64) | +4,69 % |
| IFEval-64 (instruction strict) | 70,59 % (72/102) | 75,49 % (77/102) | +4,90 % |
| LongBench-v2 (24 short, <=28K) | 37,50 % (9/24) | 37,50 % (9/24) | 0,00 % |
| BFCL-24 tool call nativo (AST) | 81,25 % (13/16) | 81,25 % (13/16) | 0,00 % |
| BFCL-24 abstención en irrelevancia | 100,00 % (8/8) | 100,00 % (8/8) | 0,00 % |
| ARC-AGI v1 (24 eval, greedy 1 intento) | 37,50 % (9/24) | 25,00 % (6/24) | -12,50 % |

Nota del autor: el checkpoint original de 17,40 GB no puede cargarse directamente en vLLM 0.35.0 sobre una única GPU de 24 GB por límites de VRAM y embeddings empaquetados en NVFP4; sus puntuaciones de Knowledge-4 se midieron mediante streaming capa a capa.

## Requisitos de hardware

- VRAM para inferencia: checkpoint en disco de 14,73 GB; con `gpu-memory-utilization 0.85` sobre 24 GB quedan aproximadamente 5,6 GB para caché KV y sobrecarga del sistema.
- GPU probada: RTX 3090 Ti de 24 GB con vLLM >= 0.35.0. El autor indica compatibilidad con RTX 3090 y RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; no se documenta funcionamiento en tarjetas de 16 GB o menos.
- Despliegue: vLLM con `--language-model-only --max-model-len 32768 --kv-cache-dtype fp8 --gpu-memory-utilization 0.85 --enforce-eager`; usa kernels Marlin de ModelOpt NVFP4. No se documentan opciones GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican mediciones de tokens por segundo).
- Caché KV: con FP8 y contexto de 32K+, el autor indica capacidad para más de 100K tokens de caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Conocimiento / instrucciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pruned 14336, text-only) | 22,01B | 32.768 (probado) | Knowledge-4 55,25 %; IFEval-64 67,19 % / 75,49 %; BFCL AST 81,25 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B-NVFP4 (original) | ~29,6B (27,85B texto + ~1,8B visión) | no disponible | Knowledge-4 59,95 %; multimodal | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-22B-Pruned-NVFP4 (sin restaurar) | ~22B | no disponible | Knowledge-4 54,33 %; IFEval-64 62,50 % / 70,59 % | Apache 2.0 | Derivado intermedio del proceso |
| Otras alternativas de ~20-30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo linaje porque la información disponible no incluye modelos de terceros comparables.

## Limitaciones y advertencias

- Solo texto: el codificador de visión (~1,8B de parámetros) fue eliminado, por lo que no hay soporte de imagen ni vídeo.
- Solo inglés: el campo `language` declara únicamente `en`; no hay datos de rendimiento en otros idiomas.
- Degradación en conocimiento experto: MMLU-Pro cae al 80,4 % de retención frente al original (38,21 % frente a 47,50 %) y ARC-Challenge al 91,4 %.
- Razonamiento abstracto: ARC-AGI v1 baja del 37,50 % al 25,00 % tras la restauración, con una muestra pequeña de 24 elementos y decodificación voraz de un solo intento.
- Muestras de evaluación reducidas: Knowledge-4 usa entre 198 y 293 preguntas por benchmark; IFEval-64, 64 prompts; LongBench-v2, 24 ejemplos. Los intervalos de confianza son amplios.
- Riesgo de alucinación: no se documenta ningún proceso de RLHF/DPO ni evaluación de seguridad en la información disponible; el conocimiento de MMLU-Pro (38,21 %) está en el rango de un modelo de 22B podado.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, y no se documenta aviso de seguridad adicional.
- Requiere vLLM >= 0.35.0 con kernels NVFP4/Marlin; el original no carga en vLLM en 24 GB, lo que hace de esta variante una vía específica de despliegue.
- Parámetros sin verificar: el repositorio advierte que el recuento de parámetros no está verificado y no debe inferirse de los pesos.
- Metadatos inconsistentes: el tag del repo indica cuantización de 8 bits mientras la model card describe NVFP4; conviene verificar la precisión efectiva al cargar el modelo.
- Repositorio recién creado (26 de diciembre de 2026) con 0 descargas y 0 likes: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336-text-only
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
