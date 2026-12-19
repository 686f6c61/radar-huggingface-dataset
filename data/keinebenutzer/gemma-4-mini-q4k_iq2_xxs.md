# keinebenutzer/Gemma-4-MINI-Q4K_IQ2_XXS

## Resumen

Gemma-4-MINI-Q4K_IQ2_XXS es una cuantización GGUF mixta, publicada por el usuario keinebenutzer, del modelo google/gemma-4-26B-A4B-it, un transformador de mezcla de expertos (MoE) de 25.233.142.046 parámetros totales con 8 expertos activos por token, 30 capas, ventana de atención deslizante de 1024 en patrón 5:1, contexto nativo de 262.144 tokens y soporte de visión. El objetivo declarado del autor es reducir el peso a unos 10.052.036.352 bytes (9571 MiB, 3,18 BPW) para que el modelo quepa en una GPU de 4 GB, en concreto una RTX A2000 Laptop.

La cuantización combina Q4_K para atención y FFN denso (con algunos tensores de atención en Q6_K), tipos IQ2_XXS/IQ2_XS/Q1_0 para los expertos MoE y un ancla de clase Q8 para embeddings y LM-Head, construida con llama-imatrix sobre un corpus propio y un fork parcheado de llama-quantize. Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de 26B en hardware muy limitado, aunque con una calidad degradada de forma agresiva y sin bloque MTP/nextn integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos, 8 activos por token), 30 capas, atención deslizante de 1024 en patrón 5:1 |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 8 expertos de 128 por token (denominación A4B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; 12.288 estables en GPU de 4 GB |
| Tipos de cuantizacion | Mixta: Q4_K (atención y FFN denso), Q6_K (algunos tensores de atención), IQ2_XXS solicitado para expertos (efectivo IQ2_XS/Q1_0 en 60 tensores), Q8_0 en embeddings/LM-Head; 3,18 BPW |
| Idiomas soportados | Multilingüe |
| Licencia | gemma-4-license (licencia del modelo base; cabecera GGUF declara apache-2.0 con enlace a la licencia de Gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 8 activos por token, 30 capas y atención deslizante con ventana de 1024 en un patrón 5:1, con contexto nativo de 262.144 tokens y capacidad de visión. Esta ficha describe la cuantización derivada, no el entrenamiento original de Gemma 4, del que no se aportan datos de tokens, composición del dataset ni fases de RLHF/DPO en la información disponible.

El proceso de cuantización partió del archivo gemma-4-26B-A4B-it-Q8_0.gguf, se calibró con llama-imatrix sobre un corpus propio de temática mixta en CPU y se cuantizó con un fork de llama-quantize con sobreescrituras por tensor (regex --tensor-type): tipo base Q4_K, expertos ffn_gate_up_exps y ffn_down_exps solicitados como IQ2_XXS, token_embd.weight fijado a Q8_0 y --allow-requantize. El resultado son 10.052.036.352 bytes y 9571 MiB de pesos a 3,18 BPW. Cabe destacar que 60 tensores de expertos cayeron a IQ2_XS/Q1_0 por fallback del cuantizador, por lo que la mezcla real de expertos es IQ2_XS/Q1_0 pese al nombre del archivo. La cuantización no incluye bloque MTP/nextn, de modo que la decodificación especulativa requiere un drafter externo.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento configurable (el autor reporta mediciones con reasoning effort low).
- Procesamiento de imagen y texto (pipeline image-text-to-text, visión nativa del modelo base).
- Capacidades multilingües heredadas del modelo base.
- Soporte de conversación multi-turno con contexto largo (hasta 262.144 tokens nativos, 12.288 estables en 4 GB).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Decodificación especulativa mediante drafter externo (DFlash2, --spec-draft-n-max 2).
- No se documenta en la información disponible soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional en portátil con GPU de 4 GB: el modelo cabe en una RTX A2000 Laptop con contexto de 12.288 tokens, KV en q4_0 y flash-attn activado, alcanzando 30,4 t/s de decodificación, suficiente para chat interactivo local.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede describir capturas, diagramas o páginas escaneadas en flujos de extracción de información, aunque la cuantización agresiva limita la precisión en tareas finas.
- Razonamiento rápido en entornos con VRAM restringida: el autor lo describe como un "caballo de batalla rápido con razonamiento", adecuado para clasificación, resúmenes y preguntas-respuestas donde prima la latencia sobre la exactitud máxima.
- Prototipado de pipelines multimodales en local: permite validar integraciones con llama.cpp y endpoints antes de migrar a cuantizaciones de mayor precisión o al modelo base completo.
- Servicio de generación de texto en CPU/GPU mixta: el prefill de 288 t/s a contexto 12.288 permite atender prompts moderados con baja latencia en hardware de gama de entrada.
- Evaluación comparativa de cuantizaciones: útil como punto de referencia de calidad mínima (3,18 BPW) frente a Q4_K_M o Q8_0 del mismo modelo base para decidir el compromiso calidad/VRAM.
- Generación de código exploratoria: el autor advierte que no es una cuantización de referencia para coding, por lo que solo sería adecuada para borradores o autocompletado no crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de inferencia medidas en una RTX A2000 de 4 GB con llama.cpp b13435:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decode | 30,4 t/s | Mediana de 6 ejecuciones en caliente |
| Prefill | 288 t/s | ctx 12288, KV q4_0, flash-attn on |
| VRAM usada | ~3,93/4 GB | Con drafter DFlash2, --spec-draft-n-max 2 |
| Contexto maximo estable | 12288 | ctx 16384 carga pero falla en cudaGraphInstantiate con prompts largos |
| MoE cache (--moe-cache-mib) | 21 vs 25 t/s | Efecto negativo en esta GPU |

## Requisitos de hardware

- VRAM para inferencia: ~3,93 GB con contexto 12.288, KV q4_0, flash-attn y drafter externo; los pesos ocupan 9571 MiB, por lo que el modelo completo no cabe en 4 GB sin el esquema de cuantización mixta y el contexto reducido.
- GPU objetivo declarada: RTX A2000 Laptop de 4 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más para el contexto reducido; con 8-12 GB se puede ampliar el contexto y prescindir de compresión KV agresiva; A100/H100 no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB como la RTX A2000 Laptop; en RTX 3050/4060 de 8 GB habría margen para contexto mayor.
- Despliegue: llama.cpp (versión b13435 o superior), con soporte de GGUF; compatible con endpoints; drafter externo oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF para decodificación especulativa.
- Latencia y throughput: 30,4 t/s de decode y 288 t/s de prefill medidos en RTX A2000 4 GB; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-MINI-Q4K_IQ2_XXS (esta ficha) | 25,2B totales, 8 activos | 262.144 nativos, 12.288 estables en 4 GB | GGUF mixta, 3,18 BPW | gemma-4-license | Hugging Face, 0 descargas, 1 like |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales, 8 activos | 262.144 | Pesos originales / Q8_0 GGUF | gemma-4-license | Hugging Face (modelo oficial) |
| oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF | Drafter especulativo | no disponible | GGUF | no disponible | Hugging Face |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q8_0) | 25,2B totales | 262.144 | Q4_K_M / Q8_0 | gemma-4-license | Hugging Face (comunidad) |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Calidad degradada de forma agresiva: el autor la describe como adecuada para un servicio rápido con razonamiento, pero no como cuantización de referencia para coding.
- Discrepancia entre nombre y contenido: los expertos se solicitaron como IQ2_XXS, pero 60 tensores cayeron a IQ2_XS/Q1_0 por fallback del cuantizador.
- Sin bloque MTP/nextn: la decodificación especulativa exige un drafter externo; no funciona de forma autónoma.
- Límite práctico de contexto en 4 GB: 12.288 tokens es el muro estable; 16.384 carga pero provoca fallos en cudaGraphInstantiate con prompts largos.
- El MoE cache (--moe-cache-mib) empeora el rendimiento en la GPU medida (21 frente a 25 t/s).
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgos ni de tasas de alucinación para esta cuantización; la compresión a 3,18 BPW puede incrementar errores en tareas de precisión.
- Restricciones de licencia: hereda la gemma-4-license del modelo base, con términos de uso comercial que deben revisarse; la cabecera GGUF declara apache-2.0 con enlace a la licencia de Gemma, lo que puede generar ambigüedad.
- Repositorio con 0 descargas y 1 like: no hay validación comunitaria ni mantenimiento demostrado.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/keinebenutzer/Gemma-4-MINI-Q4K_IQ2_XXS
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter DFlash2: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
