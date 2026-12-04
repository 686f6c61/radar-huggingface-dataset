# laion/moss-audio-burst-caption-dual-gemini

## Resumen

MOSS-Audio Burst Caption Dual-Gemini es un adaptador LoRA de tipo PEFT publicado por LAION sobre el modelo base OpenMOSS-Team/MOSS-Audio-8B-Instruct, un modelo multimodal audio-texto de 8 mil millones de parametros. El adaptador esta especializado en una tarea muy concreta: describir vocalizaciones no verbales (suspiros, risitas, sollozos, jadeos, carraspeos, silbidos, gemidos, etc.) que aparecen en intervalos de tiempo especificos dentro de una grabacion de audio completa. El modelo recibe el audio integro y un intervalo numerico [inicio, fin] en segundos, sin transcripcion ni etiqueta de clase, y genera una descripcion textual del evento vocal.

La innovacion principal de esta release es el diseno "dual-prompt": un mismo adaptador puede producir descripciones concisas de 5 a 11 palabras o descripciones detalladas de aproximadamente 26 palabras, segun la instruccion del prompt. El adaptador original de LAION tendia a generar parrafos verbosos de 20 a 35 palabras que citaban el habla circundante; este refinamiento reduce la longitud media de 21,5 a 8,8 palabras en modo conciso, mantiene el 100% de las salidas dentro del rango de 5 a 11 palabras y elimina por completo las citas de palabras habladas (de 11 de 24 casos a 0 de 24).

El repositorio es autocontenido: incluye el adaptador dual por defecto en la raiz, el adaptador detallado original en adapters/original_detailed/, los pesos del modelo base fijados en una revision concreta en base_model/ para ejecucion offline, y cinco clips de validacion retenidos en examples/ para comparar ambos adaptadores. Esta pensado para investigadores y desarrolladores que necesiten anotacion automatica de prosodia y eventos vocales no verbales en corpus de habla multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MOSS-Audio-8B-Instruct (audio-text-to-text) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors sin cuantizar) |
| Idiomas soportados | en, de, fr, es |
| Licencia | cc-by-4.0 (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base incluido en base_model/ |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MOSS-Audio-8B-Instruct, un modelo audio-texto que procesa la grabacion completa junto con el intervalo temporal y genera la descripcion del burst vocal. El adaptador es un LoRA refinado con dos objetivos simultaneos: 1.000 parafrasis concisas balanceadas de 5 a 11 palabras que cubren las 73 clases finas de vocalizaciones, mas 250 clips de retencion de descripcion larga. El entrenamiento se realizo durante 2 epocas con una tasa de aprendizaje de 2,5e-5.

El objetivo del refinamiento es doble: por un lado, forzar la concision (media de 8,8 palabras, minimo 7, mediana 9, maximo 11) y eliminar las citas de habla; por otro, preservar la capacidad original de localizacion de intervalos y descripcion contextual, que se mantiene con una longitud media de 26,1 palabras en modo detallado (frente a 25,6 del adaptador original). El dataset de anotaciones es laion/whisper-gemini-voice-annotations. No se detalla la composicion completa del corpus de entrenamiento ni el numero total de tokens de audio.

## Capacidades

- Descripcion de vocalizaciones no verbales con marca temporal: suspiros, risitas, sollozos, jadeos, gruñidos, gemidos, silbidos, carraspeos y otras clases finas (73 en total).
- Generacion controlada por prompt en dos modos: conciso (5-11 palabras) y detallado (aproximadamente 26 palabras).
- Localizacion de intervalos temporales dentro de grabaciones completas sin transcripcion previa.
- Capacidad multilingue en ingles, aleman, frances y espanol.
- Anotacion de prosodia y eventos paralinguisticos en contexto conversacional.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Anotacion automatica de corpus de habla: el adaptador genera descripciones etiquetadas por intervalo temporal para bases de datos de prosodia y paralinguistica, reduciendo el trabajo manual de anotadores sobre las 73 clases de vocalizaciones.
- Analisis de interacciones en atencion al cliente: permite detectar y describir suspiros, risas nerviosas o carraspeos en grabaciones de llamadas para medir carga emocional o frustracion del usuario.
- Investigacion en emocion y paralinguistica: la salida detallada de aproximadamente 26 palabras aporta contexto acustico y conversacional util para estudios de prosodia afectiva.
- Generacion de subtitulos enriquecidos para accesibilidad: las descripciones concisas de 5 a 11 palabras se integran bien en pistas de subtitulado que indican eventos no verbales ademas del habla.
- Curacion de datasets de audio multilingue: el soporte de en, de, fr y es permite etiquetar corpus en cuatro idiomas con un unico adaptador y un formato de salida controlado.
- Moderacion y analisis de contenido en plataformas de audio: la descripcion de gemidos, jadeos u otras vocalizaciones permite clasificar y filtrar contenido de forma automatizada.
- Evaluacion comparativa de adaptadores: el repositorio incluye el adaptador original y cinco clips de validacion, lo que facilita reproducir la comparacion conciso frente a detallado en el mismo hardware.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una evaluacion interna sobre 24 bursts de validacion retenidos, no a benchmarks estandar:

| Metrica (24 bursts de validacion) | Adaptador original | Adaptador dual (por defecto) |
|---|---:|---:|
| Longitud media en modo conciso | 21,5 palabras | 8,8 palabras (min 7, mediana 9, max 11) |
| Dentro de 5-11 palabras en modo conciso | no disponible | 24/24 (100,0%) |
| Citas de palabras habladas en modo conciso | 11/24 (45,8%) | 0/24 (0,0%) |
| Longitud media en modo detallado (retencion) | 25,6 palabras | 26,1 palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo base es de 8B parametros, por lo que en fp16 requiere aproximadamente 16 GB solo para pesos, mas el coste del encoder de audio y el adaptador.
- GPU recomendadas: no especificadas; por tamano del modelo base, una A100 o H100 ofrecen margen comodo, y una RTX 4090 (24 GB) podria ser suficiente en fp16 si el encoder de audio no anade demasiada memoria.
- Cabe en GPU de consumo: probablemente en RTX 4090 y posiblemente en GPUs de 16 GB con cuantizacion, aunque no se documenta soporte de cuantizacion en esta release.
- Opciones de despliegue: el repositorio esta pensado para clonarse completo y ejecutarse offline con la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/moss-audio-burst-caption-dual-gemini | 8B (base) + LoRA | no disponible | Descripcion de vocalizaciones con marca temporal, modo conciso y detallado | cc-by-4.0 (adaptador), Apache-2.0 (base) | Hugging Face, repo autocontenido |
| laion/moss-audio-burst-caption-gemini | 8B (base) + LoRA | no disponible | Descripcion detallada de vocalizaciones (20-35 palabras) | no disponible | Hugging Face |
| laion/moss-audio-voice-caption-gemini | 8B (base) + LoRA | no disponible | Descripcion de voz completa | no disponible | Hugging Face |
| laion/humaneness-ears-base-medium | no disponible | no disponible | Deteccion de vocalizaciones | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para describir bursts vocales en intervalos temporales; no es un modelo de proposito general ni un asistente conversacional.
- La evaluacion publicada se limita a 24 clips de validacion, una muestra pequena que no garantiza el comportamiento en dominios acusticos distintos.
- Riesgo de alucinacion: el modelo puede describir eventos vocales que no estan presentes o atribuir emociones no evidenciadas en el audio.
- El modo conciso elimina las citas de habla por diseno; si se necesita contexto conversacional literal, hay que usar el modo detallado o el adaptador original.
- Cobertura limitada a cuatro idiomas (en, de, fr, es); el rendimiento en otros idiomas no esta documentado.
- La licencia cc-by-4.0 del adaptador exige atribucion; el modelo base es Apache-2.0, por lo que conviene revisar ambas condiciones antes de un uso comercial.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ruido, solapamiento de hablantes o audio de baja calidad.
- El repositorio pesa 18,8 GB al incluir los pesos del modelo base, lo que condiciona el almacenamiento y la distribucion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/laion/moss-audio-burst-caption-dual-gemini
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Adaptador original detallado: https://huggingface.co/laion/moss-audio-burst-caption-gemini
- Adaptador de descripcion de voz completa: https://huggingface.co/laion/moss-audio-voice-caption-gemini
- Detector de vocalizaciones recomendado: https://huggingface.co/laion/humaneness-ears-base-medium
- Dataset de anotaciones: https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations
