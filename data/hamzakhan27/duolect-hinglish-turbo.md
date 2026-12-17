# Hamzakhan27/duolect-hinglish-turbo

## Resumen

Duolect Hinglish Turbo es un modelo de reconocimiento automático del habla (ASR) obtenido por ajuste fino de OpenAI Whisper large-v3-turbo sobre voz con cambio de código hindi-inglés (Hinglish), el registro real de millones de hablantes en la India. Lo desarrolla el usuario Hamzakhan27 y se publica en Hugging Face con licencia CC BY-SA 4.0. El modelo transcribe en un mismo texto palabras en hindi en escritura devanagari y palabras en inglés en alfabeto latino, sin traducir, lo que resuelve el problema habitual de los ASR multilingües: forzar un único idioma o transliterar el otro.

Con 808,9 millones de parámetros (la arquitectura turbo de Whisper, con menos capas de decodificador que large-v3), el modelo logra 13,81 de WER en el conjunto de test ciego de MUCS 2021, frente a 16,43 de la mejor entrada del desafío. Se distribuye en dos formatos: safetensors fp16 para transformers y CTranslate2 float16 para faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (safetensors); float16 e int8/ int8_float16 en CTranslate2 |
| Idiomas soportados | Hindi (hi) e ingles (en), con cambio de codigo |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 float16 (faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, una variante de Whisper large-v3 con el decodificador reducido a 4 capas, lo que baja el total a unos 809 M de parámetros mientras conserva el encoder de large-v3. Sobre esa base se realizó un ajuste fino supervisado orientado a pares de audio-transcripción Hinglish, con el objetivo de que el decodificador emita hindi en devanagari e inglés en latino dentro de la misma frase.

La model card no detalla el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles. Sí se indica que los hablantes del conjunto de evaluación IndicVoices no aparecen en los datos de entrenamiento, lo que sugiere una separación por hablante. La inferencia con faster-whisper recomienda añadir 0,2 s de silencio inicial y usar `condition_on_previous_text=False`, además de trocear audios largos en segmentos de 15 s o menos por pausas con VAD.

## Capacidades

- Transcripción de voz con cambio de código hindi-inglés en una sola pasada, sin traducción.
- Salida mixta: hindi en devanagari e inglés en alfabeto latino.
- Reconocimiento de habla leída (lecturas tipo Spoken Tutorial) y habla espontánea conversacional.
- Soporte de audio largo mediante segmentación por pausas con VAD y procesamiento por lotes en faster-whisper (`BatchedInferencePipeline`).
- Inferencia en GPU (fp16/int8_float16) y en CPU (int8) vía CTranslate2.
- No es un modelo de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Subtitulado de contenido indio en YouTube o redes: transcribir vídeos donde los hablantes mezclan hindi e inglés, manteniendo cada palabra en su escritura original para que el espectador la lea tal como se pronuncia.
- Atención al cliente en centros de contacto indios: transcribir llamadas bilingües para análisis de calidad y búsqueda posterior, con segmentación por VAD para llamadas de varios minutos.
- Actas de reuniones de equipos distribuidos en India: generar transcripciones de reuniones internas donde se alterna inglés técnico con hindi coloquial, usando `faster-whisper` en servidor con GPU.
- Investigación en lingüística de contacto: obtener transcripciones fieles de corpus Hinglish para estudiar patrones de cambio de código sin la distorsión de la transliteración automática.
- Accesibilidad y documentación de formación: transcribir tutoriales y clases grabadas en hindi-inglés para generar apuntes o material de estudio.
- Pipelines de análisis de voz a escala: procesar lotes de clips con CTranslate2 int8 en CPU para métricas de calidad o clasificación posterior, aprovechando el bajo coste del formato cuantizado.
- Evaluación comparativa de ASR: usar el modelo como referencia en benchmarks de cambio de código, ya que la model card publica intervalos de confianza bootstrap pareados frente a alternativas.

## Benchmarks y rendimiento

Test ciego oficial de MUCS 2021 (Subtask 2, 4.026 clips):

| Modelo | WER | T-WER |
|---|---|---|
| Duolect (todos los clips) | 13,81 | 13,14 |
| Mejor entrada del desafío 2021 (JHU-CLSP / GoVivace) | 16,43 | 15,51 |
| Baseline del desafío | 25,53 | 23,80 |

Subconjunto de 1.000 clips ciegos (cada cuarto clip), todos con faster-whisper beam 5 salvo Srota:

| Modelo | Tamano | WER | T-WER |
|---|---|---|---|
| Duolect | 809 M | 13,85 | 13,27 |
| Trelis/whisper-hinglish-preview | 1,55 B (large-v3) | 14,04 | 13,90 |
| DKube-asr-hinglish-v1-0.8B | 809 M | 22,63 | 20,99 |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6 B | 24,91 | 23,48 |
| Whisper large-v3-turbo sin ajustar | 809 M | 31,96 | 26,48 |

La ventaja frente a Trelis es pequeña pero estadísticamente significativa: 0,86 de WER con intervalo del 95 % de 0,06 a 1,70.

Habla conversacional espontánea (IndicVoices Hindi, 450 clips, 256 hablantes):

| Modelo | WER | Script-ignored WER |
|---|---|---|
| Duolect | 19,6 | 18,7 |
| Trelis (large-v3) | 19,8 | 17,3 |
| Srota | 44,8 | 41,2 |
| DKube | 49,5 | 45,3 |
| Whisper large-v3-turbo sin ajustar | 46,9 | 40,7 |

En este conjunto Duolect y Trelis están empatados en WER (diferencia de 0,2, intervalo −0,8 a 1,2), pero Trelis es 1,4 puntos mejor en WER ignorando escritura (intervalo 0,5 a 2,4).

HiACC (hindi-inglés con acento, 800 clips, 44 hablantes):

| Modelo | WER | Script-ignored WER |
|---|---|---|
| Trelis (large-v3) | 12,0 | 10,8 |
| Duolect | 17,6 | 15,8 |
| DKube | 24,4 | 22,4 |

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 2 a 3 GB de pesos más overhead de activaciones y búferes de audio; en la práctica cabe con holgura en 4 a 6 GB.
- Con int8_float16 en CTranslate2 el consumo baja a alrededor de 1 a 1,5 GB, apto para GPUs de gama media.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB (RTX 3050, RTX 4060, RTX 4090) para inferencia local; A100 o H100 solo si se procesa en lote a gran escala.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en CPU con `compute_type="int8"`.
- Despliegue: faster-whisper (recomendado, formato CTranslate2), transformers con pipeline ASR, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: la model card indica que en habla casual es 1,76 veces más rápido que un modelo del doble de tamaño; no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento (MUCS 1k clips, WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duolect Hinglish Turbo | 809 M | safetensors + CTranslate2 | 13,85 | CC BY-SA 4.0 | Hugging Face |
| Trelis/whisper-hinglish-preview | 1,55 B | Whisper large-v3 | 14,04 | No disponible en la informacion | Hugging Face |
| DKube-asr-hinglish-v1-0.8B | 809 M | Whisper turbo | 22,63 | No disponible en la informacion | Hugging Face |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6 B | transformers | 24,91 | No disponible en la informacion | Hugging Face |
| Whisper large-v3-turbo sin ajustar | 809 M | safetensors | 31,96 | MIT (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Sesgos: el ajuste se centra en hindi-inglés de la India; el rendimiento en otros registros o acentos no está documentado.
- Riesgo de alucinación: como todo Whisper, puede generar texto plausible en segmentos con silencio o ruido; la model card recomienda VAD y `condition_on_previous_text=False` para mitigarlo.
- Idioma: hay que fijar siempre `language="hi"`; con detección automática, las frases con mucho inglés pueden traducirse o escribirse íntegramente en latino.
- Escritura: en habla casual con acento, Trelis obtiene mejor WER ignorando escritura (17,3 frente a 18,7), es decir, Duolect puede elegir una escritura distinta a la esperada aunque oiga bien la palabra.
- Licencia: CC BY-SA 4.0 obliga a atribución y a compartir derivados bajo la misma licencia; conviene revisar implicaciones para uso comercial propietario.
- Producción: el modelo es solo ASR; no incluye puntuación garantizada ni diarización de hablantes, y los audios largos requieren segmentación externa.
- Datos de entrenamiento no documentados: no se especifica el volumen ni la composición del corpus de ajuste, lo que dificulta auditar cobertura de dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo
- Versión CTranslate2: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- MUCS 2021 (OpenSLR 104): https://www.openslr.org/104/
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- HiACC: https://zenodo.org/records/15551669
- Trelis/whisper-hinglish-preview: https://huggingface.co/Trelis/whisper-hinglish-preview
- DKube-asr-hinglish-v1-0.8B: https://huggingface.co/dkubeio/DKube-asr-hinglish-v1-0.8B
- Srota (Qwen3-ASR 0.6B Hinglish): https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish
