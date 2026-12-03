# guizme/pulaar-asr-omniasr-ctc-1b

## Resumen

pulaar-asr-omniasr-ctc-1b es un modelo de reconocimiento automático del habla (ASR) especializado en pulaar, la variedad fula de Fuuta Tooro (Senegal y Mauritania). Lo publica el usuario guizme como fine-tuning de aadel4/omniASR-CTC-1B, una conversión a Hugging Face del modelo omniASR-CTC-1B de Meta. El modelo transcribe audio en la ortografía latina estándar del pulaar, incluyendo caracteres especiales como ɓ, ɗ, ƴ, ŋ y ñ, además de vocales largas y geminadas.

El modelo resuelve un problema clásico de las lenguas de bajos recursos: la escasez de sistemas ASR de calidad para variedades africanas. Con 962 millones de parámetros y una arquitectura wav2vec2 con cabecera CTC, se ha ajustado sobre 6 horas y 51 minutos de audio transcrito (3.636 segmentos) procedentes de un corpus curado de 9 horas y 25 fuentes. El resultado es un CER del 6,34 % en un conjunto de test interno con hablantes disjuntos, muy por delante de alternativas públicas como fula-whisper-medium (10,3 % CER en el mismo subconjunto).

Es relevante ahora porque demuestra que un fine-tuning ligero (28 minutos en una RTX 4090) sobre un modelo base multilingüe puede superar a sistemas más grandes y genéricos en una lengua de bajos recursos, y porque publica una comparativa rigurosa contra otros modelos de pulaar y fula con métricas homogéneas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC (fine-tuning de omniASR-CTC-1B) |
| Parámetros totales | 962.540.962 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio segmentado en tramos de hasta 20 s, cortados en silencios) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ff (fula), fuc (pulaar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un encoder convolucional y transformer que procesa la forma de onda directamente, con una cabecera CTC para la decodificación. Se parte del modelo base aadel4/omniASR-CTC-1B, al que se recorta la capa de salida a un vocabulario de 34 símbolos específico del pulaar. Durante el fine-tuning se congelan las 24 capas inferiores, de modo que solo se entrenan 472 millones de los 963 millones de parámetros totales. El entrenamiento usa AdamW con learning rate de 2e-5 para el encoder y 1e-4 para la cabecera, schedule coseno, batch efectivo de 16, EMA de pesos con decay 0,995 y sin SpecAugment; se ejecutan 10 épocas en 28 minutos sobre una RTX 4090.

Los datos de entrenamiento son 6 h 51 de audio transcrito (3.636 segmentos) extraídos de un corpus curado de 9 horas y 25 fuentes, con particiones agrupadas por familia de fuente para evitar fugas. El autor detectó colecciones ocultas del mismo hablante mediante embeddings ECAPA y las confirmó con un oyente nativo. El CER de validación zero-shot era del 10,07 % y tras el fine-tuning bajó al 4,43 %. El autor también entrenó un modelo de lenguaje de 5-gramas KenLM sobre las transcripciones de entrenamiento, pero no lo distribuye porque reproduce fragmentos del corpus, que tampoco se libera. El modelo admite decodificación greedy o beam search con pyctcdecode y un ARPA externo.

## Capacidades

- Reconocimiento automático del habla en pulaar (fula de Fuuta Tooro) con salida en ortografía latina estándar que incluye ɓ, ɗ, ƴ, ŋ y ñ.
- Transcripción de audio de cualquier frecuencia de muestreo, remuestreado a 16 kHz mono.
- Segmentación automática de grabaciones largas (más de 20 s) cortando en silencios.
- Decodificación greedy por defecto y decodificación con modelo de lenguaje externo (5-gramas ARPA) mediante pyctcdecode con beam search.
- Ajuste de pesos del modelo de lenguaje mediante los parámetros alpha y beta.
- Soporte de lectura de ARPA en Python puro (arpa_lm.py) cuando KenLM nativo no está disponible, por ejemplo en Windows.
- No soporta tool calling, agentes, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Transcripción de archivos de radio y televisión en pulaar: el modelo se entrenó sobre habla leída y de radiodifusión (cuentos, programas), por lo que es adecuado para digitalizar y buscar contenido de emisoras de Fuuta Tooro con un CER del 6,34 % en test interno.
- Subtitulado de vídeos y programas divulgativos: la segmentación automática en silencios permite procesar grabaciones largas y generar subtítulos en pulaar con ortografía normalizada.
- Documentación de patrimonio oral: cuentos y relatos grabados pueden transcribirse para preservar y estudiar el patrimonio lingüístico, aprovechando que el modelo maneja las letras especiales del pulaar.
- Investigación lingüística y corpus: generación de transcripciones para anotación y análisis de variedades fula, con la advertencia de que el modelo no cubre fulfulde oriental.
- Aplicaciones educativas y de accesibilidad: transcripción de material didáctico en pulaar para estudiantes y personas con dificultades auditivas.
- Integración en pipelines de ASR con modelo de lenguaje propio: el soporte de ARPA externo permite adaptar la decodificación al dominio concreto (por ejemplo, vocabulario agrícola o administrativo) sin reentrenar el acoustic model.
- No se recomienda para habla espontánea con cambio de código o radio agrícola ruidosa: en Kallaama Pulaar el CER sube al 31,7 % y el WER al 76,8 %, por lo que para ese dominio conviene un modelo entrenado específicamente en ese tipo de habla.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de test | Métrica | Valor |
|---|---|---|
| Pulaar internal test (325 utterances, 42 min, hablantes disjuntos) | CER greedy | 6,34 % |
| Pulaar internal test | WER greedy | 28,12 % |
| Kallaama Pulaar (test) | CER greedy | 31,7 % |
| Kallaama Pulaar (test) | WER greedy | 76,8 % |

Comparativa del autor con otros modelos públicos (CER / WER en %, misma implementación de métricas):

| Modelo | Tinndol (67 utt.) | Kallaama Pulaar (352 utt.) | FLEURS ff_sn (200 utt.) |
|---|---|---|---|
| Este modelo (greedy) | 7,2 / 30,7 | 31,7 / 76,8 | 25,0 / 82,4 |
| Este modelo + LM 5-gramas (no publicado) | 5,8 / 22,3 | 31,2 / 74,3 | 26,5 / 85,8 |
| cawoylel/fula-whisper-medium | 10,3 / 36,0 | 50,5 / 88,1 | 34,5 / 88,8 |
| Leonel-Maia/Wav2vec2-fula | 15,1 / 55,4 | 35,4 / 82,4 | no disponible |
| abdouaziz/pulaar-V2 | 15,3 / 56,3 | 17,9 / 36,0 | 28,1 / 74,4 |
| abdouaziiz/pulaar_stt_1 | 16,2 / 58,6 | 74,6 / 111,5 | 39,6 / 97,8 |
| ngia/whisper-small-pulaar | 28,4 / 77,2 | 247,4 / 324,4 | 46,0 / 103,1 |
| morlayecis0003/whisper-small-pulaar-v4 | 33,8 / 85,0 | 308,9 / 409,5 | 30,3 / 86,9 |
| asr-africa/wav2vec2-xlsr-fula-google-fleurs-5-hours-plus-lm | 37,4 / 88,0 | 49,6 / 92,2 | 21,5 / 57,4 |

El autor señala que el modelo es el más preciso en pulaar leído y de radiodifusión de Fuuta Tooro incluso sin modelo de lenguaje, mientras que abdouaziz/pulaar-V2 es claramente mejor en habla espontánea de radio agrícola (Kallaama) y el modelo entrenado en FLEURS es mejor en FLEURS, que corresponde a fulfulde oriental y queda fuera del alcance de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 962 millones de parámetros, en fp32 ocuparía aproximadamente 3,9 GB de pesos; en fp16 unos 1,9 GB, más memoria para activaciones.
- GPU recomendadas: el autor entrenó el fine-tuning en una RTX 4090, por lo que una GPU consumer de gama alta es suficiente para inferencia. GPU de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más de VRAM en fp16, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: transformers (>= 4.46) con torch, soundfile y scipy; decodificación con pyctcdecode 0.5.0 y opcionalmente kenlm. El autor no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El único dato de rendimiento es el tiempo de entrenamiento (28 minutos en una RTX 4090 para 10 épocas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER Tinndol | CER Kallaama | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pulaar-asr-omniasr-ctc-1b | 962 M | no disponible | 7,2 % | 31,7 % | Apache 2.0 | Hugging Face |
| cawoylel/fula-whisper-medium | no disponible | no disponible | 10,3 % | 50,5 % | no disponible | Hugging Face |
| abdouaziz/pulaar-V2 | no disponible | no disponible | 15,3 % | 17,9 % | no disponible | Hugging Face |
| asr-africa/wav2vec2-xlsr-fula-google-fleurs-5-hours-plus-lm | no disponible | no disponible | 37,4 % | 49,6 % | no disponible | Hugging Face |

El modelo destaca en habla leída y de radiodifusión de Fuuta Tooro, mientras que abdouaziz/pulaar-V2 es superior en habla espontánea de radio agrícola y el modelo de asr-africa es mejor en FLEURS. La elección depende del dominio de despliegue.

## Limitaciones y advertencias

- Dominio: el rendimiento cae mucho en habla espontánea, ruidosa o con cambio de código; en Kallaama Pulaar el CER es del 31,7 % y el WER del 76,8 %.
- Dialecto: el fulfulde oriental (por ejemplo FLEURS ff_sn) queda fuera del alcance del modelo.
- Letras difíciles: ŋ, vocales largas y geminadas son los errores más frecuentes con decodificación greedy (20,8 %, 15,1 % y 16,1 % de tasa de error respectivamente en el test interno).
- Modelo de lenguaje no publicado: los mejores resultados con 5-gramas (5,37 % CER / 21,87 % WER) no son reproducibles con los artefactos liberados, porque el LM y los datos de entrenamiento no se distribuyen.
- Datos de entrenamiento no liberados: limita la reproducibilidad y la auditoría del modelo.
- Riesgo de alucinación: no disponible en la información proporcionada; en ASR CTC el riesgo principal es la sustitución de fonemas y la omisión de segmentos, no la generación libre.
- Sesgos: no documentados por el autor; el corpus procede de 25 fuentes y está agrupado por familia, lo que puede sobrerrepresentar ciertos registros (leído y radiodifusión) frente a otros.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de origen, que no se publican.
- Decodificación con LM: requiere pyctcdecode y, opcionalmente, kenlm; en sistemas sin kenlm nativo se usa un lector ARPA en Python puro con resultados ligeramente distintos (5,40 % CER frente a 5,37 % con KenLM nativo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guizme/pulaar-asr-omniasr-ctc-1b
- Modelo base: https://huggingface.co/aadel4/omniASR-CTC-1B
- Dataset de test Kallaama Pulaar: https://huggingface.co/datasets/Alioukun/kallaama-pulaar-filtered
- Corpus OpenFulaSpeechCorpora (citado por el autor): https://huggingface.co/cawoylel/OpenFulaSpeechCorpora
- Modelo comparado cawoylel/fula-whisper-medium: https://huggingface.co/cawoylel/fula-whisper-medium
- Modelo comparado abdouaziz/pulaar-V2: https://huggingface.co/abdouaziz/pulaar-V2
- Modelo comparado Leonel-Maia/Wav2vec2-fula: https://huggingface.co/Leonel-Maia/Wav2vec2-fula
- Modelo comparado asr-africa/wav2vec2-xlsr-fula-google-fleurs-5-hours-plus-lm: https://huggingface.co/asr-africa/wav2vec2-xlsr-fula-google-fleurs-5-hours-plus-lm
- pyctcdecode: https://github.com/kensho-technologies/pyctcdecode
- KenLM: https://github.com/kpu/kenlm
