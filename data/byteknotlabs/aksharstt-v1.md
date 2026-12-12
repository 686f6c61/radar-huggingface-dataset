# byteknotlabs/AksharSTT-V1

## Resumen

AksharSTT v1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por byteknotlabs, diseñado específicamente para transcribir hindi, inglés y hinglish (código mixto hindi-inglés) en dispositivos con CPU convencional y teléfonos móviles. Se trata de un fine-tuning de Cactus-Compute/whistle, un modelo compacto de aproximadamente 55 millones de parámetros con arquitectura encoder-decoder de 8 capas cada uno y anchura 512, destilado a partir de Shruti (udgamlabs/Shruti) como profesor. El resultado se distribuye como un único archivo de 29,5 MB con pesos cuantizados a 4 bits, ejecutado por el motor needle de Cactus.

La relevancia del modelo reside en su orientación a inferencia totalmente offline y de bajo coste computacional: no requiere GPU ni servicios en la nube, lo que lo hace adecuado para aplicaciones en regiones con conectividad limitada o para escenarios donde la privacidad del audio es crítica. Cubre un nicho concreto, el code-switching hindi-inglés, que los modelos ASR multilingües genéricos suelen manejar con dificultad.

El modelo se publica bajo licencia Apache 2.0 y el autor mantiene versiones posteriores (AksharSTT v4 y AksharSTT Lite v4) con mejor rendimiento medio (WER de 20,78 y 20,4 respectivamente, frente a 22,28 de esta v1), por lo que esta versión debe considerarse un punto de partida histórico más que la recomendación actual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas encoder, 8 capas decoder, anchura 512) |
| Parámetros totales | ~55 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier longitud según la model card; clips de entrenamiento limitados a 30 s) |
| Tipos de cuantización | Pesos a 4 bits, activaciones a 8 bits (QAT); formato propietario .cact |
| Idiomas soportados | Hindi (hi), inglés (en), hinglish (code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo único .cact (29,5 MB), ejecutable con motor needle |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Cactus-Compute/whistle: un transformer encoder-decoder de 8 capas por bloque con anchura 512, unos 55 millones de parámetros en total. El tokenizador de Whistle se extendió con 714 piezas Devanagari y la etiqueta de idioma `hi` que Shruti había añadido previamente. El entrenamiento se realizó en tres etapas sobre una RTX 5080 durante aproximadamente 11,5 horas, empleando cuantización consciente (QAT) a 4 bits en pesos y 8 bits en activaciones en todas las etapas, y destilación desde Shruti con un peso de 0,5 frente a las etiquetas objetivo.

La primera etapa consistió en 56.000 actualizaciones con learning rate 8e-4 usando las transcripciones de Shruti como objetivo, sobre hasta 364 horas de audio. La segunda añadió 64.000 actualizaciones a 4e-4 sobre el corpus completo (524 horas efectivas de entrenamiento). La tercera etapa, de 2.400 actualizaciones a 1e-4, sustituyó las transcripciones de Shruti por las transcripciones verbatim propias de cada dataset (IndicVoices, Kathbath, Rural Women, FLEURS y LibriSpeech) convertidas al estilo de salida del modelo, mientras que MUCS y NPTEL mantuvieron las de Shruti; esta etapa redujo el WER medio de 22,45 a 22,28. Los datos de entrenamiento incluyen IndicVoices (83 h), Kathbath (135 h), Rural Women ASR v2 (80 h), FLEURS hindi (3 h), NPTEL inglés (53 h) y hindi (60 h), LibriSpeech train-clean-100 parcial (22 h), MUCS 2021 (92 h) y 2 horas de silencio y ruido generados. Se descartaron clips de más de 30 segundos y cualquier clip coincidente con los conjuntos de test.

## Capacidades

- Transcripción de voz a texto en hindi (escritura Devanagari), inglés (minúsculas latinas) e hinglish con code-switching.
- Salida en un único estilo normalizado: números como palabras, sin puntuación, sin dígitos ni otros alfabetos.
- Marcas de tiempo a nivel de palabra con probabilidad asociada mediante `word_timestamps=True`.
- Procesamiento de audio de cualquier duración (archivo WAV o muestras float mono a 16 kHz en [-1, 1]).
- Inferencia totalmente offline en CPU y dispositivos móviles.
- Detección de silencio y ruido: en 100 clips de prueba no emitió ninguna palabra.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de modo thinking, visión ni audio de salida.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el archivo de 29,5 MB y la ejecución en CPU permiten integrar dictado por voz en apps Android/iOS sin conexión ni coste de API, útil en zonas rurales de India con conectividad intermitente.
- Subtitulado de reuniones y clases en hinglish: el modelo maneja code-switching hindi-inglés, adecuado para tutoriales técnicos y grabaciones educativas donde los hablantes alternan idiomas, con marcas de tiempo por palabra para alinear subtítulos.
- Atención al cliente en centros de llamadas: transcripción de conversaciones telefónicas en hindi para análisis de calidad y búsqueda de texto, ejecutándose en servidores CPU sin GPU dedicada.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo real en dispositivos de bajo coste, con la ventaja de que el audio no abandona el dispositivo.
- Investigación lingüística y sociolingüística: análisis de corpus de habla espontánea en hindi e hinglish con anotación automática, gracias a la salida normalizada y a las marcas temporales.
- Despliegue en entornos con requisitos de privacidad: procesamiento de audio médico, legal o financiero en local, sin transmitir datos a servicios externos, cumpliendo con normativas de protección de datos.
- Prototipado rápido de pipelines ASR: el motor needle y la API de Python (`model.transcribe`) permiten integrar el modelo en pocas líneas de código para validar productos de voz antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados de WER en porcentaje sobre los conjuntos de test completos, comparados con Shruti 4-bit (profesor). Ambos evaluados con el arnés de akshar, normalizador `nfc-lower-punct2space-v1`, motor needle 3.3.3 y 5 haces por defecto.

| Conjunto de test | Clips | Tipo de audio | Shruti 4-bit | AksharSTT v1 |
|---|---|---|---|---|
| Monsoon, hindi | 753 | conversaciones telefónicas | 20,54 | 21,78 |
| FLEURS, hindi test | 418 | frases leídas | 20,21 | 19,37 |
| Lahaja | 6.152 | hindi con múltiples acentos | 26,29 | 26,49 |
| MUCS 2021, hindi-inglés | 3.136 | tutoriales técnicos, code-mixed | 35,26 | 34,41 |
| Svarah | 6.656 | inglés con acento indio | 22,45 | 24,68 |
| LibriSpeech test-clean | 2.620 | inglés leído | 5,95 | 6,92 |
| Media de los seis | | | 21,78 | 22,28 |

Monsoon se evalúa con OIWER (acepta cualquier grafía de las referencias, Devanagari o latina); el resto con WER estándar. El modelo supera a Shruti en FLEURS hindi y en MUCS hinglish, y queda por detrás en inglés con acento indio (Svarah) y en LibriSpeech.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 29,5 MB en disco con pesos a 4 bits y se ejecuta en CPU.
- GPU recomendadas: no aplica; el entrenamiento se realizó en una RTX 5080, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU consumer y en teléfonos móviles; no necesita VRAM dedicada.
- Opciones de despliegue: motor needle de Cactus (`cactus-needle==3.2.8`), con API Python `needle.Whistle`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que se ejecuta en CPU y teléfonos ordinarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER medio (6 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AksharSTT v1 | ~55 M | No disponible | 22,28 | Apache 2.0 | Hugging Face, archivo .cact |
| Shruti (profesor) | No disponible | No disponible | 21,78 | No disponible en la información | Hugging Face (udgamlabs/Shruti) |
| AksharSTT v4 | No disponible | No disponible | 20,78 | No disponible en la información | Hugging Face (byteknotlabs/AksharSTT-V4) |
| AksharSTT Lite v4 | No disponible | No disponible | 20,4 | No disponible en la información | Hugging Face, 20,4 MB |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de benchmarks de alternativas como Whisper o modelos ASR de ai4bharat en la información proporcionada.

## Limitaciones y advertencias

- Estilo de salida rígido: solo Devanagari para hindi, minúsculas latinas para inglés, números como palabras y sin puntuación; la puntuación, dígitos y otros alfabetos deben gestionarse en la aplicación.
- Las palabras inglesas prestadas pueden aparecer en cualquiera de los dos alfabetos, lo que complica la normalización posterior.
- Peor rendimiento en inglés con acento indio (WER 24,68 en Svarah) y en inglés leído (6,92 en LibriSpeech) frente a Shruti.
- Entrenado solo con clips de hasta 30 segundos; el comportamiento en audios muy largos no está documentado más allá de que la API acepta cualquier duración.
- No se han documentado sesgos específicos, pero el corpus de entrenamiento está sesgado hacia hindi y contextos indios (IndicVoices, Kathbath, Rural Women, NPTEL), lo que puede afectar a otros dialectos o variedades.
- Riesgo de alucinación no cuantificado; la model card solo indica que en 100 clips de silencio y ruido no generó palabras.
- El motor needle reporta telemetría por defecto; es necesario establecer `NEEDLE_TELEMETRY=0` y `DO_NOT_TRACK=1` para desactivarla.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias CC-BY-4.0 y CC-BY-SA-4.0 (MUCS), lo que puede imponer obligaciones de atribución o compartir-igual en productos derivados.
- Versión obsoleta: el autor recomienda migrar a AksharSTT v4 o Lite v4, con mejor WER en todos los conjuntos de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byteknotlabs/AksharSTT-V1
- Modelo base: https://huggingface.co/Cactus-Compute/whistle
- Profesor (Shruti): https://huggingface.co/udgamlabs/Shruti
- Versión posterior v4: https://huggingface.co/byteknotlabs/AksharSTT-V4
- Versión Lite v4: https://huggingface.co/byteknotlabs/AksharSTT-Lite-V4
- Repositorio de código, datos y evaluación: https://github.com/byteknotlabsai/akshar
- Dataset Monsoon: https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-hi-IN
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Lahaja: https://huggingface.co/datasets/ai4bharat/Lahaja
- Dataset MUCS 2021: https://www.openslr.org/104
- Dataset Svarah: https://huggingface.co/datasets/ai4bharat/Svarah
- Dataset LibriSpeech: https://www.openslr.org/12
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Dataset Rural Women ASR v2: https://huggingface.co/datasets/ai4bharat/Rural_Women_ASR_v2
- Dataset NPTEL: https://huggingface.co/datasets/ai4bharat/NPTEL
