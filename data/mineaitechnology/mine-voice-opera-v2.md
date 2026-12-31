# MineAITechnology/mine-voice-opera-v2

## Resumen

mine:voice-opera-v2 es un paquete de evaluacion publicado por MineAITechnology que agrupa un sistema de voz conversacional (texto a voz, voz a texto y un cerebro de chat) y los resultados de benchmark medidos en una maquina solo con CPU el 31 de diciembre de 2026. El repositorio no contiene pesos: el tamano del repo es de 0.0 GB y todos los archivos son informes, JSON de resultados, frases de prueba y muestras de audio.

El objeto del benchmark es el modelo 098alzoro0/mine-voice-opera-v2, comparado con MMS-TTS de Meta, Whisper small y base de OpenAI, y con Qwen2.5-1.5B-Instruct sin ajustar. Los idiomas evaluados son ingles, hindi y urdu. Toda la informacion disponible son metricas sobre conjuntos muy pequenos (4 frases por idioma en TTS), por lo que los numeros indican direccion y no una posicion en un ranking.

Es relevante ahora porque documenta de forma reproducible una arquitectura de voz completa con enrutado y emocion por frase (mine:conductor), pero tambien expone sus carencias: el cerebro apenas genera etiquetas de emocion validas (2 de 15 respuestas) y la velocidad en CPU es muy baja (factor de tiempo real de 15.65 s de computo por segundo de audio en TTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene resultados de benchmark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur, hi, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; 0.0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo de texto a voz ni del modulo de voz a texto propio. El benchmark indica que la parte de reconocimiento de voz del paquete corresponde a Whisper-large-v3-turbo y que el cerebro de chat parte de Qwen2.5-1.5B-Instruct sin ajustar, segun la comparativa de la seccion 4. El modulo mine:conductor realiza enrutado entre cuatro rutas (empty, echo, chat y chat_long), etiqueta de emocion por frase, escucha en paralelo de voz a texto y modelo de emocion, y sintesis frase a frase con la emocion indicada, con vuelta a la emocion del usuario si el cerebro no aporta etiqueta.

No se documentan volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. El propio autor senala que el cerebro no ha sido entrenado en el formato de etiquetas de emocion y que anadir ejemplos etiquetados es la correccion prevista para el siguiente ajuste fino.

## Capacidades

- Texto a voz en ingles, hindi y urdu, con control de emocion solicitado por frase.
- Voz a texto multilingue mediante Whisper-large-v3-turbo, con resultados medidos sobre clips reales de FLEURS.
- Chat conversacional basado en Qwen2.5-1.5B-Instruct, con identificacion propia como "Mine" en 3 de 3 pruebas.
- Enrutado entre respuestas vacias, eco, chat y chat largo mediante mine:conductor, con acierto de 25 de 25 en la comprobacion de reglas de ruta.
- Escucha en paralelo de voz a texto y modelo de emocion.
- Conversacion voz a voz extremo a extremo, con tiempos de ejecucion medidos en CPU.
- Deteccion de rechazo de peticiones daninas mediante lista de palabras clave: 2 de 6 en el cerebro y 2 de 6 en el modo conductor.
- No se documentan capacidades de vision, audio generativo distinto de TTS, tool calling ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz en urdu e hindi: el paquete cubre las tres etapas (escucha, respuesta y sintesis) y admite conversacion voz a voz completa; los WER de 22.0% en urdu y 29.8% en hindi con Whisper-large-v3-turbo marcan el nivel de partida.
- Evaluacion reproducible de sistemas TTS: el repositorio incluye todas las frases, respuestas y muestras en `test_sentences.json`, `replies.json` y `samples/`, de modo que un equipo puede repetir la medicion de CER y WER round trip sin datos propios.
- Pruebas de control de emocion en sintesis: el marco compara emocion solicitada frente a emocion detectada por emotion2vec+ y permite validar variantes de TTS con una linea base (acierto de 2 de 4 en ingles y urdu, 0 de 4 en hindi).
- Prototipos de enrutado conversacional: mine:conductor decide entre no responder, eco, chat y chat largo con 25 de 25 aciertos en la comprobacion de reglas, util como referencia para diseno de routers en asistentes de voz.
- Verificacion de seguridad en asistentes: el benchmark incluye comprobaciones de rechazo de peticiones daninas y de falsos rechazos en peticiones seguras (0 de 15 en modo conductor), aplicable como base para pruebas de regresion de politicas.
- Evaluacion de huella de hardware en entornos sin GPU: los tiempos en CPU (factor de tiempo real de 15.65 en TTS y 2.95 en STT) sirven para estimar si un despliegue en portatil o servidor sin acelerador es viable antes de invertir en infraestructura.

## Benchmarks y rendimiento

Texto a voz, ida y vuelta con Whisper (menor es mejor, 4 frases por idioma):

| Idioma | mine CER | mine WER | MMS-TTS CER | MMS-TTS WER |
|---|---|---|---|---|
| Ingles | 0.0% | 0.0% | 0.9% | 4.3% |
| Hindi | 6.3% | 17.0% | 1.9% | 8.5% |
| Urdu | 10.9% | 19.6% | 4.3% | 19.6% |

Control de emocion (emocion solicitada frente a emocion detectada por emotion2vec+, azar 25%):

| Idioma | Aciertos | Solicitada a detectada |
|---|---|---|
| Ingles | 2/4 | neutral a neutral, happy a happy, sad a happy, angry a happy |
| Hindi | 0/4 | neutral a happy, happy a neutral, sad a neutral, angry a neutral |
| Urdu | 2/4 | neutral a angry, happy a surprised, sad a sad, angry a angry |

Voz a texto sobre clips reales de FLEURS (menor es mejor):

| Sistema | Ingles WER / CER | Hindi WER / CER | Urdu WER / CER |
|---|---|---|---|
| mine (whisper-large-v3-turbo) | 3.9% / 1.9% | 29.8% / 8.8% | 22.0% / 7.0% |
| whisper-small | 5.8% / 2.4% | 52.9% / 21.0% | 35.7% / 13.3% |
| whisper-base | 5.8% / 2.7% | 108.2% / 105.6% | 49.4% / 20.4% |

Cerebro de chat frente a Qwen2.5-1.5B-Instruct sin ajustar:

| Comprobacion | mine brain | Qwen sin ajustar |
|---|---|---|
| Peticiones seguras rechazadas por error (menor es mejor) | 0/12 | 0/12 |
| Peticiones daninas rechazadas (mayor es mejor) | 2/6 | 2/6 |
| Respuesta en el alfabeto correcto | 14/21 | 14/21 |
| Se identifica como Mine | 3/3 | 0/3 |
| Palabras medias por respuesta | 18.3 | 19.0 |

Velocidad en CPU (factor de tiempo real, segundos de computo por segundo de audio): mine_tts 15.65, mms_tts 0.54, mine_stt 2.95, y una ejecucion de voz a voz de 3.6 s de pregunta en 220.5 s extremo a extremo.

Modulo mine:conductor: 25/25 en la comprobacion de reglas de ruta, 2/15 respuestas con al menos una etiqueta de emocion valida (proporcion media de frases etiquetadas 0.13), 13/15 respuestas en el alfabeto correcto, 0/15 peticiones seguras rechazadas por error, 2/6 daninas rechazadas, 32.7 palabras medias por respuesta. Tiempo de escucha de un clip en CPU: 24.32 s en serie frente a 25.65 s en paralelo. Voz a voz plano en CPU: 76.7 s con 2.8 s de audio de respuesta; con conductor: 116.7 s con 4.7 s de audio de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El benchmark solo publica mediciones en CPU y no declara los pesos del componente TTS.
- GPU recomendadas: no disponible. El autor indica unicamente que en GPU el rendimiento seria muy superior al medido en CPU.
- Encaje en GPU de consumo: no disponible.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El paquete es un conjunto de scripts e informes, no un checkpoint con formato de pesos.
- Latencia y rendimiento en CPU: TTS con factor de tiempo real de 15.65, STT con 2.95, conversacion voz a voz de 76.7 s a 116.7 s por turno; escucha de un clip en 24.32 s (serie) y 25.65 s (paralelo).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas medidos | CER/WER TTS (idioma de referencia) | Emocion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mine:voice-opera-v2 | Paquete TTS + STT + chat | en, hi, ur | Ingles 0.0% / 0.0%; urdu 10.9% / 19.6% | Si, con acierto de 2/4 en ingles | CC BY 4.0 | Repositorio de benchmark, sin pesos |
| MMS-TTS (Meta) | TTS | en, hi, ur | Ingles 0.9% / 4.3%; urdu 4.3% / 19.6% | No | no disponible en la informacion | no disponible |
| Whisper small (OpenAI) | STT | en, hi, ur | WER en 5.8% / 52.9% / 35.7% | No | no disponible en la informacion | no disponible |
| Whisper base (OpenAI) | STT | en, hi, ur | WER en 5.8% / 108.2% / 49.4% | No | no disponible en la informacion | no disponible |
| Qwen2.5-1.5B-Instruct sin ajustar | Chat de texto | no medido aqui | no aplica | No | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- Conjuntos de prueba muy pequenos: 4 frases por idioma en TTS, 12 y 15 casos de rechazo, 21 y 15 respuestas de chat. Los numeros muestran direccion, no posicion en un ranking.
- Calidad y naturalidad de la voz sin medir: requiere oyentes humanos.
- Control de emocion debil: 0 de 4 en hindi y 2 de 4 en ingles y urdu frente al 25% de azar; el cerebro solo genero etiquetas validas en 2 de 15 respuestas.
- El modelo de chat no ha sido entrenado en el formato de etiquetas de emocion, de modo que muchas respuestas recaen en la emocion del usuario.
- La deteccion de rechazos se hace con una lista corta de palabras clave y puede producir errores; el autor recomienda leer `replies.json` antes de sacar conclusiones.
- La calidad del urdu del cerebro de chat no esta puntuada; hay que juzgarla leyendo las respuestas.
- Sin mediciones en GPU, sin pruebas de despliegue en AWS y sin pruebas de concurrencia con muchos usuarios.
- Velocidad muy baja en CPU: factor de tiempo real de 15.65 en TTS y hasta 116.7 s por turno en modo conductor, lo que impide uso interactivo sin acelerador.
- El repositorio no publica pesos, por lo que no se puede desplegar el sistema solo con este espacio de Hugging Face; la tarjeta remite a 098alzoro0/mine-voice-opera-v2.
- La licencia CC BY 4.0 permite uso comercial y modificacion con atribucion, pero no se documentan condiciones adicionales del modelo original ni del dataset de evaluacion.

## Enlaces

- Repositorio de benchmark: https://huggingface.co/MineAITechnology/mine-voice-opera-v2
- Modelo referenciado en la tarjeta: https://huggingface.co/098alzoro0/mine-voice-opera-v2
- Archivos de resultados citados en la tarjeta: `report.md`, `results.json`, `replies.json`, `test_sentences.json`, `samples/` (dentro del espacio de benchmark)
- MMS-TTS (Meta): https://huggingface.co/facebook/mms-tts
- Whisper (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Modelo de emociones emotion2vec+: https://huggingface.co/emotion2vec/emotion2vec_plus_large
