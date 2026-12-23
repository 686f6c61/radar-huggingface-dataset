# Abdullahu5mani/FlowScribe-350M-GGUF

## Resumen

FlowScribe-350M-GGUF es un ajuste fino completo del modelo ibm-granite/granite-4.0-h-350m (arquitectura hibrida Mamba-2 y atencion) especializado en limpiar dictados: elimina muletillas, aplica autocorrecciones del hablante, anade puntuacion y formato, y conserva el resto tal cual se dijo. Lo publica Abdullahu5mani en formato GGUF para llama.cpp, con 340.332.224 parametros y licencia Apache 2.0.

Forma parte de Taurscribe, una aplicacion de transcripcion local, y resuelve el paso intermedio entre el reconocimiento de voz y el texto final: convertir transcripciones crudas en texto utilizable sin depender de una API en la nube. Su relevancia practica esta en la eficiencia: con cuantizacion Q8_0 (366 MB) procesa un dictado en unos 223 ms de mediana en un Apple M4 Mac mini con Metal, lo que permite ejecucion offline en hardware de consumo.

El modelo esta entrenado con 28.702 dictados sinteticos generados por un LLM y solo soporta ingles. No es un modelo conversacional generalista: su proposito es una tarea acotada de reescritura de texto controlada por etiquetas (motor de ASR, nivel de limpieza, aplicacion de destino y vocabulario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion (base: granite-4.0-h-350m) |
| Parametros totales | 340.332.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda de ibm-granite/granite-4.0-h-350m una arquitectura hibrida que combina capas Mamba-2 con capas de atencion, lo que reduce el coste de inferencia en secuencias cortas y medias frente a un transformer puro. Sobre esa base se realizo un ajuste fino completo (no LoRA) durante 2 epocas con 28.702 ejemplos, tasa de aprendizaje 3e-5 con decaimiento coseno y tamano de lote efectivo 16.

Los datos de entrenamiento son exclusivamente sinteticos: 28.702 dictados generados por un LLM junto con sus reescrituras limpias como objetivo. Cubren muletillas, autocorrecciones, numeros e importes, preguntas, listas y comandos de formato, respuestas de una a cinco palabras y palabras como "no" o "actually" usadas como contenido real. No se emplearon dictados reales en el entrenamiento; los 222 dictados reales del autor se reservaron solo para pruebas. No se menciona RLHF ni DPO.

La inferencia se controla mediante la plantilla de chat de Granite con un prompt de sistema fijo y etiquetas en el turno de usuario: `engine` (reconocedor que genero el texto: whisper, parakeet, granite, qwen3...), `level` (verbatim o clean), `app` (messages, email, notes, generic) y `vocab` (palabras a escribir exactamente como se indiquen). Se recomienda decodificacion codiciosa (temperatura 0) y un limite de unos `len(text) / 3 + 48` tokens de salida.

## Capacidades

- Reescritura de dictados: elimina muletillas y aplica autocorrecciones del hablante ("by Tuesday, actually no, Wednesday" pasa a "by Wednesday").
- Puntuacion y formato segun la aplicacion de destino (`messages`, `email`, `notes`, `generic`).
- Dos modos de limpieza: `verbatim` (solo puntuacion, conserva muletillas) y `clean` (elimina muletillas y aplica correcciones).
- Vocabulario forzado mediante la etiqueta `vocab` para nombres propios o terminos tecnicos.
- Contexto de frase previa mediante la etiqueta `<prev>`, lo que permite coherencia entre dictados consecutivos.
- Adaptacion al reconocedor de voz de origen mediante la etiqueta `engine`.
- Generacion de texto en ingles; no dispone de capacidades de vision, audio ni tool calling.

## Casos de uso

- Dictado en aplicaciones de mensajeria: con `app=messages`, el modelo convierte una transcripcion cruda de Whisper en un mensaje punteado y limpio, eliminando muletillas y aplicando correcciones, en unos 223 ms por dictado.
- Redaccion de correos por voz: con `app=email`, anade formato de parrafo y puntuacion adecuados para un correo, manteniendo el contenido literal salvo las autocorrecciones explicitas.
- Notas rapidas en movil o escritorio: con `app=notes`, genera listas y elementos cuando el hablante los dicta, util para capturar ideas sin teclear.
- Transcripcion de reuniones con terminologia especifica: la etiqueta `vocab=Zendesk; Taurscribe` fuerza la grafia exacta de nombres de producto o clientes que el ASR suele transcribir mal.
- Integracion en pipelines de transcripcion local: al ser GGUF y ejecutarse en llama.cpp, puede insertarse como paso posterior a cualquier ASR (whisper, parakeet, granite, qwen3) sin salida a red.
- Modo verbatim para actas o transcripciones legales: con `level=verbatim` se conserva cada palabra y solo se anade puntuacion, reduciendo el riesgo de perder contenido en dictados largos.
- Correccion de dictados con autocorrecciones: frases del tipo "el martes, perdon, el miercoles" se resuelven a la intencion final del hablante sin intervencion manual.
- Procesamiento por lotes de grabaciones: al ser un modelo de 340M y 366 MB en Q8_0, se pueden procesar cientos de dictados en CPU o en GPU de consumo con latencias subsegundo.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de prueba reservado de 339 dictados nunca usados en entrenamiento:

| Modelo | Fair match | Word error rate | Invented words |
|---|---:|---:|---:|
| Este modelo, Q8_0 | 57,5 % | 5,4 % | 2,7 % |
| Este modelo, F16 | 57,8 % | 5,3 % | 2,7 % |
| Claude Sonnet 5.5 (API) | 53,1 % | 13,3 % | 9,7 % |
| Claude Opus 5.5 (API) | 57,2 % | 6,9 % | 9,1 % |

El autor advierte que la referencia sigue su estilo interno, por lo que la comparacion favorece al modelo ajustado.

Rendimiento por cuantizacion (tiempo tipico en Apple M4 Mac mini con Metal):

| Cuantizacion | Tamano | Fair match | Palabras perdidas (dictados reales) | Tiempo tipico |
|---|---:|---:|---:|---:|
| F16 | 685 MB | 57,8 % | 12 | 287 ms |
| Q8_0 | 366 MB | 57,5 % | 13 | 223 ms |
| Q6_K | 284 MB | 55,8 % | 15 | 206 ms |
| Q5_K_M | 252 MB | 56,0 % | 16 | 198 ms |
| Q4_K_M | 223 MB | 54,6 % | 19 | 189 ms |

En 222 dictados reales del autor (solo prueba), el modelo omitio contenido relevante en 6 casos y nunca entro en bucles de repeticion.

## Requisitos de hardware

- VRAM estimada: entre 223 MB (Q4_K_M) y 685 MB (F16) solo para los pesos; con overhead de llama.cpp, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte Metal, CUDA o ROCm; el autor reporta 223 ms de mediana en un Apple M4 Mac mini con Metal.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada o integrada moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m flowscribe-350m-Q8_0.gguf --temp 0 -n 200 -f prompt.txt`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 223 ms de mediana (p50) y 276 ms de media en dictados reservados con Q8_0 en M4 Mac mini; las cuantizaciones menores ganan solo 30-40 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowScribe-350M-GGUF | 340M | no disponible | Limpieza de dictados (ingles) | Apache 2.0 | GGUF en Hugging Face |
| granite-4.0-h-350m (base) | 340M | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Claude Sonnet 5.5 (API) | no disponible | no disponible | Generacion de texto general | Propietaria | API |
| Claude Opus 5.5 (API) | no disponible | no disponible | Generacion de texto general | Propietaria | API |

Frente al modelo base, FlowScribe anade la tarea especifica de limpieza de dictados con etiquetas de control; frente a los modelos Claude comparados en la evaluacion del autor, obtiene mejor WER (5,4 % frente a 13,3 % y 6,9 %) y menos palabras inventadas (2,7 % frente a 9,7 % y 9,1 %), con la salvedad del sesgo de estilo de la referencia.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Procesa un dictado cada vez; los dictados largos deben dividirse en fragmentos de unos cientos de palabras.
- En modo `clean` puede recortar contenido en dictados largos y divagantes; para casos donde cada palabra importa, usar `verbatim`.
- Riesgo de numeros erroneos: el autor recomienda verificar las cifras contra la transcripcion; Taurscribe rechaza cualquier salida con un numero que el hablante no dijo.
- Entrenado solo con datos sinteticos, sin dictados reales, lo que puede introducir sesgos de estilo hacia las reescrituras generadas por el LLM de entrenamiento.
- La evaluacion compara contra referencias del propio autor, lo que favorece al modelo en las metricas de fair match.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Abdullahu5mani/FlowScribe-350M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Repositorio Taurscribe: https://github.com/Abdullahu5mani/Taurscribe
