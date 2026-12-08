# ghostwriter-app/gigaam-v3-e2e-rnnt-gguf

## Resumen

GigaAM-v3-e2e-rnnt-gguf es la conversion a formato GGUF del modelo ai-sage/GigaAM-v3, un sistema de reconocimiento automatico del habla (ASR) especializado en ruso desarrollado por el equipo ai-sage (Sber). El modelo original es un Conformer de 16 capas con cabeza transductora RNN-T, entrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso, y esta disenado para transcripcion offline con puntuacion y normalizacion de texto. La version GGUF, publicada por ghostwriter-app, permite ejecutar el modelo en CPU y GPU de consumo mediante transcribe.cpp, sin necesidad de frameworks de deep learning pesados.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar ASR ruso de alta calidad en entornos locales: el modelo completo en cuantizacion Q8_0 ocupa solo 274 MB y mantiene un WER del 5,35% en FLEURS ru, identico al de la version F32. Con 222,5 millones de parametros, se trata de un modelo compacto que cabe holgadamente en cualquier GPU consumer e incluso funciona en CPU con factores de tiempo real (RTF) de 10,68 en un Ryzen 4750U.

El modelo no es streaming, no traduce y no detecta idioma; su ambito es la transcripcion offline de audio ruso de hasta 25 segundos por ventana, con ventanas solapadas para audio mas largo. La licencia MIT heredada del modelo base facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (16 capas) con cabeza transductora RNN-T |
| Parametros totales | 222.518.657 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrenamiento de 25 s de audio; audio mas largo se procesa en ventanas solapadas |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repo | 2,2 GB |
| Libreria | transcribe.cpp |
| Modelo base | ai-sage/GigaAM-v3 (commit ec1dc1f, fijado 2026-05-12) |
| Tokenizer | SentencePiece de 1024 piezas |
| Timestamps | a nivel de token |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer de 16 capas como encoder, combinada con una cabeza transductora RNN-T para decodificacion greedy sin modelo de lenguaje externo. El encoder se preentreno con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso, y posteriormente se afinó con la cabeza RNN-T para la tarea ASR. La variante e2e_rnnt anade puntuacion y normalizacion de texto directamente en la salida, de modo que el resultado es ruso con mayusculas y signos de puntuacion, decodificado desde un tokenizer SentencePiece de 1024 piezas.

El entrenamiento de GigaAM-v3 incorpora nuevos conjuntos de datos internos: conversaciones de call center, habla con musica de fondo, habla natural y habla con caracteristicas atipicas. Segun la model card original, los modelos rinden de media un 30% mejor en estos dominios nuevos manteniendo la misma calidad en benchmarks publicos. No se especifica en la informacion disponible el numero exacto de tokens de texto ni si se aplico RLHF o DPO; el objetivo de entrenamiento documentado es HuBERT-CTC seguido de fine-tuning con RNN-T. La conversion GGUF fue validada contra el paquete de referencia del autor en el commit 0fff13f8 de transcribe.cpp el 2026-10-15.

## Capacidades

- Transcripcion de voz a texto en ruso con mayusculas y puntuacion (modelo e2e).
- Decodificacion greedy con cabeza RNN-T, sin modelo de lenguaje externo.
- Generacion de timestamps a nivel de token.
- Procesamiento de audio de hasta 25 segundos por ventana; audio mas largo se codifica en ventanas solapadas.
- Ejecucion en CPU y GPU mediante transcribe.cpp, con soporte de Metal y Vulkan.
- No soporta streaming.
- No soporta traduccion.
- No soporta deteccion de idioma.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al ruso.

## Casos de uso

- Transcripcion de reuniones y llamadas en ruso: el modelo procesa audio de 16 kHz mono y genera texto con puntuacion, adecuado para actas automaticas en entornos empresariales rusoparlantes; su ventana de 25 s con solapamiento permite cubrir grabaciones largas.
- Subtitulado offline de contenido audiovisual: con timestamps a nivel de token se pueden generar subtitulos sincronizados para videos en ruso, ejecutando el modelo en local sin depender de APIs en la nube.
- Analisis de call centers: el modelo fue entrenado especificamente con conversaciones de call center y logra un WER del 9,5% en ese dominio (variante RNNT), lo que lo hace adecuado para mineria de conversaciones y control de calidad.
- Transcripcion en dispositivos de borde: la cuantizacion Q4_K_M ocupa 184 MB y mantiene un WER del 5,36%, permitiendo ejecutar ASR ruso en portatiles, mini-PC o incluso moviles con CPU, con RTF de 10,68 en un Ryzen 4750U.
- Accesibilidad para hablantes de ruso: conversion de voz a texto en tiempo casi real (RTF 28,85 en CPU de M4 Max) para personas con dificultades auditivas o para generar transcripciones de clases y conferencias.
- Investigacion en ASR: al ser un modelo abierto con licencia MIT y pesos GGUF, sirve como base para experimentos de fine-tuning, evaluacion de tecnicas de cuantizacion o comparacion de decodificadores en ruso.
- Procesamiento por lotes de archivos de audio: la CLI de transcribe.cpp permite automatizar la transcripcion de grandes volumenes de WAV en pipelines de datos, con throughput alto gracias a Metal (RTF 409,42 en M4 Max).

## Benchmarks y rendimiento

Resultados de WER (%) en FLEURS ru (775 utterances, batch sizes 1 y 8, sin timestamps, decodificacion greedy sin LM externo):

| Cuantizacion | Tamano | WER FLEURS ru |
|---|---:|---:|
| F32 | 890 MB | 5,35% |
| F16 | 452 MB | 5,35% |
| Q8_0 | 274 MB | 5,35% |
| Q6_K | 228 MB | 5,37% |
| Q5_K_M | 206 MB | 5,42% |
| Q4_K_M | 184 MB | 5,36% |

Comparativa de dominios publicada por el autor del modelo base (WER %):

| Conjunto | V3_CTC | V3_RNNT | T-One + LM | Whisper |
|---|---:|---:|---:|---:|
| Open Datasets | 3,0 | 2,6 | 5,7 | 12,0 |
| Golos Farfield | 4,5 | 3,9 | 12,2 | 16,7 |
| Natural Speech | 7,8 | 6,9 | 14,5 | 13,6 |
| Disordered Speech | 20,6 | 19,2 | 51,0 | 59,3 |
| Callcenter | 10,3 | 9,5 | 13,5 | 23,9 |

Nota: el paquete de referencia del autor midio 6,78% en el mismo manifiesto FLEURS ru; la diferencia de 1,4 pp se debe a que el paquete original rechaza 5 utterances largas (>25 s) contandolas como errores de delecion al 100%. En el subconjunto de 770 utterances que ambos decodifican, transcribe.cpp coincide exactamente con el autor. ai-sage no publica WER de FLEURS ru; la cifra esta medida en esta conversion.

Rendimiento de velocidad (RTF, mayor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 28,85 |
| Apple M4 Max | Metal | 409,42 |
| Ryzen 4750U | CPU | 10,68 |
| Ryzen 4750U | Vulkan | 14,73 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en F32 (890 MB de pesos); 274 MB en Q8_0; 184 MB en Q4_K_M. El modelo cabe en cualquier GPU con al menos 1 GB de memoria libre.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, Apple M1/M2/M3/M4) es mas que suficiente; en GPU de datacenter como A100 o H100 el modelo esta limitado por el ancho de banda, no por computo.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en iGPU y CPU.
- Opciones de despliegue: transcribe.cpp (CLI y libreria), con backends CPU, Metal y Vulkan. No se mencionan soportes de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: RTF de 28,85 en CPU de M4 Max y 409,42 con Metal; RTF de 10,68 en CPU de Ryzen 4750U y 14,73 con Vulkan. Un RTF de 10 implica procesar 10 segundos de audio por segundo de computo.
- Conversion de audio requerida: entrada en WAV mono a 16 kHz (se puede usar ffmpeg para convertir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Callcenter | Licencia | Formato |
|---|---:|---|---:|---|---|
| GigaAM-v3 e2e RNNT (este) | 222,5 M | 25 s por ventana | 9,5% | MIT | GGUF |
| GigaAM-v3 CTC | ~220-240 M | 25 s por ventana | 10,3% | MIT | pesos originales |
| T-One + LM | no disponible | no disponible | 13,5% | no disponible | no disponible |
| Whisper (OpenAI) | no disponible | 30 s | 23,9% | MIT | multiples |

GigaAM-v3 RNNT supera a T-One + LM y a Whisper en todos los dominios reportados por el autor, con especial ventaja en habla con trastornos (19,2% frente a 51,0% y 59,3%) y en call center (9,5% frente a 13,5% y 23,9%). La variante CTC es ligeramente peor que RNNT en todos los conjuntos. La comparativa se limita al ambito ruso; para otros idiomas no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no detecta idioma ni traduce, por lo que audio en otros idiomas producira transcripciones incorrectas o vacias.
- No es un modelo streaming: requiere el audio completo (o ventanas de hasta 25 s) antes de transcribir, lo que anade latencia en aplicaciones en tiempo real.
- El audio de mas de 25 segundos se procesa en ventanas solapadas, lo que puede introducir errores en las fronteras entre ventanas.
- Riesgo de alucinacion en audio con ruido extremo, musica o habla atipica; aunque el modelo fue entrenado para estos dominios, el WER en habla con trastornos sigue siendo del 19,2%.
- Sesgos conocidos: no se documentan en la informacion disponible, pero al estar entrenado principalmente con datos rusos puede tener sesgos dialectales o de dominio.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, pero se recomienda revisar el NOTICE y la licencia del modelo base.
- La licencia y los terminos del modelo base ai-sage/GigaAM-v3 son la fuente autoritativa; esta conversion GGUF hereda la licencia MIT.
- El modelo no incluye modelo de lenguaje externo, por lo que la puntuacion y normalizacion dependen exclusivamente de lo aprendido en el fine-tuning e2e.
- Requiere audio en WAV mono a 16 kHz; no acepta directamente MP3 u otros formatos sin conversion previa.
- No soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/ghostwriter-app/gigaam-v3-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Commit del modelo base: https://huggingface.co/ai-sage/GigaAM-v3/commit/ec1dc1f
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0fff13f8
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-v3-e2e-rnnt.md
- Paper (arXiv): https://arxiv.org/abs/2506.01192
- Licencia en el repo: https://huggingface.co/handy-computer/gigaam-v3-e2e-rnnt-gguf/blob/main/LICENSE
- NOTICE en el repo: https://huggingface.co/handy-computer/gigaam-v3-e2e-rnnt-gguf/blob/main/NOTICE
