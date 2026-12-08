# msfmsf777/khelper-lyrics-aligner

## Resumen

khelper-lyrics-aligner es una conversión a ONNX de facebook/wav2vec2-xlsr-53-espeak-cv-ft, el modelo de reconocimiento fonético multilingüe de Meta AI (Facebook AI) basado en wav2vec2 con vocabulario de fonemas IPA (espeak). El autor, msfmsf777, lo publica como artefacto auxiliar para la función de autoalineación de letras de KHelper Live, una aplicación de karaoke. No se trata de un modelo nuevo entrenado desde cero: los pesos, el vocabulario y la configuración son idénticos a los del modelo original; solo cambia el formato de serialización y, en una de las variantes, la precisión numérica.

El modelo resuelve un problema concreto: la alineación forzada (forced alignment) de una letra conocida sobre una pista vocal separada, convirtiendo la letra a fonemas IPA y alineándolos con la salida CTC del modelo. No está pensado para transcripción de habla abierta, sino para localizar en el tiempo cada fonema de una letra ya conocida. Su relevancia práctica radica en que ofrece el modelo en un formato portable y ejecutable con ONNX Runtime, con dos variantes (fp32 para GPU y int8 para CPU) que permiten integrarlo en aplicaciones de escritorio o móviles sin depender de PyTorch.

La arquitectura subyacente es wav2vec2, un transformer convolucional auto-supervisado, con una cabeza CTC sobre un vocabulario de 392 tokens fonéticos. El repositorio ocupa 1,6 GB e incluye además una copia sin modificar del diccionario de pronunciación CMUdict para convertir letras en inglés a fonemas. La licencia es Apache 2.0, heredada del modelo original de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional auto-supervisado) con cabeza CTC |
| Parámetros totales | no disponible (el modelo base facebook/wav2vec2-xlsr-53-espeak-cv-ft ronda los 300 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio mono a 16 kHz con eje de muestras dinámico |
| Tipos de cuantización | fp32 (model.fp32.onnx) e int8 dinámica (model.int8.onnx, QInt8 en MatMul y Gemm) |
| Idiomas soportados | no disponibles en esta ficha; el modelo base es multilingüe con fonemas IPA |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32 e int8), más vocab.json, config.json y cmudict.dict |

## Arquitectura y entrenamiento

El modelo es una conversión directa de facebook/wav2vec2-xlsr-53-espeak-cv-ft en la revisión 2c733782da5604684829819a5eb744c193fe9398. Se cargó con transformers.Wav2Vec2ForCTC en modo eval y se envolvió para que la salida sea log_softmax(logits[0], dim=-1) en lugar de logits crudos. La exportación fp32 se hizo con torch.onnx.export (exportador basado en TorchScript, dynamo=False), opset 17 y constant folding, con ejes dinámicos en la dimensión de muestras de entrada y en la de frames de salida, a partir de una entrada dummy de 4 segundos. La variante int8 se obtuvo con onnxruntime.quantization.quantize_dynamic, aplicando QInt8 solo a nodos MatMul y Gemm; el codificador convolucional de características permanece en fp32 porque el execution provider de CPU no dispone de kernel de convolución int8.

No se aporta información sobre el entrenamiento original más allá de lo que indica el modelo base: wav2vec2 preentrenado sobre XLSR-53 y ajustado con datos de Common Voice para reconocimiento fonético con espeak. No se documentan en esta ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica del repositorio es exclusivamente de empaquetado: conversión a ONNX, cuantización dinámica int8 y fijación de un conjunto de ficheros con checksums SHA-256 para que la aplicación descargue una versión reproducible. En pruebas sobre 13 canciones, ambas variantes (fp32 e int8) dieron la misma precisión de alineación; la inferencia en GPU con fp16 no resultó utilizable, por lo que no se ofrece fichero fp16.

## Capacidades

- Reconocimiento fonético: produce log-probabilidades sobre un vocabulario de 392 tokens fonéticos (IPA), una trama cada 20 ms (320 muestras a 16 kHz).
- Alineación forzada de letras conocidas sobre audio vocal separado, mediante conversión de la letra a fonemas IPA y alineación CTC.
- Entrada de audio mono a 16 kHz con longitud dinámica; salida de forma [frames, 392] con token 0 (pad) como blank de CTC.
- Conversión de letras en inglés a fonemas mediante la copia incluida de CMUdict.
- Ejecución con ONNX Runtime: fp32 con CUDA execution provider (GPU) e int8 con CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No es un modelo de transcripción de habla abierta; su uso previsto es la alineación de letras, no el ASR general.
- Capacidades multilingües: no confirmadas en esta ficha; dependen del modelo base, que emplea fonemas IPA.

## Casos de uso

- Karaoke con sincronización automática de letras: la aplicación convierte la letra a fonemas IPA y alinea cada fonema con la pista vocal separada usando la salida CTC, generando marcas de tiempo por sílaba o palabra; es el caso de uso para el que se publicó el repositorio.
- Herramientas de edición de vídeo musical: alinear letras sobre una pista vocal para generar subtítulos sincronizados o animaciones de texto sin intervención manual.
- Investigación en fonética y análisis del habla cantada: obtener una segmentación temporal a nivel fonémico de una grabación vocal para estudiar duraciones, articulación o desviaciones de pronunciación.
- Evaluación de pronunciación en aplicaciones de aprendizaje de idiomas: al comparar la alineación esperada de una letra o frase con la obtenida, se pueden detectar desajustes temporales o fonéticos.
- Aplicaciones de escritorio o móviles sin PyTorch: la variante int8 (355 MB) permite ejecutar la alineación en CPU con ONNX Runtime, integrable en apps que descargan los ficheros en el primer uso.
- Pipelines de procesamiento por lotes de canciones: procesar bibliotecas completas de audio y letras en un servidor con GPU usando la variante fp32 y el execution provider CUDA.
- Prototipado de sistemas de sincronización de subtítulos musicales: usar la salida de log-probabilidades por trama como base para un alineador propio (por ejemplo, Viterbi sobre la matriz CTC).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que, en pruebas sobre 13 canciones, las variantes fp32 e int8 dieron la misma precisión de alineación, y que la inferencia en GPU con fp16 no fue utilizable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero fp32 ocupa 1,26 GB, por lo que la GPU debe disponer de al menos esa cantidad más el margen del runtime.
- GPU recomendadas: no especificadas; la model card menciona el CUDA execution provider de ONNX Runtime para la variante fp32.
- Ejecución en CPU: la variante int8 (355 MB) está pensada para CPU con ONNX Runtime; no se detallan requisitos mínimos de RAM ni de núcleos.
- ¿Cabe en GPU consumer? No confirmado; por tamaño de fichero, la variante fp32 es compatible con GPUs consumer con suficiente VRAM, pero no se aportan pruebas.
- Opciones de despliegue: ONNX Runtime (execution providers CUDA y CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| msfmsf777/khelper-lyrics-aligner | wav2vec2 + CTC (ONNX) | no disponible | audio dinámico | ONNX fp32/int8 | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | wav2vec2 + CTC (PyTorch) | no disponible | audio dinámico | PyTorch (pytorch_model.bin) | Apache 2.0 | Hugging Face |
| Otros alineadores forzados (por ejemplo, basados en Montreal Forced Aligner o WhisperX) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base de Meta, del que este repositorio solo difiere en formato y precisión numérica. Para alternativas de alineación forzada no se dispone de datos verificados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de transcripción de habla abierta; usarlo para ASR general produciría resultados fuera de su dominio previsto.
- La alineación depende de que la letra sea correcta y de que la pista vocal esté separada; errores en la letra o voces mezcladas degradan el resultado.
- La conversión de letras a fonemas incluida está basada en CMUdict, orientada al inglés; el soporte para otros idiomas no está confirmado en esta ficha.
- La variante int8 mantiene el codificador convolucional en fp32; no se garantiza paridad numérica exacta con fp32 más allá de la prueba sobre 13 canciones.
- No se ofrece variante fp16 porque la inferencia en GPU con fp16 no resultó utilizable.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se remite a la model card del modelo base.
- Licencia Apache 2.0 para los ficheros del modelo; CMUdict se distribuye bajo su propia licencia (BSD-2-Clause), incluida en cmudict-LICENSE. Verificar el cumplimiento de ambas en uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/msfmsf777/khelper-lyrics-aligner
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Diccionario CMUdict: https://github.com/cmusphinx/cmudict
