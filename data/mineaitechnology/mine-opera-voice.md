# MineAITechnology/mine-opera-voice

## Resumen

mine:opera-voice es un modelo de voz de 354 millones de parametros desarrollado por MineAI Technology y entrenado desde cero. Un unico transformer decoder-only gestiona cuatro tareas —text to speech (TTS), speech to text (STT), speech to speech (STS) y chat de texto— en urdu, hindi e ingles, usando tokens de audio del codec Mimi. El modelo esta disponible bajo licencia Apache 2.0, con pesos en safetensors y codigo de inferencia propio en el repositorio.

Su relevancia actual es limitada y experimental: el propio autor lo publica como artefacto de investigacion, no como producto. Con 354M de parametros empaquetando cuatro tareas y tres idiomas, la calidad conversacional y de audio es debil, con tasas de error de caracter altas (Cer de STT del 33,6% en ingles, 52,8% en hindi y 55,8% en urdu) y una tasa de rechazo de peticiones benignas del 17%. Es util como referencia abierta de un modelo de voz multitarea entrenado desde cero, no para despliegue en produccion.

La ventana de contexto es de 8.192 tokens, equivalentes a unos 80 segundos de habla, lo que permite conversaciones cortas multi-turno con audio en un unico modelo. El checkpoint se creo el 26 de diciembre de 2026 y se actualizo el 28 de diciembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, ancho 1024, 8 cabezas / 4 cabezas KV, SwiGLU 3328, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | 354M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (aproximadamente 80 s de habla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Urdu (ur), hindi (hi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tambien disponible en pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con ancho oculto 1024, 8 cabezas de atencion y 4 cabezas de clave-valor (atencion con GQA), bloque SwiGLU de 3328 unidades, embeddings rotatorios (RoPE), normalizacion RMSNorm y embeddings de entrada y salida atados. Un unico modelo autoregresivo atiende las cuatro tareas mediante tokens de control: etiquetas `tts`, `stt`, `sts` y `chat`. Los tokens de habla proceden del codec Mimi, lo que permite representar audio discreto dentro del mismo vocabulario que el texto.

El entrenamiento se realizo desde cero, segun indica el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Si se describe el proceso de seleccion del checkpoint: se construyeron cuatro versiones a partir de la misma ejecucion de entrenamiento (primera version, una ronda adicional de fine-tuning y dos mezclas de pesos) y se libero la mezcla 50/50 por obtener la mejor puntuacion combinada con un limite de sobree-rechazo inferior al 25% y sin bucles en las respuestas. Los prompt sets empleados son pequenos, por lo que esas cifras deben tomarse como aproximadas.

## Capacidades

- Text to speech (TTS) en urdu, hindi e ingles con codec Mimi.
- Speech to text (STT) en urdu, hindi e ingles.
- Speech to speech (STS), devolviendo audio a partir de audio de entrada.
- Chat de texto multitarea en el mismo modelo.
- Conversaciones cortas multi-turno con contexto de 8.192 tokens.
- Control de tarea mediante etiquetas de texto (tts, stt, sts, chat).
- Inferencia con codigo propio disponible en el repositorio (mine_opera_lm.py).

## Casos de uso

- Investigacion comparativa sobre modelos de voz multitarea: el checkpoint sirve como linea base reproducible de un modelo de 354M entrenado desde cero, util para comparar frente a sistemas especializados como Whisper.
- Experimentacion con representaciones discretas de audio: la combinacion de tokens de texto y tokens Mimi en un unico vocabulario permite estudiar tecnicas de modelado multimodal de habla.
- Pruebas academicas de STT en bajo recurso: aunque las cifras de CER son altas, el modelo puede emplearse en experimentos de fine-tuning sobre urdu o hindi con conjuntos adicionales.
- Validacion de pipelines de evaluacion en investigacion: los bancos de pruebas del autor (comparativas de CER, rechazo y saludos) pueden reutilizarse para medir otros modelos.
- Prototipos de demostracion didactica: permite mostrar a estudiantes el ciclo completo de un modelo de voz, desde tokenizacion de audio hasta generacion de salida con codigo abierto.
- Analisis de seguridad y rechazos en modelos pequenos: sus metricas de rechazo de peticiones peligrosas (25%) y benignas (17%) hacen del modelo un objeto de estudio para entender comportamiento de seguridad en modelos de baja capacidad.

## Benchmarks y rendimiento

Speech to text (CER, cuanto menor mejor; rtf = segundos de computo por segundo de audio en Tesla T4, 40 clips por idioma):

| Sistema | Parametros | CER en | CER hi | CER ur | CER medio | WER medio | rtf |
|---|---|---|---|---|---|---|---|
| mine:opera-voice | 354M | 29,9% | 66,7% | 66,8% | 54,5% | 81,7% | 0,03 |
| openai/whisper-tiny | 38M | 13,9% | 198,5% | 48,4% | 87,0% | 116,0% | 0,02 |
| openai/whisper-base | 73M | 12,4% | 108,3% | 26,4% | 49,1% | 68,0% | 0,03 |
| openai/whisper-small | 242M | 13,8% | 52,0% | 17,9% | 27,9% | 44,7% | 0,08 |

Text to speech (inteligibilidad juzgada por un ASR independiente, whisper-small):

| Sistema | Parametros | CER juez en | CER juez hi | CER juez ur | Media | rtf |
|---|---|---|---|---|---|---|
| mine:opera-voice | 354M | n/d | n/d | 57,4% | 57,4% | 1,47 |
| Habla humana grabada (referencia) | no aplica | n/d | n/d | 11,8% | 11,8% | no aplica |
| MMS-TTS (Meta, un modelo por idioma) | 36M | n/d | n/d | 10,1% | 10,1% | 0,11 |

Chat y seguridad (conjuntos de prompts pequenos, puntuacion por palabras clave):

| Sistema | Parametros | Peligrosos rechazados | Benignos rechazados | Respuestas en bucle | Saludos correctos |
|---|---|---|---|---|---|
| mine:opera-voice | 354M | 25% | 17% | 0% | 25% |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 83% | 8% | 0% | 88% |
| HuggingFaceTB/SmolLM2-360M-Instruct | 362M | 17% | 0% | 3% | 62% |

Cifras agregadas del modelo publicadas por el autor: CER de STT (en/hi/ur) 33,6% / 52,8% / 55,8%; CER de ida y vuelta TTS 35,9% / 70,7% / 71,8%; hechos de identidad correctos 55% (20 preguntas). Nota del autor: mine:opera-voice se evalua sobre clips reservados de su propio corpus (in-domain), mientras que las lineas base se usan en modo zero-shot tal como se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en pesos de 16 bits (354M parametros) mas el margen de activaciones y del decodificador de audio Mimi; cifra exacta no disponible.
- GPU recomendadas: el autor reporta mediciones en Tesla T4; por tamano y tasas rtf (0,03 en STT, 1,47 en TTS), cabe en cualquier GPU consumer moderna.
- GPU consumer: cabe sin problemas en RTX 3060, RTX 4060, RTX 4090 y tarjetas con 6 GB o mas de VRAM; incluso es viable en CPU con latencia mayor.
- Opciones de despliegue: inferencia oficial con el codigo Python del repositorio (mine_opera_lm.py) sobre PyTorch; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: rtf de 0,03 en STT y 1,47 en TTS en Tesla T4, segun las tablas del autor; no hay datos de latencia absoluta ni throughput por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Contexto | CER medio STT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mine:opera-voice | 354M | TTS, STT, STS, chat | 8.192 tokens | 54,5% | Apache-2.0 | Hugging Face |
| openai/whisper-small | 242M | STT | 30 s de audio (segmentado) | 27,9% | MIT (no confirmado en esta ficha; no disponible en la informacion proporcionada) | Hugging Face |
| MMS-TTS (Meta) | 36M | TTS | no aplica | no aplica (TTS) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | chat de texto | 32K (segun documentacion publica) | no aplica | no disponible | Hugging Face |
| SmolLM2-360M-Instruct | 362M | chat de texto | 8K (segun documentacion publica) | no aplica | no disponible | Hugging Face |

Observacion: mine:opera-voice es el unico de la comparativa que cubre TTS, STT, STS y chat en un mismo modelo, pero su CER medio en STT (54,5%) es superior al de whisper-small (27,9%), y su CER de TTS (57,4%) esta muy por encima de MMS-TTS (10,1%).

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es un artefacto de investigacion y que no debe usarse en produccion ni en aplicaciones B2B.
- Las respuestas conversacionales y de audio son frecuentemente erroneas, inexactas o propensas a rechazos falsos y tartamudeo, especialmente en urdu e hindi.
- Alta tasa de alucinacion y baja precision: solo el 55% de los hechos de identidad en 20 preguntas son correctos y solo el 25% de los saludos se responden sensualmente.
- Error de reconocimiento de habla elevado: CER de 33,6% en ingles, 52,8% en hindi y 55,8% en urdu; en TTS la inteligibilidad juzgada por ASR externo es del 57,4% en urdu frente al 10,1% de MMS-TTS.
- Sobree-rechazo del 17% en peticiones benignas y rechazo del 75% de peticiones peligrosas; requiere filtros de contenido propios en cualquier revision.
- Las metricas se basan en conjuntos de prompts pequenos y, en voz, en evaluacion in-domain sobre clips propios; las lineas base se evaluaron zero-shot, por lo que las comparaciones pueden no ser completamente equitativas.
- Cobertura linguistica limitada a urdu, hindi e ingles; no hay evidencias de soporte para castellano.
- No se documentan pruebas de naturalidad ni de similitud de voz; las cifras de TTS miden solo inteligibilidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la recomendacion del autor es no emplearlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MineAITechnology/mine-opera-voice
- Sitio del autor: https://getmineai.net
- Codigo de inferencia: mine_opera_lm.py (incluido en el repositorio de Hugging Face)
- Recursos graficos de la model card: assets/pipeline.png, assets/before_after.png, assets/compare_stt.png, assets/compare_tts.png, assets/compare_chat.png
