# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF es un repositorio de cuantizaciones GGUF (formato para llama.cpp y derivados) publicado por mradermacher del modelo sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags. El modelo subyacente es una variante de Qwen4-35B-A3B (arquitectura MoE de Qwen, 35 000 millones de parametros totales y 3000 millones activos segun su nombre), sometida a tecnicas de abliteration o "heretic" (eliminacion de rechazos), ajustada con LoRA orientado a roleplay en japones para contenido NSFW y entrenada para generar etiquetas Danbooru como prompts de Stable Diffusion/A1111.

El pack de cuantizaciones incluye un fichero imatrix (0,5 GB) y pesos i1-Q2_K (25,7 GB) e i1-IQ3_M (28,2 GB) entre las variantes listadas, con el resto de tipos anunciados en los metadatos (Q2_K, IQ2_M, Q4_K_M, Q6_K, Q4_0, etc.) distribuidos en el repo de 54,1 GB. La etiqueta "qwen4_moe" y el soporte de idiomas ja/en/zh indican una orientacion conversacional multilingue centrada en el japones. La relevancia es practica: permite ejecutar en hardware local una variante especializada del modelo base sin censura para generacion de tags de arte, con licencia Apache 2.0 declarada, aunque el manifiesto advierte explicitamente de contenido no apto para todos los publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta qwen4_moe; detalles internos no disponibles) |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M listados; metadatos anuncian Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | ja, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix, i1) |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura de mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos, segun la denominacion Qwen4-35B-A3B. El ajuste combina LoRA (etiquetas lora y unsloth, LoRA en japones para roleplay NSFW y generacion de etiquetas Danbooru), ademas de metodos de abliteration ("heretic"/"abliterated") orientados a desinhibir rechazos. No se dispone de informacion detallada sobre el corpus de preentrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

Los datasets declarados son dartags/danbooru-2408-blind-captions (imagenes estado de anime con etiquetas) y Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted (20 000 muestras sinteticas de roleplay japones). No se han publicado detalles sobre el proceso de desbloqueo de censura, la perdida de capacidades tras la abliteration, la dinosaurizacion de contextos ni las innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multilingue en japones, ingles y chino.
- Roleplay conversacional con personajes y continuidad, orientado a escenarios NSFW.
- Generacion de etiquetas Danbooru para prompts (tag prompts) con formato compatible con Stable Diffusion y A1111.
- Capacidades de vision (mencionadas en la model card: "This is a vision model - mmproj files"). No se detalla el tipo de vision ni su entrenamiento en el README.
- Etiquetas heretic/abliterated indican comportamiento desinhibido, pero no se documenta conservacion de desempeno general tras la abliteration.
- Soporte de tool calling, function calling y agentes: no disponible.
- Modo razonamiento o thinking mode: no disponible.

## Casos de uso

- Generacion de prompts para Stable Diffusion: el modelo traduce descripciones de escenas en japonés o inglés a cadenas de etiquetas Danbooru compatibles con los parsers de A1111. Es su especializacion explicita.
- Roleplay interactivo local: conversaciones multi-turno en japonés con modelos desinhibidos, para experimentar con configuraciones de personaje y simulaciones en entornos de ocio.
- Evaluacion de abliteration: comparar el comportamiento "heretic" frente al modelo base original para estudiar tradeoffs entre censura y utilidad en modelos abiertos.
- Pension de datos sinteticos: generar anotaciones o descripciones estilo captions de anime a partir de imagenes (si se emplea el modulo de vision, previa verificacion de mmproj).
- Pruebas en local con cuantizacion agresiva: ejecutar modelos de 35B MoE en GPUs de consumo con i1-Q2_K o i1-IQ3_M para validar viabilidad de despliegue sin servidor.
- Investigacion sobre alineacion y seguridad: integramientos contra el fin del modelo para estudiar riesgos de contenido no deseado y evaluar politicas de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos GGUF listados ocupan 25,7 GB (i1-Q2_K) y 28,2 GB (i1-IQ3_M); el repo completo ocupa 54,1 GB. No se descarga el repo completo para inferencia, sino sólo el quant elegido.
- VRAM estimada: con i1-Q2_K y i1-IQ3_M (25-28 GB), cabe en GPUs con 32-48 GB (A6000, L40, A100 40 GB) o en consumer GPUs de 24 GB solo con cuantizaciones mas pequenas (IQ2_M, IQ2_S, Q2_K_S) y offload parcial.
- GPUs recomendadas: A100 80 GB, H100, L40S, RTX A6000 para IQ3_M y superiores; RTX 4090/3090 24 GB con quants de menor numero de bits; no cabe en vRAM completa en GPU de consumidor por encima de i1-Q2_K si no se usa offload a RAM. La inferencia MoE con 3B activos es MAS ligera que un denso de 35B pero el peso total sigue dependiendo del quant.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (via GGUF), vLLM no soporta GGUF de forma nativa.
- No se dispone de mediciones de latencia ni throughput publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags (base) | 35B MoE / 3B activos (segun nombre) | No disponible | apache-2.0 | HF (original y GGUF de este repo) |
| Qwen4-35B-A3B (base pretendida) | 35B MoE / 3B activos | No disponible | Apache 2.0 (segun modelo Qwen) | No verificado en esta ficha |
| Qwen3-30B-A3B (variante MoE anterior) | 30B / 3B activos | 32K-128K no confirmado | Apache 2.0 | GGUF, safetensors |
| Otros quants de roleplay NSFW (p. ej. en base Qwen2.5-32B) | ~32B denso | Variable | Variable | GGUF |

Los comparables en el mismo formato y nicho (loRA de roleplay NSFW + Danbooru) son especificos y no existen datos publicados de benchmarks que permitan una comparativa numerica valida. La licencia Apache 2.0 es relevante porque permite uso comercial y redistribucion del pack de pesos, aunque no los datos de entrenamiento.

## Limitaciones y advertencias

- Contenido marcado "not-for-all-audiences": el modelo esta entrenado para roleplay NSFW y no es apto para menores ni para despliegues sin filtrado.
- La abliteration ("heretic") puede degradar precisamente capacidades de razonamiento, codigo y seguridad; no hay evaluacion publicada del deterioro.
- Riesgo de alucinacion elevado en tag prompts Danbooru (etiquetas inventadas o no existentes en el indice actual de Danbooru).
- Contexto no documentado: si el modelo tiene una ventana corta, monitorea la calidad en conversaciones largas.
- El repositorio es de cuantizacion por un tercero (mradermacher); no garantiza el proceso de cuantizacion ni la calidad final respecto al modelo base.
- No se confirman variables de fidelidad vision-mmproj: la model card indica que los ficheros mmproj (si existen) estan en el repo estatico, no aqui.
- Licencia Apache 2.0 declarada en Hugging Face; verifica terminos aplicables a redistribucion y no se avala el uso de datos sinteticos derivados de DeepSeek-V3 en produccion comercial sin revision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags
- Repositorio de quants estaticos: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF
- Vista general de cuants: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF
- Dataset Danbooru: https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions
- Dataset roleplay japones: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Preguntas sobre cuantizacion: https://huggingface.co/mradermacher/model_requests
