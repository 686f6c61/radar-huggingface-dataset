# argonrobotics-ai/corvo

## Resumen

Corvo es un modelo de reconocimiento automático del habla (ASR) publicado por argonrobotics-ai, derivado mediante cuantización y reducción de vocabulario de CohereLabs/cohere-transcribe-2.0. Emplea una arquitectura encoder-decoder compuesta por un encoder Conformer de 48 capas y un decoder Transformer autorregresivo de 8 capas, e incorpora 2.122.551.808 parámetros cargados (embedding atado contado una vez). El checkpoint combina empaquetado de 3 y 4 bits con tensores en FP16, lo que reduce el peso en disco a 948,5 MB frente a los 4,30 GB del baseline original.

El modelo resuelve transcripción de voz en inglés, español, francés, mandarín e hindi romanizado, con una tasa de error de palabras (WER) media de 4,661% en siete particiones públicas de evaluación en inglés, prácticamente idéntica al 4,65% del baseline FP16 con una cuarta parte del tamaño. Es relevante porque demuestra que una cuantización agresiva combinada con reducción de vocabulario puede mantener la precisión del ASR mientras permite desplegar un reconocedor de 2.100 millones de parámetros en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer encoder de 48 capas + Transformer decoder autorregresivo de 8 capas |
| Parámetros totales | 2.122.551.808 (embedding atado contado una vez) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de hasta 35 s intactas; audio más largo dividido en intervalos de 30 s; hasta 256 tokens nuevos por ventana en generación greedy |
| Tipos de cuantización | Empaquetado mixto de 3 bits y 4 bits con tensores FP16; en ejecución, FP16 por defecto en CUDA, FP32 en CPU, opción bfloat16 |
| Idiomas soportados | Inglés (modos `verbatim` y `clean`), español, francés, mandarín, hindi romanizado (`hi-Latn`, salida en alfabeto latino) y detección automática de idioma (`unklang`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato binario propietario empaquetado (`model.bin`, 948.529.299 bytes) con lector Python propio; no compatible con pipelines genéricos de Transformers |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clásico para ASR. El encoder es un Conformer de 48 capas, que combina atención y convoluciones para capturar dependencias locales y globales en la señal de audio. El decoder es un Transformer autorregresivo de 8 capas que genera la transcripción token a token en modo greedy, con un máximo de 256 tokens nuevos por ventana. Los pesos están empaquetados en un formato binario propio que mezcla cuantización de 3 y 4 bits con tensores FP16; la decodificación expande los pesos en memoria, por lo que el consumo de RAM/VRAM supera el tamaño de descarga. El repositorio incluye un lector Python (`recognize.py`) que verifica el SHA-256 antes de cargar, convierte el audio a mono a 16 kHz y devuelve una transcripción por grabación. Se recomienda Python 3.12 con torch 2.10.0, transformers 5.27.1, numpy 2.3.5, soundfile 0.14.0, soxr 0.5.0 y librosa 0.11.0.

El modelo se deriva de CohereLabs/cohere-transcribe-2.0 (commit e7a14c47621a0b2f905fe22e42f601ac0e218201). Los cambios documentados incluyen reducción de vocabulario y eliminación de componentes; la model card aparece truncada en la sección de dataset de entrenamiento, por lo que no se detallan el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO. El modelo base original sí es un ASR entrenado por Cohere Labs; Corvo actúa como destilado/cuantizado del mismo.

## Capacidades

- Transcripción automática de voz en inglés, español, francés, mandarín e hindi romanizado, con detección automática de idioma (`unklang`).
- Dos modos de transcripción en inglés: `verbatim` (transcripción literal) y `clean` (limpieza de disfluencias).
- Salida en alfabeto latino para hindi (`hi-Latn`), sin producción de escritura devanagari (0 salidas devanagari en 286 sondas hindi-inglés).
- Procesamiento por lotes (`batch_size` configurable) con mezcla a mono y 16 kHz automática.
- Manejo de audio de hasta 35 segundos sin cortes; audio más largo se divide en intervalos de 30 segundos.
- No produce marcas de tiempo ni etiquetas de hablante.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio de hasta 35 segundos por ventana y divide grabaciones largas en intervalos de 30 segundos, lo que permite transcribir llamadas de negociación o reuniones por lotes con un WER del 4,661% en inglés.
- Subtitulado y accesibilidad: con 948,5 MB de pesos y soporte de FP16 en CUDA, se puede desplegar en servidores modestos para generar transcripciones de vídeo o audio en inglés, español, francés y mandarín.
- Atención al cliente multilingüe: el modo `unklang` detecta automáticamente el idioma, útil para enrutar llamadas entrantes en centros de contacto que operan en varios idiomas.
- Análisis de entrevistas y podcasts: el modo `verbatim` conserva disfluencias para estudios cualitativos, mientras que `clean` produce texto legible para publicación.
- Evaluación de calidad de audio telefónico: el modelo mantiene un WER del 5,10% en simulación de telefonía a 8 kHz, adecuado para auditar grabaciones de call center.
- Procesamiento de audio en entornos con recursos limitados: al ocupar 948,5 MB en disco frente a los 4,30 GB del baseline, es viable en GPUs consumer o incluso CPU (FP32) para transcripción por lotes no crítica en latencia.
- Verificación de comandos de voz en dispositivos: el modelo procesa clips cortos con salida greedy y hasta 256 tokens, apto para transcripción embebida en inglés.

## Benchmarks y rendimiento

| Benchmark | WER |
|---|---:|
| AMI-Cleaned | 6,54% |
| Earnings22-Cleaned-AA-chunked | 4,43% |
| GigaSpeech-Cleaned | 7,13% |
| SPGISpeech | 3,04% |
| URGENT24 | 7,21% |
| Voice Arena Monsoon en-IN | 2,87% |
| VoxPopuli-AA-Cleaned | 1,41% |
| **Media de los siete WER mostrados** | **4,661%** |
| VoiceCodeBench, 300 grabaciones | 6,94% |
| Open ASR, ocho particiones, scorer actual (82.115 filas) | 4,70% |
| Open ASR, scorer histórico (82.185 filas) | 4,89% |

El baseline FP16 de Cohere Transcribe 2.0 (4,30 GB) obtuvo 4,65% en ocho particiones con el scorer actual, frente al 4,70% de Corvo. En los subconjuntos públicos de Artificial Analysis, el WER ponderado por duración fue 1,52% en VoxPopuli-Cleaned-AA y 4,28% en Earnings22-Cleaned-AA, con una media de 2,901% (estimación local con normalizador proxy; AA-AgentTalk no medido). La velocidad mediana fue de 166,7x en cuatro extractos de diez minutos sobre una A100 en caliente, de PCM a texto final sincronizado, excluyendo carga y red.

Pruebas de estrés: babble en inglés a 0 dB dio 23,74% WER; Expresso a -35 dBFS dio 2,70% WER con cero descartes en 640 clips originales y 640 silenciosos; importes con signo acertados 15/15 tras normalización y 12/15 literalmente; sin salidas en 126 trampas de no-habla; sin salidas en blanco al límite de tokens; descartados 5 de 7.936 clips de habla (cuatro a 0 dB). Sobre voz de desarrollo: babble a +5 dB dio 10,86% WER; simulación telefónica a 8 kHz, 5,10%. Español 2,87%, francés 3,46%, mandarín 7,33% CER, Hinglish real 19,48% WER.

## Requisitos de hardware

- Huella en disco de 948,5 MB (`model.bin` 948.529.299 bytes + `gate.bin` opcional 248.848 bytes); memoria en ejecución mayor porque la decodificación expande los pesos cuantizados.
- CUDA: FP16 por defecto; bfloat16 si el hardware lo soporta; CPU: FP32.
- GPU recomendada: A100 para máximo throughput (166,7x medido en extractos de 10 minutos); GPUs con ≥4 GB de VRAM en FP16 son suficientes en teoría, aunque la memoria expandida real no está documentada.
- Cabe en GPUs consumer (RTX 3060/4060 y superiores) por tamaño de pesos, si bien no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: lector Python propio (`recognize.py`) con torch 2.10.0 y transformers 5.27.1; no es compatible con pipelines genéricos de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no soportan este formato binario propietario de forma nativa.
- Latencia y throughput: 166,7x en tiempo real sobre A100 (cuatro extractos de diez minutos, PCM a texto sincronizado, excluyendo carga y red); no hay datos de latencia por ventana ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corvo (argonrobotics-ai) | 2.122.551.808 (empaquetado 3/4 bits, 948,5 MB) | 35 s intactos; split a 30 s | 4,661% en 7 particiones EN | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 (baseline FP16) | No disponible | No disponible | 4,65% en 8 particiones (scorer actual) | No disponible | Hugging Face |
| Parakeet TDT 0.6B v3 | 0,6 B | No disponible | 6,51% | No disponible | No disponible |
| Corvo Mini | No disponible | No disponible | No disponible | No disponible | Hugging Face |

Según la model card, frente al snapshot del leaderboard Open ASR del 30 de diciembre de 2026, Corvo domina 48 de 63 checkpoints con tamaños reportados y ninguno de los 63 lo domina (dominancia definida como tamaño no mayor y WER no mayor, con al menos una mejora estricta); se trata de una comparación sobre las siete columnas públicas y no reclama rango oficial de leaderboard.

## Limitaciones y advertencias

- Riesgo de alucinación o pérdida en ruido: con babble a 0 dB el WER sube al 23,74%; se descartaron 5 de 7.936 clips de habla, cuatro de ellos a 0 dB. El ruido puede borrar habla.
- El Hinglish real obtiene 19,48% WER y no produce devanagari; para hindi nativo escrito en ese sistema no es adecuado.
- Las transcripciones pueden truncarse por el límite de 256 tokens por ventana o dividirse a mitad de palabra en audios largos; los resultados pueden variar en los puntos de corte.
- No genera marcas de tiempo ni etiquetas de hablante; no soporta diarización.
- Las evaluaciones son locales y con scorer propio; no establecen rendimiento en conjuntos de test privados. La puntuación CTEM de VoiceCodeBench está pendiente de calificación oficial.
- Verificar importes, nombres y datos consecuentes contra el audio antes de uso en producción.
- El formato binario propietario impide usar herramientas estándar (vLLM, llama.cpp, Ollama, TGI, pipelines de Transformers); requiere el lector Python incluido y las versiones exactas de dependencias indicadas.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Cohere Transcribe 2.0 conviene revisar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argonrobotics-ai/corvo
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Commit del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Corvo Mini: https://huggingface.co/argonrobotics-ai/corvo-mini
- Snapshot del Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard/tree/3502a5fd9026d4e7b3e2d436087ea08e88c88fb1
- Metodología de Artificial Analysis: https://artificialanalysis.ai/methodology/speech-to-text
