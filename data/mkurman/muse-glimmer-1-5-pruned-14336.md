# mkurman/muse-glimmer-1.5-pruned-14336

## Resumen
Muse-Glimmer-1.5-Pruned-14336 es un modelo multimodal derivado de meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario mkurman. Se trata de un modelo image-text-to-text con capacidad de entrada de texto, imagen y vídeo, y salida únicamente en texto. El trabajo principal consiste en una poda estructurada de la anchura FFN de las 52 capas del decoder de lenguaje (de 19.968 a 14.336, un 28,2 % menos) manteniendo intacto de forma literal el encoder de percepción ViT-G/14, de unos 1,9B parámetros.

El resultado reduce el tamaño total de 29,6B a 23,93B parámetros (22,01B de lenguaje) y el checkpoint de 17,40 GB a 16,46 GB en 5 shards, lo que permite cargarlo en una única GPU de 24 GB con vLLM usando embeddings BF16. La calidad se recupera tras la poda con un método de una sola pasada y sin retropropagación, ejecutado en 11,5 segundos en una RTX 3090 Ti, sin descenso de gradiente ni estados de optimizador.

Es relevante ahora porque combina tres publicaciones recientes: cuantización NVFP4 con ModelOpt, poda estructurada y restauración "backprop-free", y demuestra que un derivado parcheado de un modelo cerrado de 30B puede ejecutarse íntegro en hardware consumer con pérdida matizada y medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder de percepción ViT-G/14 y decoder de lenguaje de 52 capas; atención con patrón `[Local (SWA-2048) × 3, Global NoPE] × 13` y GQA 32Q / 2KV |
| Parametros totales | 23,93B (22,01B de lenguaje + ~1,9B de visión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; los benchmarks se ejecutan en vLLM con `max_model_len=32768` y ventana local SWA-2048 |
| Tipos de cuantizacion | ModelOpt Mixed-Precision NVFP4 con embeddings BF16 (8-bit); el base usaba NVFP4 también en embeddings |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 16,46 GB en disco) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal: un encoder de visión ViT-G/14 (50 capas, anchura 1536, patch 14) conectado mediante adaptador y proyección de visión al decoder de lenguaje, que consta de 52 capas con dimensión oculta 6.656. La atención alterna tres capas de ventana deslizante (SWA-2048) por cada capa global NoPE, trece repeticiones en total, con GQA de 32 cabezas de consulta y 2 de clave/valor. Las FFN SwiGLU tenían 19.968 de anchura intermedia y se podaron a 14.336, eliminando 5,85B parámetros de lenguaje. El encoder de percepción, adaptador y proyección no se tocan en absoluto: son idénticos bit a bit al upstream.

No hay información detallada sobre el dataset de entrenamiento original (tokens, composición, si hubo RLHF o DPO). Lo que sí se documenta es el procedimiento post-poda: restauración en una sola pasada, completamente sin retropropagación, sin gradientes, sin estados de optimizador ni LoRA/SFT. Consume 11,5 segundos de cómputo (30,4 s extremo a extremo incluyendo exportación) en una RTX 3090 Ti. Los benchmarks reportados comparan tres estados (base 30B, podado sin restaurar y podado con restauración) sobre las mismas 1.056 preguntas retenidas de Knowledge-4 y sobre tareas en vLLM 0.35.0 con `kv_cache_dtype="fp8"`.

## Capacidades
- Generación de texto, razonamiento y conocimiento enciclopédico y científico en inglés.
- Comprensión de imágenes y vídeo en la entrada (image-text-to-text), con salida exclusivamente textual.
- Seguimiento de instrucciones y formatos, incluida la tarea IFEval.
- Tool calling nativo con protocolo propio (`<atem:invoke>`) y abstención ante herramientas irrelevantes (100 % en BFCL-24 IR).
- Razonamiento de múltiples pasos y agentic workflows, con puntuación BFCL de 81,25 % AST.
- Contexto largo: probado en LongBench-v2 con contextos de hasta 28K, con 100 % de retención tras la poda.
- Modo de respuestas directas para evaluated knowledge (`to=user<|message|>`).

## Casos de uso
- Atención al cliente multimodal: el modelo acepta texto e imagen en la entrada con ventana global configurable, permitiendo conversaciones multi-turno donde el usuario adjunta capturas o documentos; útil en soporte técnico o reclamaciones de seguros por daños.
- Análisis de documentos y facturas: extracción de campos de imágenes escaneadas con salida estructurada en texto, aprovechando la integridad del encoder ViT-G/14 para reconocimiento visual.
- Revisión de vídeo/streaming: como soporta entrada de vídeo, puede etiquetar clips cortos con descripciones textuales y alimentar pipelines de moderación de contenido o monitoreo industrial.
- Asistentes con tool calling en producción: el protocolo nativo `<atem:invoke>` y la abstención del 100 % lo hacen adecuado para agentes que deciden cuándo llamar a una API y cuándo responder directamente.
- Razonamiento científico con contexto largo: al conservar GPQA-Diamond por encima del modelo original (34,85 % frente a 33,33 %), sirve para asistencia en preguntas de física, química o biología donde el usuario aporta artículos largos.
- Agentes de codificación con verificación de instrucciones: IFEval-64 con 67,19 % instruction strict permite pipelines que exigen formato rígido (JSON, listas numeradas) en el output.
- Despliegue en GPU única de 24 GB: con 16,46 GB en disco y `--language-model-only` opcional (que deja ~14,3 GiB), permite prototipados locales en RTX 3090 Ti o 4090 sin cuotas de API.
- Investigación sobre pruning y cuantización: es un caso reproducible de restauración sin retropropagación documentada, útil como base experimental para métodos de compresión posteriores.

## Benchmarks y rendimiento

### Conocimiento y razonamiento (Knowledge-4, mismas 1.056 preguntas)

| Benchmark | 30B-NVFP4 (17,40 GB) | Podado (14.336) | Podado + restauración (16,46 GB) | Retención vs. base |
|---|---:|---:|---:|---:|
| MMLU (285) | 71,93 % | 68,07 % | 68,42 % | 95,1 % |
| ARC-Challenge (293) | 87,03 % | 78,50 % | 79,52 % | 91,4 % |
| MMLU-Pro (280) | 47,50 % | 38,93 % | 38,21 % | 80,4 % |
| GPQA-Diamond (198) | 33,33 % | 31,82 % | 34,85 % | 104,6 % |
| Macro promedio | 59,95 % | 54,33 % | 55,25 % | 92,2 % |

### Instrucciones, contexto largo, tool calling y ARC-AGI (vLLM 0.35.0, RTX 3090 Ti)

| Benchmark | Podado | Podado + restauración | Delta |
|---|---:|---:|---:|
| IFEval-64 (prompt strict) | 62,50 % | 67,19 % | +4,69 pp |
| IFEval-64 (instruction strict) | 70,59 % | 75,49 % | +4,90 pp |
| LongBench-v2 (24 cortas, ≤28K) | 37,50 % | 37,50 % | 0,00 pp |
| BFCL-24 tool call nativo (AST) | 81,25 % | 81,25 % | 0,00 pp |
| BFCL-24 abstención en irrelevancia | 100,00 % | 100,00 % | 0,00 pp |
| ARC-AGI v1 (24, greedy 1-intento) | 37,50 % | 25,00 % (parcial) | caída |

Nota: la medición de ARC-AGI en el modelo restaurado aparece truncada en la información disponible; el dato del modelo podado sin restaurar es 37,50 %.

## Requisitos de hardware
- Checkpoint en disco: 16,46 GB en 5 shards safetensors; requiere mover 16,5 GB si se copia filtrado, o aproximadamente 17 GB con la versión de repositorio.
- VRAM para inferencia multimodal: cabe en 24 GB dedicados (RTX 3090 Ti, RTX 4090, A5000, L4, etc.) con KV cache FP8 y `max_model_len=32768`.
- VRAM en modo texto (`--language-model-only`): ~14,3 GiB, permitiendo mayor margen de KV cache o convivencia con otros procesos.
- El base sin podar de 17,40 GB no carga en vLLM 0.35.0 en una GPU única de 24 GB por límite de VRAM y embeddings NVFP4 empaquetados; por eso su evaluación se hizo con streaming capa a capa.
- Recomendación de producción: una GPU de 24 GB para pruebas; en un A100/H100 80 GB se puede aumentar batch, contexto y usar FP16/BF16 si se necesita compatibilidad con otros runtimes.
- Despliegues compatibles: vLLM 0.35.0+ (verificado), además de ejecución con llama.cpp/Ollama, aunque el formato NVFP4 requiere soporte específico; no se garantiza刹那 funcionamiento en runtimes que no hayan incorporado pesos NVFP4.
- Latencia: no se reporta throughput específico; se da tiempo de restauración (11,5 s) pero no tokens/s en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Visión | Contexto | Licencia | Notas |
|---|---|---|---:|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (base) | ~29,6B (27,85B texto + 1,9B visión) | Sí (ViT-G/14) | 28K+ | Apache 2.0 | No carga en 24 GB con vLLM; embeddings NVFP4 |
| Muse-Glimmer-1.5-pruned-14336 (este) | 23,93B (22,01B texto + 1,9B visión) | Sí | 28K+ | Apache 2.0 | 16,46 GB; embeddings BF16 |
| Muse-Glimmer-1.5-pruned-14336-text-only | 22,01B | No | ~28K | Apache 2.0 | 14,73 GB; solo texto, más margen KV cache |
| Alternativas comerciales abiertas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- Modelo derivado de una publicación de usuario individual (mkurman) con 0 descargas y 0 likes en el momento del registro; no hay validación independiente de terceros en la información disponible.
- Idioma limitado a inglés; no se han evaluado capacidades multilingües.
- La poda reduce MMLU-Pro y ARC-Challenge de forma notable (80,4 % y 91,4 % de retención); en tareas de razonamiento de opción múltiple con opciones contraintuitivas el impacto es apreciable.
- ARC-AGI v1 cae del 37,50 % al 25,00 % (parcial) tras la restauración, lo que indica que el método backprop-free restaura conocimiento pero no necesariamente razonamiento abstracto.
- Riesgo de alucinación: no se aportan tasas de truthfulness ni evals de alucinación en la información disponible.
- La restauración preserva tool calling, contexto largo e instrucciones, pero no corrige sesgos; no se han publicado análisis de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un base cuyo acuerdo de uso debe verificarse por separado antes de producción.
- El formato NVFP4 y los embeddings BF16 limitan la portabilidad a runtimes no actualizados; verificar versiones mínimas de vLLM antes de desplegar.
- No hay garantía de que las matrices podadas estén disponibles como pistas interpretables; los shards exportados no permiten revertir a la anchura original.

## Enlaces
- Hugging Face: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- Variante solo texto: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336-text-only
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
