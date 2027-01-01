# binarychase/TinyASR-Naija

## Resumen

TinyASR-Naija v5 es un modelo de reconocimiento automático del habla (ASR) de código abierto desarrollado por binarychase, ajustado a partir de TelegramMessenger/TinyASR. Emplea una arquitectura Zipformer RNN-T stateless con convoluciones 1D y está cuantizado a INT4, lo que reduce el fichero de pesos a 30,61 MiB (32,10 MB decimales) con 65.929.446 parámetros. Su objetivo es cubrir las cinco principales lenguas de Nigeria —inglés nigeriano, pidgin nigeriano, hausa, yoruba e igbo— en un único modelo ejecutable en dispositivos móviles sin GPU ni conexión a internet.

El modelo se entrenó con 1.146,89 horas de audio (1.012.553 clips) procedentes de múltiples corpus públicos, con exclusión estricta de los conjuntos de test para evitar fuga de datos. Según la model card, alcanza entre 18 y 26 veces tiempo real en CPU convencional y supera a modelos mucho mayores en FLEURS hausa (33,41 % WER frente a 86,2 % de Whisper-large-v3), así como a MMS-1B-all en FLEURS yoruba e igbo, con un tamaño unas 96-120 veces menor.

Su relevancia actual radica en que demuestra que un ASR multilingüe de calidad razonable para lenguas africanas de bajos recursos puede desplegarse íntegramente offline en un teléfono, abriendo casos de uso en atención sanitaria, comercio y administración en zonas con conectividad limitada. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer RNN-T stateless con convoluciones 1D (base: TelegramMessenger/TinyASR) |
| Parámetros totales | 65.929.446 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR por segmento de audio) |
| Tipos de cuantización | INT4 (fichero distribudo en 30,61 MiB); safetensors en el repo |
| Idiomas soportados | Inglés nigeriano (en), pidgin nigeriano (etiqueta en), hausa (ha), yoruba (yo), igbo (ig) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; además fichero empaquetado `tinyasr-naija-v5-en-yo-ig-ha.tzf.gz` (32.100.621 B) |

## Arquitectura y entrenamiento

TinyASR-Naija v5 parte de la arquitectura Zipformer RNN-T stateless de TelegramMessenger/TinyASR, originalmente entrenada para inglés, español, italiano y portugués. El ajuste fino cubre cinco variedades lingüísticas nigerianas y sustituye el vocabulario original por uno adaptado. El modelo se cuantizó a INT4 para reducir el tamaño a unos 30,61 MiB, lo que permite su ejecución en CPU de móvil con velocidades declaradas de 18 a 26 veces tiempo real.

El entrenamiento utilizó 1.146,89 horas de audio (1.012.553 clips) combinando NaijaVoices, WaxalNLP, FLEURS, Nigerian Common Voice, Nigerian Pidgin 1.0, Nigerian Pidgin Audio-Text, Naija Speech AfriSpeech-NG, Nigerian Accented English y LibriSpeech ASR. La model card afirma que todos los splits de test se excluyeron estrictamente del entrenamiento. No se detalla en la información disponible si hubo etapas de RLHF, DPO ni técnicas de decodificación especulativa; tampoco se especifica la composición exacta por idioma ni el esquema de aumentación de datos.

## Capacidades

- Transcripción de voz a texto en inglés nigeriano, pidgin nigeriano, hausa, yoruba e igbo en un único modelo.
- Ejecución completamente offline en CPU, sin GPU ni conexión a internet, con velocidades de 18 a 26 veces tiempo real según la model card.
- Cuantización INT4 que reduce el peso a 30,61 MiB, apta para dispositivos móviles.
- Decodificación con `beam=4` en CPU, según los resultados publicados.
- Salida en formato texto con errores medidos en WER y CER sobre 16 benchmarks públicos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio de entrada distinto de voz, ni modo de razonamiento extendido.
- Soporte multilingüe limitado a las cinco variedades nigerianas indicadas.

## Casos de uso

- Transcripción offline en dispositivos móviles de bajo coste: el modelo cabe en 30,61 MiB y corre en CPU a 18-26× tiempo real, por lo que puede integrarse en aplicaciones Android/iOS para dictado de notas en hausa, yoruba, igbo, pidgin o inglés nigeriano sin conexión.
- Atención primaria en zonas rurales: permite registrar síntomas dictados por pacientes en su lengua materna y convertirlos a texto para el historial clínico, sin depender de conectividad ni de servidores externos.
- Automatización de atención al cliente por voz en comercio local: combinado con un agente ligero offline (la model card cita Ayo-Commerce-Nano-135M), forma un stack de reconocimiento y respuesta de unos 130 MB que puede operar en mostrador sin internet.
- Acceso a servicios administrativos en lengua local: transcripción de formularios o consultas orales en hausa, yoruba o igbo para su procesado posterior en sistemas de gestión, reduciendo la barrera lingüística.
- Subtitulado y archivado de contenidos radiofónicos y podcasts nigerianos: la velocidad en CPU permite transcribir horas de audio en minutos en un portátil estándar, útil para medios locales.
- Investigación lingüística y creación de corpus: el modelo sirve como etiquetador automático para preanotar grabaciones en lenguas de bajos recursos y acelerar la construcción de datasets adicionales.
- Evaluación de calidad de audio en campo: al ejecutarse en tiempo real en CPU, puede usarse en aplicaciones de campo para verificar que las grabaciones son inteligibles antes de subirlas a un servidor.

## Benchmarks y rendimiento

Resultados en splits de test no vistos, decodificación en CPU con `beam=4` (WER y CER en %, menor es mejor):

| Benchmark | Idioma | Clips | TinyASR stock WER | TinyASR-Naija v5 WER | v5 CER | Velocidad CPU |
|---|---|---:|---:|---:|---:|---:|
| Google FLEURS | Hausa | 200 | 99,56 % | 33,41 % | 14,13 % | 24,7× RT |
| Google FLEURS | Igbo | 200 | 99,53 % | 41,63 % | 18,54 % | 23,5× RT |
| Google FLEURS | Yoruba | 200 | 99,18 % | 51,99 % | 22,03 % | 22,2× RT |
| SimbaBench (EMNLP 2025) | Hausa | 200 | 99,62 % | 22,62 % | 6,89 % | 18,5× RT |
| SimbaBench (EMNLP 2025) | Yoruba | 200 | 99,95 % | 27,66 % | 14,26 % | 20,0× RT |
| SimbaBench (EMNLP 2025) | Igbo | 5 | 100,00 % | 44,44 % | 20,87 % | 19,7× RT |
| NaijaS2ST (junio 2026) | Hausa | 200 | 99,50 % | 30,64 % | 13,67 % | 22,5× RT |
| NaijaS2ST (junio 2026) | Igbo | 200 | 99,60 % | 38,29 % | 14,85 % | 20,8× RT |
| NaijaS2ST (junio 2026) | Yoruba | 200 | 99,71 % | 49,65 % | 28,47 % | 22,4× RT |
| NaijaS2ST (junio 2026) | Pidgin | 200 | 77,90 % | 56,29 % | 26,00 % | 22,1× RT |
| NaijaS2ST (junio 2026) | Inglés nigeriano | 200 | 28,39 % | 38,73 % | 18,72 % | 22,9× RT |
| Nigerian Common Voice | Hausa | 100 | 99,76 % | 25,89 % | 6,21 % | 20,2× RT |
| Nigerian Common Voice | Inglés nigeriano | 100 | 24,29 % | 27,00 % | 17,02 % | 26,1× RT |
| Nigerian Pidgin 1.0 | Pidgin | 100 | 61,90 % | 28,44 % | 16,84 % | 21,8× RT |
| Nigerian Common Voice | Yoruba | 100 | 100,00 % | 30,26 % | 14,08 % | 18,1× RT |
| Nigerian Common Voice | Igbo | 100 | 100,00 % | 58,89 % | 35,16 % | 22,7× RT |

## Requisitos de hardware

- Inferencia en CPU: el modelo corre a 18-26× tiempo real en CPU convencional según la model card, sin necesidad de GPU.
- VRAM estimada: no disponible como requisito de GPU; el tamaño del modelo tras cuantización INT4 es de 30,61 MiB (32,10 MB decimales), por lo que está pensado para ejecutarse en memoria RAM de dispositivos móviles.
- GPU recomendadas: no aplica para el modo principal; la model card no publica requisitos ni aceleraciones en GPU.
- ¿Cabe en GPU de consumo?: sí por tamaño, aunque no se documentan benchmarks en GPU (RTX 4090, etc.).
- Opciones de despliegue: la librería propia `tinyasr` (según metadatos del Hub); integración offline en dispositivos móviles; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: 18 a 26 veces tiempo real en CPU según el idioma y benchmark, con `beam=4`.

## Comparativa con modelos similares

Comparativa en Google FLEURS (WER ↓) según la model card:

| Modelo | Tamaño | Offline en móvil | FLEURS Hausa | FLEURS Igbo | FLEURS Yoruba | Media 3 idiomas |
|---|---:|---:|---:|---:|---:|---:|
| Axiveri/NaijaVox-2.0 (Whisper-L3 FT, 50 clips) | ~3.100 MB | No (GPU) | 25,8 % | 30,5 % | 22,3 % | 26,2 % |
| Meta MMS-1B-all | ~3.860 MB | No (servidor) | 25,5 % | 44,6 % | 53,6 % | 41,2 % |
| TinyASR-Naija v5 (este modelo) | 32 MB (30,6 MiB) | Sí (23× RT CPU) | 33,4 % | 41,6 % | 52,0 % | 42,3 % |
| Meta MMS-300M (3× FT monolingüe) | ~3.600 MB | No | 47,6 % | 47,3 % | 57,0 % | 50,6 % |
| Meta MMS-300M (FT multilingüe) | ~1.200 MB | No | 47,7 % | 59,1 % | 68,0 % | 58,3 % |
| Meta XLS-R 300M (FT multilingüe) | ~1.200 MB | No | 51,1 % | 58,4 % | 69,2 % | 59,6 % |
| Whisper-small (FT NaijaVoices) | ~970 MB | Lento | 39,3 % | 74,7 % | 79,8 % | 64,6 % |
| Meta SeamlessM4T-v2 Large (zero-shot) | ~9.200 MB | No (GPU) | — | 96,9 % | 83,5 % | 90,2 % |
| OpenAI Whisper-large-v3 (zero-shot) | ~3.090 MB | No (GPU) | 86,2 % | 101,5 % | 103,6 % | 97,1 % |
| Telegram TinyASR stock (en-es-it-pt) | 33 MB (31,9 MiB) | Sí | 99,6 % | 99,5 % | 99,2 % | 99,4 % |

## Limitaciones y advertencias

- La model card no documenta sesgos sociales, acentuales ni de género específicos; dado el dominio nigeriano, el rendimiento puede degradarse con hablantes de otras variedades regionales no representadas.
- Riesgo de alucinación: como todo ASR, puede generar transcripciones incorrectas, especialmente en yoruba e igbo en FLEURS (WER 52 % y 41,6 %) y en igbo de Common Voice (58,89 % WER).
- El entrenamiento está orientado exclusivamente a las cinco variedades nigerianas; los resultados en otras lenguas africanas o no africanas no están documentados y previsiblemente serán muy pobres (el modelo base stock ya marca ~99 % WER en estas lenguas).
- En inglés nigeriano con acento o con ruido, los WER rondan el 27-38 %; conviene evaluar en el dominio concreto antes de producción.
- No se publica información sobre longitud de contexto máxima, chunking de audio ni comportamiento con segmentos largos.
- No hay datos de latencia detallados más allá de las cifras de velocidad CPU; la ejecución en GPU no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los datasets usados en el entrenamiento (FLEURS, Common Voice, LibriSpeech, NaijaVoices, entre otros), cuyas licencias individuales pueden imponer condiciones adicionales.
- Al ser un modelo muy pequeño (65,9 M de parámetros), el rendimiento en habla ruidosa, vocabularios abiertos o nombres propios puede ser inferior al de modelos grandes.
- Número de descargas y likes en el Hub: 0 y 0 en el momento de la consulta, lo que indica poca validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/binarychase/TinyASR-Naija
- Código de entrenamiento y evaluación: https://github.com/0xedev/tinyasr-naija
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Agente offline de comercio companion: https://huggingface.co/oxdev/Ayo-Commerce-Nano-135M
- Paper de referencia citado: arXiv:2505.20564 (https://arxiv.org/abs/2505.20564)
- Datasets citados: naijavoices/naijavoices-dataset, google/WaxalNLP, google/fleurs, benjaminogbonna/nigerian_common_voice_dataset, asr-nigerian-pidgin/nigerian-pidgin-1.0, EYEDOL/nigerian-pidgin-audio-text, Johniblazee/naija-speech-afrispeech-ng, benjaminogbonna/nigerian_accented_english_dataset, openslr/librispeech_asr
