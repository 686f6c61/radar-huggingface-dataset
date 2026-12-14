# inductiveML/Coastline-Inkling-2-Mini-1.69bit

## Resumen

Coastline-Inkling-2-Mini-1.69bit es una compresión completa del modelo `thinkingmachines/Inkling-2-Mini` (26,1B parámetros, MoE con bucle de 48 visitas) realizada por inductive.ml mediante su stack propietario de compresión y runtime. El checkpoint ocupa 5,49 GB en disco (1,69 bits por peso) e incluye un drafter especulativo de 4 bits de 178,7 MB, para un total combinado de unos 5,67 GB. Está pensado para ejecutarse de forma nativa en Apple Silicon mediante MLX, con un pico de RAM Metal activa de 5,50 GB (5,72 GB con el especulador cargado), lo que permite ejecutarlo en Macs de 8 GB o más.

La relevancia de esta ficha radica en que demuestra que un modelo de razonamiento MoE de más de 26B parámetros puede comprimirse por debajo de 1,7 bits por peso manteniendo métricas de calidad competitivas (WikiText-2 de 9,83 / 7,31 / 6,80 en ventanas de 512 / 2K / 4K, GSM8K del 90,5 % en modo raw y HumanEval pass@8 del 93,3 %). El modelo se distribuye bajo licencia Apache 2.0 y se integra con un servidor HTTP/SSE compatible con OpenAI, además de soportar decodificación especulativa sin pérdida y control de esfuerzo de razonamiento mediante etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE) de 48 visitas, según la model card; detalles internos de capas no disponibles |
| Parámetros totales | 26,1B (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 1,69 bpw (compresión propietaria de inductive.ml); drafter especulativo en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de `coastline-mlx` (librería MLX); no se indica GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle de 48 visitas orientado a razonamiento, según indica la model card. Esta ficha no dispone de información sobre el número de capas, dimensión del modelo, número de expertos, tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Tampoco se detallan innovaciones de atención (lineal, ventana deslizante, etc.) más allá de la naturaleza MoE y el bucle de visitas.

La aportación técnica de este checkpoint concreto es la compresión a 1,69 bits por peso (5,49 GB) mediante el stack propietario de inductive.ml, junto con un drafter especulativo de 4 bits (178,7 MB) que acelera la decodificación. El runtime `coastline-mlx` emplea kernels Metal de tasa variable sin relleno (zero-padding), decodificación especulativa sin pérdida con verificación exacta (128/128 tokens idénticos en modo greedy, `max_logit_diff == 0.0` entre lotes de tamaño 1 y 2..7) y streaming de etiquetas think con control de `reasoning_effort` (off, low, medium, high).

## Capacidades

- Generación de texto conversacional y de razonamiento en modo thinking con control de esfuerzo (`off`, `low`, `medium`, `high`).
- Razonamiento matemático: GSM8K del 90,5 % en modo raw y 90,0 % en modo thinking.
- Generación de código: HumanEval pass@8 del 93,3 % y 57,3 % en formato ChatML.
- Decodificación especulativa sin pérdida con drafter de 4 bits (`--speculative auto`, activada por defecto).
- Servidor HTTP/SSE compatible con OpenAI, con integración en Open WebUI, Cursor, Cline, Jan, curl y el SDK de Python de OpenAI.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente, aunque el modo thinking y el bucle de 48 visitas apuntan a razonamiento iterativo.
- Visión y audio: no disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede atender peticiones de generación y revisión de código con HumanEval pass@8 del 93,3 % y una velocidad de decodificación de 60,7 tok/s en código sobre M4 Max, integrándose en Cursor, Cline o Jan mediante el servidor compatible con OpenAI.
- Razonamiento matemático en local: con GSM8K del 90,5 % y control de `reasoning_effort`, es adecuado para resolver problemas paso a paso en un portátil Apple Silicon sin depender de la nube.
- Chat conversacional con modo thinking: el streaming de etiquetas think y los niveles off/low/medium/high permiten ajustar el coste computacional según la tarea, útil en asistentes de escritorio.
- Prototipado de agentes en Apple Silicon: el servidor HTTP/SSE compatible con OpenAI y la API de Python (`coastline_mlx.load`) facilitan montar pipelines de agentes locales con tool calling si el modelo base lo soporta.
- Evaluación de compresión extrema: investigadores pueden reproducir los benchmarks (WikiText-2, C4, KL de divergencia) para estudiar el impacto de la cuantización sub-1,7 bits en modelos MoE de razonamiento.
- Despliegue en hardware con poca memoria: con 5,50 GB de RAM Metal activa (5,72 GB con especulador), cabe en Macs de 8 GB, lo que permite inferencia de un modelo de 26,1B en equipos consumer.
- Benchmarking de rendimiento MLX: el comando `uvx coastline-mlx bench` permite medir prefill (501,0 tok/s en pp512) y decodificación en tres dominios (código, matemáticas, prosa) sobre Apple Silicon.

## Benchmarks y rendimiento

| Métrica / Benchmark | Coastline Inkling-2-Mini (este repo) | SyzygyResearch/Majorana-1 | Unsloth UD-IQ1_S | Official NVFP4/MXFP8 Text |
|---|---|---|---|---|
| Tamaño en disco del decoder | 5,49 GB (1,69 bpw) | 5,59 GB (1,71 bpw) | 7,76 GB (2,38 bpw) | 18,89 GB |
| RAM activa de ejecución (decoder) | 5,50 GB (nativo, Macs de 8 GB+) | ~19 GB (re-inflado a MXFP8) | ~8,2 GB | ~19,5 GB |
| WikiText-2 PPL (512 / 2K / 4K) | 9,83 / 7,31 / 6,80 | 10,25 / 7,51 / 6,95 | — | — |
| C4-512 PPL | 12,95 | 13,57 | — | — |
| Divergencia KL en C4 held-out | 0,1006 | 0,1323 | — | 0,0000 |
| PIQA / WinoGrande | 83,3 % / 73,8 % | — | — | — |
| GSM8K (Raw / Thinking) | 90,5 % / 90,0 % | — | — | — |
| HumanEval (pass@8 / ChatML) | 93,3 % / 57,3 % | — | — | — |
| Retención de thinking en 250 prompts | 97,0 % | — | — | 100,0 % |

Rendimiento en Apple Silicon MLX (M4 Max, GPU de 40 núcleos, 48 GB, `coastline-mlx` v0.3.1):

| Modo | Prefill pp512 | Decode tg128 (código / matemáticas / prosa) | Aceptación empírica (α) | RAM Metal activa | Hardware objetivo |
|---|---|---|---|---|---|
| `--speculative auto` (4-bit, K=5, por defecto) | 501,0 tok/s | 60,7 / 61,3 / 39,1 tok/s | 71,1 % / 74,8 % / 38,9 % | 5,72 GB | Macs de 8 GB+ |
| Standalone (`--speculative off`) | 501,0 tok/s | 39,8 / 39,2 / 40,0 tok/s (38,9 tg128, 36,0 tg256) | — | 5,50 GB | Macs de 8 GB+ |

## Requisitos de hardware

- VRAM/RAM estimada: 5,50 GB de RAM Metal activa en modo standalone; 5,72 GB con el drafter especulativo de 4 bits cargado.
- GPU recomendadas: Apple Silicon con Metal; las mediciones se han realizado en un M4 Max con GPU de 40 núcleos y 48 GB de memoria unificada.
- Cabe en GPU consumer: sí, en Macs de 8 GB o más según la model card; no se proporcionan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime nativo `inductiveML/coastline-mlx` (instalable vía `uvx`), servidor compatible con OpenAI, API de Python (`coastline_mlx.load`), chat de terminal y modo generate. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 501,0 tok/s; decodificación de 60,7-61,3 tok/s en código y matemáticas con especulación, 39,2-40,0 tok/s en standalone, sobre M4 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Calidad destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Coastline-Inkling-2-Mini-1.69bit | 26,1B (MoE, 48 visitas) | 5,49 GB (1,69 bpw) | no disponible | WikiText-2 9,83/7,31/6,80; GSM8K 90,5 %; HumanEval 93,3 % | Apache 2.0 | Hugging Face, runtime `coastline-mlx` |
| SyzygyResearch/Majorana-1 | no disponible | 5,59 GB (1,71 bpw) | no disponible | WikiText-2 10,25/7,51/6,95; KL 0,1323 | no disponible | Hugging Face |
| Unsloth UD-IQ1_S (Inkling-2-Mini) | 26,1B (mismo base) | 7,76 GB (2,38 bpw) | no disponible | no disponible | Apache 2.0 (heredada del base) | Hugging Face |
| Official NVFP4/MXFP8 Text | 26,1B (mismo base) | 18,89 GB | no disponible | KL 0,0000; retención thinking 100 % | Apache 2.0 (heredada del base) | Hugging Face |

## Limitaciones y advertencias

- Compresión agresiva a 1,69 bpw: aunque las métricas publicadas son competitivas, la divergencia KL de 0,1006 frente al modelo oficial indica una pérdida de fidelidad respecto a los pesos originales; conviene validar en el dominio de uso concreto.
- Retención de thinking del 97,0 % en 250 prompts: un 3 % de casos no mantiene el modo thinking, lo que puede afectar a tareas de razonamiento largo.
- HumanEval en formato ChatML cae al 57,3 % frente al 93,3 % en pass@8, lo que sugiere sensibilidad al formato de prompt en tareas de código.
- Sin datos de idiomas soportados ni de sesgos conocidos en la información disponible.
- Sin información sobre tool calling, function calling ni capacidades de agente; no asumir su disponibilidad en producción.
- Dependencia del runtime propietario `coastline-mlx` y de Apple Silicon: no hay soporte documentado para CUDA, ROCm ni CPU x86.
- Licencia Apache 2.0 del checkpoint, pero el modelo base y el stack de compresión tienen sus propias condiciones; revisar el archivo NOTICE antes de uso comercial.
- Riesgo de alucinación no cuantificado en la información proporcionada; como todo modelo generativo, requiere verificación en aplicaciones críticas.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/inductiveML/Coastline-Inkling-2-Mini-1.69bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime `coastline-mlx`: https://github.com/inductiveML/coastline-mlx
- Sitio de inductive.ml: https://inductive.ml
- Modelo comparable Majorana-1: https://huggingface.co/SyzygyResearch/Majorana-1
