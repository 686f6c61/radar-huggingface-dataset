# laion/moss-audio-director-caption-dual-gemini

## Resumen

MOSS-Audio-8B Director Caption Dual es un adaptador LoRA publicado por LAION sobre el modelo de audio multimodal OpenMOSS-Team/MOSS-Audio-8B-Instruct. Su funcion no es transcribir ni describir el audio en tercera persona, sino generar instrucciones de direccion actoral: indicaciones sobre timbre, tono, ritmo, arco emocional, respiraciones, pausas y recursos no verbales que permitan a un actor reproducir la interpretacion audible. El adaptador se activa mediante prompt y ofrece dos modos: uno conciso de 8 a 12 palabras y otro detallado de aproximadamente 100 palabras con guion cronologico y dialogo en el idioma original.

El modelo parte del adaptador previo laion/moss-audio-voice-caption-gemini y se refina durante 3 epocas sobre 1.000 subtitulos de direccion concisos balanceados en los 41 estratos emocionales de EmoNet, mas 250 subtitulos de direccion completos generados con Gemini. El resultado medido en 30 clips de validacion retenidos reduce la longitud media de 34,0 palabras (prosa descriptiva del adaptador base) a 9,2 palabras en modo conciso, con el 100 % de las salidas dentro del rango de 6 a 12 palabras y sin citas de palabras habladas.

Es relevante para flujos de doblaje, sintesis de voz expresiva y anotacion de corpus de habla, donde se necesita una representacion accionable de la interpretacion vocal en lugar de una mera descripcion. El repositorio incluye el adaptador base para comparacion, el modelo MOSS-Audio-8B-Instruct fijado en una revision concreta y cinco clips de validacion CC-BY-4.0 en ingles y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MOSS-Audio-8B-Instruct, modelo multimodal audio-texto |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, de, fr, es, ja, ru |
| Licencia | cc-by-4.0 (modelo base Apache-2.0) |
| Formato de pesos | safetensors (PEFT/LoRA); el modelo base incluido en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre MOSS-Audio-8B-Instruct, un modelo audio-texto que recibe la grabacion completa y un prompt de tarea en ingles, sin transcripcion, etiqueta emocional ni marcas de tiempo. El entrenamiento parte de los pesos del adaptador laion/moss-audio-voice-caption-gemini y se refina durante 3 epocas con 1.000 subtitulos de direccion concisos balanceados en los 41 estratos emocionales de EmoNet y 250 subtitulos de direccion completos y disjuntos generados con Gemini. El mejor checkpoint reportado es checkpoint-158, con una perdida de validacion de 1,8741.

La innovacion principal es el control por prompt de dos formatos de salida sobre un mismo adaptador: el modo conciso produce una direccion de 8 a 12 palabras sin citar el texto hablado, mientras que el modo detallado genera un guion actoral cronologico de unas 100 palabras con dialogo en el idioma original. Los datos de anotacion provienen del dataset laion/whisper-gemini-voice-annotations. No se detalla la composicion completa del dataset ni el volumen total de tokens de audio empleado.

## Capacidades

- Generacion de subtitulos de direccion actoral a partir de audio completo, en modo conciso (8 a 12 palabras) y detallado (unas 100 palabras).
- Captura de timbre vocal, tono, ritmo, arco emocional, respiraciones, pausas y recursos no verbales como suspiros, risas y quiebres de voz.
- Produccion de guiones actorales cronologicos con dialogo en el idioma original en modo detallado.
- Cobertura equilibrada de las 41 emociones de EmoNet en el corpus de entrenamiento.
- Capacidades multilingues declaradas para ingles, aleman, frances, espanol, japones y ruso.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Doblaje y localizacion: el adaptador genera una direccion actoral concisa que el director puede entregar al actor de doblaje para reproducir el tono, el ritmo y las pausas de la interpretacion original, sin necesidad de escuchar la referencia completa.
- Sintesis de voz expresiva: el modo detallado produce un guion cronologico con marcas de respiracion, pausas y cambios de tono que puede alimentar un sistema TTS para replicar la interpretacion.
- Anotacion de corpus de habla: permite etiquetar grandes colecciones de audio con instrucciones de direccion en lugar de descripciones pasivas, facilitando el entrenamiento de modelos de voz expresiva.
- Audiolibros y narracion: el modo conciso ofrece indicaciones breves por fragmento que un narrador o un motor TTS puede aplicar de forma consistente.
- Videojuegos y personajes: la direccion actoral generada sirve para definir la interpretacion de voces de personajes a partir de grabaciones de referencia.
- Analisis de interpretacion emocional: la cobertura de los 41 estratos de EmoNet permite clasificar y describir la carga emocional de una grabacion con vocabulario de direccion.
- Control de calidad de doblaje: comparar la direccion generada para la version original y la doblada ayuda a detectar desviaciones de tono o ritmo.

## Benchmarks y rendimiento

| Metrica (clips de validacion retenidos) | Adaptador base (adapters/init_voice_caption) | Adaptador director dual (raiz) |
|---|---:|---:|
| Longitud media en modo conciso (n = 30) | 34,0 palabras (prosa en tercera persona) | 9,2 palabras (min 8, mediana 9, max 12) |
| Dentro de 6 a 12 palabras en modo conciso | No disponible | 30 / 30 (100,0 %) |
| Citas de palabras habladas en modo conciso | No disponible | 0 / 30 (0,0 %) |
| Longitud media en modo detallado (n = 12) | 104,2 palabras (prosa descriptiva) | 100,6 palabras (guion completo con dialogo) |
| Mejor perdida de validacion | No disponible | 1,8741 (checkpoint-158) |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 8B parametros, la inferencia en precision completa requiere del orden de 16 a 20 GB, y en cuantizacion de 8 bits aproximadamente 8 a 10 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar A100, H100 o RTX 4090, pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente en RTX 4090 y tarjetas con 16 GB o mas en cuantizacion, sin confirmacion oficial.
- Opciones de despliegue: el repositorio esta pensado para ejecutarse completamente offline con la libreria PEFT y el modelo base incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/moss-audio-director-caption-dual-gemini | Adaptador sobre 8B | No disponible | Subtitulos de direccion actoral (conciso y detallado) | cc-by-4.0 | Hugging Face |
| laion/moss-audio-voice-caption-gemini | Adaptador sobre 8B | No disponible | Subtitulos de voz descriptivos en tercera persona | No disponible | Hugging Face |
| laion/moss-audio-burst-caption-dual-gemini | Adaptador sobre 8B | No disponible | Subtitulos de vocalizaciones no verbales | No disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Audio-8B-Instruct | 8B | No disponible | Audio-texto instructivo general | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador esta especializado en subtitulos de direccion actoral; no es un modelo de proposito general ni un transcriptor.
- El prompt de tarea se proporciona en ingles; el soporte multilingue se refiere a los idiomas del audio y del dialogo generado, no necesariamente a prompts en otros idiomas.
- La evaluacion se limita a 30 clips de validacion retenidos en ingles y aleman; no hay evidencia publicada para frances, espanol, japones o ruso.
- Riesgo de alucinacion en la descripcion de emociones, acentos o recursos no verbales que no esten presentes en el audio.
- El modo conciso fuerza el rango de 6 a 12 palabras, lo que puede perder matices en interpretaciones complejas.
- La licencia cc-by-4.0 del adaptador exige atribucion; el modelo base es Apache-2.0, por lo que conviene revisar ambas condiciones para uso comercial.
- El repositorio ocupa 18,8 GB e incluye el modelo base completo, lo que condiciona el almacenamiento y la descarga.
- No se documentan sesgos especificos ni tasas de error por idioma o emocion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/moss-audio-director-caption-dual-gemini
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Adaptador previo de subtitulos de voz: https://huggingface.co/laion/moss-audio-voice-caption-gemini
- Adaptador de vocalizaciones no verbales: https://huggingface.co/laion/moss-audio-burst-caption-dual-gemini
- Detector de vocalizaciones recomendado: https://huggingface.co/laion/humaneness-ears-base-medium
- Dataset de anotaciones de voz: https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations
