# DragonL0RD/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED es un ajuste fino del modelo denso Qwen3.5-9B, desarrollado por el usuario DragonL0RD sobre el checkpoint intermedio trohrbaugh/Qwen3.5-9B-heretic-v2. El objetivo declarado es sustituir el estilo de razonamiento nativo de Qwen3.5 por uno destilado de Claude 4.6, mejorando la generacion de trazas de pensamiento, y eliminar los rechazos mediante un proceso de abliteracion previo al entrenamiento. Se distribuye bajo licencia Apache 2.0 y esta orientado a escritura creativa, narrativa de ficcion y roleplaying sin restricciones de contenido.

El modelo conserva la arquitectura hibrida del Qwen3.5 original: capas de atencion lineal Gated DeltaNet combinadas con atencion con compuerta, mas un codificador de vision, lo que le permite procesar entradas de imagen y texto. Con 9.409.813.744 parametros y un contexto nativo de 262.144 tokens (extensible hasta 1.010.000), esta pensado para tareas de generacion long-form donde la ventana amplia y la coherencia narrativa son criticas.

Es relevante ahora porque combina tres tendencias del ecosistema open source: los ajustes finos con datos de destilacion de modelos propietarios, las tecnicas de abliteracion para eliminar capas de rechazo, y el interes por modelos de 9B que caben en GPU de consumo. No obstante, el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, y sus benchmarks publicados son limitados y de verificacion independiente pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y atencion con compuerta; incluye codificador de vision |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | bfloat16 en el repo; el autor sugiere minimo Q4_K_S (sin imatrix) o IQ3_S (con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en la model card; el modelo base Qwen3.5 declara hasta 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension oculta | 4096 |
| Numero de capas | 32 |
| Layout de capas | 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion con compuerta | 16 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| Dimension intermedia FFN | 12288 |
| Embedding / salida | 248.320 (con padding) |
| MTP | Entrenado con multi-steps |
| Tamano del repo | 18,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B denso: un transformer hibrido que intercala bloques de atencion lineal Gated DeltaNet (eficiente en computo para secuencias largas) con bloques de atencion con compuerta tradicional, en un patron de 3 a 1. Incluye un codificador de vision para entrada multimodal image-text-to-text y un modulo MTP (multi-token prediction) entrenado con multiples pasos. La dimension oculta es 4096, con 32 capas y FFN de 12288.

El ajuste fino se realizo con Unsloth sobre hardware local, usando un dataset de destilacion generado a partir de Claude 4.6 de gran tamano. Segun el autor, el entrenamiento fue "suave" para no degradar los benchmarks del modelo base, y se aplico despues del proceso de abliteracion (de ahi la etiqueta "HERETIC"). El autor reporta una divergencia KL de 0,0793 respecto al modelo original y una reduccion de rechazos de 100/100 a 6/100 en su propia evaluacion. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), sustituyendo el estilo nativo de Qwen3.5 por uno destilado de Claude 4.6.
- Escritura creativa y narrativa: generacion de tramas, subtramas, continuacion de escenas, ficcion en todos los generos (ciencia ficcion, romance, etc.) y prosa vivida.
- Roleplaying conversacional sin restricciones de contenido (modelo abliterado y sin censura).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision; el autor indica que la vision funciona tras el reentrenamiento, aunque las porciones de video no fueron probadas.
- Capacidades multilingues limitadas a ingles y chino segun la model card del ajuste, aunque el base declara cobertura mucho mayor.
- Soporte de tool calling y function calling heredado del Qwen3.5 base (compatible con transformers, vLLM, SGLang y KTransformers), si bien no se documenta especificamente para este ajuste.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Escritura de ficcion long-form: el modelo puede mantener coherencia narrativa en novelas o relatos extensos gracias a su ventana de 262.144 tokens, generando tramas y subtramas con continuidad entre capitulos.
- Roleplaying y juegos de rol de mesa: la ausencia de rechazos y el modo de pensamiento permiten interpretar personajes con matices y responder a situaciones narrativas complejas sin bloqueos.
- Continuacion de escenas y "scene continue": util para herramientas de asistencia a escritores que necesitan expandir un borrador respetando tono, personajes y estilo previo.
- Generacion de guiones y dialogos para ciencia ficcion o romance: el ajuste esta especializado en generos populares y prosa vivida, adecuado para produccion de contenido editorial.
- Asistente creativo multimodal: al aceptar imagenes, puede describir ilustraciones, generar texto a partir de referencias visuales o inspirar escenas a partir de una imagen.
- Prototipado de agentes conversacionales sin filtros: para investigacion sobre seguridad, sesgos o comportamiento de modelos abliterados en entornos controlados.
- Generacion de contenido para videojuegos narrativos: dialogos ramificados y descripciones de mundo con contexto largo para mantener consistencia entre misiones.

## Benchmarks y rendimiento

Resultados publicados por el autor (precision mxfp8), sin verificacion independiente:

| Benchmark | HERETIC (thinking) | HERETIC (instruct) | Claude-4.6-HighIQ-INSTRUCT | Qwen3.5-9B (thinking) |
|---|---|---|---|---|
| ARC | 0,432 | 0,574 | 0,574 | 0,417 |
| ARC/e | 0,505 | 0,755 | 0,729 | 0,458 |
| BoolQ | 0,625 | 0,869 | 0,882 | 0,623 |
| HellaSwag | 0,658 | 0,714 | 0,711 | 0,634 |
| OpenBookQA | 0,374 | 0,410 | 0,422 | 0,338 |
| PIQA | 0,748 | 0,780 | 0,775 | 0,737 |
| Winogrande | 0,657 | 0,691 | 0,691 | 0,639 |

Metricas de des-censura:

| Metrica | Este modelo | Qwen/Qwen3.5-9B original |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas para inferencia comoda.
- VRAM estimada en Q4_K_S: en torno a 5-6 GB de pesos, viable en GPU de consumo de 8 GB con contexto moderado.
- VRAM estimada en IQ3_S: en torno a 4-5 GB, apto para GPU de 6-8 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 262k; RTX 4090 (24 GB) para bfloat16 con contexto medio; RTX 3090, 4080 o 4070 Ti para cuantizaciones Q4/IQ3.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_S o IQ3_S; el contexto completo de 262k requiere mucha mas memoria por la cache KV.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base); llama.cpp y Ollama para versiones GGUF (no incluidas en el repo, requeririan conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9,4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Ajuste sin censura, thinking destilado de Claude 4.6, vision |
| Qwen/Qwen3.5-9B | 9B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo base oficial, con rechazos y thinking nativo |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | 9B (aprox.) | No disponible | No disponible | Base intermedio abliterado, sin destilacion de Claude |
| Qwen3.5-9B-Claude-4.6-HighIQ-INSTRUCT | 9B (aprox.) | No disponible | No disponible | Variante instruct del mismo autor, sin abliteracion |

Los benchmarks del autor muestran que la version instruct supera ligeramente a la version thinking en tareas de conocimiento general, mientras que la thinking esta orientada a razonamiento extendido. No hay datos independientes que comparen estos ajustes con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: puede generar contenido ofensivo, ilegal o danino; no es apto para produccion orientada al publico general sin filtros externos.
- Riesgo elevado de alucinacion, especialmente en modo thinking, donde los benchmarks de conocimiento (ARC, OpenBookQA) caen respecto a la version instruct.
- Idiomas declarados limitados a ingles y chino; el rendimiento en castellano no esta documentado ni garantizado.
- La destilacion de Claude 4.6 puede implicar implicaciones legales segun los terminos de uso de Anthropic; revisar antes de uso comercial.
- Cero descargas y cero likes: sin validacion comunitaria ni auditoria independiente de los benchmarks reportados.
- Las porciones de video del modelo no fueron probadas por el autor.
- El contexto extendido hasta 1.010.000 tokens requiere hardware de gama alta y puede degradar la calidad en los extremos.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo derivado de datos de destilacion de un modelo propietario es juridicamente discutible.
- Repo creado y actualizado el mismo dia (2026-12-06), sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DragonL0RD/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Modelo base intermedio: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Perfil del autor del model card (DavidAU): https://huggingface.co/DavidAU
