# abishek-aiml/ada-stt-tamil-244m

## Resumen

ADA-STT Tamil v1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en tamil e inglés, desarrollado por el usuario abishek-aiml. Se trata de un fine-tuning de openai/whisper-small (244 millones de parámetros) convertido a formato CTranslate2 para inferencia eficiente en CPU mediante faster-whisper. El modelo resuelve el problema del reconocimiento de voz en tamil con alta precisión en hardware de consumo, sin necesidad de GPU ni conexión a internet.

La propuesta diferencial es su rendimiento en tamil: reduce el error de caracteres (CER) a cifras de un solo dígito en múltiples conjuntos de test con hablantes no vistos, superando ampliamente tanto a Whisper small original como a Whisper large-v3 en esta lengua. Además, unifica tamil e inglés en un único modelo, a diferencia de su versión anterior (v0.1, 74M) que derivaba el inglés a Whisper estándar.

El modelo está entrenado sobre 539 horas de audio abierto (354 h de tamil, 185 h de inglés), con simulación de canal telefónico y ruido de fondo en el 30 % de los clips. Su tamaño es de 253 MB en int8 y requiere 528 MB de RAM, con un factor de tiempo real de 0.40 en 4 hilos de CPU. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a CTranslate2 |
| Parametros totales | 244 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (arquitectura Whisper); recomendado fragmentar en trozos de 15 segundos o menos |
| Tipos de cuantizacion | int8 (CTranslate2); el repo incluye pesos en formato CTranslate2 |
| Idiomas soportados | Tamil (ta), inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido); modelo base en safetensors (openai/whisper-small) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper small de OpenAI, un transformer encoder-decoder con 244 millones de parámetros diseñado para ASR multilingüe. La conversión a CTranslate2 permite ejecutar la inferencia con cuantización int8 en CPU, reduciendo el peso a 253 MB y habilitando un rendimiento de aproximadamente 2.5 veces más rápido que el tiempo real en 4 hilos. El pipeline recomendado es faster-whisper con `BatchedInferencePipeline`, VAD activado y fragmentación en chunks de 15 segundos.

El entrenamiento utilizó 539 horas de audio: 354 horas de tamil provenientes de Mozilla Common Voice Tamil (67 h de entrenamiento), AI4Bharat Kathbath (160 h) e IISc-MILE Tamil ASR corpus (128 h); y 185 horas de inglés de LibriSpeech train-clean-100 (101 h) y Common Voice English con acentos indios (85 h). Durante el entrenamiento, el 30 % de los clips se transformaron en audio de línea telefónica (canal de 8 kHz) y otro 30 % recibió ruido de fondo de 10 a 15 dB. Los checkpoints se seleccionaron únicamente con datos de desarrollo, y ningún hablante o frase de test aparece en entrenamiento. No se menciona el uso de RLHF ni DPO; se trata de un fine-tuning supervisado convencional sobre el modelo base.

## Capacidades

- Transcripción de voz a texto en tamil e inglés con un único modelo.
- Reconocimiento robusto en audio telefónico simulado (8 kHz) y con ruido de fondo (10-15 dB).
- Detección de actividad de voz (VAD) integrada en el pipeline de faster-whisper, con 0 % de texto generado en clips de silencio o ruido sin habla.
- Manejo de audio largo mediante fragmentación en chunks de 15 segundos.
- Ejecución en CPU sin GPU ni conexión a internet.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada a los dos idiomas entrenados (ta, en).

## Casos de uso

- Transcripción de reuniones y notas de voz en tamil: el modelo procesa audio grabado en portátil o móvil con un factor de tiempo real de 0.40, permitiendo transcribir una hora de audio en unos 24 minutos en CPU de 4 hilos, sin depender de servicios en la nube.
- Subtitulado de contenido audiovisual en tamil: adecuado para generar subtítulos de vídeos con habla leída o semi-espontánea, con un CER de 4-6 % en hablantes no vistos, suficiente para revisión humana posterior.
- Atención al cliente en centros de llamadas: el entrenamiento con canal telefónico simulado (CER 5.74 % en Kathbath phone line) lo hace apto para transcribir grabaciones de call center en tamil, aunque requiere validación con audio telefónico real.
- Procesamiento de corpus de investigación lingüística: permite transcribir grandes volúmenes de audio tamil de forma local y económica, facilitando anotación y análisis sin costes de API.
- Asistentes de voz embebidos en dispositivos sin conectividad: al ejecutarse en CPU con 528 MB de RAM y sin internet, puede integrarse en aplicaciones de escritorio o sistemas embebidos con recursos limitados.
- Transcripción bilingüe tamil-inglés en entornos educativos o administrativos de la India: un solo modelo cubre ambos idiomas, simplificando el despliegue en contextos donde se alternan lenguas (aunque la mezcla intra-frase no está probada).
- Generación de actas y documentación a partir de audio en inglés con acento indio: con un WER de 13.76 % en Svarah y 8.99 % en FLEURS en, es viable para borradores que luego se revisan.

## Benchmarks y rendimiento

Resultados en tamil (CER %, menor es mejor), CPU de portátil, int8, beam 5, VAD activado:

| Test set | ADA-STT v1.0 (244M) | ADA-STT v0.1 (74M) | Whisper large-v3 (1.55B) | Whisper small (244M) |
|---|---|---|---|---|
| Common Voice ta | 5.78 | 7.00 | 10.98 | 17.62 |
| Kathbath, hablantes no vistos | 4.67 | 5.12 | 11.33 | 19.05 |
| Kathbath, hablantes conocidos | 3.95 | 4.47 | 11.04 | 18.51 |
| IISc-MILE, hablantes no vistos | 4.01 | 4.55 | 13.79 | 19.66 |
| IISc-MILE, hablantes conocidos | 2.90 | 3.13 | 11.47 | 18.99 |
| FLEURS ta, sin dígitos | 9.61 | 10.68 | 16.07 | 27.49 |
| Kathbath, línea telefónica | 5.74 | 6.54 | 13.00 | 20.86 |
| Kathbath, ruido 10 dB | 6.03 | 7.52 | 14.19 | 24.24 |
| Kathbath, teléfono y ruido | 5.93 | 7.20 | 13.99 | 23.40 |
| IISc-MILE, línea telefónica | 4.37 | 4.82 | 14.52 | 20.22 |

Resultados en inglés (WER %, menor es mejor):

| Test set | ADA-STT v1.0 (244M) | Whisper base (74M) |
|---|---|---|
| Svarah (inglés indio) | 13.76 | 13.89 |
| Svarah, sin dígitos | 11.30 | 11.66 |
| FLEURS en | 8.99 | 9.32 |
| FLEURS en, sin dígitos | 7.28 | 8.30 |
| Svarah, línea telefónica | 15.95 | 17.71 |

En FLEURS tamil con todos los clips (incluidos los que contienen dígitos), el CER es 14.01 (v0.1: 15.25); si se convierten las palabras numéricas del modelo a dígitos, baja a 11.40 (v0.1: 12.68).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU.
- RAM: 528 MB en inferencia con int8.
- Almacenamiento: 253 MB en disco (int8, CTranslate2).
- GPU recomendadas: no aplica; opcionalmente puede ejecutarse en GPU mediante faster-whisper, pero no es el objetivo del modelo.
- Cabe en cualquier CPU de consumo moderna; no requiere GPU dedicada.
- Opciones de despliegue: faster-whisper (recomendado, con `BatchedInferencePipeline`), paquete `ada-speech` (CLI y API Python), CTranslate2 directamente.
- Latencia y throughput: factor de tiempo real (RTF) de 0.40 en 4 hilos de CPU, es decir, 5 segundos de audio se transcriben en aproximadamente 2.0 segundos. Una grabación de 3 minutos obtiene un CER de 3.3 %. Whisper large-v3 en la misma CPU tiene un RTF de 1.65 (más lento que tiempo real).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | CER tamil (Common Voice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADA-STT Tamil v1.0 | 244M | 30 s por segmento (chunks de 15 s recomendados) | 5.78 | MIT | Hugging Face |
| ADA-STT Tamil v0.1 | 74M | 30 s por segmento | 7.00 | MIT | Hugging Face |
| Whisper small (original) | 244M | 30 s | 17.62 | MIT | OpenAI / Hugging Face |
| Whisper large-v3 | 1.55B | 30 s | 10.98 | MIT | OpenAI / Hugging Face |

Frente a Whisper large-v3, ADA-STT v1.0 obtiene mejor CER en tamil (5.78 vs 10.98 en Common Voice) con 6 veces menos parámetros y ejecución en CPU. Frente a Whisper small original, la mejora es de más del triple en precisión (5.78 vs 17.62). La versión v0.1 es más pequeña y rápida (78 MB, 3 veces más rápida) pero solo cubre tamil y tiene peor CER.

## Limitaciones y advertencias

- Los números se emiten como palabras en tamil (por ejemplo, இருபத்தி நான்கு en lugar de 24) y no hay puntuación.
- Entrenado con habla leída; llamadas telefónicas reales, solapamiento de hablantes y dialectos marcados no están probados. Los resultados de teléfono y ruido son simulados.
- No se ha probado con frases que mezclan tamil e inglés en una misma oración.
- El audio largo requiere fragmentación en chunks de 15 segundos; no se ha validado con grabaciones de duración arbitraria sin segmentar.
- Riesgo de alucinación en segmentos con ruido o habla ininteligible, aunque el VAD mitiga el texto en silencios (0 % en clips sin habla).
- Licencia MIT permite uso comercial sin restricciones, pero el modelo base Whisper small también es MIT, por lo que no hay conflicto.
- El rendimiento en inglés es similar a Whisper base (74M), no a Whisper small, por lo que para inglés puro podría ser preferible un modelo específico.
- No se han publicado datos sobre sesgos demográficos o de acento más allá de los conjuntos de test utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Modelo anterior v0.1: https://huggingface.co/abishek-aiml/ada-stt-tamil-74m
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (arXiv:2207.13331): https://arxiv.org/abs/2207.13331
- Paper de robustez de Whisper (arXiv:2207.13333): https://arxiv.org/abs/2207.13333
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paquete ada-speech: no disponible en la información proporcionada
- Dataset Common Voice: https://huggingface.co/datasets/mozilla-foundation/common_voice
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/kathbath
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
