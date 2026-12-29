# dikiyplayerpig/dpp-gpt-V2.25-Pro-260m

## Resumen
dpp-gpt V2.25 Pro es un modelo de lenguaje multilingue de 260 millones de parametros (259M unicos, 293M con embeddings atados) desarrollado integramente desde cero por un autor individual (dikiyplayerpig) usando una RTX 4060 domestica y TPU gratuitas de Kaggle y Colab. Esta entrenado en ruso, ingles y frances y sigue una arquitectura estilo Llama (`LlamaForCausalLM`) con 20 capas, 1024 de dimension oculta y atencion GQA con 4 cabezas KV.

El modelo parte de una base preentrenada con 43,7B tokens (`dpp-gpt-V2.25-base-260m`) a la que se aplico un transplante de vocabulario de 16k a 32k tokens y 12,7B tokens adicionales de continuacion de preentrenamiento. Sobre esa base se aplico un SFT en fp32 con 126,2M tokens unicos (292.500 dialogos, contexto de 8192) y 605 pasos de GRPO on-policy con SFT Replay en 29 categorias de tarea, incluyendo verificacion de consistencia entre etiquetas think y respuesta.

Su relevancia radica en que demuestra que un modelo de 260M entrenado desde cero con recursos muy limitados puede superar a Gemma 3 270M-it en la suite multilingue propia del autor (41,72% frente a 36,89%), con un enfasis claro en aritmetica digito a digito, tool calling y razonamiento con etiquetas think. La licencia Apache 2.0 y la disponibilidad en GGUF y safetensors facilitan su despliegue en entornos con recursos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style (`LlamaForCausalLM`), transformer decoder-only con GQA |
| Parametros totales | 259M unicos / 293M con embeddings atados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-5`) |
| Tipos de cuantizacion | GGUF f16 (559 MB), GGUF Q8_0 (297 MB); safetensors (494 MB) |
| Idiomas soportados | Ruso (ru), ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, weights-only `.pth` |

Detalles adicionales de arquitectura: 20 capas, hidden size 1024, 16 cabezas de atencion, 4 cabezas KV (GQA), FFN SwiGLU con dimension intermedia 2816, vocabulario BPE propio de 32.768 tokens con numeros de un solo digito, token `<|im_start|>tool` y sin merges `\r`.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de estilo Llama con atencion de consulta agrupada (GQA, ratio 4:1) y FFN SwiGLU. El vocabulario BPE propio de 32.768 tokens se diseno con numeros de un solo digito y sin merges de retorno de carro, lo que elimina el bug del token #232 en Windows CRLF que afectaba a la generacion anterior.

El entrenamiento consta de tres fases. Primero, un preentrenamiento from-scratch hasta 43,7B tokens que incluye un transplante de vocabulario de 16k a 32k y 12,7B tokens de continuacion de preentrenamiento (CPT) sobre datos limpios. Segundo, un SFT en fp32 con pesos maestros en fp32 (corrigiendo un bug previo en bf16 puro) sobre el dataset `dpp-gpt-2.25-sft-dataset` de 126,2M tokens unicos y 292.500 dialogos con contexto de 8192, que incluye GSM8K train en ru/en/fr, verificacion de rimas letra a letra con etiquetas think, Python ampliado, HTML/CSS/JS y trazas multi-paso de tool calling. Tercero, 605 pasos de GRPO on-policy v1 con SFT Replay en TPU v5e-8 de Kaggle sobre 29 categorias balanceadas, con comprobaciones de consistencia think/respuesta y penalizacion por filtrar pensamientos en el modo sin think.

## Capacidades
- Generacion de texto conversacional en ruso, ingles y frances con formato ChatML.
- Razonamiento con modo thinking (etiquetas think) y verificacion de consistencia entre pensamiento y respuesta.
- Aritmetica digito a digito hasta 10^40, con 73,4% de acierto en la suite propia de 2.200 tareas.
- Tool calling y function calling con token `<|im_start|>tool` y trazas multi-paso de agentes.
- Generacion de codigo Python basico y abierto, ademas de HTML, CSS y JS en fase beta.
- Generacion de poesia con auto-verificacion de rimas letra a letra.
- Instrucciones y formato JSON (81,5% en la suite propia de JSON).
- Razonamiento multi-paso y agentic traces tempranos.

## Casos de uso
- Asistente conversacional multilingue en ru/en/fr: el modelo gestiona dialogos multi-turno con 8192 tokens de contexto y formato ChatML, adecuado para atencion al cliente de bajo coste en los tres idiomas soportados.
- Calculo aritmetico verificable en pipelines financieros o educativos: la aritmetica digito a digito hasta 10^40 con 73,4% de acierto permite integrarlo como calculadora textual en flujos donde no se quiere depender de una herramienta externa.
- Agente con tool calling en entornos de automatizacion: el soporte de `<|im_start|>tool` y trazas multi-paso permite encadenar llamadas a funciones en asistentes de automatizacion domestica o scripts de operaciones.
- Generacion de codigo Python en prototipado: con 8,2% en MBPP y 14,4% en una version SFT previa, es util para autocompletar fragmentos pequenos o generar scripts auxiliares en entornos con restricciones de VRAM.
- Clasificacion y extraccion estructurada con salida JSON: el 81,5% en la suite propia de JSON lo hace viable para extraer campos de texto libre en pipelines de ingestion de datos.
- Generacion de contenido creativo en ruso y frances: poesia con verificacion de rimas y ensayos, aprovechando el entrenamiento especifico en estos idiomas.
- Despliegue en dispositivos edge o CPU: con GGUF Q8_0 de 297 MB cabe en portatiles y Raspberry Pi, util para demos offline o entornos sin GPU.

## Benchmarks y rendimiento

Suite propia de 13 benchmarks (2.450 preguntas RU/EN/FR x 2 pasadas + 2.200 tareas aritmeticas), disenada por el autor y por tanto favorable a sus formatos nativos:

| Modelo | Params | Avg (13) | suite (12) | math | instr | read | wmath | json | tools | know | mcq | pysmall | pyopen | poem | essay | chat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 0.6B | 600M | 59.20 | 60.13 | 48.0 | 65.8 | 96.0 | 86.8 | 91.3 | 65.8 | 42.3 | 66.4 | 40.7 | 48.1 | 32.7 | 55.8 | 29.8 |
| SmolLM2 360M (solo EN) | 360M | 47.64 | 50.87 | 8.8 | 56.1 | 73.7 | 27.7 | 92.1 | 0.0 | 80.6 | 35.0 | 71.9 | 24.0 | 36.1 | 74.4 | 38.9 |
| Qwen2.5 0.5B | 500M | 46.74 | 48.62 | 24.2 | 36.3 | 85.0 | 61.7 | 85.3 | 73.9 | 28.4 | 51.5 | 63.1 | 27.7 | 27.0 | 27.3 | 16.3 |
| dpp-gpt 2.25 Pro (GRPO v1) | 260M | 41.72 | 39.08 | 73.4 | 51.8 | 71.8 | 25.3 | 81.5 | 68.2 | 11.1 | 25.8 | 50.1 | 12.9 | 34.6 | 30.9 | 4.8 |
| dpp-gpt 2.25 Pro (SFT v5 LF) | 260M | 39.24 | 36.74 | 69.2 | 49.5 | 65.5 | 21.8 | 80.5 | 65.0 | 11.7 | 26.1 | 42.7 | 11.1 | 32.2 | 31.4 | 3.3 |
| Gemma 3 270M-it | 270M | 36.89 | 39.03 | 11.2 | 28.9 | 70.5 | 37.7 | 74.4 | 14.9 | 26.2 | 25.2 | 62.0 | 13.5 | 38.7 | 57.6 | 18.7 |
| SmolLM2 135M (solo EN) | 135M | 26.92 | 29.09 | 0.8 | 33.5 | 52.6 | 6.9 | 45.0 | 0.0 | 44.6 | 20.8 | 43.2 | 10.0 | 23.9 | 51.1 | 17.3 |
| dpp-gpt 2.2 Pro (anterior) | 260M | 24.22 | 21.96 | 51.3 | 30.5 | 25.2 | 12.3 | 53.3 | 59.7 | 3.5 | 24.8 | 22.3 | 4.4 | 19.2 | 6.9 | 1.6 |

Benchmarks publicos independientes (`lm-evaluation-harness` + IFEval / MBPP / GSM8K):

| Modelo | HellaSwag EN | HellaSwag RU | HellaSwag FR | ARC-Easy | PIQA | IFEval (prompt / inst) | MBPP | GSM8K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dpp-gpt 2.25 Pro (GRPO v1) | 31.3 | 29.08 | 30.55 | 46.8 | 62.8 | 22.2 / 34.3 | 8.2 (SFT v2: 14.4) | 3.3 |
| dpp-gpt 2.2 Pro | 28.9 | 27.25 | 28.25 | 39.2 | 57.7 | 14.1 / 24.2 | 0.4 | 1.8 |
| Gemma 3 270M-it | 39.3 | 32.38 | 33.89 | 55.3 | 65.6 | 25.5 / no disponible | 16.3 | 8.6 |
| SmolLM2 135M (solo EN) | 42.9 | no disponible | no disponible | 54.0 | 66.7 | 22.7 / no disponible | 13.6 | 1.7 |

Notas: los valores de HellaSwag, ARC-Easy y PIQA para dpp-gpt 2.25 Pro se midieron en la base de 43,7B tokens (SFT v5 LF HellaSwag RU/FR: 28,87% / 30,25%). IFEval, MBPP y GSM8K se midieron en el modelo final GRPO v1 en modo sin think; con etiquetas think los resultados bajan (IFEval 19,8% / 32,4%, MBPP 4,7%, GSM8K 2,5%).

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,6 GB en fp16 (293M parametros atados), 0,3 GB en Q8_0 GGUF y 0,15-0,2 GB en cuantizaciones 4-bit.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM sirve; RTX 4060, RTX 3060 o incluso integradas modernas son suficientes. El autor lo entreno en una RTX 4060 domestica.
- Cabe en GPU consumer y en CPU: el Q8_0 de 297 MB permite inferencia en portatiles y dispositivos edge; en CPU la latencia sera mayor pero viable para demos.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (via safetensors), Hugging Face transformers y TGI. Los GGUF f16 y Q8_0 estan publicados en el repo.
- Latencia y throughput: no se han publicado datos concretos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Avg suite propia (13) | HellaSwag EN | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| dpp-gpt 2.25 Pro | 260M | 8192 | 41.72 | 31.3 | Apache 2.0 | HF (safetensors, GGUF) |
| Gemma 3 270M-it | 270M | no disponible en la ficha | 36.89 | 39.3 | Gemma Terms | HF |
| SmolLM2 360M | 360M | no disponible en la ficha | 47.64 | no disponible en la ficha | Apache 2.0 | HF |
| Qwen2.5 0.5B | 500M | no disponible en la ficha | 46.74 | no disponible en la ficha | Apache 2.0 (segun modelo) | HF |

dpp-gpt 2.25 Pro destaca en aritmetica (73,4% frente a 48,0% de Qwen3 0.6B y 11,2% de Gemma 3 270M-it) y en tool calling (68,2% frente a 14,9% de Gemma), pero queda por detras en conocimiento general (11,1% frente a 42,3% de Qwen3), chat (4,8%) y GSM8K (3,3%). En HellaSwag queda por debajo de Gemma 3 270M-it en los tres idiomas.

## Limitaciones y advertencias
- Conocimiento general muy bajo: 11,1% en la suite propia de conocimiento y HellaSwag EN de 31,3, por debajo de Gemma 3 270M-it (39,3).
- Chat conversacional debil: 4,8% en la suite propia de chat, muy inferior a Gemma 3 270M-it (18,7%) y Qwen3 0.6B (29,8%).
- Razonamiento matematico formal limitado: GSM8K de 3,3% y MBPP de 8,2%, con caida adicional en modo think (GSM8K 2,5%, MBPP 4,7%). El fuerte en matematicas es la aritmetica digito a digito, no el razonamiento simbolico.
- La suite de 13 benchmarks es propia del autor y esta disenada para favorecer sus formatos nativos (ChatML, `<tool_call>`, aritmetica digito a digito); los resultados no son directamente comparables con suites estandar.
- Cobertura idiomatica limitada a ruso, ingles y frances; no hay soporte declarado para espanol ni otros idiomas.
- Riesgo de alucinacion elevado en preguntas de conocimiento factual dado el bajo rendimiento en la categoria `know`.
- Entrenado por un autor individual con recursos limitados; no hay validacion externa independiente de los resultados mas alla de los benchmarks publicos reportados.
- Contexto de 8192 tokens, inferior a modelos mas grandes de la misma categoria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni soporte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-Pro-260m
- Modelo base: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-base-260m
- Version anterior: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-Pro-260m
- Dataset SFT: https://huggingface.co/datasets/dikiyplayerpig/dpp-gpt-2.25-sft-dataset
- Repositorio de benchmarks: https://github.com/dikiyplayerpig-ship-it/dpp-gpt-bench
