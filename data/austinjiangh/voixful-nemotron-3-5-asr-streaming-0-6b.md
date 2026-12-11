# AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b

## Resumen

Voixful-nemotron-3.5-asr-streaming-0.6b es una conversión del modelo de reconocimiento automático del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA al formato Core AI (`.aimodel`) de Apple, realizada por el desarrollador independiente AustinJiangH. El modelo original es un RNN-T cache-aware de tipo streaming, con 0,6 mil millones de parámetros y un prompt de identificación de idioma que cubre 40 locales, lo que permite transcribir audio en tiempo real con detección o selección manual del idioma. La conversión está pensada para el motor Voixful y la aplicación de dictado PrivoVoice, ambos orientados a inferencia en dispositivo (on-device) en hardware Apple.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un ASR multilingüe de calidad en un Mac con GPU integrada, sin depender de la nube ni de servicios externos. El build v2 corrige el contrato de chunks cache-aware de NeMo, aplica cuantización int8 selectiva y fusiona operaciones del encoder, logrando una velocidad entre un 80 % y un 89 % superior a una implementación MLX de referencia y una precisión en inglés casi idéntica a la del modelo original en fp32 (80 errores de palabra frente a 80 sobre 572 palabras de referencia en FLEURS en_us).

El modelo base es de NVIDIA, con licencia OpenMDW-1.1, y esta conversión mantiene esa licencia. El repositorio ocupa 2,2 GB y el artefacto descargable pesa 975 MB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no es un modelo de lenguaje general, sino un sistema ASR especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T cache-aware de tipo streaming (encoder Transformer + red de predicción + joint), convertido a Core AI (`.aimodel`) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por chunks; tiers de 320, 1120 ms y batch de 4, 12 o 24 chunks) |
| Tipos de cuantizacion | int8 con una escala por cada 32 canales de entrada en Linears feed-forward y convolucionales; Linears de atención en fp16; activaciones en fp16 |
| Idiomas soportados | 40 locales: en, es, fr, it, pt, nl, de, tr, ru, ar, hi, ja, ko, vi, uk, pl, sv, cs, nb, da, bg, fi, hr, sk, zh, hu, ro, et (entre otros) |
| Licencia | OpenMDW-1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | Core AI `.aimodel` (directorio con `main.mlirb`, `main.hash`, `metadata.json`, `nemotron.json`, `mel.json`/`mel.bin`, `transducer.json`/`transducer.bin`, `pieces.txt`) |

## Arquitectura y entrenamiento

El modelo base es un RNN-T (Recurrent Neural Network Transducer) con encoder cache-aware de tipo streaming, desarrollado por NVIDIA. La arquitectura combina un encoder que procesa ventanas de audio solapadas mediante caché de estados, una red de predicción que modela la secuencia de tokens de texto y una red conjunta (joint) que combina ambas para producir la distribución sobre el vocabulario. El prompt de identificación de idioma es un vector de 128 dimensiones que se inyecta en cada función del encoder, lo que permite seleccionar el idioma de forma explícita o dejar que el modelo lo detecte automáticamente entre los 40 locales soportados.

La conversión a Core AI introduce varias optimizaciones técnicas destacables. En primer lugar, se implementa el contrato de chunks cache-aware de NeMo: cada chunk posterior al primero comienza con los últimos 9 frames mel del chunk anterior y descarta los 2 frames que producen, mientras que el primer chunk usa funciones propias (`encode_first_*`). En segundo lugar, el encoder fusiona las proyecciones q/k/v sobre [cache | chunk], usa atención de producto escalar compuesta con término de posición relativa y máscara limitada por chunk como máscara aditiva, precalcula la proyección de posición y convierte las convoluciones pointwise en Linears. En tercer lugar, se incluyen dentro del artefacto el log-mel de NeMo (`mel.json`/`mel.bin`) y un decoder RNN-T en CPU (`transducer.json`/`transducer.bin`) que evalúa el joint por bloques de 16 frames sobre rachas de blank. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla y no se ha proporcionado la del modelo original.

## Capacidades

- Transcripción de voz a texto en tiempo real (streaming) con latencia de chunk de 320 ms o 1120 ms según el tier.
- Reconocimiento multilingüe en 40 locales, con selección manual del idioma o detección automática mediante prompt de language-ID de 128 dimensiones.
- Procesamiento por lotes de audio: una llamada puede codificar 4, 12 o 24 chunks (funciones `encode_457`, `encode_1353`, `encode_2697`), lo que permite transcribir clips de hasta 25,7 s con un primer chunk más un despacho.
- Decodificación RNN-T en CPU con joint evaluado por bloques de 16 frames, lo que reduce el coste computacional en rachas de blank.
- Ejecución on-device en hardware Apple mediante Core AI, sin necesidad de conexión a la nube.
- Integración con el motor Voixful (versión superior a 0.6.0, rama `speed-vs-mlx`) y con la aplicación de dictado PrivoVoice.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio macOS: el modelo se integra en PrivoVoice para transcribir en tiempo real lo que el usuario dicta, con latencia de chunk de 11 ms en el tier de 320 ms y sin enviar audio a servidores externos, lo que preserva la privacidad.
- Subtitulado automático de reuniones y videollamadas: gracias al modo streaming y a los 40 locales, puede generar subtítulos en directo en entornos corporativos multilingües, con la posibilidad de fijar el idioma de la reunión o dejar que se detecte automáticamente.
- Transcripción de notas de voz y podcasts en lote: las funciones de batch (`encode_457`, `encode_1353`, `encode_2697`) permiten procesar clips de hasta 25,7 s por despacho, adecuadas para pipelines de post-procesado de audio grabado.
- Asistentes de voz locales para personas con discapacidad visual o motriz: al ejecutarse on-device en un Mac, el modelo puede alimentar interfaces de control por voz sin depender de conectividad ni de servicios de terceros.
- Análisis de llamadas de atención al cliente en local: permite transcribir conversaciones grabadas en varios idiomas y alimentar sistemas de análisis de calidad o compliance sin que el audio salga de la infraestructura de la empresa.
- Investigación en lingüística computacional y evaluación de ASR: el modelo sirve como referencia reproducible para comparar precisión y latencia entre implementaciones (Core AI frente a MLX o NeMo fp32), con métricas publicadas sobre FLEURS en_us.
- Aplicaciones de accesibilidad en tiempo real: transcripción de conversaciones cara a cara en dispositivos Apple con GPU integrada, útil en entornos educativos o sanitarios donde la privacidad del audio es crítica.

## Benchmarks y rendimiento

La model card proporciona métricas de velocidad y precisión, pero no benchmarks estándar de NLP (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es exclusivamente ASR. Los datos disponibles son los siguientes.

Velocidad frente a MLX (mlx-audio 0.6.10, bf16), medidas en Apple M5 Pro (64 GB), macOS 27, GPU mediante Core AI, mediana de 10 ejecuciones en caliente tras descartar 2:

| Clip | Este build | mlx-audio | Diferencia |
|---|---|---|---|
| 10,0 s | 90,5–94,3 ms | 472–476 ms | 80 % más rápido |
| 25,7 s | 128–136 ms | 1171–1184 ms | 89 % más rápido |

Precisión en inglés (23 clips FLEURS `en_us`, 572 palabras de referencia, tier de 1120 ms, idioma `en-US`):

| Implementación | Errores de palabra |
|---|---|
| Este build | 80 / 572 |
| Build anterior | 133 / 572 (2 clips vacíos) |
| mlx-audio bf16 | 81 / 572 |
| NeMo fp32 upstream (mismo feeding) | 80 / 572 |

Este build difiere de NeMo upstream en una palabra en un clip (`en_us-1887`: "ligans" → "liggings"). Las transcripciones en vivo (tier de 1120 ms) y en lote son idénticas en los 23 clips. En comprobaciones puntuales en alemán, español, japonés y francés el texto coincide con el de mlx-audio; la precisión en idiomas distintos del inglés no se ha puntuado.

Huella del modelo:

| Métrica | Build anterior | Este build |
|---|---|---|
| Tamano de descarga | 1194 MB | 975 MB |
| Memoria pico | 0,61 GB | 0,80 GB |
| Primera carga, especialización nueva / en caché | 23,6 s / 0,9 s | 15,5 s / 1,2 s |

## Requisitos de hardware

- VRAM estimada: 0,80 GB de memoria pico en el build actual (frente a 0,61 GB del build anterior), según medición en Apple M5 Pro con 64 GB.
- GPU recomendadas: hardware Apple con soporte de Core AI (el autor midió en un Apple M5 Pro). No se dispone de datos para GPUs NVIDIA, AMD o Intel, ya que el artefacto es específico de Core AI.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 64 GB de memoria unificada según la medición publicada; no se especifica el mínimo para configuraciones inferiores.
- Opciones de despliegue: motor Voixful (versión superior a 0.6.0, rama `speed-vs-mlx` hasta la próxima release) y aplicación PrivoVoice. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 11 ms por chunk en vivo en el tier de 320 ms; 90,5–94,3 ms para un clip de 10,0 s y 128–136 ms para uno de 25,7 s en modo batch (tier de 1120 ms). Las mediciones se tomaron con el GPU ocupado entre un 63 % y un 88 % por otras aplicaciones, alternando ejecuciones de Voixful y mlx-audio en dos rondas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Precisión en inglés (FLEURS en_us) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voixful-nemotron-3.5-asr-streaming-0.6b (este) | 0,6B | Streaming cache-aware, tiers de 320 y 1120 ms | 80 / 572 errores de palabra | OpenMDW-1.1 | Core AI (`.aimodel`), repo de 2,2 GB |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6B | Streaming cache-aware, 40 locales | 80 / 572 errores de palabra (fp32) | OpenMDW-1.1 | Pesos originales en NeMo |
| voixful-nemotron-speech-streaming-en-0.6b | 0,6B | Streaming, solo inglés | No disponible en la información (el autor indica que es más preciso en inglés; upstream reporta WER 7,91 en FLEURS en-US) | no disponible | Core AI (`.aimodel`) |
| mlx-audio (referencia bf16) | 0,6B | Streaming | 81 / 572 errores de palabra | no disponible | MLX |

## Limitaciones y advertencias

- El modelo es exclusivamente ASR: no genera texto libre, no razona, no escribe código y no soporta tool calling ni agentes. No debe evaluarse con benchmarks de lenguaje general.
- La precisión solo se ha puntuado en inglés (FLEURS en_us); para los otros 39 locales únicamente hay comprobaciones cualitativas en alemán, español, japonés y francés, por lo que el rendimiento en el resto de idiomas es incierto.
- El build anterior mostraba una desviación del 24–65 % (L2 relativa) respecto a NeMo fp32 por el paletizado a 4 bits de las capas feed-forward; este build lo corrige con int8, pero la cuantización sigue introduciendo una diferencia de una palabra en un clip respecto al original.
- Riesgo de alucinación: como todo sistema ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos no vistos o solapamiento de hablantes; no se han publicado métricas de robustez en esas condiciones.
- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base de NVIDIA, los sesgos de su dataset de entrenamiento podrían persistir, pero no se detallan.
- Restricciones de licencia: OpenMDW-1.1; es necesario revisar sus términos para uso comercial, ya que la model card enlaza a la licencia del modelo base de NVIDIA y no se incluye el texto completo en la información proporcionada.
- Dependencia de hardware Apple: el artefacto `.aimodel` solo funciona con Core AI y el motor Voixful; no es portable a otras plataformas sin reconversión.
- Requiere Voixful posterior a 0.6.0 en la rama `speed-vs-mlx` hasta la próxima release, lo que implica una dependencia de una versión no estable del motor.
- Las mediciones de velocidad se tomaron con el GPU ocupado por otras aplicaciones (63–88 % de utilización), por lo que los valores en un equipo dedicado podrían diferir.
- El repositorio tiene solo 7 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-nemotron-3.5-asr-streaming-0.6b
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo alternativo solo inglés: https://huggingface.co/AustinJiangH/voixful-nemotron-speech-streaming-en-0.6b
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Licencia OpenMDW-1.1 (enlace de la model card): https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset FLEURS (CC-BY-4.0, usado en las mediciones): no disponible en la información proporcionada
