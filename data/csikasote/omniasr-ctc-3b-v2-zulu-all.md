# csikasote/omniASR-CTC-3B-v2-Zulu-All

## Resumen

omniASR-CTC-3B-v2-Zulu-All es un modelo de reconocimiento automático del habla (ASR) especializado en isiZulu, una de las lenguas oficiales de Sudáfrica. Se trata de un ajuste fino del checkpoint facebook/omniASR-CTC-3B, que a su vez deriva del sistema OmniLingual ASR de Meta (fairseq2), convertido al formato de Hugging Face `transformers` como `Wav2Vec2ForCTC`. El autor del ajuste es csikasote, vinculado al repositorio uctnlp (University of Cape Town NLP), y lo publica bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: la escasez de sistemas ASR de calidad para lenguas de bajos recursos como el isiZulu. Frente a soluciones multilingües genéricas, este checkpoint se ha entrenado sobre la totalidad de los datos de ASR en isiZulu disponibles en la mezcla del autor, lo que lo orienta a un dominio lingüístico único. Con 3.081 millones de parámetros, 60 capas de encoder y un vocabulario SentencePiece de 10.288 tokens, es un modelo grande para los estándares de ASR y requiere infraestructura de GPU de gama alta para inferencia cómoda.

Es relevante ahora porque ejemplifica la tendencia de adaptar modelos fundacionales de audio de gran escala a lenguas africanas mediante ajuste fino y conversión de ecosistema (fairseq2 a transformers). No obstante, la model card advierte de que la verificación de paridad numérica entre el checkpoint original y la conversión falló, lo que introduce un caveat importante para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer convolucional + transformer, CTC) |
| Parametros totales | 3.081.401.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la arquitectura wav2vec2; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,3 GB) |
| Clase HF | Wav2Vec2ForCTC |
| Capas de encoder | 60 |
| Tamano oculto | 2048 |
| Cabezas de atencion | 32 |
| FFN intermedio | 8192 |
| Tamano de vocabulario | 10288 (SentencePiece) |
| Framework origen | fairseq2 (checkpoint omniASR_CTC_3B_v2) |
| Verificacion de paridad | fallida |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 en su variante CTC: un extractor de características convolucional que procesa la forma de onda a 16 kHz, seguido de un encoder transformer de 60 capas con 2048 dimensiones ocultas, 32 cabezas de atención y FFN de 8192. La salida es una secuencia de logits CTC sobre un vocabulario SentencePiece de 10.288 tokens, decodificada habitualmente mediante argmax y colapso de repeticiones.

El entrenamiento parte del checkpoint fundacional facebook/omniASR-CTC-3B, entrenado originalmente en fairseq2 dentro del proyecto OmniLingual ASR de Meta. El ajuste fino se realizó sobre la totalidad de los datos de ASR en isiZulu de la mezcla del autor ("Zulu-All"), y posteriormente se convirtió a `transformers`. No se documentan en la model card el número de tokens de audio, la composición exacta del dataset, ni si hubo etapas de RLHF/DPO (poco habituales en ASR). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La conversión de fairseq2 a transformers arrojó una discrepancia en la comprobación de paridad numérica, lo que sugiere posibles diferencias en las salidas respecto al modelo original.

## Capacidades

- Reconocimiento automático del habla en isiZulu a partir de audio a 16 kHz.
- Salida de transcripciones mediante decodificación CTC (logits por frame).
- Procesamiento de audio de duración variable según la ventana del encoder.
- Integración nativa con `transformers` (`Wav2Vec2ForCTC` y `AutoProcessor`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de texto).
- No dispone de capacidades de visión, audio generativo ni modo thinking.
- Multilingüismo limitado al isiZulu; no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripción de reuniones y actas en isiZulu: el modelo convierte grabaciones de voz en texto para documentación administrativa o institucional en contextos sudafricanos, aprovechando el ajuste sobre datos específicos de la lengua.
- Subtitulado automático de contenido audiovisual en isiZulu: útil para medios públicos y plataformas que necesitan accesibilidad en lenguas oficiales de Sudáfrica.
- Digitalización de archivos orales y patrimonio cultural: transcripción de entrevistas, historias orales y grabaciones etnográficas en isiZulu para su indexación y búsqueda textual.
- Atención ciudadana y servicios públicos: transcripción de llamadas o mensajes de voz en isiZulu para su enrutamiento y análisis en centros de contacto gubernamentales.
- Investigación lingüística y corpus: generación de transcripciones a gran escala para estudios de fonética, morfología y variación dialectal del isiZulu.
- Asistentes de voz para aplicaciones locales: conversión de comandos hablados en isiZulu a texto como paso previo a un NLU, en apps de salud, banca o transporte.
- Evaluación comparativa de ASR de bajos recursos: uso como referencia o baseline en experimentos académicos sobre lenguas africanas, dado su origen en un modelo fundacional de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 12,3 GB solo para pesos, más activaciones y buffers de audio; se recomienda al menos 16-24 GB.
- En FP16/BF16: alrededor de 6,2 GB para pesos; con activaciones, un mínimo práctico de 10-12 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; GPU de 16 GB (RTX 4080, A4000) pueden ser ajustadas según la duración del audio.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en RTX 4080/4070 Ti Super con FP16 y audios no muy largos; en FP32 requiere 24 GB o más.
- Opciones de despliegue: `transformers` con PyTorch (ruta oficial documentada); vLLM no aplica (no es un modelo de lenguaje); llama.cpp/Ollama no soportan wav2vec2 de forma estándar; TGI no está orientado a ASR CTC.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-3B-v2-Zulu-All | 3,08 B | no disponible | isiZulu | Apache 2.0 | Hugging Face |
| facebook/omniASR-CTC-3B (base) | ~3 B | no disponible | multilingue (OmniLingual) | no disponible en la informacion | Hugging Face |
| Whisper large-v3 | 1,55 B | 30 s por ventana | multilingue (99 idiomas) | MIT (segun modelo original) | Hugging Face, OpenAI |
| MMS (Massively Multilingual Speech) | ~1 B (variant) | no disponible | multilingue (1000+) | CC-BY-NC 4.0 (segun modelo original) | Hugging Face |

La comparación con Whisper large-v3 es la más directa en términos de uso práctico: Whisper ofrece cobertura multilingüe con ventanas de 30 segundos y menor tamaño, mientras que este modelo está especializado en isiZulu y no documenta métricas comparativas. MMS de Meta cubre más lenguas pero con licencia no comercial en su variante original. No se dispone de datos de rendimiento (WER) para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La verificación de paridad entre el checkpoint fairseq2 original y la conversión a transformers falló; pueden existir diferencias de comportamiento respecto al modelo de referencia.
- Solo soporta isiZulu; no es adecuado para otras lenguas sin un ajuste adicional.
- No se documentan datos de entrenamiento, composición del corpus ni métricas de calidad (WER), lo que dificulta evaluar su robustez.
- Riesgo de alucinación en ASR: posibles transcripciones incorrectas en audio con ruido, acentos no representados o vocabulario técnico fuera del corpus.
- Sesgos potenciales derivados de la distribución del corpus de entrenamiento (posible sobrerrepresentación de determinados dialectos, géneros o registros).
- El modelo tiene solo 20 descargas y 0 likes en el momento de la ficha, con actualización reciente; madurez y validación comunitaria limitadas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la advertencia de paridad fallida y la falta de benchmarks aconsejan validación propia antes de desplegarlo en producción.
- Requiere audio a 16 kHz; es necesario remuestrear entradas de otras frecuencias.
- El tamaño de 3 B parámetros implica costes de inferencia y latencia superiores a alternativas más ligeras como Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csikasote/omniASR-CTC-3B-v2-Zulu-All
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-3B
- Repositorio OmniLingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Referencia alternativa citada en la model card: https://huggingface.co/uctnlp/omniASR-CTC-3B-v2-Zulu-All
