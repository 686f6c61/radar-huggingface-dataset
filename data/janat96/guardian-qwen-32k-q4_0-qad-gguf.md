# Janat96/guardian-qwen-32k-q4_0-qad.gguf

## Resumen

Guardian Qwen 32k Q4_0 QAD es una cuantización GGUF en Q4_0 del checkpoint pre-SFT `Janat96/guardian-qwen-32k`, derivado a su vez de `Qwen/Qwen2.5-0.5B-Instruct` mediante poda progresiva de vocabulario (de 151.936 a 32.768 tokens). El modelo conserva la arquitectura Qwen2 (`Qwen2ForCausalLM`) con 387 millones de parámetros activos y una ventana de contexto de 32.768 tokens, y está pensado como pieza de un runtime local llamado Cerberus para narrar grafos de código y dependencias.

La cuantización se ha realizado con AutoRound 0.17.0 (SignRoundV2 más destilación KL de modelo completo, QAD), calibrando con 128 filas mixtas de prosa en inglés y código Python/Cypher. El resultado es un fichero de 233.881.664 bytes (223,05 MiB) con 290 tensores: 168 proyecciones lineales en Q4_0, los embeddings en Q8_0 y 121 tensores de normalización y sesgos en F32.

Es relevante para desarrolladores que necesitan un modelo pequeño, de licencia Apache 2.0 y ejecutable en GPU de consumo o incluso en iGPU con memoria unificada, capaz de generar explicaciones en lenguaje natural de trazas de grafos de llamadas bajo restricciones gramaticales (llguidance), manteniendo además capacidad de instrucciones generales en inglés al no haber pasado por SFT específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, 24 bloques, hidden_size 896, intermediate_size 4864, 14 cabezas de consulta y 2 cabezas KV, RoPE con theta 1.000.000, rms_norm_eps 1e-6) |
| Parametros totales | 387.258.240 (metadatos del Hub; 387M activos según la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_0 (168 proyecciones lineales), Q8_0 (token_embd.weight), F32 (121 tensores de normas RMS y sesgos Q/K/V); 4,81 BPW sobre carga de tensores |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tokenizer gpt2 con pre-tokenizador qwen2, plantilla ChatML, eos_token_id 32748, 32.490 merges BPE) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2 de 24 bloques con 14 cabezas de consulta y 2 cabezas KV (GQA), dimensión oculta 896 y dimensión intermedia 4864. El vocabulario está podado a 32.768 tokens frente a los 151.936 del Qwen2.5-0.5B-Instruct original, tras una cadena de poda intermedia por `Janat96/guardian-qwen-latin` (105.062 tokens). El checkpoint base es pre-SFT: no ha recibido ajuste supervisado específico de la familia Guardian, lo que le permite conservar capacidad de seguimiento de instrucciones generales en inglés además de tareas de narración de código.

La cuantización se llevó a cabo en dos fases con `auto-round==0.17.0` (`scheme="W4A16"`, `format="gguf:q4_0"`, `model_dtype="float32"`, `amp=False`, semilla 2027) sobre una GTX 1080 Ti, en 549,7 segundos y con 6,07 GiB de VRAM pico. La primera fase aplicó `SignRoundV2Quantizer` (150 iteraciones, `enable_alg_ext=True`) en los 24 bloques; la segunda aplicó `QADQuantizer` (destilación KL de modelo completo, 120 iteraciones, LR 3e-4, `minmax_lr` 1,5e-4, acumulación de gradiente 2, gradient checkpointing), alcanzando una pérdida KL mínima de 3,576e-02. La calibración usó 128 filas concatenadas a seqlen 768 y batch 2 (68 ventanas empaquetadas): 64 fragmentos de prosa inglesa de `NeelNanda/pile-10k` y 64 fragmentos de código Python/Cypher. Los embeddings se mantuvieron en Q8_0 porque los 896 features no alineaban limpiamente con las restricciones de bloque de Q4_0.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones generales (checkpoint pre-SFT).
- Generación de explicaciones en lenguaje natural de grafos de dependencias y llamadas, orientadas al runtime Cerberus Codemap.
- Salida estructurada compatible con restricciones gramaticales de `llguidance` (esquemas JSON con campos como `overview`, `how_its_used`, `steps[]`, `unable_note`).
- Comprensión y narración de código Python y Cypher.
- Prefijado de tokens (`ff_tokens`) para forzar prefijos como rutas de fichero, títulos de método o marcas `UNABLE:`.
- Conversación multi-turno con plantilla ChatML, limitada por ventana de 32.768 tokens.
- Sin capacidades de tool calling, agentes autónomos, visión, audio ni modo de razonamiento explícito documentadas.

## Casos de uso

- Narración de trazas de ejecución de grafos de código en IDE o CLI: el runtime inyecta el grafo de dependencias (por ejemplo una traza de `SnapshotCypher.execute` llamando a `_project`) y el modelo redacta una explicación por pasos en inglés, con el vocabulario de 32.768 tokens suficiente para nombres de símbolos de un repositorio concreto.
- Asistente de revisión de código local: sobre una máquina con GPU de consumo o iGPU, el modelo puede resumir qué hace una función y quién la invoca usando contexto de hasta 32k tokens para volcar ficheros relevantes.
- Generación de comentarios y documentación de Python/Cypher: al estar calibrado con fragmentos de ambos lenguajes, mantiene coherencia al describir consultas de grafo y código Python en documentación técnica.
- Salida estructurada con gramáticas llguidance: integrable en pipelines que exijan JSON estricto (por ejemplo campos `file`, `lines`, `title`), donde el runtime prellena parte de los campos y el modelo completa el resto.
- Servicio de texto en entornos con VRAM muy limitada: el fichero de unos 224 MiB permite servir generación de texto en GPU integrada o tarjetas con 4 GB, dejando margen para la caché KV en Q8_0.
- Evaluación y desarrollo de técnicas de cuantización: con SHA-256 y receta de calibración documentadas, sirve como referencia reproducible para comparar AutoRound SignRoundV2 y QAD frente a cuantizaciones GGUF estándar en un modelo de 387M parámetros.
- Filtro o pre-clasificador textual en pipelines de código: al conservar instrucciones generales en inglés, puede etiquetar fragmentos o prosa corta antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones del runtime propio (`cerb_runtime.dll` con `llguidance` sobre Vulkan0, iGPU AMD Radeon con memoria unificada, `n_ctx = 3072`, caché KV en Q8_0) narrando una traza real `.rl`:

| Configuracion | Carga / prefill / generacion | Tokens (gen / ff_tokens) | Observacion |
|---|---:|---:|---|
| Esquema JSON completo, `repeat_penalty = 1.0` | 0,98 s / 1601,3 ms / 5336,0 ms | 338 / 36 | Repetía frases literalmente entre `overview`, `how_its_used` y `unable_note`; añadía `/` al inicio de rutas |
| Esquema JSON completo, `rp = 1.10` | 0,97 s / 1584,8 ms / 6160,8 ms | 416 / 34 | Menos solape en `steps[]`, pero seguían duplicados los textos de `how_its_used` y `unable_note` |
| Esquema JSON completo, `rp = 1.12` | 0,97 s / 1617,5 ms / 5005,2 ms | 317 / 34 | Eliminaba bucles entre campos y respetaba los rangos de líneas, con recorte menor en títulos |
| Prosa sin esquema + prefijos `ff_tokens` + ancla de símbolo, `rp = 1.12` (recomendada) | 1,09 s / 1725,0 ms / 3892,1 ms | 259 / 50 | Mejor velocidad y coherencia: el runtime inyecta `file`, `lines` y `title` |

Estos datos corresponden a una iGPU con memoria unificada y a un caso concreto; no se han reportado mediciones en GPU dedicada ni de throughput en lote.

## Requisitos de hardware

- VRAM para inferencia: el fichero GGUF ocupa 223,05 MiB; hay que sumar la caché KV en Q8_0, que depende del contexto (la medición del runtime usa `n_ctx = 3072`). Con 1-2 GB de memoria total sobra para uso conversacional corto.
- GPU recomendadas: cualquier GPU discrete con 2 GB o más (GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, etc.) ejecuta el modelo con holgura; también funciona en iGPU con memoria unificada (el autor midió en una AMD Radeon integrada con corrección UMA).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo con al menos 2 GB de VRAM o memoria compartida; también en CPU.
- Opciones de despliegue: llama.cpp y las herramientas que lo envuelven (Ollama, LM Studio, llama-cpp-python); el runtime documentado es `cerb_runtime.dll` con `llguidance` sobre Vulkan (Vulkan0). El repo no documenta despliegue con vLLM ni TGI (no soportan GGUF Q4_0 de forma directa).
- Latencia y throughput estimados: en iGPU con `n_ctx = 3072` y caché KV Q8_0, el prefill medido ronda 1,6-1,7 s y la generación de 259-416 tokens entre 3,9 y 6,2 s según configuración de gramática y penalización de repetición. No hay datos de throughput en GPU dedicada.
- Cuantización de referencia para hardware muy ajustado: el propio Q4_0 del repo (4,81 BPW), con embeddings en Q8_0 y normas/sesgos en F32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| Guardian Qwen 32k Q4_0 QAD (este) | 387M | 32.768 | Inglés | Apache 2.0 | GGUF (Q4_0/Q8_0/F32) | Pre-SFT, vocabulario podado a 32.768, calibrado con prosa y Python/Cypher, orientado a narración de grafos |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 | Multilingüe (29+ idiomas) | Apache 2.0 | safetensors, GGUF, etc. | Instruct ajustado con RLHF; vocabulario completo de 151.936 tokens; más tamaño y sin poda |
| Janat96/guardian-qwen-32k (BF16) | 387M | 32.768 | Inglés | Apache 2.0 | safetensors (BF16) | Mismo checkpoint base pre-punto de cuantización; mayor huella de memoria y sin compatibilidad GGUF directa |
| Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf | ~387M (derivado) | 32.768 | Inglés | Apache 2.0 | GGUF Q4_0 | Variante SFT especializada en veredictos `approve`/`deny` de autorización de herramientas; menos capacidad conversacional general |

No hay resultados de benchmarks públicos de MMLU, HumanEval u otros que permitan comparar rendimiento numérico con las alternativas; la comparativa se limita a arquitectura, tamaño, contexto y licencia.

## Limitaciones y advertencias

- Alucinación de rutas y símbolos: en las pruebas del autor el modelo insertaba `/` inicial en rutas de fichero y derivaba a nombres incorrectos (por ejemplo "Connection class") bajo esquemas completos; conviene forzar `file`, `lines` y `title` como prefijos de tokens como hace el runtime recomendado.
- Bucles de repetición: con `repeat_penalty = 1.0` repetía frases entre campos (`overview`, `how_its_used`, `unable_note`); se recomienda `repeat_penalty = 1.12`.
- Idioma: solo inglés declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: aunque la arquitectura soporta 32.768 tokens, las mediciones publicadas usan `n_ctx = 3072`; no hay validación reportada de comportamiento con ventanas de 32k completas.
- Calidad tras cuantización: el vocabulario podado a 32.768 tokens puede degradar la cobertura de identificadores raros o multilingües respecto al Qwen2.5-0.5B original; no se han publicado evaluaciones de fidelidad frente al BF16.
- Sin capacidades de agentes ni tool calling documentadas: no es adecuado para flujos con llamadas a herramientas sin capa externa.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; no obstante, al derivar de `Qwen/Qwen2.5-0.5B-Instruct` conviene conservar avisos de atribución.
- Estado de publicación: el repo tenía 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria externa ni resultados de terceros que respalden el comportamiento fuera del runtime del autor.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Janat96/guardian-qwen-32k-q4_0-qad.gguf
- Modelo base pre-SFT BF16: https://huggingface.co/Janat96/guardian-qwen-32k
- Variante SFT especializada en veredictos: https://huggingface.co/Janat96/guardian-qwen-latin-sft-250k-32k-q4_0-qad.gguf
- Modelo ancestral con poda intermedia: https://huggingface.co/Janat96/guardian-qwen-latin
- Modelo original del que deriva la familia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
- Motor de restricciones gramaticales llguidance: https://github.com/guidance-ai/llguidance
