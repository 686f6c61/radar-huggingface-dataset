# diarizeapp/wav2vec2-aligner

## Resumen

`diarizeapp/wav2vec2-aligner` es una exportación ONNX de `facebook/wav2vec2-base-960h` especializada en alineamiento forzado (forced alignment) CTC. No es un modelo entrenado desde cero ni un fine-tuning sustantivo: es un artefacto de despliegue que empaqueta los pesos del modelo base de Meta en formato ONNX Runtime con cuantización INT8 selectiva, junto con un vocabulario reducido de 32 tokens y un fichero de metadatos que documenta el contrato de ejecución y las métricas de paridad frente a la referencia en PyTorch.

El modelo resuelve un problema concreto en pipelines de diarización y subtitulado: dado un audio y una transcripción conocida, determinar las marcas temporales exactas de cada palabra o fonema. Para ello aprovecha la cabeza CTC del wav2vec2 base, que emite logits por frame y permite aplicar decodificación Viterbi restringida al texto de referencia. El bundle pesa 0,1 GB e incluye únicamente el grafo INT8 de 123,2 MB, el vocabulario y los metadatos.

Su relevancia práctica es la de un componente de infraestructura: elimina la dependencia de PyTorch en producción, reduce el tamaño del artefacto y permite ejecutar el alineador en CPU ARM64 con una latencia p50 de 1624,4 ms para una sonda de 5 segundos, frente a los 1956,0 ms de la referencia FP32. La licencia Apache 2.0 facilita su integración comercial sin fricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer convolucional + encoder, cabeza CTC) |
| Parametros totales | no disponible (modelo base wav2vec2-base-960h, ~95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; la sonda documentada es de 5,0 s) |
| Tipos de cuantizacion | INT8 (solo operaciones MatMul) y FP32 de referencia |
| Idiomas soportados | no disponible (el modelo base se entrenó sobre inglés, 960 h de LibriSpeech; no se declara en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`), más `vocab.json` y `metadata.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `facebook/wav2vec2-base-960h`, un transformer de tipo wav2vec2 con extractor convolucional de características seguido de un encoder de 12 capas y una cabeza de clasificación CTC sobre un vocabulario de caracteres. Se entrenó originalmente sobre 960 horas de LibriSpeech en inglés con el objetivo de reconocimiento de voz, y aquí se reutiliza su distribución de logits por frame para alineamiento forzado: la decodificación CTC restringida al texto de referencia produce las marcas temporales.

Esta exportación concreta no documenta entrenamiento adicional ni fine-tuning. El trabajo técnico consiste en la conversión a ONNX Runtime con cuantización INT8 aplicada únicamente a las operaciones MatMul, preservando el resto del grafo en precisión original. El bundle declara un vocabulario de 32 tokens con `blank_id=0` y `word_sep_id=4`, y un fichero `metadata.json` que actúa como contrato de ejecución. La model card reporta métricas de paridad frente a PyTorch FP32: coseno de logits de 0,99226 y coincidencia de argmax del 100,00 % sobre la sonda de 5 segundos.

## Capacidades

- Alineamiento forzado CTC: genera marcas temporales de palabras o tokens dado un audio y su transcripción.
- Extracción de logits por frame mediante el encoder wav2vec2, apta para decodificación Viterbi restringida.
- Ejecución en ONNX Runtime sin dependencia de PyTorch, con grafo INT8 de 123,2 MB.
- Inferencia en CPU, incluida ARM64, con latencia medida en la sonda documentada.
- Integración como componente dentro de pipelines de diarización (el autor es `diarizeapp`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo acústico de alineamiento, no un LLM.
- No se declaran capacidades multilingües ni modos especiales (thinking, visión, audio generativo).

## Casos de uso

- Diarización de hablantes con marcas temporales: el alineador proporciona los límites de palabra necesarios para segmentar turnos de habla y atribuirlos a cada interlocutor en una reunión o llamada.
- Subtitulado automático con sincronización precisa: a partir de una transcripción ya generada por un ASR, el modelo calcula los tiempos de entrada y salida de cada palabra para generar ficheros SRT o VTT.
- Verificación de transcripciones: comparar la transcripción con los logits alineados permite detectar palabras mal reconocidas o segmentos donde el ASR se desvía del audio.
- Indexación y búsqueda en archivos de audio: las marcas temporales permiten construir índices navegables sobre horas de grabación (podcasts, entrevistas, clases) para saltar a la frase buscada.
- Análisis de calidad de locución: medir duración por palabra, pausas y ritmo a partir del alineamiento para evaluar doblaje, lectura o pronunciación.
- Despliegue en entornos sin GPU y con arquitectura ARM: el grafo INT8 en ONNX Runtime permite ejecutar el alineador en servidores ARM64 o dispositivos de borde donde PyTorch no es viable.
- Preprocesado para datasets de voz: generar alineamientos a escala para entrenar o evaluar otros modelos de ASR y diarización.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de paridad y la latencia de la sonda de 5,0 segundos en CPU ARM64:

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | p50 en CPU ARM64 | Tamano |
|---|---:|---:|---:|---:|
| Referencia FP32 | 1,0 | 100,00 % | 1956,0 ms | no disponible |
| INT8 solo MatMul | 0,99226 | 100,00 % | 1624,4 ms | 123,2 MB |

No se han publicado resultados de benchmarks estándar (WER, alineamiento, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso documentado, que es ejecución en CPU; el grafo INT8 ocupa 123,2 MB en disco y una fracción similar en memoria.
- GPU recomendadas: no se documentan; al ser un modelo de ~95 M de parámetros, cualquier GPU consumer (RTX 3060 en adelante) sería sobrada si se ejecutara con el backend CUDA de ONNX Runtime.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU de escritorio y en servidores ARM64.
- Opciones de despliegue: ONNX Runtime (documentado), con posibilidad de exportación a otros runtimes ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: p50 de 1624,4 ms para 5,0 s de audio en CPU ARM64 con INT8, es decir, aproximadamente 3,1× tiempo real en ese hardware; el throughput escala con la longitud del audio y el número de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| diarizeapp/wav2vec2-aligner | ~95 M (base) | ventana de audio, sonda de 5 s | ONNX INT8 | Apache 2.0 | Alineador CTC empaquetado, sin PyTorch |
| facebook/wav2vec2-base-960h | ~95 M | ventana de audio | PyTorch (safetensors/bin) | Apache 2.0 | Modelo base original de ASR en inglés |
| torchaudio MMS_FA (wav2vec2 forced aligner) | ~300 M | ventana de audio | PyTorch | CC-BY-NC 4.0 | Alineador multilingüe, licencia no comercial |
| whisper-timestamped / WhisperX | variable (tiny a large) | 30 s | PyTorch | MIT / Apache 2.0 | Alineamiento vía ASR con marcas temporales, mayor coste computacional |

La comparativa se limita a alternativas de la misma tarea; no se dispone de datos de rendimiento comparables publicados para este bundle frente a ellas.

## Limitaciones y advertencias

- El modelo base se entrenó sobre inglés (LibriSpeech); el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Al ser un alineador, requiere una transcripción de referencia: no transcribe audio por sí mismo de forma fiable como ASR general.
- La cuantización INT8 reduce el coseno de logits a 0,99226; aunque la coincidencia de argmax es del 100 % en la sonda, pueden aparecer desviaciones en límites temporales finos con audios más largos o ruidosos.
- La latencia documentada (1624,4 ms para 5 s en ARM64) implica un coste de aproximadamente 3,1× tiempo real en ese hardware; para lotes grandes conviene paralelizar o usar GPU.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay evidencia de uso en producción ni de validación comunitaria.
- No se declaran sesgos específicos, pero al derivar de LibriSpeech hereda el sesgo demográfico y acústico de ese corpus (habla leída, dominio limitado).
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de cualquier dependencia de ONNX Runtime.
- El bundle solo contiene el grafo INT8, el vocabulario y los metadatos; no incluye tokenizador de texto ni pipeline de preprocesado de audio, que deben implementarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner
- Modelo base: https://huggingface.co/facebook/wav2vec2-base-960h
- Paper de wav2vec 2.0: https://arxiv.org/abs/2006.11477
- ONNX Runtime: https://onnxruntime.ai/
- Repositorio de referencia de fairseq para wav2vec2: https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
