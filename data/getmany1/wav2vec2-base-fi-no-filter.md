# GetmanY1/wav2vec2-base-fi-no-filter

## Resumen

wav2vec2-base-fi-no-filter es un modelo de representaciones de habla auto-supervisado basado en la arquitectura wav2vec 2.0 Base, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en habla de la Universidad de Aalto (Aalto Speech). Se trata de un checkpoint de preentrenamiento (no un modelo ASR listo para uso directo) entrenado sobre 890.000 horas de audio en finés procedente de archivos de radio y televisión, corpus parlamentarios y otras fuentes, con el objetivo de servir como extractor de características acústicas para tareas posteriores de reconocimiento automático del habla.

El modelo es relevante porque forma parte de un estudio a gran escala sobre filtrado de datos en el preentrenamiento de modelos de habla auto-supervisados. En concreto, este checkpoint corresponde a la ablación "sin filtrado" de la Figura 1 del paper "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", y existe principalmente como referencia comparativa frente a las variantes que aplican filtrado por identificación de idioma o por confianza. Los autores recomiendan explícitamente no usar este checkpoint para producción, sino los modelos principales del paper.

La arquitectura es un transformer wav2vec 2.0 Base de 12 capas con 95 millones de parámetros, dimensión oculta de 768 y feed-forward de 3072, entrenado con 125.000 actualizaciones sobre audio mono a 16 kHz. El modelo no incluye tokenizador ni cabeza CTC, por lo que requiere fine-tuning supervisado sobre habla transcrita para su uso en ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, hidden 768, FFN 3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la longitud de la señal, no documentada) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en fp32 y checkpoint fairseq) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un extractor convolucional de características sobre audio crudo que alimenta un transformer de 12 capas con dimensión oculta 768 y capa feed-forward de 3072. El preentrenamiento es auto-supervisado mediante enmascaramiento de representaciones latentes y una pérdida contrastiva, sin necesidad de transcripciones. La entrada es audio mono a 16 kHz con `do_normalize=False`.

Los datos de preentrenamiento provienen del archivo de radio y televisión de la agencia finlandesa de artes y cultura KUVI (antes Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el material pasó por detección de actividad de voz (VAD) y deduplicación basada en transcripciones, pero en esta variante no se aplicó ningún filtrado adicional, reteniéndose el 100% de las 890.000 horas. El entrenamiento consistió en 125.000 actualizaciones con tasa de aprendizaje 6e-4, usando aproximadamente 3 minutos de audio por GPU en 512 GPUs. El código y las configuraciones están disponibles en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas a partir de audio en finés a 16 kHz.
- Base para fine-tuning en reconocimiento automático del habla (ASR) sobre habla transcrita.
- Aprendizaje de representaciones fonéticas y prosódicas útiles para tareas de habla descendentes.
- Uso potencial como extractor de características para clasificación de audio, detección de emociones o identificación de hablante, previo fine-tuning.
- No incluye cabeza CTC ni tokenizador: no genera transcripciones por sí mismo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingüe limitada al finés; no se documenta transferencia a otras lenguas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Investigación en preentrenamiento de habla auto-supervisado: sirve como punto de comparación en estudios de ablación sobre filtrado de datos, replicando la Figura 1 del paper con las mismas condiciones de entrenamiento.
- Fine-tuning para ASR en finés: partiendo de este checkpoint y del conjunto transcrito de 4,6K horas, se puede entrenar un modelo de reconocimiento del habla con una cabeza CTC o un decodificador seq2seq.
- Extracción de embeddings para análisis fonético: los vectores de las capas del transformer pueden usarse para estudiar la estructura fonética del finés en corpus de broadcast.
- Detección de habla y segmentación: las representaciones latentes sirven como entrada a clasificadores de actividad de voz o de cambio de hablante.
- Evaluación de robustez frente a ruido: al haberse entrenado sin filtrado, el modelo conserva material ruidoso que puede ser útil para estudiar el efecto del ruido en las representaciones aprendidas.
- Reproducibilidad de experimentos: al incluir el checkpoint fairseq original, permite reproducir exactamente el entrenamiento y comparar con las variantes filtradas del mismo estudio.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras fine-tuning sobre el conjunto transcrito de 4,6K horas, según la Figura 1 del paper. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación), este modelo | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificación de idioma | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, τ = −0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, τ = −0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, τ = −0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, τ = −0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, τ = −0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

El checkpoint sin filtrado obtiene los peores resultados de la ablación en los cuatro conjuntos, lo que sugiere que el filtrado por confianza con τ = −0.10 es la mejor estrategia en este estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 95M parámetros en fp32, ocupa aproximadamente 380 MB de pesos; en fp16 unos 190 MB. La memoria adicional depende de la longitud del audio de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia; para fine-tuning se recomienda RTX 4090, A100 o H100 según el tamaño del lote y la longitud del audio.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia; para fine-tuning con lotes grandes se recomienda 24 GB o más.
- Opciones de despliegue: transformers (Wav2Vec2Model), fairseq (checkpoint original), y exportación a ONNX o TorchScript para producción. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no son adecuados para modelos de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos | WER FLEURS (fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-no-filter | 95M | 890K h sin filtrado | 13.65 | Apache 2.0 | Hugging Face |
| GetmanY1/wav2vec2-base-fi (confianza τ=−0.10) | 95M | 53% de 890K h filtradas | 11.67 | Apache 2.0 | Hugging Face (colección del paper) |
| wav2vec 2.0 Base original (Facebook) | 95M | 960 h LibriSpeech (inglés) | no comparable (otro idioma) | MIT | Hugging Face / fairseq |
| XLS-R (Facebook) | 300M–2B | 436K h multilingüe | no disponible para finés en esta ficha | MIT | Hugging Face |

La comparación directa más relevante es con las otras variantes del mismo paper, ya que comparten arquitectura, datos y protocolo de evaluación. Frente a wav2vec 2.0 Base original, este modelo está especializado en finés y entrenado con tres órdenes de magnitud más de audio, pero no es directamente comparable por idioma y dominio.

## Limitaciones y advertencias

- No es un modelo ASR listo para uso: carece de tokenizador y cabeza CTC; requiere fine-tuning supervisado.
- Los autores recomiendan no usar este checkpoint para uso general, sino los modelos principales de la colección del paper.
- Al no aplicar filtrado, el modelo se entrenó con material potencialmente ruidoso, con solapamiento de hablantes o con segmentos de baja calidad, lo que se refleja en un WER peor que las variantes filtradas.
- Sesgos conocidos: no documentados explícitamente, pero el corpus de broadcast y parlamentario puede sobrerrepresentar registros formales y variedades estándar del finés.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero un fine-tuning descuidado puede producir transcripciones plausibles incorrectas.
- Limitación de idioma: solo finés; no se documenta rendimiento en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no es utilizable directamente en producción sin fine-tuning.
- Caveat de producción: el checkpoint fairseq incluido puede requerir versiones específicas de fairseq para cargarse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-no-filter
- Paper: https://arxiv.org/abs/2610.13102
- Colección de modelos del paper: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
