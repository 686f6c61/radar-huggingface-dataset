# gabrione/pocket-tts-phonemes-africa

## Resumen

Pocket TTS phonemes Africa es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario gabrione, un fine-tune del modelo base kyutai/pocket-tts de Kyutai. Su particularidad es que no recibe texto ortográfico sino transcripciones fonéticas en IPA (Alfabeto Fonético Internacional), lo que permite que un único modelo sirva para varias lenguas africanas sin necesidad de un vocabulario de texto específico por idioma. Está ajustado para swahili, amárico, zulú, yoruba, hausa, luganda y kinyarwanda.

El modelo emplea una arquitectura de 24 capas FlowLM combinada con el códec neural Mimi a 24 kHz, con capacidad de clonación de voz a partir de unos pocos segundos de audio. Cuenta con aproximadamente 336 millones de parámetros en pesos completos y un repositorio de 1,3 GB. Su relevancia radica en que aborda la escasez de sistemas TTS de calidad para lenguas africanas de bajos recursos mediante una estrategia fonética compartida: añadir un idioma nuevo consiste en incorporar su G2P (grafema a fonema) y una etapa corta de entrenamiento.

El modelo forma parte del ecosistema mynah-s2s como "talker" opcional del perfil hybrid-african, y se distribuye bajo licencia CC-BY-4.0. La entrada debe ser IPA separada por espacios, sin puntuación y sin marcas de acento, con el mismo G2P con el que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FlowLM de 24 capas + códec neural Mimi (24 kHz) |
| Parámetros totales | 336.068.290 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | sw, am, zu, yo, ha, lg, rw |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (formato de inferencia pocket-tts: `flow_lm.*`, `mimi.*`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Pocket TTS de Kyutai: un transformer FlowLM de 24 capas acoplado al códec neural Mimi, que opera a 24 kHz y permite clonación de voz a partir de unos pocos segundos de audio de referencia. El texto de entrada no es ortográfico sino IPA, tokenizado mediante un SentencePiece de 4000 piezas con byte fallback, tomado sin cambios de la receta de entrenamiento de AfricaTTS. La entrada se procesa palabra a palabra, con africasas escritas con barra de unión (t͡ʃ d͡ʒ t͡s d͡z) y sin marcas de acento.

El entrenamiento partió del modelo base en inglés, se ajustó primero en IPA para lenguas europeas (MLS, FLEURS), después para swahili, amárico, zulú, yoruba y hausa (FLEURS train, ~10 h por lengua), luego para luganda, kinyarwanda y 20 h adicionales de swahili (Common Voice 17), y finalmente una etapa de pulido. En total fueron 11.000 pasos con batch 32, precisión bf16 y pérdida de flujo LSD. Las marcas de tiempo por palabra se obtuvieron por alineamiento forzado con Omni ASR CTC, con un máximo de 15 minutos por hablante. El entrenador empleado es el código oficial de Pocket TTS (MIT), tal como se distribuye en AfriSpeech/africa-tts.

## Capacidades

- Síntesis de voz a partir de entrada fonética IPA, palabra a palabra, sin puntuación ni marcas de acento.
- Clonación de voz a partir de unos 5 segundos de audio de un hablante de referencia.
- Cobertura multilingüe de siete lenguas africanas: swahili, amárico, zulú, yoruba, hausa, luganda y kinyarwanda.
- Pronunciación controlada mediante tablas de léxico (palabra a IPA) y reglas G2P por idioma, lo que permite servir sin depender de espeak-ng en tiempo de ejecución.
- Soporte de entrada de números escritos como palabras (el modelo no incluye normalizador numérico interno).
- Integración como talker en un motor de voz conversacional (mynah-s2s), con modo de proceso único y batch continuo.
- Tonos del yoruba representados como letras de tono (˥ ˩).

## Casos de uso

- Atención al cliente en lenguas africanas: el modelo puede generar respuestas habladas en swahili, hausa o yoruba dentro de un agente conversacional, usando las tablas de léxico para pronunciar de forma consistente los términos del dominio y los nombres propios.
- Locución de contenidos comerciales traducidos: los textos de tienda traducidos se convierten a IPA mediante las tablas del repositorio y se sintetizan con una voz clonada del locutor de marca, manteniendo coherencia entre idiomas.
- Accesibilidad y lectura en voz alta: para usuarios de luganda o kinyarwanda, el modelo lee textos cortos por frases (10-20 s), que es el régimen donde la evaluación muestra menor degradación.
- Doblaje y audiolibros multilingües: al compartir un único modelo y una única representación fonética, se puede producir la misma voz clonada en varias lenguas sin reentrenar por completo, añadiendo solo el G2P correspondiente.
- Sistemas de voz para comercio minorista: los números, fechas y precios se normalizan a palabras antes del G2P, lo que permite anunciar precios y horarios en swahili o amárico con pronunciación controlada.
- Investigación en TTS de bajos recursos: sirve como base para experimentar con nuevas lenguas africanas, ya que añadir un idioma requiere únicamente su G2P y una etapa corta de ajuste, con herramientas de evaluación incluidas (FLEURS).
- Asistentes de voz embebidos en el motor mynah-s2s: el modo de proceso único y el batch continuo permiten desplegarlo como componente de un pipeline de voz completo.

## Benchmarks y rendimiento

La model card reporta evaluación mediante voces clonadas (5 s de otro hablante del mismo conjunto de test), transcritas con Omni ASR CTC 3B v2. La métrica es la brecha (gap) entre el WER del habla sintética y el WER de las grabaciones reales de las mismas frases, es decir, lo que pierde el talker.

Frases cortas (100 por lengua, FLEURS test; kinyarwanda: Common Voice test):

| Métrica | sw | am | zu | yo | ha | lg | rw |
|---|---|---|---|---|---|---|---|
| WER grabaciones reales | .102 | .235 | .255 | .458 | .182 | .433 | .378 |
| Brecha con G2P de este repo | .110 | .165 | .112 | .108 | .079 | .027 | .068 |

Textos de dos frases (~10-20 s, locutados frase a frase): brecha de sw .094, am .129, zu .070, yo .105, ha .028, lg −.019, rw .037.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 millones de parámetros y pesos en safetensors de 1,3 GB de repositorio, la inferencia en bf16 requiere del orden de 1 GB de pesos, más el coste del códec Mimi y del estado de inferencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamaño reducido del modelo, pero no confirmada en la documentación.
- Opciones de despliegue: el modelo se sirve mediante el motor mynah-s2s (`hybrid/tts/phonemes/`, con `inproc.py` y `batch.py`) y el modo `--talker-mode phonemes-africa`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS phonemes Africa (este) | 336 M | 7 lenguas africanas | IPA | CC-BY-4.0 | Hugging Face |
| kyutai/pocket-tts (base) | no disponible | inglés (principalmente) | texto | CC-BY-4.0 | Hugging Face |
| AfricaTTS (AfriSpeech) | no disponible | más lenguas africanas que este modelo | texto | MIT (código y receta) | Hugging Face / GitHub |

El modelo base comparte arquitectura y licencia pero está orientado al inglés y a entrada ortográfica. AfricaTTS cubre más lenguas africanas y es el talker por defecto del perfil hybrid-african, mientras que este fine-tune se distingue por la entrada fonética compartida y por el control de pronunciación mediante léxico. No se dispone de datos de benchmarks comparativos entre los tres en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser IPA palabra a palabra, sin puntuación, sin marcas de acento y con africasas unidas por barra; usar otro G2P distinto al del repositorio degrada la calidad.
- No incluye normalizador numérico: los números, fechas y precios deben convertirse a palabras antes del G2P.
- Los textos mucho más largos que los clips de entrenamiento (~30 s) se degradan si se locutan de una sola vez; conviene dividir por frases.
- La calidad varía por lengua: el yoruba presenta el mayor WER en grabaciones reales (.458), y las brechas son mayores en swahili y amárico que en luganda o hausa.
- Riesgo de alucinación y artefactos en la síntesis, especialmente en palabras fuera de las tablas de léxico y en hablantes de referencia atípicos.
- Sesgos de los datos de entrenamiento (FLEURS, Common Voice 17, MLS) en cuanto a variedad de hablantes, acentos y dominios.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Kyutai y a los autores del fine-tune; las tablas G2P son MIT y el tokenizer procede de AfricaTTS (MIT).
- El repositorio no incluye el código de servicio ni de entrenamiento, que reside en mynah-s2s; la reproducibilidad depende de ese repositorio externo.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrione/pocket-tts-phonemes-africa
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio mynah-s2s: https://github.com/mynah-org/mynah-s2s
- Receta AfricaTTS (AfriSpeech): https://github.com/AfriSpeech/africa-tts
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset MLS: https://www.openslr.org/94/
