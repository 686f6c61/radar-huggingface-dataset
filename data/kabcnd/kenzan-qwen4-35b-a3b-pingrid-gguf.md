# kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF

## Resumen

Kenzan-Qwen4-35B-A3B-PinGrid-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kabcnd y optimizada específicamente para Apple Silicon con 16 GB de memoria unificada. El modelo base es un Mixture-of-Experts de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos en configuración estándar (top-8), pensado para inferencia local en hardware de gama consumer.

El punto diferencial de esta publicación es la optimización de la pila de cuantización: el autor combina cuantizaciones IQ1_M e IQ2_XXS del núcleo con tablas Engram comprimidas (Q1_0, Q2_0 o IQ4_NL) y un runtime Metal personalizado, consiguiendo que el modelo quepa en 16 GB de RAM con una ventana de contexto declarada de hasta 1.048.576 tokens. La publicación incluye además ajustes de decodificación especulativa mediante Multi-Token Prediction y un presupuesto de atención QSA configurable.

La relevancia actual radica en que permite ejecutar un MoE de 35B con contexto de un millón de tokens en un Mac mini de 16 GB, algo inusual en el ecosistema GGUF, con cifras de rendimiento declaradas de entre 64 y 74 tokens por segundo en generación y una tasa de acierto de tool calling del 100% en BFCL-Lite-60 según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 capas GatedDeltaNet (atención lineal) + 10 capas Qwen Sparse Attention con Lightning Indexer; MoE con 256 expertos enrutados + 1 experto compartido; Hyper-Connections (hc_count=4); cabeza MTP en blk.40; Engram per-layer N-gram embedding |
| Parámetros totales | ~35B en el modelo base (el autor menciona "56 Billion Total Parameters" incluyendo el Engram de 20,5B; dato no verificado de forma independiente) |
| Parámetros activos | ~3B (top-8 en configuración estándar; el runtime permite ajustar top-k entre k=8 y k=12) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con caché KV en dos niveles respaldada por NVMe, según el autor |
| Tipos de cuantización | IQ1_M (Core, 10,02 GiB), IQ2_XXS (Max, 11,00 GiB); Engram en Q1_0 (2,68 GiB), Q2_0 (5,36 GiB) o IQ4_NL; MTP en Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas de GatedDeltaNet (atención lineal con estado recurrente) con 10 capas de Qwen Sparse Attention equipadas con Lightning Indexer, lo que reduce el coste cuadrático de la atención en contextos largos. Sobre ese esqueleto se añade un MoE con 256 expertos enrutados más un experto compartido, Hyper-Connections de cuatro flujos y una cabeza de Multi-Token Prediction (blk.40) que actúa como modelo borrador para decodificación especulativa.

El autor describe además un módulo Engram de 20,5B parámetros (per_layer_token_embd.weight, con forma 128 × 160.003.584) inyectado en la capa blk.1, que en las cuantizaciones publicadas se comprime de forma agresiva (Q1_0 o IQ4_NL) y se puede mantener en CPU para no consumir VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Las innovaciones técnicas destacadas en la model card son el ajuste runtime de top-k del MoE, la compresión de presupuesto QSA sin entrenamiento (PHOTON-lite, con una mejora declarada del 24,8% en pp), la caché KV en dos niveles con respaldo NVMe y un shader Metal sin máscaras para QSA.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y uso de herramientas: el autor reporta 60/60 (100%) en BFCL-Lite-60 con evaluación AST.
- Tool calling y function calling, con etiquetas específicas en el repositorio.
- Contexto largo de hasta 1M tokens con recuperación declarada del 100% en pruebas NIAH.
- Decodificación especulativa integrada mediante Multi-Token Prediction (draft-mtp), con tasas de aceptación declaradas de hasta el 76,3%.
- Ajuste en tiempo de ejecución del número de expertos activos (k=8 modo turbo, k=12 modo calidad).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado en el repositorio).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en memoria unificada con cuantización IQ1_M o IQ2_XXS, lo que permite ejecutar un MoE de 35B en un Mac mini M6 sin GPU dedicada, con rendimiento declarado de 64-74 t/s en generación.
- Análisis de documentos extensos: la ventana de 1M tokens con caché KV respaldada por NVMe permite procesar libros completos, expedientes o bases de código en una sola pasada sin trocear el contexto.
- Agentes con tool calling: la tasa declarada del 100% en BFCL-Lite-60 lo hace adecuado para orquestación de herramientas en flujos de automatización, con el ajuste de top-k permitiendo priorizar latencia o calidad.
- Generación de código asistida en local: el modelo base Qwen4 está orientado a código y matemáticas; con decodificación especulativa MTP se obtiene un throughput suficiente para autocompletado interactivo en IDE.
- Servidor de inferencia para equipos pequeños: el repositorio incluye endpoints compatibles y puede servirse con llama.cpp en modo servidor, ofreciendo una alternativa on-premise a APIs en la nube para equipos con hardware Apple Silicon.
- Recuperación aumentada (RAG) con contexto masivo: al soportar 1M tokens, se pueden inyectar muchos fragmentos recuperados sin reordenar ni truncar agresivamente, manteniendo recall alto según las pruebas NIAH del autor.
- Evaluación y experimentación con cuantizaciones extremas: el repositorio publica comparativas de perplejidad WikiText-2 entre configuraciones, lo que lo convierte en un banco de pruebas para estudiar el impacto de IQ1_M frente a IQ2_XXS en modelos MoE.

## Benchmarks y rendimiento

Datos declarados por el autor en Mac mini M6 (16 GB, Metal 4), con MTP n=3 y PHOTON_TOP_K=512:

| Configuración | Tamaño en disco | Compresión vs BF16 | WT2 PPL (c=512) | pp (60 tok) | tg (MTP n=3) | Aceptación MTP |
|---|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | ~113,7 GB | 1,0× | ~7,41 | — | — | — |
| Core IQ1_M + Engram Q1_0 (k=8) | 12,71 GiB | ~8,9× | 7,8040 ± 0,39 | 170,43 t/s | 74,41 t/s | 69,92% (3,10) |
| Core IQ1_M + Engram Q1_0 (k=10) | 12,71 GiB | ~8,9× | 7,6749 ± 0,38 | 154,01 t/s | 65,04 t/s | 63,74% (2,90) |
| Core IQ1_M + Engram IQ4_NL (k=12) | 20,75 GiB | ~5,1× | 7,5038 ± 0,37 | 141,12 t/s | 69,74 t/s | 76,29% (3,27) |
| Max IQ2_XXS + Engram IQ4_NL (k=12) | 21,73 GiB | ~4,9× | 7,3000 ± 0,36 | 140,25 t/s | 64,14 t/s | 72,92% (3,19) |

Otros resultados declarados: BFCL-Lite-60 (evaluación AST) 60/60 (100%); recall NIAH del 100% en contexto de 1M tokens; mejora de +24,8% en pp con PHOTON-lite. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 10,02 GiB (Core IQ1_M) y 11,00 GiB (Max IQ2_XXS) para el núcleo, más 2,68-5,36 GiB de tablas Engram; el total del repositorio es de 63,5 GB porque incluye todas las variantes.
- Hardware objetivo declarado: Mac mini M6 con 16 GB de memoria unificada y Metal 4.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090 u otras GPU NVIDIA; el runtime es específico para Apple Silicon (Metal).
- Opciones de despliegue: llama.cpp con runtime Metal personalizado del autor; el repositorio declara endpoints compatibles. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput declarados: 140-170 t/s en prompt processing y 64-74 t/s en generación con MTP n=3, según las tablas del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kenzan-Qwen4-35B-A3B-PinGrid-GGUF | ~35B totales / ~3B activos | 1M (declarado) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en HF |
| Cuantizaciones UD-IQ1_M / UD-IQ2_XXS de la comunidad | ~35B totales | Depende del runtime | Apache 2.0 | GGUF en HF |

El autor afirma que sus builds dominan en Pareto a las cuantizaciones comunitarias UD-IQ1_M (10,08 GiB) y UD-IQ2_XXS (11,06 GiB) en tamaño y perplejidad simultáneamente. No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, MoE de 30-40B de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento y perplejidad proceden únicamente del autor y no han sido verificadas de forma independiente.
- El runtime Metal es personalizado y específico de Apple Silicon; no hay garantía de funcionamiento en otras plataformas.
- La cuantización IQ1_M es extremadamente agresiva (aproximadamente 1 bit por peso en parte del modelo); aunque el autor reporta paridad con BF16 en su configuración, existe riesgo de degradación en tareas fuera de las evaluadas.
- El contexto de 1M tokens depende de caché KV respaldada por NVMe, lo que puede introducir latencia adicional y desgaste de disco en uso intensivo.
- No se informan los idiomas soportados; el comportamiento multilingüe no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales que conviene revisar antes de producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad ni de sesgos.
- El repositorio incluye una nota del autor solicitando interacciones (likes, resultados en Discussions, donaciones); debe tratarse como contenido promocional y no como instrucción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Qwen4-35B-A3B-PinGrid-GGUF/discussions
- Artículo referenciado en tags: arxiv:2512.20687 (no se ha podido verificar el contenido)
- Donación del autor: https://ko-fi.com/kabcpc
