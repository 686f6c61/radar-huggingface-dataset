# kinit/whisper-medium-sk

## Resumen

kinit/whisper-medium-sk es un ajuste fino completo del modelo openai/whisper-medium para reconocimiento automatico del habla (ASR) en eslovaco, desarrollado por el equipo KInIT (Kempelen Institute of Intelligent Technologies). El modelo parte de la arquitectura encoder-decoder de Whisper, con aproximadamente 763,9 millones de parametros, y ha sido entrenado sobre un corpus eslovaco curado que combina fuentes publicas e internas, con aumentacion de ruido para mejorar la robustez en condiciones de grabacion reales.

La relevancia de este modelo radica en la magnitud de la mejora obtenida: el ajuste fino reduce la tasa de error de palabras (WER) en eslovaco del 36,44% al 9,33% sobre Common Voice 24.0, y del 29,19% al 6,02% en el conjunto de evaluacion interno de KInIT. Ademas, el entrenamiento incorpora una pequena proporcion de habla en checo, ingles, polaco, ucraniano, hungaro y aleman como datos de replay, lo que mantiene la precision en esos idiomas cerca del modelo base.

El modelo esta pensado para transcripcion de audio en eslovaco en dominios variados y condiciones de grabacion realistas, y esta catalogado en SLAIH, el catalogo de recursos de PLN en eslovaco. Se distribuye con licencia Apache 2.0 y formato safetensors compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | 763.857.920 (~0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Eslovaco (principal); checo, ingles, polaco, ucraniano, hungaro y aleman (mantenidos via replay) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura estandar de Whisper, un transformer encoder-decoder disenado para reconocimiento automatico del habla, en su variante medium con aproximadamente 0,8B de parametros. Se realizo un ajuste fino completo de todos los parametros (full fine-tuning) sobre el checkpoint openai/whisper-medium.

El corpus de entrenamiento es un conjunto interno curado de habla eslovaca compilado en KInIT, que combina SloPalSpeech, grabaciones de sesiones de consejos municipales, literatura leida, Mozilla Common Voice 24.0, el corpus de conferencias TEDxSK y JumpSK, FLEURS (solo eslovaco) y grabaciones internas de KInIT. Las grabaciones con datos personales se anonimizaron y las muestras se filtraron por calidad mediante un umbral basado en CER validado con varios modelos ASR. Durante el entrenamiento, el 75% de los lotes se aumento en tiempo real con ruido de fondo sintetico. Para preservar los otros seis idiomas se mezclaron datos publicos de habla con transcripciones humanas en checo (ParCzech4Speech, VoxPopuli, Common Voice 27.0, Vystadial 2013), ingles (Common Voice 27.0, VoxPopuli) y otros idiomas. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en eslovaco con alta precision en dominios variados (lectura, conferencias, sesiones municipales, habla espontanea).
- Transcripcion robusta en condiciones de ruido gracias a la aumentacion con ruido sintetico durante el entrenamiento.
- Mantenimiento de capacidades ASR en checo, ingles, polaco, ucraniano, hungaro y aleman, con rendimiento cercano al modelo base.
- Integracion con la libreria transformers y el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se menciona soporte de tool calling, capacidades de agente, vision, audio mas alla de ASR ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y actas municipales: el modelo fue entrenado con grabaciones de sesiones de consejos municipales, por lo que es adecuado para transcribir este tipo de audio con terminologia administrativa y habla formal.
- Subtitulado de conferencias y charlas: los corpus TEDxSK y JumpSK forman parte del entrenamiento, lo que lo hace idoneo para generar subtitulos de ponencias en eslovaco.
- Transcripcion de contenido audiovisual y podcasts: su robustez ante ruido de fondo permite procesar grabaciones no profesionales con calidad aceptable.
- Generacion de actas y resumenes a partir de audio: combinado con un modelo de lenguaje, sirve como primer paso de pipelines de documentacion automatica en eslovaco.
- Accesibilidad y transcripcion en directo con chunking adecuado: puede emplearse para subtitulado de eventos, aunque requiere segmentacion apropiada del audio (el streaming en tiempo real sin chunking esta fuera de alcance segun el autor).
- Procesamiento de habla multilingue centroeuropea: util en entornos donde se mezcla eslovaco con checo, polaco o hungaro, ya que mantiene precision razonable en estos idiomas.
- Investigacion en PLN para eslovaco: como recurso catalogado en SLAIH, sirve de base para experimentos academicos y comparativas de ASR.

## Benchmarks y rendimiento

WER y CER sobre eslovaco (menor es mejor):

| Modelo | CV24 WER | CV24 CER | Interno WER | Interno CER |
|---|---:|---:|---:|---:|
| kinit/whisper-medium-sk | 9,33% | 2,53% | 6,02% | 2,80% |
| openai/whisper-medium | 36,44% | 10,85% | 29,19% | 13,01% |

WER en FLEURS test para otros idiomas:

| Idioma | Base WER | Ajustado WER |
|---|---:|---:|
| Checo | 22,8% | 16,9% |
| Ingles | 5,7% | 8,7% |
| Polaco | 9,1% | 12,1% |
| Ucraniano | 12,0% | 13,4% |
| Hungaro | 27,4% | 23,3% |
| Aleman | 6,8% | 8,1% |

Comparativa de tamanos Whisper sobre el conjunto interno eslovaco:

| Modelo | Base WER | Ajustado WER |
|---|---:|---:|
| Whisper Large v3 | 16,22% | 4,98% |
| Whisper Large v3 Turbo | 18,35% | 5,46% |
| Whisper Medium | 29,19% | 6,02% |
| Whisper Small | 47,90% | 7,90% |
| Whisper Base | 76,38% | 13,64% |
| Whisper Tiny | 99,47% | 18,97% |

En los otros 31 idiomas FLEURS no cubiertos, el WER medio empeora del 36,8% (base) al 134,0% (ajustado).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~0,8B parametros; en fp16 requiere aproximadamente 1,6 GB de pesos, mas memoria para activaciones y buffers de audio. En la practica, cabe en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); para lotes grandes o alto throughput, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eslovaco (interno) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kinit/whisper-medium-sk | ~0,8B | ventana de audio de 30 s | 6,02% | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~0,8B | ventana de audio de 30 s | 29,19% | Apache 2.0 | Hugging Face |
| kinit/whisper-large-v3-turbo-sk-lora | no disponible (adaptador LoRA sobre large-v3-turbo) | ventana de audio de 30 s | 6,62% | no disponible | Hugging Face |
| Whisper Large v3 ajustado (KInIT) | no disponible | ventana de audio de 30 s | 4,98% | no disponible | Hugging Face (coleccion KInIT) |

El adaptador LoRA sobre large-v3-turbo es la alternativa recomendada por el autor cuando se necesita cubrir mas idiomas ademas del eslovaco.

## Limitaciones y advertencias

- Idiomas fuera de los siete cubiertos sufren una degradacion severa: el WER medio en 31 idiomas FLEURS pasa del 36,8% al 134,0%; para esos casos debe usarse el modelo base o el adaptador LoRA.
- El streaming en tiempo real sin chunking adecuado esta explicitamente fuera de alcance.
- No debe usarse para transcripcion en entornos criticos de seguridad sin revision humana.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de silencio o audio de baja calidad.
- El conjunto de evaluacion interno no es publico, lo que limita la reproducibilidad externa de esas cifras.
- No se documentan sesgos especificos ni el impacto de la anonimizacion sobre la representatividad del corpus.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kinit/whisper-medium-sk
- Modelo base: https://huggingface.co/openai/whisper-medium
- Adaptador LoRA alternativo: https://huggingface.co/kinit/whisper-large-v3-turbo-sk-lora
- Coleccion ASR de KInIT: https://huggingface.co/collections/kinit/automatic-speech-recognition
- Ficha en SLAIH: https://slaih.sk/en/catalog/whisper-medium-sk
- SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Mozilla Common Voice 24.0: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/CHANGELOG.md#corpus-240
- Corpus TEDxSK y JumpSK: https://nlp.kemt.fei.tuke.sk/speech/tedx
- FLEURS: https://huggingface.co/datasets/google/fleurs
- ParCzech4Speech: https://huggingface.co/datasets/ufal/parczech4speech-segmented
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Vystadial 2013: https://www.openslr.org/6/
