# abishek-aiml/ada-stt-tamil-244m

## Resumen

ADA-STT Tamil v1.0 es un modelo de reconocimiento automático del habla (ASR) derivado de Whisper small (244 millones de parámetros) y ajustado por el usuario abishek-aiml para transcribir tamil e inglés. El modelo se distribuye en formato CTranslate2 para su uso con faster-whisper, lo que permite ejecutar la inferencia en CPU de portátil sin GPU ni conexión a internet.

Resuelve la transcripción bilingüe tamil-inglés con un único modelo de 253 MB (int8), entrenado con 539 horas de audio abierto: 354 horas de tamil procedentes de Common Voice, AI4Bharat Kathbath e IISc-MILE, y 185 horas de inglés procedentes de LibriSpeech train-clean-100 y Common Voice con acentos indios. La relevancia actual radica en que alcanza tasas de error de carácter (CER) de entre el 2,90 % y el 9,61 % en distintos conjuntos de prueba en tamil, muy por debajo de Whisper large-v3 (1,55B) en esos mismos datos, con un factor de tiempo real de 0,40 en 4 hilos de CPU.

El modelo se publica con licencia MIT, un tamaño de repositorio de 0,2 GB y unas 161 descargas en el momento de redactar esta ficha. Está pensado como alternativa ligera y sin GPU para transcripción tamil-inglés en entornos de desarrollo, atención al cliente telefónica simulada o procesamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) adaptado a CTranslate2 |
| Parametros totales | 244 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de audio de 30 s propia de Whisper; recomendado segmentar en fragmentos de 15 s o menos |
| Tipos de cuantizacion | int8 (CTranslate2); otros tipos no especificados en la información disponible |
| Idiomas soportados | Tamil (ta) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (253 MB en int8) |
| Modelo base | openai/whisper-small |
| Repo | 0,2 GB |
| Libreria | ctranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura estándar de Whisper small (transformer encoder-decoder, 244M parámetros) y se ha convertido a CTranslate2 para reducir el tamaño de pesos y acelerar la inferencia en CPU. No se mencionan innovaciones arquitectónicas adicionales ni decodificación especulativa; las mejoras provienen del ajuste fino supervisado sobre los corpus indicados.

El entrenamiento utilizó 539 horas de audio abierto. Para tamil: Mozilla Common Voice Tamil (67 h train), AI4Bharat Kathbath (160 h train) e IISc-MILE Tamil ASR corpus OpenSLR 127 (128 h train). Para inglés: LibriSpeech train-clean-100 (101 h) y Mozilla Common Voice English con acentos indios (85 h). Los conjuntos de prueba empleados fueron FLEURS (tamil e inglés), Svarah (inglés indio) y porciones de los propios corpus de tamil, sin solapamiento de hablantes ni frases con entrenamiento. Durante el ajuste se aplicó aumento de datos: un 30 % de los clips se convirtieron en audio de línea telefónica (8 kHz) y otro 30 % recibió ruido de fondo de 10 a 15 dB. No se indica en la información disponible si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en tamil e inglés con un único modelo.
- Transcripción robusta en condiciones de audio telefónico simulado (8 kHz) y con ruido de fondo (10–15 dB).
- Detección de silencio: los clips sin voz obtuvieron un 0 % de texto espurio.
- Rechazo implícito de ruido mediante VAD en el pipeline batched de faster-whisper.
- Soporte de decodificación beam (beam_size=5) y decodificación por lotes (batch_size=4).
- Manejo de números en tamil como palabras (no como dígitos).
- No se mencionan capabilities de tool calling, agentes, visión, audio multimodal ni modo thinking; no disponibles en la información proporcionada.

## Casos de uso

- Transcripción en tiempo real en portátil sin GPU: el modelo consume 528 MB de RAM y factor de tiempo real 0,40 en 4 hilos, por lo que puede ejecutarse en segundo plano mientras se graba audio de llamadas o reuniones.
- Atención al cliente en tamil por línea telefónica: el ajuste con audio simulado de 8 kHz y ruido de fondo permite transcribir llamadas de baja calidad sin infraestructura de GPU.
- Procesamiento de corpus de research offline: transcripción de entrevistas o datasets de tamil/inglés indio en entornos sin acceso a internet, con licencia MIT para uso comercial.
- Subtitulado o indexación bilingüe de contenidos: combinación de un único modelo para tamil e inglés, adecuado para archivos audiovisuales con segmentación previa en fragmentos de 15 segundos.
- Pipelines de CI/CD con faster-whisper: integración como librería Python (`ada.stt.Transcriber` o `faster_whisper.BatchedInferencePipeline`) en servicios de transcripción para grabaciones de soporte técnico.
- Transcripción de audio médico o de campo con ruido: los resultados con 10 dB de ruido (CER 6,03 % en Kathbath) son competitivos frente a Whisper large-v3 (14,19 %) con un modelo mucho más ligero.
- Asistentes de voz en dispositivos de borde: el tamaño de 253 MB int8 y la ausencia de necesidad de GPU lo hacen apto para Raspberry Pi o portátiles modestos en modo offline.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card, con CPU de portátil, int8, beam 5 y VAD activado.

Tamil (CER %, menor es mejor):

| Test set | ADA-STT v1.0 (244M) | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | Whisper small (244M) |
|---|---|---|---|---|
| Common Voice ta | 5,78 | 7,00 | 10,98 | 17,62 |
| Kathbath, hablantes no vistos | 4,67 | 5,12 | 11,33 | 19,05 |
| Kathbath, hablantes vistos | 3,95 | 4,47 | 11,04 | 18,51 |
| IISc-MILE, hablantes no vistos | 4,01 | 4,55 | 13,79 | 19,66 |
| IISc-MILE, hablantes vistos | 2,90 | 3,13 | 11,47 | 18,99 |
| FLEURS ta, sin dígitos | 9,61 | 10,68 | 16,07 | 27,49 |
| Kathbath, línea telefónica | 5,74 | 6,54 | 13,00 | 20,86 |
| Kathbath, ruido 10 dB | 6,03 | 7,52 | 14,19 | 24,24 |
| Kathbath, línea + ruido | 5,93 | 7,20 | 13,99 | 23,40 |
| IISc-MILE, línea telefónica | 4,37 | 4,82 | 14,52 | 20,22 |

FLEURS ta con todos los clips (incluidos los que contienen dígitos): 14,01 (v0.1: 15,25). Convirtiendo las palabras en dígitos: 11,40 (v0.1: 12,68).

Inglés (WER %, menor es mejor):

| Test set | ADA-STT v1.0 (244M) | Whisper base (74M) |
|---|---|---|
| Svarah (inglés indio) | 13,76 | 13,89 |
| Svarah, sin dígitos | 11,30 | 11,66 |
| FLEURS en | 8,99 | 9,32 |
| FLEURS en, sin dígitos | 7,28 | 8,30 |
| Svarah, línea telefónica | 15,95 | 17,71 |

Velocidad y recursos medidos: 253 MB en disco, 528 MB de RAM, RTF 0,40 en 4 hilos de CPU (5 s de audio en 2,0 s). En una grabación de 3 minutos, CER 3,3 %. Whisper large-v3 en el mismo CPU obtiene RTF 1,65 (más lento que tiempo real).

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; en modo CPU consume 528 MB de RAM con cuantización int8.
- Huella en disco: 253 MB en int8 (repositorio total 0,2 GB).
- GPU recomendadas: no aplica para el uso previsto; el modelo está optimizado para CPU. Puede ejecutarse en cualquier GPU apoyada por CTranslate2, aunque la model card no detalla configuraciones GPU.
- Cabe en GPU de consumo (por ejemplo RTX 4090, RTX 3060, RTX 4090) sin problema de memoria, si bien no se han publicado mediciones de latencia en GPU.
- Opciones de despliegue: faster-whisper (WhisperModel + BatchedInferencePipeline), librería `ada-speech` (Transcriber), o directamente CTranslate2. Compatible con pipelines de Python y con la interfaz de línea de comandos `ada-stt`.
- Latencia y throughput: RTF 0,40 en CPU de 4 hilos (2,5 veces más rápido que tiempo real según el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | CER/WER tamil (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v1.0 | 244M | Whisper 30 s (recomendado 15 s) | 4,67 % Kathbath no vistos; 5,78 % Common Voice ta | MIT | Hugging Face (formato CTranslate2) |
| ADA-STT Tamil v0.1 | 74M | Whisper 30 s | 5,12 % Kathbath no vistos; 7,00 % Common Voice ta | no disponible en la información | Hugging Face |
| Whisper small | 244M | Whisper 30 s | 19,05 % Kathbath no vistos; 17,62 % Common Voice ta | MIT | Hugging Face / OpenAI |
| Whisper large-v3 | 1,55B | Whisper 30 s | 11,33 % Kathbath no vistos; 10,98 % Common Voice ta | MIT (según openai/whisper) | Hugging Face / OpenAI |

En inglés indio, ADA-STT v1.0 (WER 13,76 % en Svarah) se sitúa ligeramente por encima de Whisper base (13,89 %) y con el mismo patrón en FLEURS en (8,99 % frente a 9,32 %).

## Limitaciones y advertencias

- Los números en tamil se emiten como palabras (por ejemplo "இருபத்தி நான்கு"), no como dígitos, y no se produce puntuación. Esto penaliza métricas cuando la referencia usa dígitos.
- El modelo se entrenó con audio de lectura; llamadas reales, personas hablando a la vez y dialectos fuertes no están probados según el autor. Los resultados telefónicos y de ruido son simulados.
- No se ha investigado el comportamiento en frases que mezclan tamil e inglés (code-switching): la model card queda truncada en ese punto en la información disponible.
- La evaluación de sesgo y robustez fuera de los conjuntos citados no está documentada; no hay datos sobre sesgos de género, edad o acento más allá de Svarah.
- Licencia MIT: permite uso comercial siempre que se mantenga el aviso de copyright y la licencia; no se imponen restricciones adicionales según el repositorio.
- Recomendación de segmentar en fragmentos de 15 s o menos con VAD activado; conservar el VAD del pipeline batched para evitar transcripciones en silencios.
- Aunque la métrica de clips sin voz es 0 % de texto, no se garantiza por completo para cualquier condición acústica no evaluada.
- El modelo está pensado para CPU; su uso en GPU no está documentado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Demo (Spaces): https://huggingface.co/spaces/abishek-aiml/ada-playground
- Modelo v0.1 (74M): https://huggingface.co/abishek-aiml/ada-stt-tamil-74m
- Repositorio base: https://huggingface.co/openai/whisper-small
- Librería `ada-speech`: instalable con `pip install -U ada-speech` (no se proporciona URL)
- Datasets citados: mozilla-foundation/common_voice, ai4bharat/kathbath, openslr/librispeech_asr (OpenSLR 127), Google FLEURS, Svarah
- Papers referenciados: arxiv 2207.13331 y arxiv 2207.13333 (no se indica título en la información disponible)
