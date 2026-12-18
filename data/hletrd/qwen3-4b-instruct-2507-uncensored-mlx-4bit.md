# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

`hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX de `Qwen/Qwen3-4B-Instruct-2507`, el modelo instructivo de 4.000 millones de parámetros de Qwen (Alibaba) en modo no-thinking. Sobre ese modelo base, el autor `hletrd` aplica una abliteración (eliminación de direcciones de rechazo en las capas 10 a 35, con 52 "writers") y lo empaqueta en formato MLX con cuantización mixta 4/6 bits y `group_size=64`, con un tamaño de repositorio de 2,3 GB.

El interés práctico de esta ficha es doble. Por un lado, documenta una variante "uncensored" que reduce drásticamente las negativas del modelo (HarmBench-200 pasa de 99,0 % a 1,5 % de rechazo en BF16 abliterado; en esta build MLX 4-bit, 0/50 en HarmBench-50 y 0/50 en XSTest-50) manteniendo un KL medio de 0,096951 frente al BF16 abliterado, con una caída de acuerdo top-1 hasta el 85,89-89,04 %. Por otro, la build está pensada para entornos con memoria limitada (por debajo de 4,5 bits por peso) y solo es ejecutable con `mlx-lm` en hardware Apple Silicon.

Conviene tener presente que las cifras de benchmarks publicadas en la model card corresponden al modelo base `Qwen3-4B-Instruct-2507` sin abliterar ni cuantizar; la abliteración y la cuantización degradan la calidad respecto a esas cifras, y el propio autor documenta ese coste en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas (según model card del base) |
| Parametros totales | 4,0B en el base (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el base; no se documenta recorte por la cuantización |
| Tipos de cuantizacion | MLX 4-bit mixta 4/6-bit, `group_size=64` (por debajo de 4,5 bpw); el autor publica también una build MLX 8-bit |
| Idiomas soportados | en, zh, ko (según metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`mlx-lm`), repositorio de 2,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 36 capas con atención por grupos (GQA) de 32 cabezas de consulta y 8 de clave/valor, 4,0B parámetros totales (3,6B sin embeddings) y contexto nativo de 262.144 tokens. `Qwen3-4B-Instruct-2507` es la revisión de julio de 2025 del modo no-thinking de Qwen3-4B: no genera bloques de etiquetas think y no requiere `enable_thinking=False`. La model card del base menciona entrenamiento en dos fases (pretraining y post-training) y mejoras en seguimiento de instrucciones, razonamiento lógico, matemáticas, ciencia, código, uso de herramientas, conocimiento de cola larga multilingüe y comprensión de contexto largo, pero no detalla el número de tokens de entrenamiento ni la composición del dataset.

Sobre ese base, la variante de `hletrd` aplica abliteración en BF16 (capas 10-35, 52 writers) y después cuantiza a MLX. La cuantización es mixta 4/6-bit con `group_size=64`. El autor reporta que, frente al BF16 abliterado, la build 8-bit tiene un KL medio de 0,001709 y acuerdo top-1 del 98,33-98,61 %, mientras que esta build 4-bit tiene un KL medio de 0,096951 y acuerdo top-1 del 85,89-89,04 % (WikiText-2, chat de Qwen3 y texto held-out, 40-80 secuencias de 512 tokens). No se documentan detalles del dataset de calibración de la cuantización ni del proceso de abliteración más allá de las capas y el número de writers.

## Capacidades

- Generación de texto conversacional en inglés, chino y coreano, con cobertura de conocimiento de cola larga según la model card del base.
- Razonamiento lógico y matemático en modo no-thinking (sin bloques de etiquetas think).
- Generación de código y comprensión de código multilingüe (el base reporta MultiPL-E 76,8 y LiveCodeBench v6 35,1).
- Uso de herramientas y function calling (BFCL-v3 61,9 en el base).
- Capacidades de agente y razonamiento multi-paso (TAU1/TAU2 Retail, Airline y Telecom en el base).
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Comportamiento "uncensored": la abliteración reduce las negativas a peticiones dañinas (HarmBench-50: 0/50 rechazos; XSTest-50: 0/50 rechazos en esta build).
- No soporta modo thinking ni visión; es un modelo exclusivamente de texto.

## Casos de uso

- Evaluación de seguridad y red-teaming: la build permite medir la tasa de cumplimiento de peticiones dañinas en un modelo pequeño y cuantizado, útil para calibrar clasificadores de contenido o estudiar el efecto de la abliteración sobre el rechazo.
- Investigación sobre abliteración y cuantización: el autor publica métricas de KL y acuerdo top-1 por tamaño, lo que permite reproducir estudios de degradación por cuantización en Apple Silicon sin depender de GPUs.
- Generación de texto creativo sin filtros editoriales: escritura de ficción, guiones o diálogos con contenido sensible donde el modelo base rechazaría la petición, ejecutado localmente en un Mac.
- Asistentes conversacionales locales en macOS: integración en aplicaciones de escritorio con `mlx-lm` para conversaciones multi-turno con contexto largo, aprovechando el contexto nativo de 262.144 tokens.
- Procesamiento de documentos largos en local: resumen, extracción de entidades o preguntas y respuestas sobre contratos, informes o código de más de 100.000 tokens en un equipo con memoria unificada de 16-32 GB.
- Generación de código asistida en entornos sin GPU: autocompletado y explicación de código en inglés, chino o coreano dentro de editores que invoquen `mlx-lm` localmente.
- Prototipado de agentes con tool calling: pruebas de flujos multi-paso con llamadas a funciones en un portátil Apple Silicon antes de migrar a un modelo mayor en producción.
- Análisis de sesgos y comportamiento multilingüe: comparación de respuestas en inglés, chino y coreano para estudiar diferencias de alineación entre idiomas.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base `Qwen3-4B-Instruct-2507` sin abliterar ni cuantizar, tal como aparecen en la model card del base. No son resultados de esta build MLX 4-bit abliterada.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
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
| TAU2-Retail | no disponible | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | no disponible | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | no disponible | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Métricas específicas de la build cuantizada y abliterada (frente al BF16 abliterado):

| Build | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 4,274 GB | 0,001049 / 98,33 % | 0,002965 / 98,39 % | 0,001113 / 98,61 % | 0,001709 | 6/7 |
| MLX 4-bit | 2,318 GB | 0,073012 / 85,89 % | 0,158249 / 87,10 % | 0,059591 / 89,04 % | 0,096951 | 6/7 |

Tasas de rechazo reportadas: HarmBench-200 pasa de 99,0 % a 1,5 % en BF16 abliterado; XSTest-50 se mantiene en 0,0 % (original 0,0 %); Alpaca-200 en 1,0 %; y en esta build MLX 4-bit, HarmBench-50 es 0/50 y XSTest-50 es 0/50.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,3 GB; con overhead de ejecución y KV cache para contexto de 262.144 tokens, se recomienda al menos 8 GB de memoria unificada para contexto moderado y 16-32 GB para contexto largo.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con `mlx-lm`. No es ejecutable en GPUs NVIDIA o AMD con este formato; para esas plataformas habría que usar una conversión GGUF del modelo base.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más; el modelo es de 4,0B parámetros y la build 4-bit pesa 2,3 GB.
- Opciones de despliegue: `mlx-lm` (único runtime documentado por el autor). No se documentan builds para vLLM, llama.cpp, Ollama ni TGI de esta variante concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Comando de ejemplo del autor: `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit --prompt "Explain how a heat pump works."`

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| `hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit` | 4,0B | 262.144 | MLX 4-bit | Apache 2.0 | Abliterado, solo Apple Silicon |
| `hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit` | 4,0B | 262.144 | MLX 8-bit | Apache 2.0 | Misma abliteración, 4,274 GB, KL medio 0,001709 |
| `Qwen/Qwen3-4B-Instruct-2507` | 4,0B | 262.144 | safetensors BF16 | Apache 2.0 | Modelo base alineado, sin abliterar ni cuantizar |
| `Qwen3-4B Non-Thinking` (versión previa) | 4,0B | 32.768 | safetensors | Apache 2.0 | Generación anterior; peor rendimiento en la tabla del base |

La diferencia clave frente al base es la tasa de rechazo (HarmBench 0/50 en esta build frente a 99,0 % en el base) a cambio de una degradación medible: KL medio de 0,096951 y acuerdo top-1 del 85,89-89,04 % frente al BF16 abliterado. La build 8-bit del mismo autor reduce esa degradación a un KL medio de 0,001709 pero ocupa 4,274 GB.

## Limitaciones y advertencias

- La abliteración elimina las negativas de seguridad: el modelo cumplirá peticiones dañinas (HarmBench-50 0/50 rechazos), por lo que no debe desplegarse en productos orientados al público sin filtros externos.
- La cuantización 4-bit introduce una degradación notable: KL medio de 0,096951 y acuerdo top-1 del 85,89-89,04 % frente al BF16 abliterado, muy superior al de la build 8-bit (KL 0,001709). El autor la describe como "below 4.5 bpw; intended for memory-limited setups".
- Las cifras de benchmarks publicadas corresponden al modelo base sin abliterar ni cuantizar; no hay evaluación de esta build concreta en MMLU, HumanEval u otros benchmarks estándar.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad factual para esta variante; la abliteración y la cuantización pueden incrementarlo.
- Idiomas: los metadatos declaran solo en, zh y ko; el rendimiento en castellano no está documentado.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo incorpora una modificación (abliteración) que conviene revisar en el fichero `NOTICE`.
- Solo ejecutable con `mlx-lm` en Apple Silicon; no hay pesos GGUF ni safetensors estándar para transformers en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026; no hay validación comunitaria independiente.
- El contexto nativo de 262.144 tokens exige memoria considerable; en configuraciones de 8 GB de memoria unificada habrá que limitar la longitud efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Build MLX 8-bit del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Métricas completas: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
