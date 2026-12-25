# abishek-aiml/ada-stt-tamil-74m

## Resumen

ADA-STT Tamil v0.1 es un modelo de reconocimiento automático del habla (ASR) especializado en tamil, desarrollado por el usuario abishek-aiml. Parte de Whisper base de OpenAI (74 millones de parámetros) y ha sido ajustado de forma supervisada sobre 354 horas de audio abierto en tamil procedente de 766 hablantes, con el objetivo de ofrecer transcripción precisa en una única lengua de bajos recursos y ejecutable en CPU convencional.

El modelo se distribuye en formato CTranslate2 cuantizado a int8 (78 MB), lo que permite inferencia sin GPU a una velocidad unas 7 veces superior al tiempo real con 4 hilos de CPU y un consumo aproximado de 256 MB de RAM. Su propuesta diferencial es combinar un tamaño reducido con una tasa de error de caracteres (CER) entre el 3 % y el 7 % en conjuntos de prueba en tamil con hablantes no vistos durante el entrenamiento.

Es relevante ahora porque demuestra que un ajuste cuidadoso y datos de dominio (incluyendo audio simulado de línea telefónica y ruido) permiten que un modelo de 74 millones supere en tamil a Whisper large-v3, unas 20 veces más grande, lo que abre la puerta a despliegues de ASR tamil en portátiles y servidores sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 74 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (recomendado trocear en segmentos de 15 s o menos) |
| Tipos de cuantizacion | int8 (CTranslate2); pesos en float16/int8 segun exportacion a CTranslate2 |
| Idiomas soportados | Tamil (ta); el audio en ingles debe derivarse al Whisper base original |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin), 78 MB en int8; compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper base de OpenAI, un transformer encoder-decoder con 74 millones de parámetros diseñado para transcripcion de voz, y se ha exportado a CTranslate2 para inferencia optimizada en CPU con faster-whisper. El ajuste fino se realizo sobre 354 horas de audio tamil de 766 hablantes procedentes de Mozilla Common Voice Tamil (CC0 1.0), AI4Bharat Kathbath (CC BY 4.0) e IISc-MILE Tamil ASR corpus de OpenSLR 127 (CC BY 2.0), complementado con 22.000 clips de LibriSpeech train-clean-100 en ingles (CC BY 4.0) para preservar cierta capacidad multilingue. Google FLEURS (tamil) se reservo exclusivamente para prueba.

Durante el entrenamiento se aplicaron aumentos de datos: un 30 % de los clips se transformaron en audio simulado de linea telefonica (canal de 8 kHz) y otro 30 % recibieron ruido de fondo entre 10 y 15 dB. La seleccion de checkpoints se hizo solo con el conjunto de desarrollo y se garantizo que ninguna frase ni hablante de prueba apareciera en entrenamiento. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion; se trata de un ajuste supervisado clasico con metrica CER/WER.

## Capacidades

- Transcripcion de voz a texto en tamil para audio de voz leida y conversacional.
- Robustez ante audio de linea telefonica simulada (8 kHz) y ruido de fondo de 10 a 15 dB.
- Deteccion de voz integrada mediante el pipeline batcheado de faster-whisper (VAD); clips de silencio o ruido sin habla producen 0 % de texto en las pruebas.
- Segmentacion y transcripcion por lotes con `BatchedInferencePipeline` (beam 5, batch 4, chunk 15 s).
- Ejecucion 100 % local en CPU, sin conexion a internet.
- Salida sin puntuacion y con numeros escritos como palabras tamil (por ejemplo, இருபத்தி நான்கு en lugar de 24).
- Multilingue limitado: solo tamil es el idioma objetivo; para ingles se recomienda el Whisper base original.

## Casos de uso

- Atencion telefonica en tamil: el modelo se entrena con audio simulado de canal telefonico de 8 kHz (CER 6,53 en Kathbath phone line y 4,82 en IISc-MILE phone line), lo que lo hace adecuado para grabar y transcribir llamadas de call center sin infraestructura GPU.
- Transcripcion de reuniones y entrevistas en portatiles: con 78 MB en int8 y 256 MB de RAM puede ejecutarse en cualquier equipo de desarrollo; troceando en bloques de 15 s se procesa audio de varios minutos con CER del 4,1 % en una grabacion de 3 minutos.
- Subtitulado y archivado de contenido en tamil: integrable en pipelines de procesamiento por lotes mediante faster-whisper y VAD, generando transcripciones sin puntuacion que luego pueden postprocesarse.
- Investigacion linguistica y corpus: sirve como base para construir corpus etiquetados en tamil o para estudiar variacion dialectal con hablantes no vistos (CER 5,12 en Kathbath con hablantes nuevos).
- Asistentes de voz offline para aplicaciones locales: al no requerir red ni GPU, encaja en asistentes de escritorio o aplicaciones de accesibilidad que transcriben dictado en tamil en tiempo real (RTF 0,13 en CPU de portatil con 4 hilos).
- Preprocesado para modelos de lenguaje: transcripcion previa a un LLM en tamil para resumir, buscar o clasificar audio; la salida sin puntuacion exige una etapa de normalizacion.
- Evaluacion comparativa de ASR en lenguas indias: util como linea base ligera frente a Whisper small, large-v3-turbo y large-v3 en tamil, con CER claramente inferior a todos ellos.

## Benchmarks y rendimiento

CER (%) sobre listas de prueba fijas, CPU de portatil, int8, beam 5, VAD activado. "Unseen" indica hablantes no presentes en entrenamiento.

| Conjunto de prueba | ADA-STT v0.1 (74M) | Whisper large-v3 (1,55B) | Whisper large-v3-turbo (809M) | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|---|---|
| Common Voice ta | 7,05 | 10,98 | 17,30 | 17,62 | 27,96 |
| Kathbath, hablantes no vistos | 5,12 | 11,33 | 15,92 | 19,05 | 32,02 |
| Kathbath, hablantes conocidos | 4,47 | 11,04 | 15,82 | 18,51 | 31,51 |
| IISc-MILE, hablantes no vistos | 4,54 | 13,79 | 16,58 | 19,66 | 30,62 |
| IISc-MILE, hablantes conocidos | 3,13 | 11,47 | 16,03 | 18,99 | 28,06 |
| FLEURS ta, clips sin digitos | 10,68 | 16,07 | 28,56 | 27,49 | 44,93 |
| Kathbath, linea telefonica | 6,53 | 13,00 | 18,32 | 20,86 | 35,86 |
| Kathbath, ruido 10 dB | 7,52 | 14,19 | 19,91 | 24,24 | 39,37 |
| Kathbath, linea telefonica y ruido | 7,18 | 13,99 | 19,64 | 23,40 | 39,08 |
| IISc-MILE, linea telefonica | 4,82 | 14,52 | 16,14 | 20,22 | 31,54 |

Metricas adicionales publicadas por el autor:

- Clips de silencio o ruido sin voz: 0 % generaron texto.
- Velocidad en CPU de portatil con 4 hilos e int8: factor de tiempo real 0,13 (5 s de audio en aproximadamente 0,65 s); Whisper large-v3 en la misma CPU tiene RTF 1,65.
- Grabacion de 3 minutos: CER 4,1 %.

## Requisitos de hardware

- Memoria: aproximadamente 256 MB de RAM en inferencia con el modelo int8 de 78 MB.
- GPU: no requiere GPU; el autor lo posiciona explicitamente para CPU. Es compatible con GPU mediante faster-whisper slo si se configura el dispositivo correspondiente, aunque no hay datos de rendimiento en GPU.
- GPU de consumo: cabe sobradamente en cualquier GPU de consumo (por ejemplo RTX 4090) si se desea ejecutar en CUDA, pero no es el caso de uso principal.
- CPU: funciona en cualquier portatil moderno; RTF 0,13 con 4 hilos.
- Despliegue: libreria `ada-speech` (`pip install ada-speech`, comando `ada-stt`), faster-whisper (`WhisperModel` y `BatchedInferencePipeline`) y, por el formato CTranslate2, herramientas compatibles con CTranslate2. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 5 s de audio en unos 0,65 s con 4 hilos de CPU en int8; el autor recomienda chunks de 15 s o menos con VAD activado.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma objetivo | CER aproximado en tamil (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v0.1 | 74M | Tamil | 3,1-10,7 segun conjunto | MIT | Hugging Face (CTranslate2, 240 descargas) |
| Whisper base | 74M | Multilingue | 28,0-44,9 | MIT | OpenAI / Hugging Face |
| Whisper small | 244M | Multilingue | 17,6-27,5 | MIT | OpenAI / Hugging Face |
| Whisper large-v3-turbo | 809M | Multilingue | 15,8-28,6 | MIT | OpenAI / Hugging Face |
| Whisper large-v3 | 1,55B | Multilingue | 11,0-16,1 | MIT | OpenAI / Hugging Face |

La comparativa se limita a los modelos Whisper evaluados por el autor en la model card; no se dispone de datos frente a otros ASR especializados en lenguas indias como AI4Bharat IndicWav2Vec en la informacion proporcionada.

## Limitaciones y advertencias

- Los numeros se transcriben como palabras tamil y la salida carece de puntuacion; no es apto para transcripcion literal con cifras y signos sin una etapa de postprocesado.
- Entrenado sobre voz leida: llamadas reales, hablantes que se solapan y dialectos muy marcados no han sido evaluados; las pruebas de telefono y ruido son simuladas.
- Oraciones que mezclan tamil e ingles no se han probado.
- Audio largo: solo validado con trozos de 15 s y grabaciones de unos pocos minutos; no hay pruebas con horas de audio.
- Con ventanas estandar de 30 s el modelo omite frases completas, segun advierte el propio autor; es obligatorio activar VAD y trocear.
- Solo tamil: para audio en ingles rinde peor que el Whisper base original y el autor recomienda usar el modelo base para ese idioma.
- Licencia MIT en pesos, heredada de Whisper, pero la atribucion de los conjuntos de datos (Common Voice CC0, Kathbath CC BY 4.0, IISc-MILE CC BY 2.0, LibriSpeech CC BY 4.0, FLEURS CC BY 4.0) debe respetarse.
- Riesgo de alucinacion y sesgo: no se documentan analisis especificos de sesgo; al derivar de Whisper base conviene validar en produccion sobre el dominio concreto y revisar clips sin voz.
- Modelo con pocas descargas (240) y 4 likes: comunidad reducida, sin garantia de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-74m
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper IISc-MILE Tamil/Kannada (arXiv:2207.13331): https://arxiv.org/abs/2207.13331
- Paper IISc-MILE Tamil/Kannada (arXiv:2207.13333): https://arxiv.org/abs/2207.13333
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- AI4Bharat Kathbath: https://huggingface.co/datasets/ai4bharat/kathbath
- IISc-MILE Tamil ASR corpus (OpenSLR 127): https://www.openslr.org/127/
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
