# abishek-aiml/ada-stt-tamil-base

## Resumen

ADA-STT Tamil v0.1 es un modelo de reconocimiento automático del habla (ASR) especializado en tamil, desarrollado por el usuario abishek-aiml. Se trata de un ajuste fino de OpenAI Whisper base (74 millones de parámetros) sobre 354 horas de audio abierto en tamil procedente de 766 hablantes. El modelo se distribuye en formato CTranslate2 cuantizado a int8, lo que reduce el peso a unos 78 MB y permite inferencia en CPU de portátil sin GPU ni conexión a internet.

El problema que resuelve es la baja precisión de Whisper en tamil: el modelo base original obtiene tasas de error de carácter (CER) superiores al 27% en los conjuntos de prueba en tamil, mientras que este ajuste fino baja hasta el 3-7% en hablantes no vistos. Además, el modelo se ha entrenado con audio simulado de línea telefónica (8 kHz) y ruido de fondo (10-15 dB), lo que lo hace adecuado para escenarios de telefonía y entornos ruidosos.

Su relevancia actual radica en que demuestra que un modelo de 74M parámetros, ajustado con datos abiertos y desplegado en CPU, supera a Whisper large-v3 (1.550M parámetros, 20 veces más grande) en todos los conjuntos de prueba en tamil. El modelo está pensado para despliegue en producción sobre hardware modesto, con un factor de tiempo real (RTF) de 0,13 en 4 hilos de CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), convertido a CTranslate2 |
| Parámetros totales | 74 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s nativas; entrenado con frases sueltas y recomendado en fragmentos de 15 s o menos |
| Tipos de cuantización | int8 (CTranslate2); el modelo base admite otras cuantizaciones de CTranslate2 no documentadas en la model card |
| Idiomas soportados | Tamil (ta); para inglés se recomienda usar Whisper base original |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de OpenAI Whisper base, un transformer encoder-decoder con 74M parámetros diseñado originalmente para ASR multilingüe. La conversión a CTranslate2 con cuantización int8 reduce el tamaño a 78 MB y habilita inferencia eficiente en CPU mediante faster-whisper. No se documentan innovaciones arquitectónicas propias: el valor está en el ajuste fino y en el pipeline de despliegue.

El entrenamiento utilizó 354 horas de audio en tamil de 766 hablantes, procedente de Mozilla Common Voice Tamil (CC0 1.0), AI4Bharat Kathbath (CC BY 4.0) e IISc-MILE Tamil ASR corpus (OpenSLR 127, CC BY 2.0), complementado con 22.000 clips de LibriSpeech train-clean-100 en inglés (CC BY 4.0). Durante el entrenamiento, el 30% de los clips se convirtieron a audio de línea telefónica (8 kHz) y otro 30% recibió ruido de fondo (10-15 dB). Los checkpoints se seleccionaron únicamente con el conjunto de desarrollo y ningún hablante ni frase de test aparece en entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en tamil con tasas de error de carácter del 3-7% en hablantes no vistos.
- Robustez ante audio de línea telefónica simulada (8 kHz) y ruido de fondo de 10-15 dB.
- Detección de voz (VAD) integrada en el pipeline batched de faster-whisper, con 0% de texto generado en clips de silencio o ruido sin habla.
- Procesamiento por lotes (batch) con `BatchedInferencePipeline` para mayor throughput.
- Inferencia en CPU sin GPU ni conexión a internet.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.
- Capacidad multilingüe limitada: solo tamil; para inglés se recomienda el Whisper base original.

## Casos de uso

- Transcripción de reuniones y entrevistas en tamil: el modelo procesa audio en fragmentos de 15 s con VAD activo y un RTF de 0,13, por lo que una grabación de 3 minutos se transcribe en unos 23 segundos en CPU de portátil, con CER del 4,1%.
- Subtitulado automático de contenido audiovisual en tamil: la salida sin puntuación ni timestamps (si se desactivan) se puede postprocesar para generar subtítulos; la velocidad en CPU permite procesar lotes sin GPU.
- Atención al cliente telefónica: el entrenamiento con audio de línea telefónica simulada (8 kHz) y ruido de 10-15 dB hace que el modelo sea adecuado para transcribir llamadas grabadas en centros de contacto, con CER del 6,53% en el conjunto Kathbath phone line.
- Digitalización de archivos de audio históricos o de campo: el modelo funciona offline en CPU, lo que permite procesar grabaciones en entornos sin conectividad o con requisitos de privacidad estrictos.
- Aplicaciones de accesibilidad para hablantes de tamil: transcripción en tiempo casi real en portátiles modestos (256 MB de RAM) para personas con discapacidad auditiva.
- Preprocesamiento para pipelines de NLP en tamil: transcripción de audio a texto como paso previo a análisis de sentimiento, resumen o búsqueda, dado el bajo coste computacional del modelo.
- Investigación en ASR de bajos recursos: el modelo sirve como baseline reproducible con licencia MIT y datos abiertos para experimentos con tamil y otras lenguas dravídicas.

## Benchmarks y rendimiento

Tasas de error de carácter (CER %, menor es mejor) en listas de test fijas, CPU de portátil, int8, beam 5, VAD activo. "Unseen" indica hablantes no vistos en entrenamiento.

| Conjunto de test | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | Whisper large-v3-turbo (809M) | Whisper small (244M) | Whisper base (74M) |
|---|---|---|---|---|---|
| Common Voice ta | 7,05 | 10,98 | 17,30 | 17,62 | 27,96 |
| Kathbath, hablantes no vistos | 5,12 | 11,33 | 15,92 | 19,05 | 32,02 |
| Kathbath, hablantes conocidos | 4,47 | 11,04 | 15,82 | 18,51 | 31,51 |
| IISc-MILE, hablantes no vistos | 4,54 | 13,79 | 16,58 | 19,66 | 30,62 |
| IISc-MILE, hablantes conocidos | 3,13 | 11,47 | 16,03 | 18,99 | 28,06 |
| FLEURS ta, clips sin dígitos | 10,68 | 16,07 | 28,56 | 27,49 | 44,93 |
| Kathbath, línea telefónica | 6,53 | 13,00 | 18,32 | 20,86 | 35,86 |
| Kathbath, ruido 10 dB | 7,52 | 14,19 | 19,91 | 24,24 | 39,37 |
| Kathbath, línea telefónica y ruido | 7,18 | 13,99 | 19,64 | 23,40 | 39,08 |
| IISc-MILE, línea telefónica | 4,82 | 14,52 | 16,14 | 20,22 | 31,54 |

Velocidad: RTF 0,13 en CPU de portátil con 4 hilos e int8 (5 segundos de audio en unos 0,65 segundos). Whisper large-v3 tarda RTF 1,65 en la misma CPU. Grabación de 3 minutos: CER 4,1%. Clips de silencio o ruido sin habla: 0% generaron texto.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con unos 256 MB de RAM.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. En GPU podría ejecutarse vía faster-whisper, pero no se documentan requisitos.
- Cabe en cualquier portátil consumer: 78 MB en disco (int8) y 256 MB de RAM, con 4 hilos de CPU recomendados.
- Opciones de despliegue: faster-whisper (CTranslate2), pipeline `BatchedInferencePipeline`, paquete `ada-speech` (CLI `ada-stt` y API `ada.stt.Transcriber`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,13 con 4 hilos e int8; aproximadamente 7 veces más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER medio en tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v0.1 | 74M | Ventanas de 30 s (recomendado 15 s) | 3,13-10,68% | MIT | Hugging Face, CTranslate2 |
| Whisper base | 74M | Ventanas de 30 s | 27,96-44,93% | MIT | Hugging Face, múltiples formatos |
| Whisper small | 244M | Ventanas de 30 s | 17,62-27,49% | MIT | Hugging Face, múltiples formatos |
| Whisper large-v3 | 1.550M | Ventanas de 30 s | 10,98-16,07% | MIT | Hugging Face, múltiples formatos |
| Whisper large-v3-turbo | 809M | Ventanas de 30 s | 15,82-28,56% | MIT | Hugging Face, múltiples formatos |

## Limitaciones y advertencias

- Los números se transcriben como palabras en tamil (இருபத்தி நான்கு en lugar de 24) y no se genera puntuación.
- Entrenado con habla leída; no se han probado llamadas telefónicas reales, solapamiento de hablantes ni dialectos marcados. Los resultados de teléfono y ruido son simulados.
- No se han probado frases que mezclan tamil e inglés.
- El audio largo funciona con fragmentos de 15 s; probado en grabaciones de pocos minutos, no de horas. Con ventanas planas de 30 s el modelo omite frases completas.
- Riesgo de alucinación en clips sin habla: mitigado con VAD, pero no se documenta comportamiento sin VAD.
- Sesgos no documentados: no se detallan sesgos de género, edad o dialecto en la model card.
- Licencia MIT para los pesos, igual que Whisper; se solicita atribución a los conjuntos de datos de entrenamiento (Common Voice, Kathbath, IISc-MILE, LibriSpeech, FLEURS).
- Solo tamil: para inglés se debe usar Whisper base original, que es mucho mejor en ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-base
- Paper IISc-MILE (arXiv:2207.13331): https://arxiv.org/abs/2207.13331
- Paper IISc-MILE (arXiv:2207.13333): https://arxiv.org/abs/2207.13333
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- AI4Bharat Kathbath / IndicSUPERB: https://ai4bharat.org/
- IISc-MILE Tamil ASR corpus (OpenSLR 127): https://www.openslr.org/127/
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- OpenAI Whisper: https://github.com/openai/whisper
