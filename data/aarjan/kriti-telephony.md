# Aarjan/kriti-telephony

## Resumen

Kriti Telephony v2 es un modelo de reconocimiento automático del habla (ASR) especializado en nepalí telefónico, desarrollado por Naamche Labs y publicado por el usuario Aarjan en Hugging Face. Se trata de un modelo Conformer-RNNT de 119 millones de parámetros construido sobre NeMo, diseñado para transcribir audio real de llamadas telefónicas (8 kHz, códecs de banda estrecha) sin degradar el rendimiento en habla limpia. Resuelve un problema concreto: los ASR genéricos de nepalí pierden precisión cuando se enfrentan a la banda de 300 a 3400 Hz y a la compresión de codecs GSM, G.711, G.726 u Opus-NB.

La relevancia del modelo radica en su doble objetivo: mejorar la transcripción telefónica manteniendo la calidad en habla leída. La versión 1 sacrificó precisión en habla limpia para ganar en teléfono; la v2 recupera el nivel del modelo base en FLEURS (24,77 % WER) conservando la mejora telefónica (32,49 % WER en NepTel 0.2 con beam search de anchura 4). El modelo se distribuye con licencia MIT y un recetario completo en GitHub.

El modelo se ofrece en dos artefactos: un checkpoint para el fork de NeMo de AI4Bharat y una versión reducida a RNNT plano compatible con NeMo 3.0 estándar. El repositorio ocupa 2,0 GB y acumula 401 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + RNNT (transducer), con decodificador adicional tipo `maes` para beam search |
| Parametros totales | 119 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos, no se documenta ventana maxima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | MIT |
| Formato de pesos | `.nemo` (checkpoint NeMo; dos variantes: fork AI4Bharat y NeMo 3.0) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer con cabeza RNNT (transducer), el esquema habitual en NeMo para ASR. El modelo se inicializa desde Kriti Telephony v1, que a su vez fue destilado del modelo offline NepaliConformer de Ampixa (divulgado en `METHODOLOGY.md`). Sobre esa base se aplica un ajuste fino completo en dos rondas.

La ronda 1 emplea IndicVoices nepalí (458 h de habla transcrita por humanos, 1.076 hablantes, transcripciones con ortografía estándar), de la cual la mitad pasa por una simulación de línea telefónica (300–3400 Hz, 8 kHz, códecs GSM / G.711 / G.726 / Opus-NB), más la mezcla de entrenamiento de v1. La ronda 2 añade unas 36 h de audio: discurso parlamentario nepalí con sus frases humanas y YouTube nepalí (YODAS2), etiquetado por el modelo de la ronda 1 y conservado solo donde las etiquetas coincidían, con un 70 % simulado como teléfono. Se usa decaimiento coseno del learning rate. La selección de checkpoints se hizo sobre un conjunto de validación de IndicVoices simulado como teléfono, no sobre NepTel; el audio y las referencias de NepTel nunca se usaron para entrenamiento ni selección. No se emplearon pesos ni salidas de Rani. El modelo base reportado es "Kriti (base)" sobre el que se construyó v1.

## Capacidades

- Transcripción de voz a texto en nepalí, con especial robustez en audio telefónico de banda estrecha (8 kHz) y codecs de compresión.
- Mantiene calidad en habla leída limpia (FLEURS nepalí) comparable al modelo base.
- Decodificación greedy y beam search (anchura 4) mediante el decodificador `maes` de NeMo.
- Identificación de idioma en la API de transcripción (`language_id="ne"`).
- Procesamiento por segmentos con latencia baja: primer texto de un clip de 10 s en 0,24 s.
- Rendimiento en CPU: 40,6 veces tiempo real en un solo hilo (Apple M5, batch 1, greedy).
- No se documentan capacidades de tool calling, agentes, visión ni audio multilingüe.

## Casos de uso

- Transcripción de centros de llamadas: el modelo está entrenado explícitamente con audio simulado de línea telefónica (300–3400 Hz, 8 kHz, GSM/G.711/G.726/Opus-NB), por lo que transcribe grabaciones reales de call center en nepalí con un WER de 32,49 en NepTel 0.2, frente a 37,89 de la v1.
- Análisis de calidad y cumplimiento en atención al cliente: permite convertir llamadas grabadas en texto para auditoría, búsqueda de palabras clave y detección de incidencias, con la ventaja de que el modelo tolera la compresión típica de las plataformas de telefonía.
- Subtitulado y documentación de reuniones telefónicas: al mantener 24,77 % WER en FLEURS (habla leída), sirve tanto para audio limpio como para llamadas, evitando desplegar dos modelos distintos.
- Digitalización de archivos de voz históricos: útil para grabaciones de radio, parlamento o entrevistas telefónicas en nepalí, dado que parte del entrenamiento incluye discurso parlamentario y YouTube nepalí.
- Procesamiento por lotes en servidores sin GPU: con 40,6 veces tiempo real en un solo hilo de CPU, es viable transcribir horas de audio en infraestructura modesta, lo que abarata la operación en regiones con acceso limitado a GPU.
- Asistentes de voz y IVR en nepalí: la latencia de 0,24 s para el primer texto de un clip de 10 s permite integrarlo en flujos interactivos de atención telefónica automatizada.
- Investigación en ASR de bajos recursos: el recetario completo (entrenamiento, decodificación y scorer) publicado en GitHub facilita reproducir y adaptar el modelo a otras lenguas de banda estrecha.

## Benchmarks y rendimiento

WER en NepTel 0.2 (audio telefónico real de 8 kHz, referencias corregidas por humanos, scorer `score_v02.py`):

| Sistema | Decodificacion | WER NepTel 0.2 |
|---|---|---:|
| Kriti Telephony v2 | beam search, anchura 4 | 32,49 |
| Kriti Telephony v2 | greedy | 33,09 |
| Rani (Ampixa Labs), salida publicada | greedy, sin modelo de lenguaje | 33,51 |
| Kriti Telephony v1 | greedy | 37,89 |

WER y CER en FLEURS nepalí test (726 frases leídas limpias, referencias humanas, no usadas en entrenamiento):

| Modelo | WER | CER |
|---|---:|---:|
| Kriti (base) | 24,33 | 8,28 |
| Kriti Telephony v1 | 31,53 | 10,54 |
| Kriti Telephony v2 | 24,77 | 8,81 |

Rendimiento del artefacto para NeMo 3.0 (mismos pesos reducidos a RNNT plano): 33,62 greedy y 33,47 beam en NepTel 0.2, aproximadamente medio punto peor que el artefacto del fork de AI4Bharat.

Velocidad: 40,6 veces tiempo real en un hilo de CPU (Apple M5, batch 1, greedy, NeMo 3.0 estándar, 25 clips de NepTel / 622,72 s); primer texto de un clip de 10 s en 0,24 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 119 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con suficiente memoria para NeMo (RTX 3060 en adelante) es viable.
- Cabe en GPU consumer: sí, por el tamaño del modelo (119 M), aunque el dato no se documenta explícitamente.
- Despliegue: NeMo (fork de AI4Bharat para el checkpoint principal; NeMo 3.0 estándar para la variante reducida). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: 40,6× tiempo real en CPU de un solo hilo; 0,24 s hasta el primer texto en un clip de 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER NepTel 0.2 | WER FLEURS ne | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kriti Telephony v2 | 119 M | no disponible | 32,49 (beam) | 24,77 | MIT | Hugging Face (2 artefactos) |
| Kriti Telephony v1 | no disponible | no disponible | 37,89 (greedy) | 31,53 | MIT | Tag `v1` del mismo repo |
| Rani (Ampixa Labs) | no disponible | no disponible | 33,51 (greedy, sin LM) | no disponible | no disponible | Salida publicada, no pesos |
| Kriti (base) | no disponible | no disponible | no disponible | 24,33 | no disponible | Referenciado en la model card |

La comparación con Rani debe tomarse con cautela: la model card indica que el bootstrap pareado de v2 (beam) frente a Rani es de −1,0 puntos con intervalo del 95 % de (−3,0, +1,0), es decir, la ventaja no es estadísticamente concluyente sobre 78 segmentos.

## Limitaciones y advertencias

- NepTel es pequeño (78 segmentos); la ventaja frente a Rani no es concluyente según el bootstrap pareado reportado.
- Los dos runtimes difieren en aproximadamente medio punto de WER en NepTel; las cifras principales corresponden al fork de AI4Bharat.
- Los préstamos del inglés en variantes de ortografía devanagari (por ejemplo लिंक / लिङ्क) siguen siendo una parte importante de los errores.
- Solo soporta nepalí; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos, pero al entrenarse con discurso parlamentario y YouTube, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en ASR: no se reportan métricas de inserción o borrado, solo WER y CER.
- La licencia del modelo es MIT, pero los datos de entrenamiento conservan sus propias licencias (IndicVoices CC-BY-4.0, YODAS2 CC-BY-3.0, Nepali Parliament DS v2 CC-BY-4.0, OpenSLR-54), lo que conviene revisar para uso comercial.
- El checkpoint principal requiere el fork de NeMo de AI4Bharat con dependencias fijadas en `ENVIRONMENT.md`; la variante para NeMo 3.0 estándar rinde peor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aarjan/kriti-telephony
- Repositorio GitHub (receta, salidas y scorer): https://github.com/Naamche-Labs/kriti-telephony
- Dataset IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset YODAS2 (ESPnet): https://huggingface.co/datasets/espnet/yodas2
- Dataset Nepali Parliament DS v2: https://huggingface.co/datasets/kiranpantha/no-filter-raw-NepaliParliamentDSv2
