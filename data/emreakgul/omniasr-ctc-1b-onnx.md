# EmreAkgul/omniASR-CTC-1B-ONNX

## Resumen

omniASR-CTC-1B-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_1B` desarrollado por Meta dentro del proyecto Omnilingual ASR. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de formato del checkpoint oficial de fairseq2 realizada por EmreAkgul, pensada para su uso con la librería `fast-omniasr` mediante ONNX Runtime. El objetivo es facilitar el despliegue en producción de un sistema de reconocimiento automático del habla (ASR) multilingüe con cabeza CTC, eliminando la dependencia del stack de fairseq2.

El modelo resuelve la transcripción de audio a texto en múltiples idiomas con un único modelo de aproximadamente 1.000 millones de parámetros (1B), lo que lo sitúa en la gama alta de los sistemas ASR monolíticos. Su relevancia actual radica en la combinación de cobertura multilingüe amplia, licencia Apache-2.0 permisiva y un formato de despliegue (ONNX dinámico) que permite inferencia tanto en CPU como en GPU sin necesidad de código propietario ni frameworks de entrenamiento pesados.

La exportación emplea `torch.onnx.export` con opset 18 y `dynamo=False`, sin modificación intencionada de pesos, y conserva el tokenizer SentencePiece original del modelo upstream. El repositorio incluye variantes en fp32, fp16, bf16 e INT8 dinámico para CPU, con informes de paridad que documentan el impacto de cada precisión en la calidad de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de salida CTC (exportación ONNX del checkpoint fairseq2 `omniASR_CTC_1B` de Meta) |
| Parametros totales | Aproximadamente 1B (según el nombre del modelo upstream; no se publica el recuento exacto en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la entrada es audio de longitud variable con forma dinámica `[1, samples]`) |
| Tipos de cuantizacion | fp32 (por defecto), fp16, bf16, INT8 dinámico para CPU |
| Idiomas soportados | Multilingüe (el modelo upstream es omnilingual); la lista completa de idiomas no está disponible en la información proporcionada. Se documentan pruebas en en_us, tr_tr, ckb_iq, de_de, es_419, fr_fr, hi_in y cmn_hans_cn |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo dinámico con archivos externos de datos de tensor), tokenizer SentencePiece (`tokenizer.model`), manifiesto `config.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo subyacente es `omniASR_CTC_1B` de Meta, un sistema ASR basado en transformer con cabeza de clasificación CTC (Connectionist Temporal Classification). La salida del grafo ONNX es un tensor `logits` de forma `[1, frames, 10288]`, lo que indica un vocabulario de 10.288 tokens, coherente con el tokenizer SentencePiece multilingüe incluido. La entrada es audio mono en float32 con forma `[1, samples]`; `fast-omniasr` se encarga del remuestreo a 16 kHz y la normalización previa.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card remite al repositorio upstream de Meta para esos detalles. La conversión a ONNX no altera los pesos ni las capacidades del modelo original. La innovación técnica principal de esta distribución es la exportación con formas dinámicas (longitud de audio variable) y el soporte de múltiples precisiones con informes de paridad verificables: fp16 y bf16 almacenan solo los pesos de MatMul en media precisión, mientras convoluciones, normalización, softmax y todas las entradas y salidas permanecen en float32.

## Capacidades

- Reconocimiento automático del habla multilingüe con un único modelo y cabeza CTC.
- Transcripción de audio mono con remuestreo automático a 16 kHz y normalización gestionados por la librería.
- Entrada de audio de longitud dinámica (grafo ONNX con formas dinámicas), sin necesidad de segmentar en fragmentos de tamaño fijo.
- Ejecución en CPU y GPU CUDA con la misma exportación, seleccionando precisión mediante el parámetro `precision`.
- Cuantización INT8 dinámica para CPU con paridad de calidad documentada por idioma.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; esta exportación es exclusivamente CTC.
- No se documentan capacidades de diarización, detección de idioma explícita ni puntuación.

## Casos de uso

- Transcripción de reuniones y notas de voz: el grafo dinámico acepta audio de duración variable, por lo que se puede transcribir una reunión completa en una sola pasada sin segmentación manual, siempre que la memoria lo permita.
- Subtitulado automático de vídeo multilingüe: al ser un modelo omnilingual con licencia Apache-2.0, se puede integrar en pipelines de generación de subtítulos para contenido en varios idiomas sin coste de licencia.
- Servicio de dictado por voz en aplicaciones: la variante INT8 dinámica permite desplegar en CPU sin GPU, reduciendo el coste de infraestructura para cargas moderadas.
- Transcripción en el borde (edge) o en servidores sin GPU: la exportación ONNX con ONNX Runtime es portable y la variante fp16 reduce la memoria residente a 3,4 GiB en CUDA, mientras que INT8 está pensada para CPU.
- Procesamiento por lotes de archivos de audio en investigación lingüística: la API `transcribe` de `fast-omniasr` y la verificación de assets por SHA-256 facilitan pipelines reproducibles sobre corpus multilingües.
- Integración en sistemas de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web, con despliegue local gracias al formato ONNX.
- Preprocesamiento para pipelines de NLP: transcripción de audio como paso previo a análisis de sentimiento, resumen o indexación de contenido hablado, usando la salida de texto del modelo.

## Benchmarks y rendimiento

La model card no publica benchmarks comparativos con otros modelos ASR, pero sí incluye un informe de paridad de la cuantización INT8 frente a FP32 con métricas WER y CER por idioma:

| Idioma | Métrica | FP32 | INT8 | Límite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 14,39 | 14,39 | 15,39 | 1,00 |
| en_us | CER | 5,19 | 5,39 | 5,69 | 0,30 |
| tr_tr | WER | 10,05 | 10,60 | 11,05 | 0,46 |
| tr_tr | CER | 2,13 | 2,17 | 2,63 | 0,46 |
| ckb_iq | WER | 28,57 | 28,57 | 30,00 | 1,43 |
| ckb_iq | CER | 5,99 | 6,09 | 6,49 | 0,41 |
| de_de | WER | 7,35 | 7,11 | 8,35 | 1,25 |
| de_de | CER | 1,74 | 1,70 | 2,24 | 0,54 |
| es_419 | WER | 5,34 | 5,53 | 6,34 | 0,80 |
| es_419 | CER | 2,19 | 2,33 | 2,69 | 0,37 |
| fr_fr | WER | 10,61 | 10,84 | 11,61 | 0,77 |
| fr_fr | CER | 4,09 | 4,20 | 4,59 | 0,39 |
| hi_in | WER | 7,53 | 7,89 | 8,53 | 0,64 |
| hi_in | CER | 4,26 | 4,36 | 4,76 | 0,40 |
| cmn_hans_cn | CER | 17,54 | 17,54 | 18,42 | 0,88 |

La paridad de precisión fp16 y bf16 frente a fp32 se midió sobre clips en inglés, turco y kurdo central, con transcripciones idénticas en 3 de 3 casos. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada en inferencia (memoria residente en CUDA, según la model card): 4,4 GiB en fp32, 3,4 GiB en fp16 y 3,5 GiB en bf16.
- La variante INT8 dinámica está orientada a CPU; el informe de paridad incluye tiempos de ejecución en CPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 5 GiB de VRAM libre para fp32; bf16 requiere arquitectura Ampere o superior. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPUs de consumo: sí, con 4,4 GiB en fp32 o 3,4 GiB en fp16, cualquier GPU consumer moderna con 6 GiB o más de VRAM es suficiente.
- Opciones de despliegue: ONNX Runtime a través de `fast-omniasr` (backend `onnx`), en CPU o CUDA. TensorRT está soportado de forma experimental en `fast-omniasr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput más allá de los tiempos del informe INT8 en CPU; no disponibles en detalle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-1B-ONNX | ~1B | Audio de longitud dinámica | Apache-2.0 | ONNX (fp32/fp16/bf16/INT8) | Hugging Face |
| Whisper large-v3 (OpenAI) | 1,55B | Audio de 30 s por ventana | MIT | safetensors, GGUF, ONNX (comunitario) | Hugging Face, múltiples runtimes |
| Whisper large-v3-turbo (OpenAI) | 809M | Audio de 30 s por ventana | MIT | safetensors, GGUF, ONNX (comunitario) | Hugging Face, múltiples runtimes |
| MMS (Meta) | Variable (300M–1B+) | Audio de longitud variable | CC-BY-NC (mayoría) | fairseq2, ONNX (comunitario) | Hugging Face |

La comparación con Whisper es la más directa por tamaño y propósito. La diferencia clave es que Whisper está entrenado con ventanas fijas de 30 segundos y decodificación seq2seq, mientras que esta exportación CTC procesa audio de longitud dinámica en una sola pasada. MMS de Meta es el antecedente directo de Omnilingual ASR, pero con licencias más restrictivas en la mayoría de variantes. No se dispone de comparativas de rendimiento cuantitativas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todas las limitaciones, sesgos y cobertura lingüística del modelo upstream de Meta, que no se detallan en la model card.
- Solo soporta la ruta de inferencia CTC; no soporta la ruta LLM/seq2seq de OmniASR.
- ONNX FP32 es la ruta verificada. TensorRT en `fast-omniasr` es experimental y FP16 puede alterar resultados de reconocimiento en palabras donde fp32 está cerca de un empate.
- En CPU, fp16 ahorra memoria pero no es más rápido, y ONNX Runtime no tiene kernels bf16 para CPU.
- La lista completa de idiomas soportados no está publicada en la información disponible; la cobertura real debe consultarse en el repositorio upstream.
- El WER en kurdo central (28,57) es notablemente superior al de otros idiomas probados, lo que sugiere variabilidad de calidad entre lenguas.
- Riesgo de alucinación y errores de transcripción inherente a todo modelo ASR, especialmente en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico.
- El repositorio tiene un tamaño de 9,0 GB y muy pocas descargas (4) y likes (0), lo que implica poca validación comunitaria de esta exportación concreta.
- La distribución es independiente y no está afiliada ni respaldada por Meta; para uso en producción conviene verificar la procedencia y los hashes SHA-256 del manifiesto `config.json`.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo upstream de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-1B-ONNX
- Repositorio upstream de Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Librería `fast-omniasr`: https://github.com/Emre-Akgul/fast-omniasr
- Informe de paridad INT8 en CPU: `parity/ctc_int8.json` (dentro del repositorio)
- Informe de paridad de precisión: `parity/precision_agreement.json` (dentro del repositorio)
