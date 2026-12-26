# mlx-community/ZONOS3-Small-nvfp4

## Resumen

ZONOS3-Small-nvfp4 es la portación para Apple Silicon (formato MLX) del modelo de audio multimodal ZONOS3-Small de Zyphra, distribuida por la comunidad mlx-community. Se trata de un modelo de mezcla de expertos (MoE) de 61.000 millones de parámetros totales con 3.900 millones activos que unifica síntesis de voz, clonación de voz, reconocimiento automático del habla, traducción de voz, conversación sobre audio y generación de efectos sonoros en un único modelo.

La relevancia de esta versión concreta reside en su cuantización: emplea los valores de los expertos ya calibrados en 4 bits NVFP4 por Zyphra, sin recuantizarlos, mientras que las capas densas permanecen en bfloat16. Esto permite ejecutar un modelo de 61B en un Mac con 64 GB de memoria unificada, algo imposible con los pesos en precisión completa.

El repositorio tiene 40,4 GB y la inferencia pico ronda los 41 GB, por lo que está orientado a estaciones de trabajo Apple con memoria unificada amplia (M4 Pro de 64 GB o superior), no a portátiles de gama base. La licencia es Apache 2.0 y la portación se publicó el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal de audio; capas densas en bfloat16 y expertos en 4 bits NVFP4 |
| Parametros totales | 61.000 millones (metadatos del Hub: 13.435.233.216 elementos en pesos) |
| Parametros activos | 3.900 millones |
| Longitud de contexto | No disponible (la transcripción en una sola llamada está limitada a 300 s según la model card) |
| Tipos de cuantizacion | NVFP4 calibrado para expertos, bfloat16 para densas (versión nvfp4) |
| Idiomas soportados | Multilingüe (sin lista detallada en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Zyphra/ZONOS3-Small es una arquitectura de mezcla de expertos (MoE) con 61B parámetros totales y 3,9B activos, diseñada como modelo de audio unificado: genera voz, clona voces, transcribe, traduce voz, mantiene conversaciones sobre contenido de audio y sintetiza efectos sonoros. La portación de mlx-community conserva exactamente los valores de expertos calibrados en NVFP4 publicados por Zyphra, sin recuantizar, y mantiene las capas densas en bfloat16. Se convirtió desde la revisión `80f532a0f8dbc597f04b5858cacd275b03902b6f` del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card tampoco describe innovaciones técnicas concretas de la arquitectura más allá de la propia naturaleza MoE y la cuantización calibrada NVFP4. La validación frente al código de referencia de Zyphra muestra diferencias máximas de logits de 0,0006 con las densas en float32, y con los pesos tal como se distribuyen (bfloat16) la opción top coincide en el 95,6 % de las predicciones de audio y el 100 % de las de texto.

## Capacidades

- Síntesis de voz (text-to-speech) con marcado de expresiones como `[laughs]` y pausas mediante `[pause:1.5]`.
- Clonación de voz a partir de audio de referencia de 1 a 240 segundos.
- Diálogo con múltiples hablantes: lista de clips como referencia y etiquetas `[speaker:1]` / `[speaker:2]`.
- Descripción de la voz mediante el parámetro `instruct`.
- Reconocimiento automático del habla (transcripción) hasta 300 segundos en una llamada.
- Traducción de voz entre idiomas (ejemplo documentado: de español a inglés).
- Conversación multimodal sobre audio: preguntas en lenguaje natural sobre un fichero de audio.
- Generación de efectos sonoros y ambientes (ejemplo: lluvia sobre techo de hojalata, hasta 10 segundos).
- Soporte multilingüe (síntesis y transcripción; lista completa no disponible).
- No consta soporte de tool calling, function calling ni uso como agente textual genérico.

## Casos de uso

- Doblaje y localización de contenido: clonar la voz original y traducir la locución, manteniendo timbre y estilo del hablante.
- Audiolibros y narración con múltiples personajes: usar referencias de varios hablantes y las etiquetas de speaker para separar turnos.
- Accesibilidad y síntesis de voz personalizada: clonar una voz propia previamente grabada (con permiso) para leer documentos largos en un Mac local.
- Transcripción de reuniones o entrevistas: transcribir audios de até 300 segundos por llamada y usar el chat sobre audio para resumir el contenido.
- Diseño sonoro y prototipado de videojuegos o podcast: generar efectos ambientales bajo demanda con `generate_sound` sin depender de librerías de samples.
- Asistentes de voz en local para privacidad: todo el flujo (STT, TTS, chat sobre audio) ocurre en el Mac sin enviar audio a servidores externos.
- Investigación en modelos de audio: base de referencia para evaluar cuantización NVFP4 frente a bfloat16 en tareas de clonación y transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales (WER, similitud de hablante, MMLU u otros) en la información disponible. La model card indica explícitamente que no se ejecutó ningún benchmark.

No obstante, la model card incluye medidas empíricas de la portación en un M4 Pro con 64 GB:

| Medida | Resultado |
|---|---|
| Coincidencia con el código de referencia (float32) | Diferencia máxima de logits de 0,0006 |
| Coincidencia top-1 en bfloat16 | 95,6 % en predicciones de audio, 100 % en predicciones de texto |
| Velocidad de síntesis | 0,75–0,85 s por segundo de audio en régimen; 1,1–2,6 s en la primera ejecución, nueva voz clonada o diálogo |
| Audio largo sintetizado | Párrafo de 61 s correcto |
| Transcripción | 239 s transcritos en 77 s (98 % de coincidencia de palabras) |
| Referencia de voz larga | 239 s leídos en 54 s |
| Memoria pico | ~41 GB; 44 GB con entradas de 239 s |
| Verificación de voz | Seis clips (inglés, alemán, voz clonada, voz descrita, diálogo de dos hablantes) transcritos correctamente por Whisper large-v3-turbo |

## Requisitos de hardware

- VRAM/memoria unificada estimada en inferencia: ~41 GB pico (44 GB con entradas largas de 239 s).
- Hardware probado: Apple M4 Pro con 64 GB de memoria unificada.
- Compatibilidad: exclusivamente Apple Silicon con soporte MLX; no se ejecuta en GPU NVIDIA ni en CPU convencional.
- En Mac de 64 GB conviene cerrar otras aplicaciones grandes durante la inferencia.
- No cabe en Mac de 16 o 24 GB; en 32 GB no hay información de viabilidad.
- Despliegue: librería `mlx-audio`, instalada desde la rama `zonos3-small` del repositorio de cguldogan (no disponible aún en una release estable).
- Latencia y throughput: 0,75–0,85 s de cómputo por segundo de audio en régimen; transcripción de 239 s en 77 s.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables a este formato MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-nvfp4 (esta portación) | 61B totales / 3,9B activos | Transcripción hasta 300 s por llamada | TTS, clonación, STT, traducción, chat sobre audio, SFX | Apache 2.0 | Hugging Face, MLX (Apple Silicon) |
| Zyphra/ZONOS3-Small (original) | 61B totales / 3,9B activos | No disponible | Las mismas | Apache 2.0 | Hugging Face, referencia Zyphra |
| Alternativas de TTS locales (p. ej. Whisper combinado con un TTS) | Variable | Variable | Solo STT o solo TTS | Variable | Requiere pipeline compuesto |

No se dispone de datos comparativos de rendimiento con otros modelos de audio de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en transcripción y en chat sobre audio: no se han medido tasas de error (WER) ni de alucinación.
- La cuantización NVFP4 de expertos en bfloat16 produce un 4,4 % de discrepancias en la predicción top-1 de audio frente a los pesos en float32; para usos sensibles conviene validar la calidad.
- Límite duro de 300 segundos por llamada de transcripción.
- No incluye el normalizador de texto de Zyphra: los números pueden leerse de forma incorrecta si no se escriben como palabras manualmente.
- No soporta streaming de texto dentro de un enunciado ni continuación de audio ya existente.
- Entradas más largas que las probadas (239 s) no han sido validadas.
- La instalación debe hacerse desde una rama de git, no desde una release estable de mlx-audio: riesgo de cambios de API.
- Exclusivo para Apple Silicon: no hay ruta documentada para GPUs NVIDIA, Windows/Linux o servidores.
- La clonación de voz exige permiso explícito del hablante: riesgo legal y ético si se usa para suplantación.
- El idioma y la calidad de síntesis varían; solo se verificaron inglés y alemán con Whisper.
- Requiere ~41 GB de memoria unificada; no es apto para portátiles estándar.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/ZONOS3-Small-nvfp4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio mlx-audio (rama zonos3-small): https://github.com/cguldogan/mlx-audio/tree/zonos3-small
