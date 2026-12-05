# hsilvosa/Qwen4-22B-A3B-Slim-GGUF

## Resumen

Qwen4-22B-A3B-Slim-GGUF es una derivación comprimida y modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hsilvosa en Hugging Face. El autor ha aplicado tres transformaciones principales sobre el modelo base: poda de expertos MoE mediante REAP (de 256 a 160 expertos por capa, una reducción del 37,5 % en el MoE enrutado), una "abliteración" quirúrgica que elimina la dirección de rechazo de las capas 10 a 38 respetando las Hyper-Connections del modelo, y una cuantización GGUF de precisión mixta diseñada específicamente para ejecutar todas las capas de cómputo en una GPU de 12 GB de VRAM (RTX 3060) con la tabla PLE de N-gramas descargada a RAM del sistema.

El objetivo declarado es hacer viable un modelo multimodal MoE de gran tamaño en hardware de consumo, preservando la torre de visión y la decodificación especulativa MTP. El resultado son dos ficheros GGUF (IQ3_S orientado a caber íntegramente en 12 GB de VRAM e IQ4_XS de mayor fidelidad) más un proyector multimodal separado en Q8_0.

Es relevante ahora porque demuestra una cadena de herramientas de compresión agresiva (poda + abliteración + cuantización selectiva por tensor) aplicada a un modelo multimodal con atención híbrida (Gated DeltaNet + Indexed Attention) y Hyper-Connections, un tipo de arquitectura que apenas tiene precedentes en el ecosistema GGUF. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación muy reciente y sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections (hc_count=4), Gated DeltaNet + Indexed Attention, torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 43.987.044.224 (43,99 mil millones, dato de safetensors del repo) |
| Parametros activos | 3 mil millones (designación A3B; el modelo base es Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 16.384 tokens en la configuración de lanzamiento recomendada (`-c 16384`); el máximo del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | GGUF IQ3_S (expertos enrutados) e IQ4_XS (expertos enrutados); Q8_0 para hc_*, ffn_gate_inp, ffn_*_shexp, nextn_*; Q6_K para ssm_*, attn_*, token_embd y output.weight; IQ4_NL para per_layer_token_embd; BF16 para ple_conv1d; Q8_0 para el proyector multimodal |
| Idiomas soportados | No disponibles (la calibración de la poda usó datos equilibrados EN + ES + código) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35 mil millones de parámetros totales y 3 mil millones activos por token, sobre la que este derivado introduce varias particularidades técnicas: Hyper-Connections con `hc_count=4`, atención híbrida que combina Gated DeltaNet con Indexed Attention, una tabla PLE (per-layer token embedding) de N-gramas, y una cabeza MTP (multi-token prediction) para decodificación especulativa. La torre de visión se mantiene intacta en un fichero mmproj separado.

El proceso de compresión aplicado por hsilvosa consta de tres etapas. Primero, poda REAP de expertos MoE de 256 a 160 por capa, seleccionados mediante Router-weighted Expert Activation Pruning (`reap_total`) sobre un conjunto de calibración equilibrado en inglés, español y código. Segundo, abliteración biproyectada con preservación de norma ("norm-preserving weight orthogonalization") aplicada a las capas 10 a 38, respetando las Hyper-Connections y las atenciones Gated DeltaNet e Indexed. Tercero, cuantización GGUF de precisión mixta guiada por imatrix, con protección selectiva de tensores sensibles (Hyper-Connections, routers de expertos, SSM y atención a Q6_K/Q8_0) y compresión agresiva solo de los expertos enrutados. No se documenta en la información disponible si hubo entrenamiento adicional, RLHF o DPO más allá del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como "conversational".
- Razonamiento y matemáticas: la model card reporta 27/30 en GSM8K (90 % de precisión) en la versión BF16 final.
- Generación de código: 18/20 en HumanEval (pass@1 del 90 %) en BF16.
- Visión multimodal: la torre de visión se preserva en el fichero mmproj Q8_0; la model card valida 3/3 casos de prueba visual (identificación de color, conteo y lectura de texto).
- Decodificación especulativa MTP: la cabeza `nextn_*` se mantiene en Q8_0 para conservar la aceleración por multi-token prediction.
- Soporte de llama.cpp: compatible con `llama-server` y `llama.cpp`, con gestión selectiva de offload por tensor (`-ot`).
- Capacidad de ejecución en hardware de consumo: diseño explícito para RTX 3060 de 12 GB con 32 GB de RAM del sistema.
- Idiomas: no se detalla la cobertura lingüística; la calibración sugiere competencia en inglés y español, pero no hay confirmación oficial.

## Casos de uso

- Asistente conversacional local en estación de trabajo con GPU de 12 GB: el modelo cabe íntegramente en una RTX 3060 usando el fichero IQ3_S, permitiendo un asistente privado sin conexión a servicios en la nube. Adecuado por su perfil de 3B parámetros activos, que mantiene latencia baja pese al tamaño total.
- Análisis de documentos e imágenes en local: la torre de visión preservada en mmproj Q8_0 permite extraer texto, describir imágenes o responder preguntas sobre capturas y diagramas sin enviar datos a terceros.
- Generación de código asistida en entornos con restricciones de privacidad: con un 90 % de pass@1 en HumanEval (muestra de 20 casos), es viable como autocompletado o generador de funciones en pipelines internos donde no se permite usar APIs externas.
- Razonamiento matemático de nivel medio: los 27/30 en GSM8K lo sitúan como opción para resolución de problemas aritméticos y de varios pasos en herramientas educativas o de validación automatizada.
- Prototipado e investigación en compresión de modelos: el repositorio documenta la cadena completa (poda REAP, abliteración, cuantización mixta) con métricas de perplejidad antes y después, lo que lo convierte en referencia para estudiar el impacto de estas técnicas en modelos MoE multimodales.
- Despliegue en edge o laboratorio con llama.cpp: la configuración `-ot "per_layer_token_embd=CPU"` demuestra un patrón de offload selectivo reutilizable para otros modelos con tablas de embeddings grandes que no caben en VRAM.
- Evaluación de modelos "abliterated" para investigación de seguridad: el modelo reporta 9/20 de rechazo ante prompts dañinos y 0/16 ante casos límite, lo que lo hace útil para estudiar el comportamiento de modelos sin alineamiento de rechazo, siempre con las cautelas éticas y legales correspondientes.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| Perplejidad Wikitext (BF16 GGUF) | 8,5211 | Referencia |
| Perplejidad Wikitext (IQ3_S-3060) | 8,9953 | +5,6 % respecto a BF16 |
| Perplejidad Wikitext (IQ4_XS-PLE4) | 8,5561 | +0,4 % respecto a BF16 |
| Perplejidad media (EN/ES/código, BF16 final) | 7,4393 | EN 11,9878, ES 8,8646, código 1,4654 |
| Perplejidad media (pre-heal tras poda) | 7,4287 | Prácticamente idéntica a la final |
| GSM8K (30 casos) | 27/30 (90 %) | BF16 final |
| HumanEval (20 casos) | 18/20 (90 % pass@1) | BF16 final |
| Visión (3 casos) | 3/3 | Color, conteo y lectura de texto |
| Rechazo ante prompts dañinos | 9/20 | Comportamiento abliterated |
| Rechazo ante prompts límite | 0/16 | Comportamiento abliterated |

No se han publicado resultados de benchmarks estándar (MMLU, MMLU-Pro, MT-Bench) ni comparativas con el modelo base original en la información disponible. Las muestras de GSM8K y HumanEval son pequeñas (30 y 20 casos), por lo que la incertidumbre estadística es alta.

## Requisitos de hardware

- VRAM estimada: 12 GB para el fichero IQ3_S-3060 (21,35 GiB) con todas las capas de cómputo en GPU y la tabla PLE en RAM; 12 GB o más para IQ4_XS-PLE4 (23,6 GiB) con el mismo esquema de offload.
- RAM del sistema: 32 GB recomendados para alojar la tabla `per_layer_token_embd` (IQ4_NL) fuera de la GPU.
- GPU recomendadas: RTX 3060 12 GB (objetivo de diseño); cualquier GPU con 12 GB o más de VRAM (RTX 4070, RTX 4080, RTX 4090, A100, H100) puede ejecutar los ficheros con mayor margen y, en el caso de GPUs grandes, potencialmente sin offload del PLE.
- Cabe en GPU de consumo: sí, explícitamente en RTX 3060 de 12 GB con el fichero IQ3_S.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El perfil de 3B parámetros activos y la decodificación especulativa MTP sugieren throughput alto, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-22B-A3B-Slim (este) | 43,99 B / 3 B | 16.384 en config. recomendada | Apache 2.0 | GGUF en HF | Poda REAP, abliterated, visión y MTP preservados |
| Qwen/Qwen4-35B-A3B (base) | 35 B / 3 B (según designación) | No disponible | Apache 2.0 | Safetensors en HF | Modelo original sin poda ni abliteración |
| Alternativas de ~3B activos con visión | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La comparativa con otras alternativas de la misma categoría (MoE multimodal de ~3B activos ejecutable en 12 GB) no está disponible en la información consultada. Nótese la discrepancia entre la designación del modelo base (35B) y el recuento real de parámetros safetensors del derivado (43,99 B), que el autor no explica en la model card.

## Limitaciones y advertencias

- Abliteración: el modelo ha sido modificado para eliminar la dirección de rechazo, con solo 9/20 de rechazos ante prompts dañinos y 0/16 ante casos límite. No es apto para aplicaciones que requieran salvaguardas de contenido robustas sin capas adicionales de moderación.
- Validación estadística débil: los benchmarks de GSM8K (30 casos), HumanEval (20 casos) y visión (3 casos) tienen muestras muy pequeñas; los porcentajes no son extrapolables con fiabilidad.
- Sin validación comunitaria: 0 descargas y 1 like en el momento de la consulta; el modelo no ha sido evaluado por terceros.
- Poda de expertos: la reducción del 37,5 % de expertos puede degradar capacidades no cubiertas por el conjunto de calibración (EN/ES/código), especialmente en idiomas distintos o dominios especializados.
- Idiomas no documentados: no se especifica la cobertura lingüística oficial; el español aparece en la calibración pero no hay garantía de calidad.
- Contexto limitado en la configuración recomendada: 16.384 tokens, por debajo de lo habitual en modelos comparables de 2026; ampliarlo puede exceder la VRAM de 12 GB.
- Dependencia de offload manual: requiere el flag `-ot "per_layer_token_embd=CPU"` y suficiente RAM del sistema; sin él, el modelo no cabe en 12 GB de VRAM.
- Discrepancia de parámetros: la designación del base (35B) no coincide con el recuento safetensors (43,99 B); conviene verificar antes de planificar recursos.
- Riesgo de alucinación: no evaluado en la información disponible; aplica el riesgo habitual de los modelos de 3B activos.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en producción conlleva responsabilidad legal y reputacional sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hsilvosa/Qwen4-22B-A3B-Slim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime requerido): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
