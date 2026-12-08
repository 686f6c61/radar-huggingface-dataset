# fengpeisheng1/Peach-2.0-9B-EVA-Dolphin-DARE_TIES-GGUF

## Resumen

Peach-2.0-9B-EVA-Dolphin-DARE_TIES es un modelo de lenguaje de 8.829 millones de parametros construido sobre la base preentrenada de 01-ai/Yi-1.5-9B. Lo publica el usuario fengpeisheng1 y consiste en una fusion por DARE_TIES de tres modelos derivados del mismo tronco Yi-1.5: Peach-2.0-9B-8k-Roleplay (orientado a roleplay en chino), EVA-Yi-1.5-9B-32K-V1 (contexto extendido) y dolphin-2.9.1-yi-1.5-9b (variante sin censura). El resultado busca combinar la capacidad de personificacion de Peach con la ventana de contexto ampliada de EVA y la desinhibicion de Dolphin.

El modelo esta distribuido unicamente en formato GGUF, con dos cuantizaciones (Q4_K_M y Q5_K_M) pensadas para inferencia local con llama.cpp y frontends como SillyTavern. La model card declara una ventana de contexto de 32K heredada de EVA, aunque el tokenizer y la plantilla de chat provienen de Peach 2.0 (formato ChatML).

Es relevante para quienes despliegan asistentes conversacionales de rol en local con hardware de consumo, ya que un modelo de ~9B en Q5_K_M ocupa unos 5,83 GB y cabe en GPUs de 8 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial, si bien el caracter "uncensored" y los sesgos de los modelos de rol exigen controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Yi-1.5) |
| Parametros totales | 8.829.407.232 (~8,83B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (heredada de EVA-Yi-1.5-9B-32K-V1) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Yi-1.5, con 8,83B de parametros y atencion causal estandar. No se ha reentrenado desde cero: se parte del checkpoint 01-ai/Yi-1.5-9B y se aplica una fusion de vectores de tarea mediante el algoritmo DARE_TIES con post_scale=1.0 y precision bfloat16. DARE_TIES combina los deltas de cada modelo componente respecto al base, podando una fraccion de los pesos (controlada por el parametro density) y resolviendo los conflictos de signo mediante TIES.

Los pesos de la fusion son 0.5 para Peach-2.0-9B-8k-Roleplay (density 0.65), 0.25 para EVA-Yi-1.5-9B-32K-V1 (density 0.55) y 0.25 para dolphin-2.9.1-yi-1.5-9b (density 0.55). El tokenizer y la plantilla de chat se toman integramente de Peach 2.0, en formato ChatML. No se documenta en la informacion disponible ningun proceso adicional de RLHF, DPO o ajuste fino posterior a la fusion, ni el volumen o composicion de datos de entrenamiento de los modelos componentes.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y personificacion de personajes.
- Conversacion sin censura (uncensored): el modelo evita los filtros de rechazo tipicos de los modelos alineados, segun declara el autor.
- Contexto largo de hasta 32K tokens, util para dialogos extensos o roleplay de larga duracion con memoria de sesion.
- Soporte bilingue chino-ingles, con recomendacion explicita de forzar el idioma de respuesta mediante el sufijo de system prompt.
- Compatibilidad con SillyTavern y llama.cpp mediante plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Roleplay conversacional en local con SillyTavern: el modelo esta disenado para sesiones de personificacion con system prompt de personaje, sampler ajustado (temperatura 0,70-0,85, top_p 0,90, min_p 0,05) y Q5_K_M para preservar la calidad de la prosa en chino.
- Generacion de ficcion interactiva y narrativa ramificada: la ventana de 32K permite mantener el hilo argumental y los rasgos de personaje a lo largo de sesiones largas sin truncar el historial.
- Prototipado de chatbots de entretenimiento para adultos: la naturaleza uncensored de Dolphin y Peach permite explorar dialogos que otros modelos rechazan, siempre con las salvaguardas legales y de contenido pertinentes.
- Asistente conversacional en chino para usuarios hispanohablantes que necesiten practicar o generar contenido en ese idioma: el sufijo "You must response in Chinese" fuerza respuestas coherentes en zh.
- Despliegue en hardware de consumo: con Q4_K_M (4,96 GB) o Q5_K_M (5,83 GB) cabe en GPUs de 8 GB y permite inferencia offline en portatiles con GPU dedicada.
- Banco de pruebas de tecnicas de fusion DARE_TIES: sirve como caso de estudio reproducible de como combinar modelos de rol, contexto largo y sin censura sobre un mismo tronco Yi-1.5.
- Generacion de dialogos para videojuegos o novelas visuales: el sesgo hacia la personificacion y el contexto largo facilitan arboles de dialogo coherentes con personalidad estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de rol, y las busquedas web realizadas no aportan datos del modelo (los resultados obtenidos corresponden a turismo en el estado de Georgia y no son relevantes).

## Requisitos de hardware

- VRAM estimada en inferencia: ~4,96 GB para Q4_K_M y ~5,83 GB para Q5_K_M, mas overhead de contexto KV cache (crece con la ventana usada; a 32K puede anadir varios GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100 o H100 para despliegues multiusuario.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M; para Q5_K_M y contexto largo se recomienda 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y SillyTavern como frontend. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Peach-2.0-9B-EVA-Dolphin-DARE_TIES (este) | 8,83B | 32K | Apache 2.0 | GGUF | Roleplay sin censura, zh/en |
| 01-ai/Yi-1.5-9B (base) | 8,83B | 32K (segun variante) | Apache 2.0 | safetensors, GGUF | Modelo generalista bilingue |
| dphn/dolphin-2.9.1-yi-1.5-9b | ~8,8B | 16K-32K | Apache 2.0 | safetensors, GGUF | Sin censura, instrucciones |
| ClosedCharacter/Peach-2.0-9B-8k-Roleplay | ~8,8B | 8K | no disponible | safetensors | Roleplay en chino |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinacion heredado de un modelo de 9B sin alineamiento reforzado documentado; no es fiable para tareas factuales o de codigo en produccion.
- El caracter uncensored implica que el modelo puede generar contenido sensible, ofensivo o inapropiado; requiere filtros y politicas de contenido en cualquier despliegue publico.
- Sesgos conocidos de los modelos de rol y de los datasets chinos/ingleses subyacentes; no se documenta ninguna evaluacion de sesgo.
- Contexto efectivo limitado en la practica: aunque la ventana es de 32K, la calidad mas alla de 8K-16K puede degradarse al no haberse validado la fusion en toda la longitud.
- Solo distribuido en GGUF; no hay safetensors en este repo, lo que dificulta el reentrenamiento o el ajuste fino directo.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La model card esta mayoritariamente en chino; la comunidad hispanohablante dispone de poca documentacion de soporte.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored exige revision legal y de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Peach-2.0-9B-EVA-Dolphin-DARE_TIES-GGUF
- Modelo base Yi-1.5-9B: https://huggingface.co/01-ai/Yi-1.5-9B
- Componente Peach-2.0-9B-8k-Roleplay: https://huggingface.co/ClosedCharacter/Peach-2.0-9B-8k-Roleplay
- Componente EVA-Yi-1.5-9B-32K-V1: https://huggingface.co/EVA-UNIT-01/EVA-Yi-1.5-9B-32K-V1
- Componente dolphin-2.9.1-yi-1.5-9b: https://huggingface.co/dphn/dolphin-2.9.1-yi-1.5-9b
- Repositorio de llama.cpp (inferencia GGUF): https://github.com/ggerganov/llama.cpp
- SillyTavern (frontend de rol): https://github.com/SillyTavern/SillyTavern
