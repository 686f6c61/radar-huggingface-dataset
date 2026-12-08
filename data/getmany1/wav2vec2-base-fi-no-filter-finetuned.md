# GetmanY1/wav2vec2-base-fi-no-filter-finetuned

## Resumen

wav2vec2-base-fi-no-filter-finetuned es un modelo de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad de Aalto. Se trata de un checkpoint de ablación: forma parte del estudio sobre filtrado de datos de preentrenamiento que acompaña al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". El modelo parte de un wav2vec 2.0 Base preentrenado sobre 890 000 horas de audio de archivo de radio y televisión finlandeses, sin ningún filtrado adicional más allá de la detección de actividad de voz y la deduplicación por transcripción.

La arquitectura es la clásica de wav2vec 2.0 Base: 12 capas de transformer con dimensión oculta 768 y 3072 en la capa feed-forward, lo que suma 94,4 millones de parámetros. Sobre esa base se aplicó un ajuste fino con CTC (Connectionist Temporal Classification) usando 4600 horas de habla transcrita procedente del corpus del Parlamento finlandés y de Lahjoita puhetta. La entrada es audio mono a 16 kHz sin normalización.

Su relevancia es metodológica más que práctica: el autor lo publica explícitamente para comparar con los demás modelos de la ablación de filtrado y recomienda usar los modelos principales del artículo para uso general. Aun así, sus cifras de WER (13,65 % en FLEURS, 14,59 % en Common Voice) lo sitúan como un ASR finlandés competitivo dentro de su categoría de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, 768/3072) con cabecera CTC |
| Parametros totales | 94.397.858 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la longitud del audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch/transformers) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; checkpoint original en fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un codificador convolucional de características que procesa la forma de onda a 16 kHz, seguido de 12 capas de transformer con dimensión 768 y feed-forward de 3072. El preentrenamiento es auto-supervisado (objetivo contrastivo tipo wav2vec 2.0) sobre 890 000 horas de audio de archivo de la Radio and Television Archive de la Agencia Finlandesa de Artes y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el material pasó por detección de actividad de voz y deduplicación basada en transcripciones, pero sin filtrado adicional (de ahí el sufijo "no-filter").

El preentrenamiento se realizó con 125 000 actualizaciones, tasa de aprendizaje 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPUs. El ajuste fino posterior es CTC sobre 4600 horas transcritas del Parlamento finlandés y Lahjoita puhetta, durante 16 000 actualizaciones, con el codificador convolucional congelado. La entrada se procesa con `do_normalize=False`.

## Capacidades

- Reconocimiento automático del habla en finlandés a partir de audio mono a 16 kHz.
- Transcripción de audio de dominio público, radio, televisión y parlamento.
- Decodificación CTC con vocabulario de caracteres (diccionario `dict.ltr.txt` en el checkpoint fairseq).
- Integración nativa con `transformers` mediante `Wav2Vec2ForCTC` y `Wav2Vec2Processor`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio más allá de ASR.
- Capacidad multilingüe limitada al finlandés.

## Casos de uso

- Transcripción de archivos audiovisuales finlandeses: el modelo está entrenado sobre radio y televisión pública, por lo que es adecuado para digitalizar y transcribir fondos de archivo de KUVI/KAVI.
- Subtitulado automático de contenido en finlandés: con WER de 13,65 % en FLEURS, sirve como primera pasada para generar subtítulos que luego se revisan manualmente.
- Análisis de sesiones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandés, lo que lo hace idóneo para transcribir y minar debates políticos.
- Investigación en tecnologías del habla: al ser un checkpoint de ablación, se usa para reproducir los experimentos de filtrado del artículo y comparar el impacto del filtrado de datos.
- Generación de datasets etiquetados: puede transcribir grandes volúmenes de audio finlandés para construir corpus de entrenamiento de otros modelos.
- Prototipado de asistentes de voz en finlandés: con 94 M de parámetros es ligero y puede desplegarse en servidores modestos para pruebas de concepto.
- Evaluación comparativa de ASR finlandés: sirve como referencia base frente a los modelos filtrados de la misma colección.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras el ajuste fino sobre 4600 horas transcritas (Figura 1 del artículo). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación) ← este modelo | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificación de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, τ = −0,30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, τ = −0,25 | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, τ = −0,20 | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| Confianza, τ = −0,15 | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, τ = −0,10 | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (94 M de parámetros); menos de 500 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para audios cortos.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en placas integradas.
- Opciones de despliegue: `transformers` (PyTorch), fairseq para el checkpoint original, y potencialmente ONNX Runtime o TorchScript para producción.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo Base, se espera throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-no-filter-finetuned | 94 M | fi | 13,65 % | Apache 2.0 | Hugging Face |
| GetmanY1/wav2vec2-base-fi-confidence-tau-0.10 (misma colección) | 94 M | fi | 11,67 % | Apache 2.0 | Hugging Face |
| Modelos principales de la colección wav2vec2-fi-471k | no disponible | fi | no disponible | Apache 2.0 | Hugging Face |
| Whisper (OpenAI, small/medium) | 244 M / 769 M | multilingüe (incl. fi) | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

## Limitaciones y advertencias

- Es un checkpoint de ablación: el propio autor recomienda usar los modelos principales de la colección para uso general.
- Solo reconoce finlandés; no es multilingüe.
- Sin filtrado de datos de preentrenamiento, el modelo puede haber absorbido ruido, música o habla no finlandesa presente en el archivo original, lo que se refleja en un WER superior al de los modelos filtrados.
- Riesgo de errores en nombres propios, siglas y terminología especializada.
- No dispone de puntuación ni capitalización nativas (salida CTC a nivel de carácter).
- Requiere audio a 16 kHz mono y `do_normalize=False` para reproducir los resultados publicados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los corpus de origen (KUVI, VoxPopuli, Lahjoita puhetta) si se redistribuyen datos derivados.
- No hay datos publicados sobre sesgos demográficos o dialectales específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-no-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-no-filter
- Colección de modelos wav2vec2 finlandeses: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
