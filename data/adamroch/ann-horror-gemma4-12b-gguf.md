# AdamRoch/ann-horror-gemma4-12b-gguf

## Resumen

Ann Horror Writer es un modelo derivado de `unsloth/gemma-4-12b-it` (familia Gemma 4 de Google, 12B parametros) afinado por AdamRoch mediante dos etapas: SFT sobre 1.361 relatos de terror y un ajuste DPO anti-slop con 401 pares de preferencia. El objetivo es generar narracion de terror hablada, con voz natural, sin muletillas tipicas de LLM (guiones largos, formato greentext, coletillas de YouTube) y con control estructurado del estilo mediante etiquetas de voz narrativa.

El modelo se distribuye como GGUF cuantizado en `Q4_K_M` (6,87 GiB), listo para consumir en Ollama o llama.cpp, e incluye un `Modelfile` con `enable_thinking=False` y parametros de muestreo anti-repeticion. Su relevancia practica reside en que demuestra un pipeline de ajuste estrecho (SFT + DPO) sobre un modelo base moderno para un dominio creativo concreto, con evaluacion humana A/B y metricas automatizadas de "slop density".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 12B IT); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (`gemma4-12b-sft-dpo-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it` y se ajusta en dos fases documentadas. La etapa 1 (SFT) utiliza 1.361 historias de terror de entrenamiento y 159 de validacion, 2 epocas, LoRA con `r=32` y `alpha=32`, enmascaramiento de perdida solo en la completion (completion-only loss masking) y `enable_thinking=False` durante el entrenamiento. La etapa 2 aplica DPO anti-slop con 401 pares de preferencia de entrenamiento y 52 de validacion, filtrados con `--min-dpo-score 5`, `beta=0.1` y 1 epoca.

El ajuste busca eliminar artefactos de estilo: en el conjunto de test no visto de 83 historias se reportan 0 guiones largos (frente a 89 en el base), 0 fugas de etiquetas think, 0 fugas de la voz "be me" y una densidad de slop un 35% menor (de 0,0365 a 0,0236 por cada 100 palabras). El resultado se fusiona y cuantiza a Q4_K_M; el adaptador LoRA sin fusionar se publica en un repo hermano (`ann-horror-gemma4-12b-lora`).

## Capacidades

- Generacion de texto narrativo en ingles, especializado en terror hablado (spoken-word horror).
- Control de voz narrativa mediante etiquetas: `first_person_spoken`, `third_person_lore` y `greentext_spoken`.
- Seguimiento de esquemas estructurados: voz, longitud objetivo (por ejemplo, ~450 palabras / ~180 s narrados), subgenero, ambientacion, tono, premisa y beats numerados.
- Generacion conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con el formato de chat de Ollama/llama.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas; el modelo esta estrechamente especializado en narracion creativa.

## Casos de uso

- Produccion de podcasts de terror: el modelo acepta un esquema con voz, duracion y beats, y genera guiones listos para locucion; la etiqueta `first_person_spoken` produce texto natural de primera persona sin formato de foro.
- Canales de narrativa en YouTube/Twitch: generacion de relatos de 300-600 palabras con ambientacion y giro final controlados por el prompt, reduciendo edicion manual de estilo.
- Escritura asistida de ficcion de terror: borradores de relatos cortos a partir de una premisa y un outline, utiles para autores que quieren variantes rapidas de una misma idea.
- Contenido interactivo y juegos de rol: generacion de testimonios o leyendas urbanas (`third_person_lore`) para ambientar modulos, audio-log o material de mesa.
- Prototipado de personajes narradores: el control de voz y tono permite fijar una "Ann" consistente en series de episodios o campañas de audio.
- Generacion de datasets sinteticos de terror: el modelo puede producir lotes de relatos etiquetados por subgenero y voz para entrenar otros modelos o para evaluacion de estilo, con baja densidad de artefactos LLM.
- Demos locales en portatil o estacion de trabajo: al ser un GGUF Q4_K_M de 6,87 GiB, se puede ejecutar en Ollama sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| A/B humano doble ciego (15 pares de test no vistos, LoRA sin cuantizar) | 13-1-1 global |
| A/B frente a `gemma-4-12b-it` base | 5-0 |
| A/B frente a `Qwen3-8B` SFT+DPO | 8-1-1 |
| Guiones largos (em dashes) en 83 historias de test | 0 (base: 89) |
| Fugas de etiquetas think | 0 |
| Fugas de voz "be me" | 0 |
| Densidad de slop por 100 palabras | 0,0236 (base: 0,0365; -35%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7-8 GB con la cuantizacion Q4_K_M publicada (6,87 GiB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; RTX 3060 Ti/4060 Ti 8 GB, RTX 4070/4080/4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizacion Q4_K_M; en 6 GB requeriria cuantizaciones mas agresivas no publicadas.
- Opciones de despliegue: Ollama (`ollama run hf.co/AdamRoch/ann-horror-gemma4-12b-gguf:Q4_K_M`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF.
- Parametros de muestreo recomendados por el autor: `--temp 0.7 --top-p 0.9 --repeat-penalty 1.12 --repeat-last-n 128`, con `enable_thinking=False`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Ann Horror Writer (este) | 11,9B | No disponible | Terror hablado en ingles | Gemma Terms of Use | GGUF Q4_K_M |
| `unsloth/gemma-4-12b-it` | ~12B | No disponible | Modelo generalista IT | Gemma Terms of Use | safetensors |
| `Qwen3-8B` (SFT+DPO citado) | ~8B | No disponible | Generalista / creativo | No disponible | No disponible |

En la evaluacion A/B del autor, Ann Horror Writer vence 5-0 al Gemma 4 12B IT base y 8-1-1 a una variante SFT+DPO de Qwen3-8B en el dominio de terror hablado. No hay comparativas publicadas frente a otros modelos especializados en narrativa de terror.

## Limitaciones y advertencias

- Modelo estrechamente especializado: no es adecuado como asistente generalista, para codigo, matematicas o tareas tecnicas.
- Solo soporta ingles; no se documenta multilingue.
- Emite ocasionalmente cierres al estilo YouTube ("like and subscribe") si no se desaconseja en el system prompt o se filtra aguas abajo.
- En relatos largos tiende a reflexiones finales repetitivas; el autor recomienda `repeat_penalty` entre 1,10 y 1,15.
- Las evaluaciones se realizaron sobre el checkpoint LoRA sin cuantizar, no sobre el GGUF Q4_K_M publicado; el rendimiento cuantizado puede diferir ligeramente.
- Licencia Gemma Terms of Use: uso comercial permitido bajo las condiciones de Google, con obligaciones de atribucion y politicas de uso aceptable; revisar antes de desplegar en produccion.
- Riesgo de alucinacion inherente a modelos generativos de 12B; en ficcion el impacto es bajo, pero no debe usarse como fuente factual.
- Contexto efectivo no documentado; el ejemplo de llama.cpp usa 4096 tokens, por lo que relatos muy largos pueden requerir truncado o ampliacion no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/AdamRoch/ann-horror-gemma4-12b-gguf
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Repo LoRA hermano (mencionado en la model card): `ann-horror-gemma4-12b-lora`
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
