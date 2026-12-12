# carneasado/lfm3-audio-2b-urdu-asr-lora

## Resumen

El modelo `carneasado/lfm3-audio-2b-urdu-asr-lora` es un adaptador LoRA de tipo LM-only que especializa el modelo multimodal `LiquidAI/LFM3-Audio-2B` para reconocimiento automatico del habla (ASR) en urdu. Lo desarrolla el usuario independiente carneasado y se publica bajo licencia Apache 2.0. El adaptador congela estrictamente el encoder de audio y el codec del modelo base, de modo que solo se entrena la torre de lenguaje, lo que reduce drasticamente el coste de entrenamiento (0,46 USD en 914 pasos) y el tamano del artefacto (0,1 GB).

El problema que resuelve es concreto: el modelo base LFM3-Audio-2B, en modo zero-shot, obtiene un WER de 93,91 % en FLEURS `ur_pk`, es decir, es practicamente inutil para urdu. Tras el ajuste fino con 7.325 clips verificados de Common Voice 22.0 (unas 9 horas), el WER baja a 41,82 % en FLEURS y a 39,90 % en el test de Common Voice, con una mejora pareada de mas de 50 puntos porcentuales y significacion estadistica (p=0,0000). El adaptador iguala aproximadamente a Whisper small zero-shot en el mismo split (41,82 % frente a 42,86 %, diferencia no significativa).

Es relevante porque demuestra que un adaptador LoRA de apenas 15,7 millones de parametros entrenables puede convertir un modelo de audio generico en un ASR funcional para un idioma de bajos recursos, manteniendo la retencion en ingles casi intacta (+0,20 pp de WER en LibriSpeech test-clean). No obstante, el propio autor documenta una degradacion notable en arabe del mismo alfabeto (+13,04 pp de WER), lo que limita su uso a escenarios estrictamente en urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo multimodal LiquidAI/LFM3-Audio-2B; solo se entrena la torre de lenguaje, encoder de audio y codec congelados |
| Parametros totales | No disponible (el adaptador tiene 15.747.840 parametros entrenables; el modelo base no se especifica en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Urdu (ur) como objetivo; ingles (en) como retencion; arabe (ar) evaluado con degradacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha | r=16 / alpha=32 |
| Modelo base | LiquidAI/LFM3-Audio-2B (commit `58b8831d765fdb2e68e67595b0ff638616c7f8ce`) |
| Libreria | peft (transformers, con `trust_remote_code=True`) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM3-Audio-2B, un modelo multimodal de audio de LiquidAI que combina un encoder de audio, un codec y una torre de lenguaje. La innovacion del adaptador es que congela completamente el encoder de audio y el codec, y solo entrena modulos LoRA en la torre de lenguaje con r=16 y alpha=32, sumando 15.747.840 parametros entrenables. El entrenamiento se realizo durante 2 epocas (914 pasos) sobre 7.325 clips de urdu verificados de Common Voice 22.0, aproximadamente 9 horas de audio, sin solapamiento de hablantes ni de hashes con los conjuntos de desarrollo y test. El coste de computo del pipeline completo fue de 4,92 USD en Akash via Barge (0,46 USD para el entrenamiento y 0,19 USD adicionales para la comprobacion de retencion en arabe).

La evaluacion se hizo con decodificacion greedy solo texto (temperature=0, do_sample=False, suppress_mixed=True, batch_size=1), manifiestos congelados `eval_lock.json`, normalizadores simetricos (`ur_v1`, `en_v1`, `ar_v1`) e intervalos de confianza bootstrap agrupados por hablante al 95 % (n=1000, seed=42). El autor documenta los hashes SHA-256 de los scripts de normalizacion y metricas, lo que facilita la reproducibilidad. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en urdu a partir de audio de entrada, con salida de texto.
- Procesamiento multimodal de audio mediante el procesador del modelo base (`AutoProcessor` con `apply_chat_template`).
- Retencion del ingles: el WER en LibriSpeech test-clean apenas empeora (+0,20 pp), por lo que conserva capacidad de transcripcion en ingles.
- Decodificacion controlada con supresion de salida mixta (`suppress_mixed`) y supresion de salida de audio (`suppress_audio_out`), pensada para forzar salida solo texto.
- Integracion con el ecosistema PEFT/transformers: carga mediante `PeftModel.from_pretrained` sobre el modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Transcripcion de audio en urdu para subtitulado: el adaptador convierte clips de 16 kHz en texto con un WER cercano al 40 %, adecuado para generar subtitulos borrador que luego se revisan manualmente.
- Archivado y busqueda de contenido hablado en urdu: transcribir grabaciones (entrevistas, programas de radio) para indexarlas y permitir busqueda por texto, aprovechando que el modelo base admite entradas de audio largas via chat template.
- Investigacion en ASR de bajos recursos: servir como punto de partida reproducible (hashes de evaluacion publicados) para experimentos con LoRA en idiomas con pocos datos.
- Prototipado rapido de asistentes de voz en urdu: integrar el adaptador en un pipeline de captura de audio y generacion de texto para validar casos de uso antes de invertir en modelos mayores.
- Evaluacion comparativa de adaptadores: usar el mismo split FLEURS `ur_pk` y las metricas documentadas para comparar nuevas variantes de LoRA frente a este adaptador y frente a Whisper small.
- Filtrado y moderacion de audio: transcribir muestras de audio en urdu para clasificacion posterior o deteccion de contenido, con la salvedad de que la precision no es de nivel produccion.
- Preservacion de capacidad bilingue urdu-ingles: en entornos donde conviven ambos idiomas, el adaptador mantiene el rendimiento en ingles mientras mejora el urdu, aunque conviene validar el cambio de idioma en cada caso.

## Benchmarks y rendimiento

Resultados de evaluacion con decodificacion greedy solo texto y normalizadores simetricos:

| Benchmark | Split / Normalizador | Enunciados | WER base (IC 95 %) | WER ajustado (IC 95 %) | Delta WER | CER base → ajustado |
|---|---|---:|---|---|---:|---|
| FLEURS `ur_pk` (OOD) | test (`ur_v1`) | 295 | 93,91 % [93,03; 94,79] | 41,82 % [40,00; 43,66] | -52,09 pp (p=0,0000) | 59,32 % → 17,89 % |
| Common Voice Urdu | test (`ur_v1`) | 5.079 | 92,90 % [92,12; 93,90] | 39,90 % [37,81; 42,22] | -53,00 pp (p=0,0000) | 52,31 % → 17,67 % |
| Common Voice Urdu | dev (`ur_v1`) | 5.023 | 95,66 % [93,01; 98,78] | 48,36 % [42,49; 54,40] | -47,30 pp (p=0,0000) | 59,19 % → 28,90 % |
| LibriSpeech `test-clean` (retencion EN) | test (`en_v1`) | 2.528 | 2,94 % [2,57; 3,35] | 3,15 % [2,79; 3,52] | +0,20 pp (PASS) | 1,20 % → 1,27 % |

Comparador en el mismo split (`fleurs_ur_pk_test`, 295 enunciados / 8.216 palabras, `ur_v1`):

| Modelo | WER (%) | IC 95 % (%) | CER (%) |
|---|---:|---|---:|
| `LiquidAI/LFM3-Audio-2B` (zero-shot) | 93,91 | [93,03; 94,79] | 59,32 |
| `openai/whisper-small` (zero-shot, `language=urdu`) | 42,86 | [38,67; 48,88] | 18,99 |
| `LFM3-Audio-2B + Urdu LoRA` (este adaptador) | 41,82 | [40,00; 43,66] | 17,89 |

Bootstrap pareado agrupado por hablante frente a `openai/whisper-small`: -1,03 pp (IC 95 %: [-7,49; +3,41], p=0,3740), es decir, diferencia no significativa.

Limitacion conocida, retencion en arabe (`fleurs_ar_eg_test`, 416 enunciados / 7.623 palabras):

| Modelo | WER (%) | IC 95 % (%) | CER (%) | Fuga de caracteres urdu |
|---|---:|---|---:|---:|
| `LiquidAI/LFM3-Audio-2B` (zero-shot) | 66,61 | [64,32; 68,96] | 33,19 | 0/416 |
| `LFM3-Audio-2B + Urdu LoRA` (este adaptador) | 79,65 | [75,41; 86,04] | 38,69 | 14/416 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador anade solo 15,7 millones de parametros entrenables y el repositorio ocupa 0,1 GB, por lo que el requisito dominante es el del modelo base LFM3-Audio-2B (no especificado en la informacion).
- GPU recomendadas: no disponible; el ejemplo de uso emplea `device_map="cuda"` y bfloat16, sin indicar modelos concretos de GPU.
- Cabe en GPU de consumo: no confirmado; depende del modelo base, cuyo tamano en VRAM no se documenta.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`) y `trust_remote_code=True`; el ejemplo usa `use_kernels=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion se hizo con batch_size=1 y decodificacion greedy, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS `ur_pk` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LFM3-Audio-2B + Urdu LoRA` (este adaptador) | 15,7 M entrenables (sobre base no especificado) | No disponible | 41,82 % | Apache 2.0 | Hugging Face (repo de 0,1 GB) |
| `LiquidAI/LFM3-Audio-2B` (zero-shot) | No disponible | No disponible | 93,91 % | No disponible en la informacion | Hugging Face |
| `openai/whisper-small` (zero-shot) | No disponible en la informacion | No disponible | 42,86 % | No disponible en la informacion | Hugging Face |

La comparacion disponible se limita a estos tres modelos en el mismo split. Frente a Whisper small, el adaptador no muestra una ventaja estadisticamente significativa (p=0,3740), pero aporta la ventaja de reutilizar el modelo base multimodal y de mantener la retencion en ingles. No se dispone de datos de otros modelos ASR en urdu en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: un WER de ~40 % en urdu no es apto para produccion sin revision humana; es un modelo de investigacion o prototipado.
- Degradacion en arabe: el WER empeora +13,04 pp y el CER +5,50 pp en FLEURS `ar_eg`, con fuga de caracteres urdu en 14 de 416 enunciados, por compartir subespacio de tokens perso-arabigo. No usar como ASR multilingue arabe-urdu.
- Sesgos: el entrenamiento usa Common Voice 22.0, con la composicion demografica y de acentos de ese corpus; no se documentan analisis de sesgo por genero, edad o dialecto.
- Riesgo de alucinacion: no evaluado en la informacion; en ASR, el riesgo se traduce en sustituciones e inserciones de texto, reflejadas en el CER.
- Limitaciones de contexto e idioma: solo urdu como objetivo y retencion parcial de ingles; no hay datos de longitud maxima de audio ni de rendimiento en audio largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LFM3-Audio-2B, no indicada en la informacion.
- Caveat de produccion: la evaluacion es con decodificacion greedy solo texto y batch_size=1; el rendimiento puede variar con otras estrategias de decodificacion o lotes mayores.
- Requiere `trust_remote_code=True` y el commit exacto del modelo base para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carneasado/lfm3-audio-2b-urdu-asr-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Modelo comparador Whisper small: https://huggingface.co/openai/whisper-small
