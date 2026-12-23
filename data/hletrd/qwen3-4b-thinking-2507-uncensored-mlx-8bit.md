# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario hletrd. Se trata de un derivado "abliterated" (con las direcciones de rechazo eliminadas) y cuantizado para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) desarrollado por el equipo Qwen, con 36 capas y una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha radica en dos aspectos: por un lado, permite ejecutar un modelo de razonamiento de ultima generacion en hardware Apple con un peso de 4,274 GB en disco; por otro, la abliteracion reduce la tasa de rechazo en HarmBench-200 del 27,0% al 0,0% manteniendo una divergencia KL media de 0,0051 frente al BF16 original. El modelo solo funciona en modo thinking, por lo que la plantilla de chat incluye por defecto las etiquetas think.

La licencia es Apache 2.0, heredada del modelo base, y los idiomas declarados en la ficha de Hugging Face son ingles, chino y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4.000 millones (4,0B); 3.600 millones sin embeddings |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8-bit affine (MLX); el autor publica tambien una variante MLX 4-bit |
| Idiomas soportados | Ingles, chino, coreano (segun la ficha de HF) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 4,3 GB; build de 4,274 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA: 32 cabezas de query y 8 de key/value) y 4.000 millones de parametros totales. La version 2507 se entreno con un enfasis especifico en escalar la capacidad de razonamiento del modelo, mejorando la profundidad y calidad de las cadenas de pensamiento, asi como las capacidades de instruccion, uso de herramientas y comprension de contexto largo. El modelo solo opera en modo thinking: no existe modo instruct sin razonamiento, y la plantilla de chat inserta automaticamente las etiquetas think.

Sobre el modelo base, hletrd aplico una abliteracion en BF16 sobre las capas 13 a 35 con 46 writers, seguida de una cuantizacion affine de 8 bits para MLX. Segun la model card, la abliteracion reduce la tasa de rechazo en HarmBench-200 del 27,0% al 0,0%, y la tasa de rechazo en modo thinking del 96,7% al 0,0% (27 de 30 casos cerrados). La divergencia KL media frente al BF16 abliterated es de 0,0051 en tres textos de evaluacion. No se detallan en la informacion disponible los datos exactos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en modo thinking obligatorio (cadenas de pensamiento extendidas).
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras notables en AIME25, HMMT25 y LiveCodeBench v6 respecto a la version anterior.
- Soporte de tool calling y function calling (BFCL-v3: 71,2).
- Capacidades de agente y razonamiento multi-paso (TAU1-Retail: 66,1; TAU2-Airline: 58,0).
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh, ko); MultiIF: 77,3.
- Sin capacidades de vision ni audio segun la informacion disponible.
- Comportamiento sin rechazos (uncensored) por la abliteracion aplicada.

## Casos de uso

- Razonamiento matematico y cientifico en local: el modelo obtiene 81,3 en AIME25 y 55,5 en HMMT25, por lo que es adecuado para resolver problemas de competicion en un portatil Apple Silicon sin depender de la nube.
- Generacion de codigo asistida en entornos de desarrollo: con LiveCodeBench v6 de 55,2 y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para generar y revisar codigo.
- Agentes autonomos de multiples pasos: los resultados en TAU2-Airline (58,0) y TAU2-Retail (53,5) lo hacen viable para flujos de reserva, atencion al cliente o gestion de tickets con llamadas a herramientas.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado.
- Investigacion sobre alineacion y seguridad: la abliteracion con metricas KL y tasas de rechazo documentadas lo convierte en una herramienta para estudiar el efecto de eliminar direcciones de rechazo en modelos de razonamiento.
- Prototipado en Apple Silicon: al estar en formato MLX y pesar 4,274 GB, permite iterar rapidamente en Mac con memoria unificada sin GPU dedicada.
- Generacion creativa sin filtros: la eliminacion de rechazos (0,0% en HarmBench-200) facilita tareas de escritura creativa o roleplay que otros modelos rechazan.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-4B Thinking y Qwen3-30B-A3B Thinking (segun la model card del modelo base):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas de fidelidad de la cuantizacion MLX 8-bit frente al BF16 abliterated (WikiText-2, chat y texto reservado):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---|---|---|---|---|
| MLX 8-bit | 4,274 GB | 0,001139 / 98,34% | 0,001217 / 98,74% | 0,001338 / 98,20% | 0,001231 |
| MLX 4-bit | 2,318 GB | 0,061919 / 87,71% | 0,063740 / 89,59% | 0,072919 / 87,52% | 0,066193 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4,3 GB para el build de 8 bits (tamano del repo), mas el overhead de contexto KV; el build de 4 bits ocupa 2,318 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el modelo esta en formato MLX y no se distribuye en GGUF ni safetensors estandar para GPU NVIDIA.
- Cabe en consumer GPU: si, en Mac con al menos 8 GB de memoria unificada; no hay version CUDA publicada en esta ficha.
- Opciones de despliegue: `mlx_lm` (comando `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit --prompt "..."`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | Apache 2.0 | MLX 8-bit | Abliterated, solo Apple Silicon |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | Apache 2.0 | safetensors BF16 | Modelo original con rechazos |
| Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | Apache 2.0 | MLX 4-bit | Mismo autor, 2,318 GB, mayor perdida (KL 0,066) |
| Qwen3-30B-A3B Thinking | 30B (MoE) | no disponible | Apache 2.0 | safetensors | Referencia de la model card; mayor calidad en varios benchmarks |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad (0,0% en HarmBench-200), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es adecuado para despliegues de cara al publico sin moderacion adicional.
- Solo funciona en modo thinking, con cadenas de razonamiento largas; esto incrementa la latencia y el consumo de tokens de salida.
- El modelo esta cuantizado a 8 bits en MLX, con una divergencia KL media de 0,001231 frente al BF16 abliterated; la variante 4-bit pierde bastante mas fidelidad (KL 0,066193).
- Idiomas soportados limitados a ingles, chino y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de razonamiento de 4B, especialmente en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia y avisos (NOTICE) que deben respetarse.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay builds CUDA, GGUF ni compatibles con vLLM en esta ficha.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper referenciado: arxiv:2505.09388
