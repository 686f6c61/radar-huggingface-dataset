# abishek-aiml/ada-stt-tamil-244m

## Resumen
ADA-STT Tamil v1.0 es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-small` (244 millones de parámetros) y optimizado para su ejecución en CPU mediante CTranslate2 y faster-whisper. Lo desarrolla el usuario `abishek-aiml` como una sintonización fina (*fine-tuning*) de Whisper small sobre 539 horas de audio abierto: 354 horas en tamil y 185 horas en inglés. El objetivo es ofrecer transcripción precisa en tamil e inglés indio en equipos sin GPU y sin conexión a internet.

El modelo convierte Whisper small —que en tamil tiene un error de caracteres muy alto (17-19 % CER en los conjuntos de prueba)— en un sistema con CER del 3-6 % en tamil con hablantes no vistos. Además, consigue el 253 MB en disco en cuantización int8, con una velocidad de 2,5 veces el tiempo real en 4 hilos de CPU y 528 MB de RAM.

Es relevante porque demuestra que un modelo de 244M bien entrenado y cuantizado puede superar a Whisper large-v3 (1,55B) en tamil por un margen amplio (CER ~4 % frente a ~11-14 %), manteniendo al mismo tiempo un rendimiento aceptable en inglés indio comparable a Whisper base. La licencia MIT facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a CTranslate2 |
| Parámetros totales | 244 millones |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 s de Whisper (uso recomendado en trozos de 15 s o menos) |
| Tipos de cuantización | int8 (CTranslate2; 253 MB en disco, 528 MB RAM) |
| Idiomas soportados | Tamil (ta) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo binario de CTranslate2; también admite uso mediante faster-whisper) |

Datos adicionales relevantes: tamaño del repositorio 0,2 GB, modelo base `openai/whisper-small`, librería `ctranslate2`, pipeline `automatic-speech-recognition`.

## Arquitectura y entrenamiento
Se parte de `openai/whisper-small`, un transformer encoder-decoder de 244M de parámetros con ventana de audio de 30 segundos. El autor lo ha convertido a formato CTranslate2 para su inferencia en CPU con cuantización int8. El modelo se ha entrenado sobre 539 horas de audio: 354 horas en tamil y 185 horas en inglés.

En el lado tamil, las fuentes son Mozilla Common Voice Tamil (67 h de train, CC0), AI4Bharat Kathbath (160 h de train, CC BY 4.0) e IISc-MILE Tamil ASR corpus de OpenSLR 127 (128 h de train, CC BY 2.0). En el lado inglés, LibriSpeech train-clean-100 (101 h, CC BY 4.0) y Mozilla Common Voice English con acento indio (85 h, CC0). Los conjuntos de test son Google FLEURS (tamil e inglés), Svarah (inglés indio) y particiones de test de los corpus anteriores, con la garantía de que ninguna frase de test ni hablante de test aparece en el entrenamiento. Los checkpoints se seleccionaron solo con datos de desarrollo.

Como innovación de robustez, el autor aplica *data augmentation* durante el entrenamiento: el 30 % de los clips se convierten en audio de línea telefónica (canal de 8 kHz) y otro 30 % se degradan con ruido de fondo de 10-15 dB. Esto explica los buenos resultados en los conjuntos simulados "phone line" y "10 dB noise". No se menciona uso de RLHF ni DPO; es un fine-tuning supervisado clásico de ASR con pérdida de entropía cruzada.

## Capacidades
- Reconocimiento automático del habla (transcripción a texto) en tamil e inglés con un único modelo.
- Ejecución en CPU sin GPU, con cuantización int8 y mediante CTranslate2/faster-whisper.
- Soporte de *batched inference* con `BatchedInferencePipeline` de faster-whisper y chunking de 15 s para audio largo.
- Robustez frente a audio telefónico simulado (8 kHz) y ruido de fondo simulado (10-15 dB).
- Detección de actividad de voz (VAD) integrada en el pipeline batch de faster-whisper.
- Soporte de timestamps opcionalmente desactivable (`without_timestamps=True`).
- No dispone de tool calling, function calling, agentes, visión, audio de entrada multimodal ni modo de razonamiento.

## Casos de uso
- Transcripción en el dispositivo de llamadas en tamil: el modelo se ha entrenado con un 30 % de audio convertido a canal telefónico de 8 kHz y obtiene CER del 5,74 % en Kathbath phone line; es adecuado para sistemas de atención al cliente o call centers desplegados en infraestructura sin GPU.
- Subtitulado y transcripción de vídeo de internet en tamil: con chunks de 15 s y VAD, el modelo procesa grabaciones de varios minutos con CER del 3,95-4,67 % en hablantes conocidos/no vistos de Kathbath; resulta útil para plataformas de contenido regional.
- Dictado y asistencia por voz en portátil: el modelo ocupa 253 MB y necesita 528 MB de RAM con RTF 0,40 en 4 hilos de CPU, por lo que cabe en un portátil estándar sin tarjeta gráfica.
- Anonimización y análisis de grabaciones de audio sin conexión: al ejecutarse totalmente en local con licencia MIT, se puede integrar en flujos de datos sensibles (sanitarios, legales) que no pueden enviar audio a la nube.
- Transcripción de entrevistas y notas de campo en tamil con ruido ambiental: el entrenamiento con 10-15 dB de ruido permite obtener CER del 6,03 % en Kathbath con 10 dB de ruido, frente al 24,24 % de Whisper small.
- Procesado de inglés indio para encuestas o reuniones: Svarah (inglés indio) obtiene WER del 13,76 % con el modelo, ligeramente mejor que Whisper base (13,89 %), lo que lo hace apto para transcripción de reuniones con acento indio.
- Transcripción de FLEURS tamil (habla leída multilingüe): CER del 9,61 % excluyendo clips con dígitos, adecuado para conjuntos de evaluación multilingües o investigación comparativa.

## Benchmarks y rendimiento

Resultados de transcripción en tamil (CER %, menor es mejor; CPU int8, beam 5, VAD activado):

| Conjunto de prueba | ADA-STT v1.0 (244M) | ADA-STT v0.1 (74M) | Whisper large-v3 (1,55B) | Whisper small (244M) |
|---|---|---|---|---|
| Common Voice ta | 5,78 | 7,00 | 10,98 | 17,62 |
| Kathbath, hablantes no vistos | 4,67 | 5,12 | 11,33 | 19,05 |
| Kathbath, hablantes conocidos | 3,95 | 4,47 | 11,04 | 18,51 |
| IISc-MILE, hablantes no vistos | 4,01 | 4,55 | 13,79 | 19,66 |
| IISc-MILE, hablantes conocidos | 2,90 | 3,13 | 11,47 | 18,99 |
| FLEURS ta, clips sin dígitos | 9,61 | 10,68 | 16,07 | 27,49 |
| Kathbath, línea telefónica | 5,74 | 6,54 | 13,00 | 20,86 |
| Kathbath, ruido 10 dB | 6,03 | 7,52 | 14,19 | 24,24 |
| Kathbath, teléfono + ruido | 5,93 | 7,20 | 13,99 | 23,40 |
| IISc-MILE, línea telefónica | 4,37 | 4,82 | 14,52 | 20,22 |

FLEURS tamil con todos los clips (incluidos los que tienen dígitos): CER 14,01 (v0.1: 15,25). Si se convierten las palabras numéricas del modelo a dígitos: CER 11,40 (v0.1: 12,68). En clips de silencio o ruido sin habla, el 0 % genera texto.

Resultados en inglés (WER %, menor es mejor; mismo entorno):

| Conjunto de prueba | ADA-STT v1.0 (244M) | Whisper base (74M) |
|---|---|---|
| Svarah (inglés indio) | 13,76 | 13,89 |
| Svarah, clips sin dígitos | 11,30 | 11,66 |
| FLEURS en | 8,99 | 9,32 |
| FLEURS en, clips sin dígitos | 7,28 | 8,30 |
| Svarah, línea telefónica | 15,95 | 17,71 |

Velocidad: RTF 0,40 en CPU de portátil con 4 hilos e int8 (5 s de audio en ~2,0 s). Una grabación de 3 minutos obtiene CER del 3,3 %. Whisper large-v3 ejecutado en la misma CPU tiene RTF 1,65 (más lento que el tiempo real).

## Requisitos de hardware
- VRAM: no requiere GPU; modelo en CPU con 528 MB de RAM en cuantización int8 (253 MB en disco).
- GPU recomendadas: ninguna obligatoria; al ser CTranslate2 int8, si se usa GPU, cualquier GPU NVIDIA Ampere o superior (RTX 4090, A100, H100) puede acelerar la inferencia, aunque el modelo está pensado para CPU.
- Cabida en GPU de consumo: sí, ocupa menos de 1 GB en cualquier GPU consumer; también funciona en Raspberry Pi o portátiles de bajos recursos (no se aportan mediciones para esos dispositivos).
- Opciones de despliegue: CTranslate2 (nativo), faster-whisper (`WhisperModel` y `BatchedInferencePipeline`), la CLI `ada-stt` del paquete `ada-speech`, o cualquier runtime compatible con CTranslate2. No hay pesos GGUF; llama.cpp no es aplicable.
- Latencia y throughput: RTF 0,40 en 4 hilos de CPU (≈2,5× tiempo real). No se aportan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v1.0 | 244M | Ventana Whisper de 30 s (chunks recomendados de 15 s) | CER 2,90-9,61 % en los tests tamil | MIT | Hugging Face |
| ADA-STT Tamil v0.1 | 74M | Ventana Whisper (modelo base) | CER 3,13-10,68 %, solo tamil, 78 MB y 3× más rápido | MIT | Hugging Face |
| Whisper large-v3 | 1,55B | Ventana Whisper de 30 s | CER 10,98-16,07 % en tamil | MIT | Hugging Face / OpenAI |
| Whisper small (original) | 244M | Ventana Whisper de 30 s | CER 17,62-27,49 % en tamil | MIT | Hugging Face / OpenAI |
| Whisper base | 74M | Ventana Whisper de 30 s | Base para inglés indio: WER 13,89 % en Svarah | MIT | Hugging Face / OpenAI |

## Limitaciones y advertencias
- Los números salen como palabras en tamil (por ejemplo, இருபத்தி நான்கு en lugar de 24) y no hay puntuación; esto penaliza la evaluación en FLEURS con dígitos (14,01 % frente a 11,40 % tras convertir a dígitos).
- Entrenado con habla leída; las llamadas reales, las conversaciones solapadas y los acentos muy marcados no se han probado. Los resultados de línea telefónica y ruido son simulados.
- No se ha probado el cambio de idioma dentro de una misma frase (code-switching tamil-inglés).
- El audio largo funciona con trozos de 15 s; solo se ha probado en grabaciones de varios minutos, no de horas.
- El modelo está pensado para frases individuales; conviene activar VAD y dividir el audio en chunks de 15 s o menos.
- No se aportan datos sobre sesgos demográficos ni sobre riesgo de alucinación en clips de habla; en silencio o ruido sin habla, el 0 % de los clips genera texto, pero no se detallan comportamientos en otras condiciones adversas.
- La licencia MIT permite uso comercial sin restricciones; hay que mantener el aviso de copyright de la licencia para los pesos (la model card se corta en "Model weigh…").
- Se debe declarar el idioma explícitamente (`language="ta"` o `language="en"`); no se proporciona detección automática de idioma documentada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Modelo anterior ADA-STT Tamil v0.1: https://huggingface.co/abishek-aiml/ada-stt-tamil-74m
- Modelo base Whisper small (OpenAI): https://huggingface.co/openai/whisper-small
- Paper Whisper: https://arxiv.org/abs/2212.04356 (referencia general de la arquitectura; no aparece en las etiquetas del modelo)
- Paper Wav2Vec 2.0 (arxiv:2006.11477; referencia citada en etiquetas arXiv:2207.13331, no disponible en la información)
- Librería CTranslate2: https://github.com/OpenNMT/CTranslate2
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Paquete `ada-speech`: `pip install -U ada-speech` (repositorio no indicado en la información)
