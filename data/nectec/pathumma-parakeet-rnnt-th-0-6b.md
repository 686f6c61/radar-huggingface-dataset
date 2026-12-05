# nectec/Pathumma-parakeet-rnnt-th-0.6b

## Resumen

Pathumma ASR RNNT 0.6B (TH) es un modelo de reconocimiento automatico del habla (ASR) especializado en tailandes e ingles, desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia) bajo el paraguas del proyecto Pathumma. Se trata de un fine-tuning del modelo ingles nvidia/parakeet-rnnt-0.6b, un FastConformer-Transducer de aproximadamente 600 millones de parametros, al que se le ha sustituido el tokenizador original por uno nuevo que cubre texto tailandes y mixto tailandes-ingles con un vocabulario de 2.048 tokens.

El modelo esta disenado para escenarios reales de audio dificiles: cambios de codigo (code-switching) entre tailandes e ingles, ruido de fondo, audio telefonico de banda estrecha (8 kHz) y grabaciones de call-center o reuniones online. Cubre multiples dominios como tecnologia, noticias, finanzas, ciencia, salud y derecho. Su relevancia actual radica en que el ASR comercial suele fallar en code-switching tailandes-ingles, y este modelo aborda ese caso especifico con un encoder XL de FastConformer y decodificador Transducer (RNNT).

La arquitectura combina un encoder FastConformer con downsampling convolucional 8x y un decodificador RNNT, heredados del modelo base de NVIDIA. La licencia CC-BY-4.0 permite uso comercial con atribucion, lo que lo hace atractivo para despliegues en produccion en el sudeste asiatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Transducer (RNNT) con encoder XL y downsampling convolucional 8x |
| Parametros totales | ~600M (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de 0.1 a 40 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th) e ingles (en), con code-switching |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo), PyTorch; tamano del repo 2.5 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer, una version optimizada del Conformer con downsampling convolucional depthwise-separable de 8x, que reduce la longitud de la secuencia antes de entrar en las capas de atencion. El encoder XL de ~600M parametros se combina con un decodificador Transducer (RNNT) y una red conjunta (joint network). Respecto al modelo base nvidia/parakeet-rnnt-0.6b, se sustituyo el tokenizador ingles por un SentencePiece Unigram tailandes-ingles de 2.048 tokens, construido a partir de las transcripciones del conjunto de entrenamiento, y se adaptaron el decodificador RNNT y la red conjunta al nuevo vocabulario (la model card deja como TODO confirmar si se reinicializaron).

El fine-tuning se realizo con el toolkit NVIDIA NeMo, usando el script de ejemplo para transductores BPE y la configuracion base de FastConformer-Transducer. El optimizador fue AdamW (betas 0.9 y 0.98, weight decay 0.001) con learning rate 3e-4, 5.000 pasos de warmup y cosine annealing hasta 1e-6. Se usaron clips de 0.1 a 40 s con bucketing dinamico de Lhotse (30 buckets, batch_duration de 1.000 s) y SpecAugment con 2 mascaras de frecuencia y 10 mascaras de tiempo. El numero total de horas de entrenamiento y la composicion exacta del dataset figuran como TODO en la model card, por lo que no estan disponibles.

## Capacidades

- Reconocimiento automatico del habla en tailandes e ingles, incluyendo code-switching (palabras y frases en ingles dentro de habla tailandesa).
- Robustez frente a ruido de fondo y condiciones de grabacion dificiles.
- Procesamiento de audio telefonico y VoIP de banda estrecha (8 kHz), grabaciones de call-center y reuniones online.
- Cobertura de multiples dominios: tecnologia, noticias, finanzas, ciencia, salud y derecho.
- Generacion de marcas de tiempo a nivel de palabra, segmento y caracter mediante el parametro `timestamps=True` en `transcribe()`.
- Decodificacion greedy sin modelo de lenguaje externo ni word boosting.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de call-centers tailandeses con mezcla de ingles: el modelo maneja audio telefonico de 8 kHz y code-switching, adecuado para digitalizar conversaciones de atencion al cliente donde los agentes intercalan terminos tecnicos en ingles.
- Subtitulado de reuniones online: gracias a las marcas de tiempo a nivel de palabra y segmento, se pueden generar subtitulos sincronizados en reuniones con hablantes bilingues tailandes-ingles.
- Analitica de voz en finanzas y seguros: transcripcion de llamadas de venta o reclamaciones en dominios financieros, donde el modelo ha sido entrenado para vocabulario especializado.
- Documentacion clinica por voz: dictado de informes medicos en tailandes con terminos clinicos en ingles, aprovechando la cobertura del dominio salud.
- Indexacion y busqueda de archivos de audio periodisticos: transcripcion de noticias y entrevistas para construir indices de busqueda textual, con marcas de tiempo para saltar al fragmento exacto.
- Sistemas de compliance y auditoria: transcripcion de grabaciones legales o de reuniones con requisitos regulatorios, donde la licencia CC-BY-4.0 permite uso comercial con atribucion.
- Asistentes de voz para atencion al ciudadano: integracion en IVR o asistentes que necesiten entender tailandes coloquial con prestamos del ingles.

## Benchmarks y rendimiento

La model card reporta WER y CER a nivel de corpus, con normalizacion previa (unificacion de variantes de codificacion tailandesa, eliminacion de puntuacion ASCII, minusculas en letras latinas). El WER usa segmentacion de palabras con PyThaiNLP 5.4.0 `newmm` y el CER ignora espacios. La decodificacion es greedy sin modelo de lenguaje externo.

Comparativa de CER medio sobre 12 conjuntos de test tailandeses (segun la grafica de la model card):

| Modelo | CER medio (%) |
|---|---:|
| Pathumma Parakeet RNNT | 8.74 |
| Pathumma ASR Streaming (atencion 1.12 s) | 9.67 |
| Pathumma FastConformer | 9.79 |
| Pathumma Whisper | 12.58 |

Resultados por conjunto de test (tabla parcial en la informacion disponible):

| Conjunto de test | WER (%) | CER (%) |
|---|---:|---:|
| Common Voice TH | 5.14 | 1.67 |
| GigaSpeech 2 | 17.47 | 11.12 |
| LOTUS Far | no disponible (truncado) | no disponible (truncado) |

No se han publicado en la informacion disponible los resultados completos de los 12 conjuntos de test ni comparaciones con modelos externos al ecosistema Pathumma.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~600M parametros; en bfloat16 ocupa aproximadamente 1,2 GB de pesos, mas overhead de activaciones y buffers de audio. Una GPU con 4-6 GB de VRAM es suficiente para inferencia en bfloat16.
- GPU recomendadas: NVIDIA A100, H100 o L4 para produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y despliegue en estaciones de trabajo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3060 en adelante). Tambien puede ejecutarse en CPU en float32, con mayor latencia.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['asr']`) es la via oficial; el modelo se carga con `EncDecRNNTBPEModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a ASR NeMo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER medio (12 test TH) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Pathumma Parakeet RNNT 0.6B | ~600M | th, en | 8.74% | CC-BY-4.0 | Hugging Face (nectec) |
| Pathumma ASR Streaming | no disponible | th, en | 9.67% (atencion 1.12 s) | no disponible | Hugging Face (nectec) |
| Pathumma FastConformer | no disponible | th, en | 9.79% | no disponible | Hugging Face (nectec) |
| Pathumma Whisper | no disponible | th, en | 12.58% | no disponible | Hugging Face (nectec) |

Los tres modelos comparables pertenecen al mismo proyecto Pathumma de NECTEC y fueron evaluados con la misma metodologia CER. No se dispone de comparaciones con modelos ASR externos (por ejemplo, Whisper de OpenAI o modelos de NVIDIA) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card deja como TODO el numero total de horas de entrenamiento y la composicion del dataset, lo que impide evaluar la cobertura real de dominios y acentos.
- Tambien queda como TODO confirmar si el decodificador RNNT y la red conjunta se reinicializaron al cambiar el tokenizador, lo que afecta a la reproducibilidad del fine-tuning.
- El modelo esta especializado en tailandes e ingles; no se garantiza su rendimiento en otros idiomas ni en acentos regionales no representados en el entrenamiento.
- Riesgo de alucinacion y errores en audio muy ruidoso o con solapamiento de hablantes; el WER en GigaSpeech 2 (17,47%) sugiere degradacion en audio menos controlado.
- La decodificacion evaluada es greedy sin modelo de lenguaje externo; en produccion podria requerir un LM o word boosting para mejorar terminos de dominio.
- La licencia CC-BY-4.0 permite uso comercial pero exige atribucion al autor (NECTEC) y al modelo base (NVIDIA); conviene revisar los terminos de la licencia del modelo base parakeet-rnnt-0.6b.
- No se documentan tipos de cuantizacion soportados ni formatos alternativos a NeMo, lo que limita el despliegue fuera del ecosistema NVIDIA NeMo.
- El ID del modelo en la model card (`nectec/pathumma-asr-rnnt-0.6b`) difiere del ID del repositorio en Hugging Face (`nectec/Pathumma-parakeet-rnnt-th-0.6b`); verificar el identificador correcto antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-parakeet-rnnt-th-0.6b
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- NVIDIA NeMo (repositorio): https://github.com/NVIDIA/NeMo
- Script de fine-tuning de transductor BPE: https://github.com/NVIDIA/NeMo/blob/main/examples/asr/asr_transducer/speech_to_text_rnnt_bpe.py
- Configuracion base FastConformer-Transducer: https://github.com/NVIDIA/NeMo/blob/main/examples/asr/conf/fastconformer/fast-conformer_transducer_bpe.yaml
- Script de construccion de tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
