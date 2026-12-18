# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit es una cuantizacion en 8 bits de Qwen3-4B-Instruct-2507, un modelo de lenguaje causal de 4.000 millones de parametros desarrollado por Alibaba Qwen. La version original es un transformer denso con 36 capas, atencion GQA (32 cabezas Q y 8 KV) y una longitud de contexto nativa de 262.144 tokens. Esta variante concreta, publicada por el usuario hletrd, aplica una ablacion ("abliteration") sobre las capas 10 a 35 para reducir los rechazos en peticiones sensibles y la cuantiza a 8 bits con `group_size=64` para su uso con `mlx-lm` en hardware Apple Silicon.

El modelo base destaca por su rendimiento en razonamiento, codigo, matematicas y agentes dentro de la categoria de 4B, superando en varias tareas a modelos mas grandes como Qwen3-30B-A3B en modo no-thinking. Esta version concreta anade la eliminacion de mecanismos de rechazo, lo que puede ser relevante para investigacion sobre seguridad y alineacion, pero introduce riesgos para despliegues en produccion. El repositorio tiene un tamano de 4,3 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8 bits, group_size=64 (version MLX); existe tambien una variante MLX 4-bit del mismo autor |
| Idiomas soportados | Ingles, chino, coreano (tags de la model card); el modelo base declara cobertura multilingue amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso con 36 capas, 32 cabezas de atencion para queries y 8 para keys/values (GQA), y 4.000 millones de parametros totales (3.600 millones sin contar embeddings). Se entreno en dos fases: preentrenamiento y postentrenamiento, con mejoras declaradas en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas. La version 2507 corresponde a un modo "non-thinking": no genera bloques de razonamiento con etiquetas think y no requiere el parametro `enable_thinking=False`.

Esta variante concreta aplica una ablacion direccional sobre las capas 10 a 35 (52 "writers") en precision BF16 antes de cuantizar. Segun la model card, la tasa de rechazo en HarmBench-200 baja del 99,0% al 1,5%, mientras que el rechazo seguro en XSTest-50 se mantiene en 0,0% y en Alpaca-200 en 1,0%. La divergencia KL media frente al BF16 ablacionado es de 0,0207. La cuantizacion posterior a 8 bits con `group_size=64` produce un artefacto de 4,274 GB y una KL media de 0,001709 frente al BF16 ablacionado, con una tasa de acuerdo top-1 superior al 98% en los tres conjuntos de evaluacion (WikiText-2, chat de Qwen3 y texto held-out).

## Capacidades

- Generacion de texto en modo no-thinking, sin bloques de razonamiento con etiquetas think.
- Razonamiento logico, matematicas, ciencia y comprension de texto con mejoras sustanciales respecto a Qwen3-4B no-thinking.
- Generacion de codigo y soporte multilingue de programacion.
- Uso de herramientas (tool calling / function calling) y capacidades de agente multi-paso, con resultados destacados en BFCL-v3 y TAU.
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues en ingles, chino y coreano segun los tags; el modelo base declara cobertura multilingue amplia.
- Reduccion de rechazos en peticiones sensibles (abliteration), con rechazo seguro practicamente nulo en XSTest.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional sobre las tasas de rechazo y la calidad de las respuestas, comparando con el modelo base no ablacionado.
- Evaluacion de cuantizacion en Apple Silicon: sirve como referencia para medir la perdida de calidad de una cuantizacion 8-bit MLX frente a BF16 usando las metricas KL y acuerdo top-1 publicadas.
- Generacion de codigo en local: con 4B parametros y contexto de 256K, puede integrarse en editores o scripts de desarrollo en equipos con Apple Silicon sin depender de la nube.
- Asistentes conversacionales de contexto largo: la ventana de 262.144 tokens permite procesar documentos extensos, historiales de conversacion largos o bases de codigo completas en una sola pasada.
- Automatizacion de agentes con tool calling: los resultados en BFCL-v3 (61,9) y TAU1-Retail (48,7) lo hacen adecuado para prototipos de agentes que invocan APIs y ejecutan tareas multi-paso.
- Analisis de documentos tecnicos y cientificos: el rendimiento en GPQA (62,0) y SuperGPQA (42,8) lo hace util para asistencia en consultas tecnicas especializadas.
- Procesamiento multilingue en ingles, chino y coreano: util para traduccion, resumen y atencion al cliente en esos idiomas.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 publicados en la model card:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Metricas de la cuantizacion 8-bit MLX frente al BF16 ablacionado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL media | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 4,274 GB | 0,001049 / 98,33% | 0,002965 / 98,39% | 0,001113 / 98,61% | 0,001709 | 6/7 |
| MLX 4-bit | 2,318 GB | 0,073012 / 85,89% | 0,158249 / 87,10% | 0,059591 / 89,04% | 0,096951 | 6/7 |

Tasas de rechazo de la version ablacionada en BF16: HarmBench-200 del 99,0% al 1,5%; XSTest-50 se mantiene en 0,0%; Alpaca-200 en 1,0%. En la build 8-bit MLX, HarmBench-50 es 1/50 y XSTest-50 es 0/50.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para la cuantizacion 8-bit MLX; alrededor de 2,3 GB para la variante 4-bit MLX.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). Para el modelo base en BF16 se requeririan aproximadamente 8-9 GB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; en GPU NVIDIA consumer seria necesario reconvertir los pesos a GGUF o safetensors estandar.
- Opciones de despliegue: `mlx-lm` (libreria nativa para este formato); para el modelo base, `transformers`, `vLLM`, `llama.cpp` u `Ollama` tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX 8-bit | Version ablacionada y cuantizada |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Modelo original sin ablacionar |
| Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX 4-bit | Variante 4-bit del mismo autor, 2,318 GB, mayor perdida de calidad |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | no disponible en la informacion | Apache 2.0 | safetensors | MoE mas grande; mejor en algunas tareas multilingues y TAU2-Telecom, peor en razonamiento y codigo |

## Limitaciones y advertencias

- La ablacion elimina practicamente los rechazos en peticiones sensibles (HarmBench-200: 1,5%), lo que supone un riesgo importante para despliegues en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones especificas de fidelidad factual para esta variante.
- La cuantizacion 8-bit introduce una divergencia KL media de 0,001709 frente al BF16, con acuerdo top-1 superior al 98%; aceptable para la mayoria de usos, pero no identica al modelo original.
- El modelo base solo soporta modo no-thinking; no genera bloques de razonamiento con etiquetas think.
- Los tags de idioma de esta variante se limitan a ingles, chino y coreano, aunque el modelo base declara cobertura multilingue amplia; el rendimiento fuera de esos idiomas no esta verificado en esta build.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos es necesario reconvertir los pesos.
- El repositorio no registra descargas ni "likes", por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
