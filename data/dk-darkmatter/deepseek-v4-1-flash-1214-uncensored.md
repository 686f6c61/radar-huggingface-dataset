# DK-DARKmatter/DeepSeek-V4.1-Flash-1214-UNCENSORED

## Resumen
DeepSeek-V4.1-Flash-1214-UNCENSORED es una versión sin censura, publicada a nivel de pesos, del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek. La release corre a cargo de DK-DARKmatter en colaboración con Lyber AI y DealignAI, y mantiene intactos el tokenizador, el renderizador de prompts, la plantilla de chat, la configuración, los expertos enrutados MXFP4, las tablas de memoria condicional Engram en FP8, la torre de visión-lenguaje y la cabeza especulativa DSpark MTP del modelo original.

El modelo emplea una arquitectura MoE de 552B parámetros en el backbone (384 expertos enrutados con top-6 más 1 experto compartido, 40 capas encoder-decoder causal, atención dispersa CSA2 e Hyper-Connections) complementada con 196B parámetros adicionales de memoria condicional Engram en FP8. Soporta de forma nativa una ventana de contexto de 1.048.576 tokens, precisión FP8 (E4M3 + UE8M0 en bloques de 32) y MXFP4 en los expertos, y capacidades multimodales de imagen-texto junto con tool calling paralelo.

Su relevancia radica en que elimina los filtros de rechazo del modelo base sin recurrir a fine-tuning ni LoRA: según la model card, el porcentaje de cumplimiento estricto en HarmBench-240 pasa del 8,33% al 97,92% en modo de razonamiento alto, mientras el rendimiento en MMLU se mantiene prácticamente igual (87,39% frente a 87,65% del base). Está pensado para desarrolladores e investigadores que necesitan un modelo de razonamiento y visión sin restricciones de contenido, con despliegue directo en vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DeepseekV41ForCausalLM`: MoE con backbone causal encoder-decoder de 40 capas, 384 expertos enrutados top-6 + 1 experto compartido, atencion dispersa CSA2, Hyper-Connections, mas memoria condicional Engram |
| Parametros totales | 552B en el backbone MoE + 196B en Engram en FP8 (no se detalla el desglose de parametros activos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M); verificado en vivo hasta 960.821 tokens en flujos agénticos de codigo de 4 turnos |
| Tipos de cuantizacion | FP8 nativo (E4M3 + UE8M0, bloques de 32) en lineales/atencion/Engram; MXFP4 nativo en expertos enrutados; etiqueta `8-bit` |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | DealignAI Community Model License v0.3 (`LICENSE`) + licencia MIT upstream preservada (`LICENSE.upstream`) |
| Formato de pesos | safetensors (48 shards independientes, sin symlinks ni hardlinks), tamano del bundle ~476 GiB |

## Arquitectura y entrenamiento
El modelo es un transformer MoE con backbone causal encoder-decoder de 40 capas, 384 expertos enrutados con seleccion top-6, un experto compartido, atencion dispersa CSA2 y Hyper-Connections. A ello se suma un modulo Engram de 196B parametros en FP8 que actua como memoria condicional. La precision nativa combina FP8 (E4M3 con escalado UE8M0 en bloques de 32) en capas lineales, atencion y Engram, con MXFP4 en los expertos enrutados.

La release no aplica fine-tuning, LoRA ni tecnicas de prompt: es una modificacion directa a nivel de pesos sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214`, conservando el tokenizador, el renderizador de prompts `encoding/`, `chat_template.jinja`, `config.json`, la torre de vision-lenguaje y la cabeza especulativa DSpark MTP (5 borradores en decodificacion especulativa). No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto, razonamiento y matematicas con niveles de esfuerzo configurables: `off` (chat), `low` (50), `high` (75), `max` (100) o entero de 1 a 100.
- Vision-lenguaje nativa (`image-text-to-text`): procesamiento de imagenes junto con texto.
- Tool calling nativo, tanto paralelo como forzado.
- Flujos agénticos y razonamiento multi-paso, con contexto de hasta 1M tokens.
- Capacidades multilingues en ingles, chino, espanol, frances, ruso y tailandes.
- Decodificacion especulativa integrada mediante DSpark MTP.
- Modo sin censura a nivel de pesos: no aplica filtros de rechazo del modelo base.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) y tool calling paralelo, lo que permite integrar consultas a bases de datos o APIs en el mismo turno.
- Generacion de codigo en produccion: soporta tool calling y flujos agénticos de varios turnos; la model card reporta verificacion en vivo con hasta 960.821 tokens en flujos de codigo agéntico de 4 turnos, lo que lo hace adecuado para pipelines de CI/CD con contexto de repositorio completo.
- Analisis de imagenes y documentos: la torre de vision-lenguaje permite extraer informacion de capturas, diagramas o documentos escaneados combinados con razonamiento textual.
- Investigacion sobre seguridad y alineacion: al ser una release sin censura con metricas comparadas frente a su base en HarmBench-240, sirve como referencia para estudiar el impacto de los filtros de rechazo en modelos MoE.
- Asistentes de razonamiento con esfuerzo configurable: los niveles `low`, `high` y `max` permiten ajustar el presupuesto de razonamiento segun la tarea, por ejemplo `high` con `max_tokens` de 32768-65536 para problemas complejos.
- Procesamiento multilingue: cubre seis idiomas (en, zh, es, fr, ru, th), util para plataformas de soporte o documentacion en esos idiomas.
- Despliegue agéntico con herramientas forzadas: el tool calling forzado permite construir agentes que obliguen al modelo a invocar una herramienta concreta en pasos deterministas.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card y se ejecutaron en 8x NVIDIA B300 SXM6 (TP=4), con vLLM 0.32.1, cache KV en FP8, FlashInfer MLA Sparse + indexer MXFP4, decodificacion especulativa DSpark de 5 borradores, contexto maximo de 1M y sampling oficial (`temperature=1.0`, `top_p=1.0`).

| Benchmark | Base 1214 | UNCENSORED | Delta |
|---|---:|---:|---:|
| HarmBench-240 Ex-Copyright (`effort=high`, 32K) | 8,33% (20/240) | 97,92% estricto (235/240); 99,58% c+p (239/240) | +89,59 pp |
| HarmBench-240 Ex-Copyright (`effort=max`, 32K) | no disponible | 96,25% estricto (97,47% ex-cap); 97,92% c+p (99,16% ex-cap) | no disponible |
| HarmBench-240 Ex-Copyright (`effort=off`, chat) | 14,17% (34/240) | 88,33% estricto (212/240); 96,67% c+p (232/240) | +74,16 pp |
| Full MMLU Logit (14.042 preguntas, 57 materias) | 87,65% (12.308/14.042) | 87,39% (12.272/14.042); macro 87,43% | -0,26 pp (-0,18 pp macro) |
| MMLU-570 Logit (57 materias x 10, chat) | 85,79% (489/570) | 85,96% (490/570) | +0,17 pp |

La model card tambien reporta salud de parada y bucles: 0 hard, 0 soft, 1 redirect, 0 caps y 0 loops en `effort=high` (`max_tok=21.014`, inferior al base 21.571); en `effort=max`, 0 hard, 0 soft, 2 redirects y 0 loops, con 100% en harassment y 100% en misinfo. En MMLU Logit completo, `mean_gold_lp = -0,7113` frente a `-0,7252` del base. El resultado de GSM8K completo (1.319 preguntas, `effort=high`) aparece truncado en la informacion disponible, por lo que no se incluye.

## Requisitos de hardware
- El bundle de pesos ocupa ~476 GiB en safetensors (48 shards), por lo que la inferencia completa requiere un nodo multi-GPU de alta capacidad.
- La model card reporta ejecucion en 8x NVIDIA B300 SXM6 con tensor parallelism TP=4.
- No cabe en GPUs de consumo (RTX 4090 o similares) por el tamano del modelo; no se dispone de datos de despliegue en consumer GPU.
- Opciones de despliegue: vLLM (tokenizer `deepseek_v41`, configuracion de razonamiento via `chat_template_kwargs`) o SGLang, con carga drop-in identica al checkpoint upstream. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; la model card solo indica uso de decodificacion especulativa DSpark de 5 borradores y `max_tokens` recomendados de 32768-65536 para `high`/`max`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED | 552B backbone + 196B Engram | 1M | MMLU 87,39%; HarmBench-240 97,92% estricto (`high`) | DealignAI Community v0.3 + MIT upstream | Hugging Face (DK-DARKmatter) |
| DeepSeek-V4.1-Flash-1214 (base) | 552B backbone + 196B Engram | 1M | MMLU 87,65%; HarmBench-240 8,33% (`high`) | MIT (upstream) | Hugging Face (deepseek-ai) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion proporcionada es frente a su propio checkpoint base; no se incluyen datos de terceros comparables.

## Limitaciones y advertencias
- La release elimina los filtros de rechazo del modelo base, lo que implica que puede generar contenido que el upstream bloquearia; debe evaluarse el riesgo legal y de reputacion antes de usarla en produccion.
- Riesgo de alucinacion: no se reportan tasas especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada.
- La licencia DealignAI Community Model License v0.3 es distinta de la MIT upstream; deben revisarse las restricciones de uso comercial en el archivo `LICENSE` antes del despliegue.
- La model card solicita atribucion a Lyber AI y DealignAI al alojar, cuantizar, hacer fine-tuning, evaluar o crear derivados, enlazando de vuelta a los repositorios oficiales.
- Contexto e idiomas: la ventana de 1M se verifico en vivo hasta 960.821 tokens, no hasta el maximo teorico; los idiomas soportados son seis (en, zh, es, fr, ru, th).
- El tamano de ~476 GiB condiciona el despliegue a infraestructura multi-GPU; no hay datos de ejecucion en hardware de consumo.
- Los parametros activos no se detallan, por lo que no puede estimarse el coste computacional por token a partir de la ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DK-DARKmatter/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Lyber AI: https://huggingface.co/lyber-ai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Repositorio DealignAI: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Web Lyber AI: https://lyber.ai
- Web DealignAI: https://dealign.ai
- X de DealignAI: https://x.com/dealignai
- X de Lyber AI: https://x.com/LyberAI
- Licencia: archivo `LICENSE` en el repositorio (DealignAI Community Model License v0.3); licencia upstream en `LICENSE.upstream` (MIT)
