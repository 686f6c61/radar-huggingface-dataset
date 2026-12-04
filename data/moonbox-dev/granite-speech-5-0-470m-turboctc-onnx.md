# moonbox-dev/granite-speech-5.0-470m-turboctc-ONNX

## Resumen

Granite Speech 5.0 TurboCTC ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) ibm-granite/granite-speech-5.0-470m-turboctc, publicada por moonbox-dev para su uso en dispositivo con ONNX Runtime en CPU, CUDA y DirectML. El modelo original lo desarrolla IBM dentro de su familia Granite y resuelve la transcripción de audio de 16 kHz mono a texto con puntuación y mayúsculas en siete idiomas.

La arquitectura es un conformer con cabeza CTC de unos 470 millones de parámetros, que emite logits sobre un vocabulario de 16.384 unidades BPE. El repositorio ofrece tres precisiones (fp16, int8 e int4) empaquetadas como un único grafo ONNX acompañado de un pipeline.py en numpy que realiza la extracción de características log-mel con deltas y la decodificación CTC voraz.

La relevancia actual de esta ficha radica en que permite ejecutar un ASR multilingüe de calidad cercana al original en hardware modesto: la variante int4 ocupa 312,7 MB y alcanza un WER de 1,24 % en el conjunto de evaluación del autor, con un factor de tiempo real (RTF) de 0,061 en CPU. Es una opción práctica para transcripción local, subtitulado y asistentes de voz sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (transformer convolucional) |
| Parametros totales | 470 M (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; T libre, el clip completo pasa por el encoder en una sola llamada |
| Tipos de cuantizacion | fp16, int8, int4 |
| Idiomas soportados | inglés, francés, alemán, español, portugués, italiano y japonés |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx) con tokenizer.json, mel_filters.npy y pipeline.py |

## Arquitectura y entrenamiento

El modelo base es un conformer-CTC de 470 M de parámetros que procesa audio de 16 kHz mono. La entrada del grafo ONNX es `input_features` con forma [1, T, 320], correspondiente a log-mel con deltas y dos tramas de 10 ms apiladas por fila, junto con una `attention_mask` de tipo int64 de forma [1, T]. La salida son `logits` de forma [1, T/2, 16384], una distribución CTC sobre 16.384 unidades BPE donde el token en blanco es el token de padding del tokenizador, indicado como `blank_id` en config.json. La atención es de bloque y autoatención, y T es libre: el clip completo atraviesa el encoder en una única llamada.

El pipeline.py incluido implementa en numpy la extracción de características y la decodificación CTC voraz, de modo que el usuario solo aporta el audio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación destacable de esta publicación es la conversión a ONNX con cuantización a int8 e int4 manteniendo una fidelidad alta respecto al modelo PyTorch original.

## Capacidades

- Reconocimiento automático del habla en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Transcripción con puntuación y mayúsculas incorporadas en la salida.
- Entrada de audio de 16 kHz mono con extracción de características log-mel con deltas integrada en el pipeline.
- Decodificación CTC voraz con vocabulario BPE de 16.384 unidades.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- Procesamiento del clip completo en una sola pasada por el encoder, sin segmentación manual.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción local en escritorio: el modelo int4 (312,7 MB) se ejecuta en CPU con RTF de 0,061, lo que permite transcribir una hora de audio en unos pocos minutos sin conexión ni servicios externos.
- Subtitulado automático multilingüe: al cubrir siete idiomas con puntuación y mayúsculas, se puede generar pistas de subtítulos para vídeo en inglés, francés, alemán, español, portugués, italiano y japonés desde un mismo binario.
- Asistentes de voz en dispositivo: la variante int8 corre en CPU con RTF de 0,16, adecuada para dictado y comandos de voz en aplicaciones de escritorio o móviles con ONNX Runtime.
- Actas y notas de reuniones: la ventana de audio es libre y el clip se procesa en una sola llamada al encoder, lo que simplifica la transcripción de grabaciones largas con un pipeline en numpy.
- Integración en aplicaciones .NET o Windows: el soporte de DirectML permite acelerar la inferencia en GPUs de consumo integradas en equipos Windows sin instalar CUDA.
- Evaluación y prototipado de ASR: las tres precisiones con sus WER y RTF documentados permiten comparar el compromiso entre tamaño, latencia y fidelidad antes de desplegar en producción.
- Pipelines de accesibilidad: generación de transcripciones en tiempo casi real para vídeos y reuniones en entornos con recursos limitados, usando int4 en CPU o fp16 en CUDA.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su conjunto de evaluación (400 enunciados de LibriSpeech test-clean de los 40 hablantes, más 200 de AISHELL-1 para modelos con chino). La columna de fidelidad indica cuántas transcripciones coinciden exactamente con el modelo PyTorch original.

| Precision | Tamano | WER | Transcripciones identicas | RTF CUDA | RTF CPU |
|---|---|---|---|---|---|
| fp16 | 946,6 MB | 1,38 % (original 1,36 %) | 394/400 | 0,0042 | no disponible |
| int8 | 483,3 MB | 1,35 % | 390/400 (0,03 % de palabras distintas) | 0,0050 | 0,16 (WER 0,73 % en 100 clips, igual al original) |
| int4 | 312,7 MB | 1,24 % | 308/400 (0,34 % de palabras distintas) | 0,0059 | 0,061 (WER 0,64 % en 100 clips) |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para fp16, 0,5 GB para int8 y 0,3 GB para int4, según el tamaño de los pesos.
- GPU recomendadas: cualquier GPU compatible con CUDA o DirectML; el RTF de 0,0042 en fp16 con CUDA indica que una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, todas las precisiones caben en GPUs con 2 GB o más de memoria, incluidas las integradas con DirectML.
- Despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el pipeline.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0042 (fp16, CUDA), 0,0050 (int8, CUDA), 0,0059 (int4, CUDA), 0,16 (int8, CPU) y 0,061 (int4, CPU). Un RTF de 0,061 implica unas 16 veces más rápido que tiempo real en CPU con int4.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Speech 5.0 TurboCTC ONNX (este) | 470 M | 7 | apache-2.0 | ONNX (fp16/int8/int4) | WER 1,24-1,38 % en el conjunto del autor; RTF 0,0042-0,061 |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470 M | 7 | apache-2.0 | PyTorch | Modelo original; WER 1,36 % en el mismo conjunto |
| Whisper large-v3 | 1.550 M | ~99 | MIT | PyTorch, ONNX, GGUF | Mayor cobertura de idiomas y tamaño; datos de WER no disponibles en esta información |
| Whisper small | 244 M | ~99 | MIT | PyTorch, ONNX, GGUF | Menor tamaño y más idiomas; datos de WER no disponibles en esta información |

## Limitaciones y advertencias

- Solo reconoce siete idiomas; no cubre el resto de lenguas que sí soportan alternativas como Whisper.
- No se dispone de información sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos demográficos o acústicos.
- Riesgo de alucinación inherente a los modelos CTC en audio con ruido, silencios largos o habla solapada; la decodificación voraz no incorpora un modelo de lenguaje externo.
- La licencia apache-2.0 permite uso comercial, pero el autor no documenta garantías ni soporte; conviene validar el WER en el dominio propio antes de producción.
- La variante int4 pierde fidelidad respecto al original en el 23 % de las transcripciones (308 de 400 idénticas), aunque el WER medido no empeora; evaluar el impacto en dominios específicos.
- El pipeline.py en numpy es una implementación de referencia, no optimizada; para producción conviene revisar el rendimiento del preprocesado.
- No se documentan requisitos de memoria para audios muy largos; T es libre, pero el consumo crece con la duración del clip.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/granite-speech-5.0-470m-turboctc-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Referencia arXiv citada en los tags: arxiv:2609.20104
