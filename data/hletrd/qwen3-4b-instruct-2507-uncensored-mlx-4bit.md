# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX de Qwen3-4B-Instruct-2507, el modelo causal de 4.000 millones de parámetros publicado por Alibaba Qwen en julio de 2025. El autor de la adaptación, hletrd, ha aplicado una ablación selectiva de componentes de rechazo (abliteration) sobre las capas 4 a 35 con 64 «writers» en precisión BF16, y después ha cuantizado el resultado a 4 bits afín para Apple Silicon. El resultado reduce la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 %, manteniendo un KL de 0,0083 frente al BF16 original en WikiText-2.

El modelo resuelve un caso de uso muy concreto: ejecutar localmente, en un Mac con memoria unificada limitada, un asistente conversacional de propósito general sin filtros de rechazo y con una ventana nativa de 262.144 tokens. Es relevante ahora porque combina tres tendencias: el auge de las ejecuciones locales en Apple Silicon mediante MLX, la demanda de modelos «uncensored» para investigación y aplicaciones de nicho, y la mejora sustancial que Qwen aplicó en la versión 2507 respecto a Qwen3-4B original (MMLU-Pro de 58,0 a 69,6, GPQA de 41,7 a 62,0, ZebraLogic de 35,2 a 80,2).

Al tratarse de una adaptación comunitaria, conviene evaluarla con cautela: la cuantización de 4 bits agrupa los pesos por debajo de 4,5 bits por peso, lo que degrada la fidelidad respecto al BF16 (concordancia top-1 del 86,1 % en WikiText-2 frente al 98,2 % de la variante de 8 bits). Los benchmarks publicados corresponden al BF16 sin cuantizar, no a los archivos de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con atención agrupada por queries (GQA), 36 capas, 32 cabezas de consulta y 8 de clave/valor |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 4 bits afín (MLX), por debajo de 4,5 bits por peso; el mismo autor publica una variante de 8 bits |
| Idiomas soportados | Inglés, chino y coreano (etiquetas del repositorio); el modelo base declara cobertura multilingüe más amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`), 2,3 GB de repositorio |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c0`) |
| Modo de razonamiento | No-thinking (no emite etiquetas think) |
| Tamaño del peso | 2,318 GB (4 bits) frente a 4,274 GB (8 bits) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de 36 capas con GQA (32 cabezas de consulta y 8 de clave/valor) y 4.000 millones de parámetros totales, de los que 3.600 millones no pertenecen a los embeddings. Qwen3-4B-Instruct-2507 corresponde a la segunda iteración de la línea Qwen3 en modo no-thinking, con mejoras declaradas en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, programación y uso de herramientas. El autor no desglosa el número de tokens de preentrenamiento ni la composición del dataset, por lo que esos datos no están disponibles en la ficha.

La innovación específica de esta adaptación es doble. Primero, una abliteración aplicada sobre el BF16 con 64 «writers» en las capas 4 a 35, que elimina la dirección de rechazo del espacio de activaciones y lleva la tasa de rechazo en HarmBench-200 del 99,0 % al 0,0 %, mientras que XSTest-50 mantiene un 0,0 % de rechazo seguro y Alpaca-200 un 1,0 %. La divergencia KL respecto al BF16 original es de 0,0083 en WikiText-2 y 0,0078 en texto reservado, lo que indica una deriva de distribución pequeña pero medible. Segundo, la cuantización afín a 4 bits en MLX, que reduce el tamaño a 2,318 GB a costa de una concordancia top-1 del 86,08 % en WikiText-2 frente al 98,22 % de la versión de 8 bits; el autor advierte explícitamente que está por debajo de 4,5 bpw y destinada a configuraciones con memoria restringida.

## Capacidades

- Generación de texto en modo conversacional con ventana nativa de 262.144 tokens, adecuada para documentos largos y conversaciones de muchos turnos.
- Razonamiento no-thinking: el modelo no emite bloques de etiquetas think y no requiere `enable_thinking=False`.
- Conocimiento general y científico evaluado en MMLU-Pro (69,6), GPQA (62,0) y SuperGPQA (42,8) en el modelo base.
- Matemáticas y razonamiento simbólico: AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2) en el modelo base.
- Programación en varios lenguajes: LiveCodeBench v6 (35,1) y MultiPL-E (76,8); Aider-Polyglot (12,9).
- Uso de herramientas y capacidad de agente: BFCL-v3 (61,9), TAU1-Retail (48,7), TAU1-Airline (32,0), TAU2-Retail (40,4), TAU2-Airline (24,0), TAU2-Telecom (13,2).
- Seguimiento de instrucciones y alineación con preferencias subjetivas: IFEval (83,4), Arena-Hard v2 (43,4), Creative Writing v3 (83,5), WritingBench (83,4).
- Multilingüismo: MultiIF (69,0), MMLU-ProX (61,6), INCLUDE (60,1), PolyMATH (31,1) en el modelo base.
- Comportamiento sin filtros de rechazo: tasa de rechazo del 0,0 % en HarmBench-200 tras la abliteración.
- No se ha documentado soporte de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente local en Apple Silicon: el repositorio está empaquetado como MLX y pesa 2,318 GB, de modo que se ejecuta con `mlx_lm` en un Mac con memoria unificada de 8 a 16 GB, sin GPU dedicada ni conexión a servicios externos.
- Atención al cliente automatizada: la ventana nativa de 262.144 tokens permite mantener conversaciones multi-turno muy largas con historial completo e insertar documentación de producto extensa sin truncar el contexto.
- Generación de código asistida en entornos de desarrollo: el modelo base puntúa 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E, y admite tool calling (BFCL-v3 de 61,9), por lo que puede integrarse en editores o pipelines internos con llamadas a funciones.
- Automatización de agentes con herramientas: los resultados en TAU/Harness indican que el modelo sigue instrucciones con retorno de API; su tamaño de 4 bits permite desplegar varios agentes en un mismo Mac o en un pequeño clúster de Apple Silicon.
- Análisis de documentos jurídicos o técnicos largos: la ventana de 256K habilitaría (en el modelo base sin cuantizar) el procesamiento íntegro de contratos, expedientes o libros de referencia en una sola pasada.
- Investigación sobre seguridad de modelos: la variante abliterada, junto con las medidas de rechazo publicadas, está pensada para estudiar cómo persisten o desaparecen las direcciones de rechazo tras la ablación, y para comparar variantes de 8 frente a 4 bits.
- Aplicaciones donde el filtro de contenido limita la tarea: escritura creativa sin censura editorial, generación de guiones sobre temas sensibles o pruebas de robustez de clasificadores de contenido, siempre dentro del marco legal aplicable.
- Prototipado de asistentes multilingües en inglés, chino y coreano: el modelo base obtiene 60,1 en INCLUDE y 61,6 en MMLU-ProX, superior a la generación anterior Qwen3-4B (53,8 y 49,6).

## Benchmarks y rendimiento

Los resultados siguientes corresponden al modelo BF16, no a los archivos cuantizados de este repositorio. La primera tabla compara la versión original con la abliterada antes de cuantizar.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 72,62 % | 91,58 % | 66,47 % | 70,24 % | 82,44 % |
| Uncensored | 72,32 % | 90,90 % | 65,87 % | 69,96 % | 81,89 % |

Fidelidad de la cuantización respecto al BF16 abliterado (WikiText-2, chat y texto reservado):

| Build | Tamaño | WikiText-2 KL / top-1 | Chat KL / top-1 | Reserva KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8 bits | 4,274 GB | 0,001204 / 98,22 % | 0,001491 / 98,45 % | 0,001380 / 98,45 % | 0,001358 |
| MLX 4 bits | 2,318 GB | 0,070950 / 86,08 % | 0,073220 / 89,18 % | 0,064660 / 88,98 % | 0,069610 |

Comparación del modelo base con otros modelos de tamaño similar (datos de la model card de Qwen, no del BF16 abliterado):

| | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | Qwen3-30B-A3B Non-Thinking | GPT-4.1-nano |
|---|---:|---:|---:|---:|
| MMLU-Pro | 69,6 | 58,0 | 69,1 | 62,8 |
| GPQA | 62,0 | 41,7 | 54,8 | 50,3 |
| AIME25 | 47,4 | 19,1 | 21,6 | 22,7 |
| LiveCodeBench v6 | 35,1 | 26,4 | 29,0 | 31,5 |
| IFEval | 83,4 | 81,2 | 83,7 | 74,5 |
| BFCL-v3 | 61,9 | 57,6 | 58,6 | 53,0 |

No se han publicado resultados de benchmarks sobre los pesos cuantizados a 4 bits de este repositorio; las métricas de cuantización se limitan a divergencia KL y concordancia top-1.

## Requisitos de hardware

- VRAM y memoria unificada: el repositorio ocupa 2,318 GB en disco; en Apple Silicon la inferencia cabe en Mac con 8 GB de memoria unificada, aunque se recomienda un mínimo de 16 GB para usar contexto largo (la ventana de 262.144 tokens requiere una KV cache considerable).
- Plataforma: los pesos están en formato MLX y están diseñados para el framework `mlx-lm` de Apple; no son directamente utilizables en vLLM, TGI ni llama.cpp sin conversión previa.
- GPU compatibles con MLX: Apple M1, M2, M3, M4 y sus variantes Pro, Max y Ultra. No se ha documentado ejecución en GPU NVIDIA o AMD con estos archivos.
- Opciones de despliegue: `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit --prompt "..."` es el comando indicado por el autor. La model card sugiere dar el enlace al agente de código para que lo instale con `mlx-lm`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la información facilitada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4.000 M | 262.144 | 72,32 % (BF16 abliterado) | Apache 2.0 | MLX, 4 bits |
| Qwen3-4B-Instruct-2507 (original) | 4.000 M | 262.144 | 72,62 % | Apache 2.0 | BF16, safetensors |
| Qwen3-4B-Instruct-2507-Uncensored (BF16) | 4.000 M | 262.144 | 72,32 % | Apache 2.0 | BF16, safetensors |
| Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4.000 M | 262.144 | 72,32 % (BF16 abliterado) | Apache 2.0 | MLX, 8 bits, 4,274 GB |

La variante de 8 bits del mismo autor conserva una concordancia top-1 del 98,2 % frente al 86,1 % de esta versión de 4 bits, a cambio de duplicar aproximadamente el peso (4,274 GB frente a 2,318 GB). El modelo base original comparte licencia y contexto, pero aplica filtros de rechazo (99,0 % en HarmBench-200). Alternativas de la misma categoría (como Qwen3-4B original o modelos densos de 4.000 millones de otros fabricantes) no tienen datos comparativos disponibles en este repositorio; el autor no publica la comparación.

## Limitaciones y advertencias

- La abliteración elimina la tasa de rechazo (0,0 % en HarmBench-200), lo que significa que el modelo puede producir contenido sensible sin avisar; el uso responsable y legal recae por completo en el operador.
- La cuantización a 4 bits degrada la fidelidad: concordancia top-1 del 86,08 % en WikiText-2 frente al BF16, con un KL medio de 0,0696, sensiblemente peor que la versión de 8 bits (0,00136). Los benchmarks del modelo base no son extrapolables directamente a esta versión.
- La deriva de la abliteración persistente: KL de 0,0083 en WikiText-2 y 0,0078 en texto reservado respecto al BF16 original; el MMLU cae 0,3 puntos y Arc-Challenge 0,6.
- Riesgo de alucinación: el modelo tiene 4.000 millones de parámetros y 3.600 millones sin embeddings, por debajo de un modelo de 30B o de un GPT-4.1-nano en varios benchmarks; conviene validar sus salidas en aplicaciones críticas.
- Idiomas: solo se han etiquetado inglés, chino y coreano; el comportamiento en castellano no está documentado ni medido.
- Contexto efectivo: Aunque la ventana nativa es de 262.144 tokens, los resultados publicados de benchmarking usan secuencias cortas; el rendimiento en contextos largos no está verificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo derivado y modificado, el aviso del autor (`NOTICE` y `LICENSE`) debe mantenerse.
- Estado del repositorio: 224 descargas, 0 «likes», creado el 18 de diciembre de 2026 y actualizado el 28 de diciembre de 2026; el autor ha tenido que retirar métricas de chat KL de una versión previa por haberse medido sobre textos erróneos.
- Plataforma: los archivos solo funcionan con MLX; no son portables a vLLM, Ollama o llama.cpp sin conversión explícita de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo abliterado en BF16: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored
- Variante de 8 bits: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Artículo arXiv: https://arxiv.org/abs/2505.09388
- Métricas de cuantización del autor (BENCHMARKS.md en el repositorio) y archivo `accuracy-by-size.csv`
