# csikasote/omniASR-CTC-300M-v2-Zulu-AUG-ANV

## Resumen

omniASR-CTC-300M-v2-Zulu-AUG-ANV es un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Wav2Vec2 con decodificación CTC, especializado en isiZulu, una de las lenguas bantúes de Sudáfrica. Lo publica el usuario csikasote en Hugging Face y deriva del checkpoint `omniASR_CTC_300M_v2` del proyecto OmniLingual de Meta (facebookresearch), convertido desde fairseq2 al formato `transformers`.

El modelo parte del checkpoint base `facebook/omniASR-CTC-300M` y se ha ajustado finamente sobre el conjunto completo de datos de entrenamiento ASR en isiZulu, incluyendo el conjunto de aumento de datos AUG-ANV. El resultado es un modelo de 325.983.920 parámetros (aproximadamente 326 M) que emite logits CTC sobre un vocabulario SentencePiece de 10.288 tokens y que reporta un WER de validación de 17,72 en el paso 690.000.

Es relevante porque cubre una lengua de bajos recursos con un modelo de tamaño contenido y licencia Apache 2.0, lo que facilita su despliegue en entornos de investigación y producción con recursos limitados. No obstante, la propia model card advierte de que la verificación de paridad frente al checkpoint original en fairseq2 falló, por lo que debe tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer) con cabeza CTC |
| Parámetros totales | 325.983.920 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, compatible con cuantización estándar de PyTorch, sin variantes publicadas) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `transformers`, clase `Wav2Vec2ForCTC`) |

Detalles adicionales del encoder: 24 capas, tamaño oculto 1024, 16 cabezas de atención, FFN intermedio de 4096 y vocabulario de 10.288 tokens. Marco de origen: fairseq2 (checkpoint `omniASR_CTC_300M_v2`).

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 de tipo encoder transformer con 24 capas y 1024 dimensiones ocultas, seguido de una cabeza de clasificación CTC. La entrada es audio mono a 16 kHz y la salida son logits CTC por fotograma sobre un vocabulario SentencePiece de 10.288 tokens. La decodificación es codiciosa (argmax) en el ejemplo de uso proporcionado, sin LM externo.

El entrenamiento consiste en un ajuste fino desde `facebook/omniASR-CTC-300M` sobre todos los datos de entrenamiento ASR en isiZulu más el conjunto de aumento AUG-ANV, y una posterior conversión de fairseq2 a `transformers`. La model card indica un WER de validación de 17,72 en el paso 690.000, pero no detalla el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de regularización o especulación. La verificación de paridad entre la conversión y el checkpoint original falló, lo que constituye una advertencia técnica relevante sobre la fidelidad de la conversión.

## Capacidades

- Reconocimiento automático del habla en isiZulu a partir de audio a 16 kHz.
- Emisión de logits CTC sobre vocabulario SentencePiece, lo que permite decodificación codiciosa o con decodificador externo (por ejemplo, un modelo de lenguaje).
- Manejo de audio de duración variable mediante el procesador `AutoProcessor` de `transformers`.
- Integración directa con el ecosistema `transformers` (`Wav2Vec2ForCTC`) y con `torchaudio` para carga y remuestreo.
- No se documentan capacidades de traducción, diarización, detección de idioma ni puntuación automática.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de audio en isiZulu para investigación lingüística: el modelo permite generar transcripciones automáticas de corpus orales y acelerar anotaciones manuales, con un WER de referencia de 17,72 que sirve como línea base.
- Subtitulado de contenido audiovisual en isiZulu: integrado en un pipeline con `torchaudio` para remuestrear a 16 kHz y decodificar por lotes, puede generar subtítulos preliminares que luego se revisan manualmente.
- Atención al cliente en lenguas sudafricanas: como primer paso de un sistema de voz a texto, permite transcribir llamadas en isiZulu antes de aplicar análisis de sentimiento o enrutamiento.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones para indexación y búsqueda por texto en archivos de radio o patrimonio oral.
- Evaluación comparativa de ASR de bajos recursos: al ser un modelo de 326 M con licencia Apache 2.0, sirve como referencia para comparar con otros sistemas en isiZulu.
- Prototipado en entornos con GPU de consumo: su tamaño contenido permite ejecutar inferencia en tarjetas de gama alta de consumo, facilitando experimentos académicos sin clúster.
- Generación de datos de entrenamiento: las transcripciones pueden usarse para preetiquetar audio y alimentar procesos de anotación activa.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el WER de validación:

| Métrica | Valor | Contexto |
|---|---|---|
| WER de validación | 17,72 | Paso 690.000, conjunto de validación del autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas ASR en isiZulu.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos (325.983.920 parámetros × 4 bytes), más memoria para activaciones y audio de entrada; en la práctica, entre 2 y 4 GB según la duración del audio y el tamaño de lote.
- En fp16/bf16 los pesos ocupan aproximadamente 0,65 GB, reduciendo el requisito total por debajo de 2 GB para audios cortos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 en audios cortos; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas. Cabe en GPU de consumo.
- Despliegue: `transformers` con PyTorch es la vía documentada; también es posible exportar a ONNX o usar `optimum` para inferencia optimizada. No se documenta soporte específico para vLLM, llama.cpp u Ollama (herramientas orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| omniASR-CTC-300M-v2-Zulu-AUG-ANV | 326 M | isiZulu | Apache 2.0 | no disponible | WER validación 17,72; paridad fallida |
| facebook/omniASR-CTC-300M | no disponible | multilingüe (OmniLingual) | no disponible | no disponible | Modelo base del que deriva |
| Wav2Vec2-base (facebook) | 95 M | multilingüe (preentrenado) | Apache 2.0 | no disponible | Requiere ajuste fino para isiZulu |
| XLS-R (facebook) | 300 M–2 B | multilingüe | no disponible | no disponible | Alternativa multilingüe para ajuste fino |

La comparación cuantitativa de rendimiento con alternativas en isiZulu no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La verificación de paridad entre la conversión a `transformers` y el checkpoint original en fairseq2 falló; el autor recomienda usarlo con cautela y reportar comportamientos inesperados.
- El modelo está especializado únicamente en isiZulu; no se ha validado para otras lenguas sudafricanas ni para code-switching.
- Riesgo de alucinación y errores de transcripción inherentes a un WER de validación de 17,72, que puede degradarse en dominios distintos al de entrenamiento (ruido, acentos, audio telefónico).
- No se documentan sesgos demográficos ni la composición del dataset de entrenamiento, lo que dificulta evaluar la representatividad.
- La decodificación codiciosa sin modelo de lenguaje puede producir salidas sin puntuación ni mayúsculas coherentes.
- Licencia Apache 2.0 permite uso comercial, pero la falta de paridad verificada y de documentación sobre el dataset exige validación propia antes de producción.
- El ejemplo de la model card usa el identificador `uctnlp/omniASR-CTC-300M-v2-Zulu-AUG-ANV`, distinto del ID del repositorio (`csikasote/...`); conviene verificar cuál es el identificador activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csikasote/omniASR-CTC-300M-v2-Zulu-AUG-ANV
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual: https://github.com/facebookresearch/omnilingual-asr
- Documentación de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
