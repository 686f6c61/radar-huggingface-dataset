# hongyue0721/banju-sensevoice-shandong-int8

## Resumen

Banju-ASR es un modelo de reconocimiento automático del habla (ASR) especializado en el dialecto de Shandong hablado por personas mayores. Lo desarrolla el usuario hongyue0721 y se distribuye como un ajuste fino completo de FunAudioLLM/SenseVoiceSmall, un modelo no autorregresivo basado en CTC con módulos de memoria FSMN. El objetivo es cubrir un nicho que los sistemas ASR generalistas chinos atienden mal: habla dialectal de personas mayores, con grabaciones de calidad variable y vocabulario coloquial.

La relevancia del modelo está en su relación precisión/coste. Frente a alternativas de mayor tamaño (FireRedASR2-AED, Qwen3-ASR-0.6B), Banju-ASR obtiene el CER más bajo (52,71 %) en su conjunto de evaluación de Shandong, con un consumo de memoria de 469 MB y una velocidad de 49,5 veces tiempo real sobre CPU. Se publica en formato ONNX INT8 cargable directamente con sherpa-onnx, lo que permite desplegarlo en hardware sin GPU.

El repositorio ocupa 0,3 GB e incluye el modelo (`model.int8.onnx`) y el vocabulario (`tokens.txt`), con un total de 228,5 MiB en inferencia. La licencia es la del modelo base de FunASR (model-license), no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice-Small: encoder con self-attention + módulos FSMN, decodificación CTC no autorregresiva |
| Parametros totales | no disponible (el modelo base SenseVoice-Small ronda los 234 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por utterance; no se especifica ventana máxima) |
| Tipos de cuantizacion | INT8 (MatMul con QUInt8 dinámico); solo se publica la versión INT8 |
| Idiomas soportados | Chino (zh), con foco en mandarín y dialectos del norte (Shandong, jilu, jiaoliao, zhongyuan) |
| Licencia | model-license (FunASR MODEL_LICENSE) |
| Formato de pesos | ONNX (opset 13), compatible con sherpa-onnx |
| Version | v2, checkpoint ep4 |
| Frontend acustico | 16 kHz mono, 80-dim Fbank, LFR (m=7, n=6, 560 dim), CMVN integrado |
| Vocabulario | 25.055 tokens |
| Tamano en disco | 228,5 MiB (modelo + tokens); repo de 0,3 GB |
| Modelo base | FunAudioLLM/SenseVoiceSmall (iic/SenseVoiceSmall) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de todos los parámetros de SenseVoice-Small, un transformer encoder con módulos de memoria FSMN y salida CTC no autorregresiva con decodificación greedy. El frontend acústico usa Fbank de 80 dimensiones con LFR (m=7, n=6, concatenando a 560 dimensiones) y CMVN integrado. La cuantización INT8 se aplica de forma dinámica a los pesos de las MatMul, lo que reduce el tamaño a 228,5 MiB sin cambiar la topología.

El entrenamiento se realizó sobre 18.070 utterances que combinan habla dialectal de personas mayores de Shandong, mandarín del norte y mandarín estándar. La versión v2 incrementa el peso del habla de personas mayores respecto a v1, lo que reduce el CER en el conjunto completo (3,02 puntos) y en el subconjunto de hablantes no vistos (3,94 puntos), a cambio de una ligera subida de ~0,2 puntos en KeSpeech y mandarín estándar. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset más allá de los totales.

## Capacidades

- Reconocimiento de voz en chino con énfasis en dialecto de Shandong y habla de personas mayores.
- Transcripción de audio de 16 kHz mono con normalización de texto opcional (`use_itn`).
- Buen comportamiento en mandarín estándar y en dialectos jilu, jiaoliao y zhongyuan (KeSpeech).
- Inferencia en CPU con sherpa-onnx, sin necesidad de GPU.
- Decodificación no autorregresiva CTC, lo que evita bucles de repetición típicos de modelos autorregresivos en audio degradado.
- No soporta tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento; es un ASR puro.
- Multilingüismo limitado: solo chino; no se documenta soporte de otros idiomas.

## Casos de uso

- Transcripción de entrevistas y testimonios de personas mayores: el modelo está entrenado específicamente con este perfil de hablante y grabaciones históricas, por lo que maneja mejor el vocabulario coloquial y la pronunciación dialectal que los ASR generalistas.
- Digitalización de archivos orales y patrimonio inmaterial de Shandong: su velocidad de 49,5× tiempo real en CPU permite procesar horas de audio en minutos sobre un portátil convencional.
- Subtitulado y actas de reuniones comunitarias o rurales: la ventana de utterance y el decodificador CTC evitan repeticiones en audio ruidoso, un fallo frecuente en Whisper-small o Fun-ASR-Nano según la evaluación del autor.
- Atención al ciudadano en oficinas públicas de la región: se puede desplegar en sherpa-onnx sobre CPU en puestos de trabajo sin GPU, con 469 MB de memoria pico.
- Investigación lingüística y dialectología: permite obtener transcripciones base de corpus de Shandong para anotación posterior, con CER de 52,71 % en el conjunto de referencia (útil como punto de partida, no como transcripción final).
- Preprocesado en pipelines de datos: al ser ONNX INT8 y ligero, encaja como etapa de ASR en sistemas de indexación o búsqueda sobre archivos de audio.
- Evaluación comparativa de ASR en entornos de bajos recursos: sirve como referencia de un modelo pequeño especializado frente a modelos grandes generalistas.

## Benchmarks y rendimiento

Evaluación sobre `eval_shandong_elder` (5 sesiones, 123 utterances, 597,2 s), AMD Ryzen 7 8845HS, `num_threads=4`, sherpa-onnx 2.0.1, `use_itn=False`, todos los modelos en INT8.

| Modelo | Arquitectura | Tamano | Memoria pico | Velocidad (×RT) | CER | CER sin tono | CER hablantes no vistos (96) |
|---|---|---|---|---|---|---|---|
| Banju-ASR | SenseVoice-Small fine-tune, CTC | 228,5 MiB | 469 MB | 49,5× | 52,71 % | 49,64 % | 53,23 % |
| Banju-ASR v1 | idem | 228,5 MiB | 464 MB | 49,6× | 55,73 % | 52,88 % | 57,17 % |
| FireRedASR2-AED | Conformer + decoder autorregresivo | 1177,5 MiB | 1828 MB | 4,1× | 56,25 % | 53,26 % | 54,95 % |
| FireRedASR2-CTC | Conformer CTC | 740,0 MiB | 1161 MB | 6,8× | 58,60 % | 54,91 % | 57,60 % |
| Qwen3-ASR-0.6B | AuT + Qwen3-0.6B | 941,3 MiB | 2047 MB | 6,4× | 62,77 % | 58,87 % | 62,28 % |
| SenseVoice-Small (base) | CTC no autorregresivo | 226,4 MiB | 475 MB | 49,8× | 64,25 % | 58,92 % | 65,42 % |
| Paraformer-zh-small | CIF no autorregresivo | 78,1 MiB | 270 MB | 133,9× | 69,53 % | 64,33 % | 69,48 % |
| Dolphin-base | E-Branchformer CTC | 99,4 MiB | 357 MB | 89,6× | 72,74 % | 68,29 % | 72,86 % |
| Fun-ASR-Nano-2512 | encoder + Qwen3-0.6B | 963,3 MiB | 1882 MB | 7,1× | 84,09 % | 79,51 % | 64,37 % |
| Whisper-small | encoder-decoder transformer | 358,1 MiB | 1206 MB | 4,6× | 88,84 % | 78,06 % | 89,85 % |

Resultados en otros conjuntos:

| Test set | Paraformer-zh-small | SenseVoice-Small | Banju-ASR v1 | Banju-ASR | Mejora vs base (pp, IC 95 %) |
|---|---|---|---|---|---|
| Shandong mayores (123) | 69,53 % | 64,25 % | 55,73 % | 52,71 % | 11,99 [8,50; 15,52], p = 4,0e-12 |
| Hablantes no vistos (96) | 69,48 % | 65,42 % | 57,17 % | 53,23 % | 12,21 [7,96; 16,41], p = 2,3e-8 |
| KeSpeech mandarín (300) | 18,97 % | 16,72 % | 8,70 % | 8,92 % | 7,83 [6,25; 9,46], p = 1,7e-19 |
| Mandarín estándar (300) | 5,68 % | 5,10 % | 3,90 % | 4,09 % | 1,05 [0,39; 1,71], p = 0,0026 |

Por sesiones: en S01 y S02 (acento ligero) FireRedASR2-AED es mejor (34,57 % y 41,38 % frente a 40,15 % y 47,75 %); en S03–S05 (acento fuerte) Banju-ASR es el mejor de todos (50,87 %, 58,35 %, 59,68 %). Fun-ASR-Nano-2512 y Whisper-small producen repeticiones e intrusiones de japonés e inglés en audio con acento fuerte (S03_0006 con CER de 1192,6 % por repetición de «耶耶耶…»).

## Requisitos de hardware

- Inferencia en CPU: 469 MB de memoria pico, 228,5 MiB en disco, sin GPU necesaria.
- Velocidad medida: 49,5× tiempo real con 4 hilos en AMD Ryzen 7 8845HS; el rendimiento escala con núcleos disponibles.
- Arranque en frío: 0,72 s.
- Cabe en cualquier equipo de consumo actual, incluidos mini-PC y portátiles de gama baja; no requiere VRAM dedicada.
- Despliegue mediante sherpa-onnx 2.0.1 o superior (`OfflineRecognizer.from_sense_voice`), con provider `cpu`.
- Alternativas de despliegue: al ser ONNX, puede ejecutarse con ONNX Runtime directamente; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo ASR).
- No se documentan cifras de throughput en GPU ni latencia por utterance más allá de la velocidad relativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/uso | CER Shandong | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Banju-ASR | no disponible (base ~234 M) | ASR por utterance | 52,71 % | 469 MB | model-license | Hugging Face, ONNX INT8 |
| SenseVoice-Small (base) | no disponible (small) | ASR por utterance | 64,25 % | 475 MB | model-license | Hugging Face / ModelScope |
| FireRedASR2-AED | no disponible | ASR autorregresivo | 56,25 % | 1828 MB | no disponible | Hugging Face |
| Qwen3-ASR-0.6B | 0,6 B | ASR con LLM decoder | 62,77 % | 2047 MB | no disponible | Hugging Face |
| Whisper-small | 244 M | ASR multilingüe | 88,84 % | 1206 MB | MIT (según OpenAI, no verificado aquí) | Hugging Face |

Banju-ASR gana en precisión sobre dialecto fuerte y en coste computacional, pero pierde frente a FireRedASR2-AED en sesiones de acento ligero y no cubre multilingüismo como Whisper.

## Limitaciones y advertencias

- CER del 52,71 % en su propio conjunto de evaluación: es un modelo de nicho, no apto para transcripción de producción sin revisión humana.
- El conjunto de evaluación es pequeño (123 utterances, 5 sesiones) y del propio autor; los resultados pueden no generalizar.
- Solo chino; no soporta otros idiomas ni traducción.
- Especializado en habla de personas mayores de Shandong; su rendimiento en hablantes jóvenes o de otras regiones no está documentado.
- Licencia `model-license` de FunASR: es necesario revisar los términos antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinación y repetición en audio muy degradado, aunque menor que en modelos autorregresivos según la evaluación; aun así se observan errores graves en muestras difíciles (S05_0025, S05_0044).
- No dispone de puntuación, diarización ni marcas de tiempo; la salida es texto plano por utterance.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y una sola versión pública; no hay garantía de mantenimiento.
- No se documentan sesgos demográficos más allá del perfil de entrenamiento; el modelo puede degradarse con acentos no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hongyue0721/banju-sensevoice-shandong-int8
- Modelo base SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Licencia del modelo: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
