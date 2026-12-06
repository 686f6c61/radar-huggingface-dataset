# jmcgomes/MOSS-Audio-8B-Thinking-MLX-8bit

## Resumen

MOSS-Audio-8B-Thinking-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo multimodal de audio MOSS-Audio-8B-Thinking, desarrollado originalmente por el equipo OpenMOSS. La conversion a formato MLX la firma jmcgomes y esta pensada para ejecutar el modelo de forma local en equipos con chip de Apple (serie M), aprovechando el framework MLX y la libreria mlx-audio. El modelo resuelve la comprension de audio en sentido amplio: no se limita al habla, sino que interpreta efectos de sonido, ambientes, musica, tono de voz y voces no humanas, y genera descripciones con marcas temporales o responde preguntas sobre un clip.

El checkpoint cuenta con 9.052.463.488 parametros (aproximadamente 9.000 millones) y un peso de repositorio de 10,4 GB. La estrategia de cuantizacion es selectiva: las capas lineales del modelo de lenguaje, los embeddings de tokens y el lm_head se cuantizan en 8 bits afines con group size 64, mientras que el encoder de audio, el adaptador y los mergers DeepStack se mantienen en bf16 para no degradar la senal que alimenta al modelo de lenguaje.

Su relevancia actual reside en dos factores. Por un lado, ofrece una via practica de inferencia local de un modelo de audio de 9B en hardware de consumo de Apple, con un pico de RAM de 11,0 GB y una velocidad de decodificacion de 49 tokens/s en un M5 Max. Por otro, incorpora modo de razonamiento (etiquetas think) que mejora la calidad de las descripciones abiertas frente a la variante de 4 bits, que tiende a entrar en bucles o a omitir partes de la escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (encoder de audio + adaptador + modelo de lenguaje); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 9.052.463.488 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines, group size 64 (lineales del LM, embeddings y lm_head); encoder de audio, adaptador y mergers DeepStack en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un sistema audio-texto que combina un encoder de audio con un modelo de lenguaje, unidos mediante un adaptador y modulos de fusion denominados mergers DeepStack. La model card de esta conversion no detalla el numero de capas, la dimension oculta ni la composicion exacta del encoder; esos datos corresponden al informe tecnico del modelo original (arXiv:2606.01802), que no se incluye en la informacion proporcionada.

El detalle tecnico mas relevante de esta version es la decision de cuantizacion. Solo se cuantizan a 8 bits las partes puramente linguisticas, mientras que toda la ruta de audio permanece en bf16 porque sus salidas alimentan al modelo de lenguaje sin atenuacion y el error de cuantizacion no se absorbe en esa etapa. Segun el autor, los tensores de la ruta de audio son identicos byte a byte a los de otros ports MLX (fredchu y RumiLabs), y el checkpoint completo a 8 bits comparte el mismo layout que el MOSS-Music 8-bit de FractalSurfer. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Comprension de audio general, no solo habla: efectos de sonido, ambientes, musica, tono de voz y voces no humanas.
- Generacion de descripciones detalladas de audio con marcas temporales, con precision temporal de aproximadamente un segundo.
- Respuesta a preguntas sobre el contenido de un clip de audio.
- Modo de razonamiento explicito mediante etiquetas think antes de emitir la respuesta.
- Posibilidad de desactivar el razonamiento insertando un bloque think vacio al inicio del turno del asistente, lo que acelera la inferencia aproximadamente 20 veces a costa de perder unos 3 puntos en preguntas.
- Soporte de decodificacion greedy para resultados reproducibles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio de salida.

## Casos de uso

- Descripcion de archivos de audio para accesibilidad: el modelo puede generar descripciones con marcas temporales de clips de sonido, utiles para transcribir a texto el contenido de un podcast, un documental o una grabacion de campo.
- Analisis de bandas sonoras y diseno sonoro: identificar efectos, ambientes e instrumentacion en una pista ayuda a catalogar librerias de sonido o a documentar una produccion audiovisual.
- Etiquetado y moderacion de contenido musical: clasificar clips por presencia de musica, ambiente o voces permite automatizar el enrutado de contenido en plataformas.
- Analisis de tono y entrega vocal: evaluar el tono y el acento de una grabacion resulta util en control de calidad de locuciones o en estudios de usabilidad de voz.
- Investigacion en percepcion auditiva: el modelo sirve como herramienta de anotacion asistida de escenas sonoras en estudios de psicoacustica o de analisis de paisajes sonoros.
- Preguntas y respuestas sobre grabaciones: responder consultas concretas sobre un clip (por ejemplo, que ocurre en un momento dado) encaja en asistentes de analisis de reuniones o de notas de voz.
- Procesamiento local y privado en Mac: al ejecutarse con MLX en Apple Silicon, permite analizar audio sensible sin enviarlo a servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversion sobre un banco de 355 elementos (efectos de sonido, ambientes, musica, entrega vocal, acentos, voces no humanas y escenas con marcas temporales), con decodificacion greedy:

| Modelo | Eleccion multiple (298) | Descripciones detalladas, 12 escenas (eventos detectados) |
|---|---|---|
| Este modelo, 8 bits, con razonamiento | 59 % | ~43 / 60 |
| Este modelo, 4 bits, con razonamiento | 62 % | ~32 / 60 |
| Este modelo, sin razonamiento | 59 % | Largas y repetitivas |
| Gemini 3.8 Flash (medium) | 58 % | — |
| Gemini 4 Hydrogen (low) | 69 % | ~45 / 60 |

Datos adicionales aportados por el autor: 8 bits y 4 bits son equivalentes en preguntas (McNemar p = 0,85 con el mismo nivel de razonamiento), pero en descripciones abiertas el 4 bits es claramente peor. Las respuestas dejan de mejorar a partir de unos 250 tokens de razonamiento, mientras que las descripciones consumen hasta unos 850, por lo que un limite de 1.024 tokens solo corta bucles descontrolados (aproximadamente el 1 % de las preguntas). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 11,0 GB de RAM con el checkpoint de 9,7 GB en 8 bits.
- Hardware de referencia: Apple M5 Max con GPU de 32 nucleos, donde alcanza 49 tokens/s de decodificacion.
- Cabe en equipos de consumo con chip de Apple y memoria unificada suficiente (16 GB o mas recomendable dado el pico de 11 GB).
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX y la libreria de inferencia es mlx-audio (probado con la version 0.6.8).
- Opciones de despliegue: mlx-audio mediante `mlx_audio.stt.load` y `model.generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Throughput: 49 tokens/s en M5 Max; no se dispone de datos de latencia para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8 bits) | ~9,05 B | no disponible | 59 % en eleccion multiple; ~43/60 en descripciones | Apache-2.0 | Hugging Face, formato MLX |
| MOSS-Audio-8B-Thinking original | ~9,05 B | no disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (OpenMOSS-Team) |
| Gemini 3.8 Flash (medium) | no disponible | no disponible | 58 % en eleccion multiple | Propietaria | API de Google |
| Gemini 4 Hydrogen (low) | no disponible | no disponible | 69 % en eleccion multiple; ~45/60 en descripciones | Propietaria | API de Google |

La comparacion con los modelos Gemini procede del propio banco de pruebas del autor y mide solo comprension de audio; no son alternativas desplegables localmente ni comparables en licencia. La variante original de OpenMOSS es la referencia directa, pero no se dispone de sus resultados en este banco.

## Limitaciones y advertencias

- El tempo y la tonalidad musical resultan poco fiables segun el autor.
- Las fuentes sonoras se identifican mal en ocasiones: por ejemplo, un crujido de puerta puede confundirse con un motor.
- Sin modo de razonamiento, las descripciones abiertas se vuelven largas y repetitivas, y se pierden unos 3 puntos en preguntas.
- La variante de 4 bits, aunque equivalente en preguntas, es claramente inferior en descripciones abiertas y puede entrar en bucles.
- No se documentan los idiomas soportados, lo que impide garantizar un rendimiento multilingue concreto.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo original.
- Licencia Apache-2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base y del informe tecnico original antes de un despliegue en produccion.
- El checkpoint esta atado al ecosistema MLX y Apple Silicon; no es portable a CUDA sin una conversion adicional.
- La cuantizacion de 8 bits puede introducir diferencias frente al modelo original en tareas linguisticas, aunque la ruta de audio se conserva en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmcgomes/MOSS-Audio-8B-Thinking-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Thinking
- Informe tecnico de MOSS-Audio: https://arxiv.org/abs/2606.01802
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
