# EmreAkgul/omniASR-CTC-1B-v2-ONNX

## Resumen

omniASR-CTC-1B-v2-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_1B_v2` de Meta, publicado por el usuario EmreAkgul. No se trata de un modelo entrenado desde cero, sino de una conversión de formato pensada para inferencia con la librería `fast-omniasr`, que permite ejecutar el modelo sobre ONNX Runtime en CPU y GPU sin depender de fairseq2.

El modelo resuelve reconocimiento automático del habla (ASR) multilingüe mediante una cabeza de salida CTC. Con aproximadamente 1.000 millones de parámetros y una salida de logits de 10.288 clases (correspondientes al vocabulario del tokenizador SentencePiece upstream), está orientado a transcripción de audio monolingüe remuestreado a 16 kHz.

Su relevancia actual reside en que facilita el despliegue del modelo OmniASR de Meta en entornos de producción basados en ONNX, con variantes de precisión fp32, fp16, bf16 e INT8, y con verificación de integridad de los pesos mediante hashes SHA-256 registrados en `config.json`. El repositorio ocupa 9,0 GB e incluye el tokenizador upstream sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC para ASR (upstream `omniASR_CTC_1B_v2`, exportado a ONNX, opset 18) |
| Parametros totales | Aproximadamente 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio dinámica, `[1, samples]`) |
| Tipos de cuantizacion | FP32, FP16, BF16, INT8 dinámico (CPU) |
| Idiomas soportados | Multilingüe (cobertura upstream de OmniASR; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` con archivos externos de tensores), tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con cabeza CTC, correspondiente al checkpoint oficial `omniASR_CTC_1B_v2` de Meta dentro del proyecto Omnilingual ASR. La conversión se realizó con `torch.onnx.export` sobre el checkpoint oficial de fairseq2, con opset 18 y `dynamo=False`, sin reentrenamiento ni modificación intencionada de pesos. La entrada es audio float32 de forma `[1, samples]` y la salida son logits float32 de forma `[1, frames, 10288]`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card remite a la documentación upstream. La innovación técnica principal de este repositorio es la exportación con formas dinámicas y la gestión de precisión por variante: fp16 y bf16 almacenan los pesos de MatMul en media precisión mientras convoluciones, normalización, softmax y entradas/salidas permanecen en float32. El repositorio incluye informes de paridad de precisión y de cuantización INT8 para CPU.

## Capacidades

- Reconocimiento automático del habla multilingüe con decodificación CTC.
- Transcripción de audio monolingüe; `fast-omniasr` remuestrea a 16 kHz y normaliza la entrada.
- Ejecución en CPU y GPU mediante ONNX Runtime, con selección de precisión (fp32, fp16, bf16, int8).
- Verificación de integridad de assets en tiempo de carga mediante manifiesto SHA-256 en `config.json`.
- Soporte de formas dinámicas de audio (sin longitud fija de entrada).
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; este repositorio es exclusivamente CTC.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio monolingüe remuestreado a 16 kHz y devuelve texto mediante decodificación CTC, adecuado para pipelines batch de actas y resúmenes posteriores.
- Subtitulado automático de vídeo: con entrada de forma dinámica, puede transcribir clips de duración variable en un servicio ONNX Runtime desplegado en CPU o GPU.
- Atención al cliente con análisis de llamadas: la variante INT8 permite ejecutar transcripción en servidores CPU sin GPU dedicada, con un WER medido de 4,15 en español (es_419) en FP32 e INT8.
- Indexación y búsqueda de archivos de audio: la transcripción CTC alimenta motores de búsqueda textual sobre archivos históricos, con coste de memoria de 5,4 GiB en fp32 y 3,4 GiB en fp16 en CUDA.
- Investigación en ASR multilingüe: sirve como referencia reproducible en ONNX para comparar precisiones (fp32 frente a fp16/bf16/int8) con informes de paridad incluidos.
- Despliegue en entornos sin fairseq2: equipos que ya operan ONNX Runtime pueden integrar el modelo sin añadir la pila de Meta, usando `fast-omniasr` como capa de carga.
- Evaluación de calidad por idioma en producción: los informes de paridad por idioma (en_us, tr_tr, ckb_iq, de_de, es_419, fr_fr, hi_in, cmn_hans_cn) permiten fijar umbrales de aceptación antes de desplegar.

## Benchmarks y rendimiento

La model card incluye resultados de paridad INT8 frente a FP32 en CPU, medidos como WER y CER por idioma:

| Idioma | Métrica | FP32 | INT8 | Límite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 10,90 | 11,83 | 11,90 | 0,07 |
| en_us | CER | 3,55 | 3,67 | 4,05 | 0,38 |
| tr_tr | WER | 8,97 | 8,97 | 9,97 | 1,00 |
| tr_tr | CER | 1,77 | 1,73 | 2,27 | 0,54 |
| ckb_iq | WER | 28,85 | 26,89 | 30,29 | 3,40 |
| ckb_iq | CER | 6,45 | 6,13 | 6,95 | 0,82 |
| de_de | WER | 8,09 | 8,09 | 9,09 | 1,00 |
| de_de | CER | 1,89 | 1,85 | 2,39 | 0,54 |
| es_419 | WER | 4,15 | 4,15 | 5,15 | 1,00 |
| es_419 | CER | 1,50 | 1,50 | 2,00 | 0,50 |
| fr_fr | WER | 8,35 | 8,35 | 9,35 | 1,00 |
| fr_fr | CER | 2,31 | 2,38 | 2,81 | 0,42 |
| hi_in | WER | 8,24 | 8,12 | 9,24 | 1,12 |
| hi_in | CER | 3,90 | 3,70 | 4,40 | 0,70 |
| cmn_hans_cn | CER | 18,02 | 18,26 | 18,92 | 0,66 |

Además, la paridad de precisión fp16 y bf16 frente a fp32 fue de 3/3 transcripciones idénticas sobre clips en inglés, turco y kurdo central. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM residente en CUDA: 5,4 GiB en fp32, 3,4 GiB en fp16 y 3,5 GiB en bf16.
- Memoria en CPU: la variante fp32 es la ruta verificada; fp16 ahorra memoria pero no acelera en CPU, y ONNX Runtime no tiene kernels bf16 para CPU.
- GPU recomendadas: no especificadas en la información disponible; bf16 requiere GPU Ampere o superior. Cualquier GPU con al menos 4-6 GiB de VRAM libre puede alojar fp16/bf16.
- Cabe en GPU de consumo: sí, en fp16/bf16 con GPUs de gama media-alta con 6 GiB o más; fp32 requiere al menos 6 GiB.
- Opciones de despliegue: ONNX Runtime a través de `fast-omniasr` (versión 0.3.0 o superior para selección de precisión); soporte TensorRT experimental.
- Latencia y throughput: no disponibles de forma agregada; el informe de paridad INT8 incluye mediciones de tiempo por idioma no detalladas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-1B-v2-ONNX | ~1B | Audio dinámico a 16 kHz | Apache-2.0 | ONNX | Hugging Face (este repo) |
| omniASR_CTC_1B_v2 (upstream) | ~1B | Audio dinámico | Apache-2.0 | fairseq2 | GitHub de Meta |
| Whisper large-v3 | 1,55B | Ventana de 30 s | MIT | safetensors, GGUF, ONNX | Hugging Face, OpenAI |
| Whisper large-v3-turbo | 809M | Ventana de 30 s | MIT | safetensors, GGUF | Hugging Face, OpenAI |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe de tamaño similar); no se dispone de resultados de benchmarks cruzados en la información proporcionada. La ventaja diferencial de este repositorio es la ruta ONNX con paridad de precisión documentada y verificación de integridad, frente a la dependencia de fairseq2 en el modelo upstream.

## Limitaciones y advertencias

- Solo admite audio monolingüe; la entrada debe remuestrearse a 16 kHz y normalizarse.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; es exclusivamente un modelo CTC.
- La variante INT8 en inglés (en_us) tiene un margen muy ajustado frente al límite de WER (0,07), por lo que puede superarlo en dominios distintos.
- El rendimiento en kurdo central (ckb_iq) es notablemente peor (WER cercano al 29 % en FP32), lo que limita su uso en ese idioma.
- La cuantización INT8 y la media precisión pueden alterar palabras individuales cuando fp32 está cerca de un empate.
- El soporte de TensorRT en `fast-omniasr` es experimental y FP16 puede cambiar los resultados de reconocimiento.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio es una distribución independiente no afiliada ni respaldada por Meta.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez en dominios ruidosos.
- El repositorio ocupa 9,0 GB e incluye archivos externos de tensores obligatorios; una descarga incompleta impide la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-1B-v2-ONNX
- Librería fast-omniasr: https://github.com/Emre-Akgul/fast-omniasr
- Repositorio upstream Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
