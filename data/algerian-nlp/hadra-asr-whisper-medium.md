# algerian-nlp/Hadra-ASR-whisper-medium

## Resumen

Hadra-ASR-whisper-medium (nombre interno EL-ANKA) es un adaptador LoRA de reconocimiento automático del habla (ASR) para dariya argelina (`arq`), desarrollado por el colectivo Algerian NLP (Kamel Touati) sobre el backbone Whisper-medium de OpenAI. Añade 69,2 millones de parámetros entrenables (rango 64, alpha 128) sobre un encoder-decoder congelado de 763,9 millones, hasta un total de 833,1 millones de parámetros.

El modelo resuelve la transcripción de audio en un dialecto árabe poco cubierto por los sistemas ASR generalistas, mediante un currículo de entrenamiento en tres fases sobre 77.150 enunciados de habla argelina (31.661 pasos acumulados). El repositorio ocupa 0,3 GB, se distribuye con PEFT y safetensors, y declara tasas de error de palabra (WER) por debajo del 1 % en tres conjuntos de test de OddAdmix.

Es relevante porque combina un backbone ampliamente soportado (Whisper) con una adaptación ligera y desplegable en hardware modesto, orientada a un idioma de bajos recursos con pocas alternativas públicas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-medium encoder-decoder con adaptador LoRA (r=64, alpha=128) |
| Parametros totales | 833,1 M (763,9 M backbone congelado + 69,2 M LoRA, 8,31 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 16 kHz mono en ventanas de 30 s (chunks de Whisper) |
| Tipos de cuantizacion | No disponible (el repo distribuye adaptador LoRA en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Dariya argelina (`arq`); transcripcion forzada con `language="arabic"` |
| Licencia | algerian-nlp-community-model-1.0 (terminos upstream de Whisper aplicables) |
| Formato de pesos | PEFT / safetensors (adaptador sobre openai/whisper-medium) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder de 763,9 millones de parametros, y añade un adaptador LoRA de rango 64 y alpha 128 con 69,2 millones de parametros entrenables. El backbone permanece congelado; solo se actualizan los pesos del adaptador, lo que reduce el coste de entrenamiento y el tamano del artefacto (0,3 GB).

El entrenamiento se organizo en un curriculo de tres fases sobre 77.150 enunciados de habla argelina, con 31.661 pasos acumulados, usando los conjuntos de audio de OddAdmix (Kahwa podcast, Loubna stories y Rawi stories). La model card indica LoRA y QLoRA entre las tecnicas empleadas, pero no detalla la composicion exacta del dataset, el numero de tokens de audio, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.). La entrada se procesa como audio mono a 16 kHz en chunks de 30 segundos, con extraccion de caracteristicas estandar de Whisper (80 mel bins, 3000 frames por segundo de audio).

## Capacidades

- Reconocimiento automatico del habla en dariya argelina (`arq`), con transcripcion en escritura arabe.
- Procesamiento de audio de 16 kHz mono en ventanas de hasta 30 segundos, con encadenamiento de chunks para audio largo.
- Transcripcion forzada de idioma mediante `generate_kwargs={"language": "arabic", "task": "transcribe"}`.
- Integracion con el ecosistema Hugging Face `transformers` (pipeline de ASR) y PEFT para cargar el adaptador.
- No se documentan capacidades de traduccion, diarizacion de hablantes, timestamps por palabra, tool calling, agentes ni modo de razonamiento.
- Capacidad multilingue limitada: el modelo esta especializado en dariya argelina; no se reportan resultados en arabe estandar (MSA) ni en otros dialectos.

## Casos de uso

- Transcripcion de podcasts argelinos: el modelo convierte episodios de audio en texto en dariya, con chunks de 30 s y WER declarado del 0,68 % en el conjunto Kahwa podcast, lo que lo hace adecuado para archivar y buscar contenido hablado.
- Subtitulado de contenido de YouTube en dariya: el pipeline de ASR permite generar subtitulos automaticos para creadores norteafricanos, un nicho con poca cobertura de ASR comercial.
- Analisis de entrevistas y material de campo: investigadores en linguistica o ciencias sociales pueden transcribir grabaciones en dariya con un adaptador ligero (0,3 GB) desplegable en una GPU consumer.
- Sistemas de atencion al ciudadano en Argelia: transcripcion de llamadas o mensajes de voz en dariya para su posterior clasificacion o derivacion, aprovechando el bajo requisito de VRAM del backbone medium.
- Archivado de patrimonio oral (cuentos, narraciones): el modelo reporta WER del 0,34 % en Loubna stories y del 0,95 % en Rawi stories, conjuntos orientados a narracion, lo que lo hace util para digitalizar relatos tradicionales.
- Preprocesado para pipelines de NLP en dariya: transcripcion previa a tareas de analisis de sentimiento, resumen o traduccion, donde el texto normalizado en escritura arabe sirve de entrada a modelos de lenguaje.
- Prototipado en local: al ser un adaptador PEFT sobre Whisper-medium, puede cargarse con `transformers` y `peft` en una unica GPU de gama media para pruebas de concepto sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, medidos con el normalizador de texto dariya `normalize_darja_text` y en una unica ejecucion (semilla no registrada, `verified: false`):

| Sistema | Kahwa Podcast (WER) | Loubna Stories (WER) | Rawi Stories (WER) |
|---|---:|---:|---:|
| EL-ANKA (LoRA) | 0,68 % | 0,34 % | 0,95 % |
| EL-ANKA-Lite (LoRA) | 34,85 % | 14,87 % | 27,54 % |

Notas: los recuentos de filas de los splits de test no estan documentados upstream (los splits de train contienen 23.264 / 48.590 / 5.296 filas). Las cifras proceden de una sola ejecucion con ajustes de decodificacion no documentados y estan pendientes de reproduccion independiente con multiples semillas. Los benchmarks de texto `DziriEval` y `MADAR` no cubren reconocimiento del habla y no se reportan.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Whisper-medium (763,9 M) en float16 ocupa aproximadamente 1,5-1,6 GB de pesos; con el adaptador LoRA (69,2 M, unos 0,14 GB en fp16) y overhead de activaciones para chunks de 30 s, el total se situa en torno a 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas. En CPU es viable pero con latencia mayor.
- Cabe en GPU consumer: si, incluidas GPUs de gama de entrada con 4-6 GB.
- Opciones de despliegue: `transformers` pipeline con `peft` (ruta documentada), y en principio cualquier runtime compatible con Whisper (vLLM, TGI, whisper.cpp/llama.cpp) si se fusiona el adaptador LoRA en los pesos base; la model card solo documenta el flujo con `transformers` + `peft`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER reportado (dariya) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-ASR-whisper-medium (EL-ANKA) | 833,1 M (763,9 M + 69,2 M LoRA) | Chunks de 30 s a 16 kHz | 0,34-0,95 % en 3 splits OddAdmix (single run) | algerian-nlp-community-model-1.0 | Hugging Face, PEFT/safetensors |
| EL-ANKA-Lite | No disponible | Chunks de 30 s a 16 kHz | 14,87-34,85 % en los mismos splits | algerian-nlp-community-model-1.0 | Hugging Face |
| openai/whisper-medium (base) | 763,9 M | Chunks de 30 s a 16 kHz | No reportado para dariya | MIT (upstream) | Hugging Face |
| Otros ASR para dariya | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con sistemas ASR especificos para dariya de otros autores no esta disponible en la informacion proporcionada. Frente a Whisper-medium base, EL-ANKA añade 69,2 M de parametros entrenables y declara WER sub-1 % en los conjuntos evaluados, aunque sin comparacion directa publicada contra el backbone sin adaptar.

## Limitaciones y advertencias

- Los WER declarados (0,34-0,95 %) proceden de una unica ejecucion con semilla no registrada y sin verificacion independiente; son cifras optimistas que deben tratarse con cautela hasta su reproduccion.
- Los recuentos de filas de los splits de test no estan documentados, lo que impide evaluar la significatividad estadistica de las metricas.
- Posible sobreajuste a los tres conjuntos de OddAdmix usados en entrenamiento y evaluacion; el rendimiento en audio fuera de dominio (otras voces, ruido, acentos regionales) no esta medido.
- Problema de compatibilidad conocido: en `transformers 4.57.6`, `WhisperProcessor.from_pretrained` y el `pipeline` lanzan `AttributeError: 'list' object has no attribute 'keys'` porque `tokenizer_config.json` almacena `extra_special_tokens` como lista en lugar de diccionario. El feature extractor y los pesos del adaptador no se ven afectados.
- El modelo esta especializado exclusivamente en dariya argelina (`arq`); no hay evidencia de rendimiento en arabe estandar ni en otros dialectos.
- Licencia `algerian-nlp-community-model-1.0`: es una licencia "other" con terminos propios (enlace en la model card); deben revisarse las restricciones de uso comercial y los terminos upstream de Whisper antes de desplegar en produccion.
- Riesgo de alucinacion tipico de Whisper en audio con silencios, ruido o habla no arabe; se recomienda forzar `language="arabic"` y `task="transcribe"` y validar la salida.
- El rendimiento reportado depende del normalizador `normalize_darja_text` (eliminacion de diacriticos, tatweel, normalizacion de alef y ya, puntuacion); comparaciones con otros sistemas sin el mismo normalizador no son equivalentes.

## Enlaces

- Hugging Face: https://huggingface.co/algerian-nlp/Hadra-ASR-whisper-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- EL-ANKA-Lite: https://huggingface.co/algerian-nlp/EL-ANKA-Lite
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-ANKA/resolve/main/LICENSE-MODEL
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Dataset Kahwa podcast: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset Loubna stories: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset Rawi stories: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
