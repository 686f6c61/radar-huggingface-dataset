# addddd123123112312/Brotik132M-E2R-LITE-GGUF

## Resumen
Brotik132M-E2R-LITE-GGUF es la distribucion en formato GGUF (cuantizacion Q8_0) del modelo Brotik132M-E2R-LITE, un modelo de lenguaje de 132 millones de parametros desarrollado por el usuario addddd123123112312 dentro del proyecto abierto BrotikLM. Se trata de un transformer decoder-only de arquitectura propia (RMSNorm, RoPE con theta 100000, GQA 12/4, SwiGLU) de 18 capas, dimension 768 y ventana de contexto de 4096 tokens, entrenado principalmente en ruso e ingles con soporte de razonamiento y llamada a herramientas.

El modelo destaca por su tamano extremadamente reducido (unos 142 MB en Q8_0) y por incluir habilidades avanzadas poco habituales en modelos de esta escala, como tool calling con herramientas predefinidas (web_search, fetch_url, calc, get_time) y modo de razonamiento mediante etiquetas think. Es relevante para desarrolladores que buscan ejecutar inferencia local en hardware muy limitado, incluso CPU o GPU consumer de gama baja, con capacidades conversacionales y de uso de herramientas basicas.

La revision incluida aqui es la v5 (E2R-LITE), que introduce un nuevo pretrain Stage 0 sobre 524,55 millones de tokens, refuerza el razonamiento en el Stage 1 y unifica en el Stage 2 estilos, conocimiento escolar, vision bridge y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura propia BrotikLM (RMSNorm, RoPE con rope_theta=100000, GQA 12/4, SwiGLU), 18 capas, d=768, d_ff=2048 |
| Parametros totales | 132.148.992 (~132M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_seq_len) |
| Tipos de cuantizacion | Q8_0 GGUF como unica cuantizacion publicada en este repo |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tokenizer.json y tokenizer_config.json incluidos en el repositorio |

## Arquitectura y entrenamiento
El modelo usa un transformer decoder-only con arquitectura denominada BrotikLM: 18 capas, dimension de modelo 768, dimension de feed-forward 2048, normalizacion RMSNorm, embeddings rotatorios RoPE con theta 100000 y atencion con GQA en proporcion 12 cabezas de consulta y 4 de clave/valor. El vocabulario es de 24.576 tokens. Con 132M de parametros y ventana de 4096 tokens, se ubica en la categoria de tiny LLM.

El entrenamiento se estructura en tres fases segun la model card. El pretrain Stage 0 se realizo sobre 524,55 millones de tokens nuevos procedentes de 13 fuentes en ruso, ingles, codigo y matematicas. El Stage 1 refuerza el razonamiento mediante etiquetas think. El Stage 2 combinado aborda estilo, conocimiento escolar anterior a 2014, un "vision bridge", categorias etiquetadas con Ц/Ф/В/П/И y herramientas. El proceso de alineamiento incluye patrones especificos para tool calling con las herramientas web_search, fetch_url, calc y get_time, que el modelo emite con etiquetas tool_call. No se especifica si se emplearon tecnicas como RLHF o DPO, por lo que se considera no disponible.

## Capacidades
- Generacion de texto conversacional en ruso e ingles.
- Razonamiento explicito mediante etiquetas think, con un bloque de categorias Ц/Ф/В/П/И integrado en el proceso de pensamiento.
- Llamada a herramientas (tool calling) con las funciones web_search, fetch_url, calc y get_time, emitidas en etiquetas tool_call.
- Capacidad de calculo y resolucion de operaciones basicas mediante la herramienta calc.
- Comprension de dominio escolar (conocimiento hasta 2014) segun la model card.
- Un modulo "vision bridge" en el Stage 2, aunque el repositorio no detalla si el modelo resultante procesa imagenes de forma efectiva.
- Soporte multilingue limitado a ru y en.
- Integracion con endpoints compatibles (tag endpoints_compatible).

## Casos de uso
- Asistente conversacional local en ruso: el modelo puede gestionar dialogos multi-turno dentro de su ventana de 4096 tokens, ejecutandose en un equipo de bajo consumo por su tamano inferior a 150 MB en Q8_0.
- Automatizacion con herramientas en un asistente domestico o bot de chat: el modelo emite tool_call para web_search, fetch_url, calc y get_time, lo que permite construir agentes sencillos de dos o tres pasos en un entorno controlado.
- Prototipado rapido de agentes de razonamiento: el bloque think permite experimentar con cadenas de razonamiento visibles y depurarlas en un modelo lo suficientemente pequeno para iterar en segundos.
- Generacion de codigo basico y scripts cortos: la mezcla de datos de entrenamiento incluye codigo, y aunque el tamano limita la complejidad, sirve para autocompletar fragmentos simples en editores locales.
- Educacion y tutoria escolar en ruso: la model card menciona entrenamiento especifico en conocimiento escolar previo a 2014 y estilos conversacionales, adecuado para un tutor de repaso basico sin conexion.
- Evaluacion e investigacion de arquitecturas tiny: al publicar codigo, modelo, tokenizer y benchmarks propios, el modelo sirve como linea base reproducible en estudios sobre tiny LLM con tool calling.
- Procesamiento en bordes o entornos sin GPU: por tamano y formato GGUF, se puede ejecutar en Raspberry Pi o dispositivos similares usando llama.cpp a baja velocidad, en tareas de clasificacion ligera o generacion corta.

## Benchmarks y rendimiento
Resultados publicados en la model card (medidos sobre RTX 3050, T=0).

Evaluacion interna (big_eval_v4 + unseen_eval_v4):

| Revision | STYLE | ANTI-REF | TOOLS | COG (strict) | КЯМ | UNSEEN |
|---|---|---|---|---|---|---|
| Brotik132M-E2R-LITE (v5) | 18/18 | 8/8 | 12/12 | 12/18 | 18/18 | 10/14 |
| Brotik132M-C2R-LITE (v4, Q8_0) | 18/18 | 8/8 | 11/12 | 14/18 | 18/18 | 11/14 |

Glint-Research/Tiny-ML-Leaderboard (ingles, <=150M):

| Modelo | Params | WT2 byte PPL ↓ | WikiScore | ARC-Easy (acc) | ARC-Easy (norm) | BLiMP (67K) | Overall | Posicion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Brotik132M-E2R-LITE (v5) | 132,15M | 3,0423 | 91,20 | 33,12 | 32,66 | 63,01 | 62,44 | #74/112 |
| Brotik132M-C2R-LITE-S2 (v4) | 132,15M | 3,8299 | 87,09 | 30,18 | 30,13 | 60,61 | 59,29 | #77/112 |
| BrotikLM-v4-132M-S1 (base) | 132,15M | 2,6540 | 93,65 | 35,69 | 33,96 | 66,87 | 65,40 | #66/112 |

Ru-Tiny-ML (ruso):

| Modelo | Params | ruWiki byte PPL ↓ | RuCoLA AUC | ruOpenBookQA (norm) | ruWorldTree (norm) | PARus (norm) | Belebele (norm) | Avg 4-MC (norm) | Avg 5-task |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Brotik132M-E2R-LITE (v5) | 132,15M | 1,5240 | 48,45 | 28,19 | 26,09 | 52,00 | 29,11 | 33,85 | 36,77 |
| Brotik132M-C2R-LITE-S2 (v4) | 132,15M | 1,5949 | 47,40 | 28,96 | 31,30 | 59,00 | 29,78 | 37,26 | 39,29 |
| BrotikLM-v4-132M-S1 (base) | 132,15M | 1,5112 | 49,57 | 29,00 | 24,35 | 55,00 | 29,22 | 34,39 | 37,43 |
| ruGPT3-small (ref) | 125,23M | 1,4155 | 53,28 | 32,12 | 27,83 | 53,00 | 30,56 | 35,88 | 39,36 |
| Brotik0.6B-A2R (ref) | 596,05M | 1,5678 | 44,50 | 31,95 | 38,26 | 60,00 | 39,89 | 42,53 | 42,92 |

## Requisitos de hardware
- VRAM estimada: alrededor de 150 MB para pesos Q8_0, mas la cache KV correspondiente a 4096 tokens (depende de la implementacion; en llama.cpp puede alojarse en RAM). Con contexto completo, el consumo total cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo con 1 GB de VRAM o mas es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en iGPU y SoC tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli con `-c 4096 -ngl 99`), Ollama (importando GGUF), cualquier runtime compatible con GGUF.
- Latencia y throughput: la model card no publica cifras de latencia o tokens por segundo; los benchmarks se midieron en una RTX 3050, pero sin reportar velocidad. Traduccion: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Brotik132M-E2R-LITE (v5) | 132,15M | 4096 | Apache 2.0 | GGUF en Hugging Face | Tool calling y think; ru + en |
| Brotik132M-C2R-LITE-S2 (v4) | 132,15M | 4096 | Apache 2.0 | GGUF | Version anterior; mejor UNSEEN y tareas RU en algunas metricas |
| ruGPT3-small | 125,23M | no disponible | no disponible | Hugging Face | Referencia en Ru-Tiny-ML; mejor PPL y tareas RU que v5 |
| Brotik0.6B-A2R | 596,05M | no disponible | no disponible | Hugging Face | Referencia de mayor tamano con mejores resultados RU |

## Limitaciones y advertencias
- Tamano muy reducido (132M) que limita conocimiento factual, coherencia en conversaciones largas y capacidad de razonamiento complejo.
- Idiomas restringidos a ruso e ingles; el rendimiento en castellano no esta documentado.
- Riesgo alto de alucinacion en preguntas factuales y temas fuera de su dominio escolar (previo a 2014).
- La model card documenta patrones problematicos en tests de saludo a T=0, como "давай я тебе помогу" con 6/10; conviene aplicar temperatura mayor y filtros.
- El bloque "vision bridge" aparece en el entrenamiento, pero no se especifica si el modelo procesa imagenes realmente.
- El modelo se publica sin datos sobre composicion exacta del dataset, filtros de seguridad ni evaluaciones de sesgo; no es recomendable para produccion con usuarios finales sin revision.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte.
- Los resultados de benchmark son mayoritariamente autoinformados y en un leaderboard comunitario (Tiny-ML-Leaderboard), no publicaciones revisadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/addddd123123112312/Brotik132M-E2R-LITE-GGUF
- Codigo y reportes del proyecto: https://huggingface.co/addddd123123112312/brotik-open-code
- BENCHMARKS.md del repositorio: https://huggingface.co/addddd123123112312/Brotik132M-E2R-LITE-GGUF/blob/main/BENCHMARKS.md
- Leaderboard Tiny-ML-Leaderboard referenciado: Glint-Research/Tiny-ML-Leaderboard (Hugging Face Space)
