# EmreAkgul/omniASR-CTC-7B-v2-ONNX

## Resumen

omniASR-CTC-7B-v2-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_7B_v2` de Meta, parte de la familia Omnilingual ASR. El modelo original es un sistema de reconocimiento automático del habla (ASR) multilingüe con cabeza de salida CTC, diseñado para transcribir audio en un amplio conjunto de idiomas. Esta versión concreta no introduce cambios en los pesos ni en el entrenamiento: es una conversión de formato pensada para su uso con la librería `fast-omniasr` y el runtime ONNX Runtime.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 7.000 millones de parámetros en entornos donde ONNX Runtime es el runtime preferido (servidores CPU, despliegues con CUDA, integración con pipelines existentes), sin depender de fairseq2. El repositorio incluye variantes en fp32, fp16, bf16 e INT8 dinámico, con un manifiesto de hashes SHA-256 para verificar la integridad de los activos.

El modelo resuelve el problema de la transcripción multilingüe a gran escala con una única red y un tokenizador SentencePiece compartido de 10.288 entradas. Su tamaño (59 GB de repositorio, 26,5 GiB de VRAM en fp32) lo sitúa en la gama alta de ASR y requiere hardware dedicado para inferencia en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer CTC (exportación ONNX del checkpoint fairseq2 `omniASR_CTC_7B_v2`) |
| Parámetros totales | 7B (según denominación del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada dinámico, `[1, samples]`) |
| Tipos de cuantización | fp32, fp16, bf16, INT8 dinámico (CPU) |
| Idiomas soportados | multilingüe; cobertura exacta no disponible (paridad medida en en, tr, ckb, de, es, fr, hi, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=False`), con archivos externos de datos de tensor; tokenizador SentencePiece `.model` |
| Entrada | `audio`, float32, forma `[1, samples]` |
| Salida | `logits`, float32, forma `[1, frames, 10288]` |
| Tamaño del repositorio | 59,0 GB |
| Runtime verificado | ONNX Runtime (FP32); TensorRT experimental |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con cabeza de clasificación CTC (Connectionist Temporal Classification) entrenado por Meta dentro del proyecto Omnilingual ASR. La exportación a ONNX se realizó con `torch.onnx.export`, opset 18 y `dynamo=False`, sin reentrenamiento ni modificación intencionada de pesos. El tokenizador es el `omniASR_tokenizer_written_v2.model` original, incluido sin cambios.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO (poco habituales en un modelo CTC puro). La innovación técnica destacable de esta distribución es la exportación con formas dinámicas y el manifiesto de activos con SHA-256 en `config.json`, que permite verificar la integridad de cada archivo descargado. Las variantes de media precisión (fp16/bf16) almacenan solo los pesos de MatMul en media precisión, manteniendo convoluciones, normalización, softmax y entradas/salidas en float32.

## Capacidades

- Reconocimiento automático del habla multilingüe con salida CTC (transcripción directa, sin decodificación autoregresiva).
- Procesamiento de audio mono; `fast-omniasr` remuestrea a 16 kHz y normaliza antes de la inferencia.
- Formas dinámicas en la entrada de audio (longitud variable de muestras).
- Tokenizador SentencePiece compartido con 10.288 entradas de vocabulario.
- Ejecución en CPU y CUDA; bf16 solo en GPU Ampere o superior.
- Cuantización INT8 dinámica para CPU con paridad de calidad verificada.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR (solo CTC).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción multilingüe en servidores CPU: con la variante INT8 dinámica, el modelo puede desplegarse en infraestructura sin GPU para transcripción por lotes, manteniendo una degradación de WER inferior a 0,5 puntos en la mayoría de idiomas evaluados.
- Subtitulado automático de vídeo: la salida CTC con marcas de tiempo por frame permite alinear transcripciones con pistas de audio, adecuado para pipelines de generación de subtítulos en varios idiomas.
- Atención al cliente con análisis de llamadas: transcripción de conversaciones telefónicas para extracción de intenciones y control de calidad, aprovechando la cobertura multilingüe y la ventana de audio dinámica.
- Investigación lingüística y documentación de lenguas minoritarias: el modelo cubre idiomas como kurdo central (ckb), útil para proyectos de preservación lingüística con presupuestos de hardware limitados.
- Integración en aplicaciones de escritorio o edge con ONNX Runtime: al no depender de fairseq2, puede embeberse en aplicaciones Python que ya usan ONNX Runtime para otros modelos.
- Verificación de integridad en producción: el manifiesto SHA-256 de `config.json` permite validar que los activos descargados no han sido alterados, requisito habitual en entornos regulados.
- Procesamiento por lotes en GPU con fp16: la variante fp16 reduce la VRAM residente a 13,4 GiB y mantiene transcripciones idénticas a fp32 en las pruebas de paridad, adecuada para servidores con una sola GPU de 16 GB.

## Benchmarks y rendimiento

Paridad de calidad FP32 frente a INT8 en CPU (WER y CER, según el informe de paridad del autor):

| Idioma | Métrica | FP32 | INT8 | Límite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 8,12 | 8,58 | 9,12 | 0,54 |
| en_us | CER | 2,54 | 2,54 | 3,04 | 0,50 |
| tr_tr | WER | 7,34 | 7,07 | 8,34 | 1,27 |
| tr_tr | CER | 1,21 | 1,18 | 1,71 | 0,54 |
| ckb_iq | WER | 25,77 | 26,05 | 27,06 | 1,01 |
| ckb_iq | CER | 5,44 | 5,44 | 5,94 | 0,50 |
| de_de | WER | 6,86 | 6,86 | 7,86 | 1,00 |
| de_de | CER | 1,62 | 1,59 | 2,12 | 0,54 |
| es_419 | WER | 2,77 | 2,96 | 3,77 | 0,80 |
| es_419 | CER | 1,03 | 1,06 | 1,53 | 0,47 |
| fr_fr | WER | 4,06 | 4,06 | 5,06 | 1,00 |
| fr_fr | CER | 1,17 | 1,21 | 1,67 | 0,46 |
| hi_in | WER | 5,97 | 6,09 | 6,97 | 0,88 |
| hi_in | CER | 2,89 | 2,94 | 3,39 | 0,45 |
| cmn_hans_cn | CER | 14,32 | 14,56 | 15,04 | 0,48 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR. La paridad fp16/bf16 frente a fp32 se midió en clips de inglés, turco y kurdo central, con 3/3 transcripciones idénticas.

## Requisitos de hardware

- VRAM en fp32: 26,5 GiB residentes en CUDA.
- VRAM en fp16: 13,4 GiB residentes en CUDA.
- VRAM en bf16: 13,5 GiB residentes en CUDA (requiere Ampere o superior).
- INT8 dinámico: orientado a CPU; el informe de paridad incluye tiempos, pero no se detallan cifras en la información disponible.
- GPU recomendadas: A100, H100 o RTX 4090 para fp16/bf16; una GPU de 16 GB puede alojar la variante fp16.
- Consumer GPU: sí, en fp16/bf16 con al menos 16 GB de VRAM; fp32 no cabe en GPUs de consumo típicas.
- Despliegue: ONNX Runtime mediante `fast-omniasr` (backend `onnx`); TensorRT experimental y puede alterar resultados; FP16 en CPU ahorra memoria pero no acelera.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omniASR-CTC-7B-v2-ONNX | 7B | audio dinámico | multilingüe | Apache-2.0 | ONNX |
| Whisper large-v3 | ~1,55B | 30 s por ventana | multilingüe | MIT | safetensors, GGUF, etc. |
| MMS (Meta) | ~1B | audio dinámico | ~1.100 idiomas | CC-BY-NC | fairseq |
| SeamlessM4T v2 | ~2,3B | audio dinámico | multilingüe | CC-BY-NC | fairseq2 |

La comparativa con Whisper large-v3, MMS y SeamlessM4T v2 se ofrece como referencia de categoría; no se dispone de resultados de benchmarks directos entre ellos y omniASR en la información proporcionada. La principal ventaja de esta distribución es la licencia Apache-2.0 (frente a las licencias no comerciales de MMS y SeamlessM4T) y el formato ONNX, que facilita el despliegue fuera de fairseq2.

## Limitaciones y advertencias

- Solo admite la ruta de inferencia CTC; no soporta el camino LLM/seq2seq de OmniASR.
- FP16 y bf16 pueden cambiar palabras individuales cuando fp32 está cerca de un empate; la paridad medida es limitada (3 clips por idioma).
- TensorRT es experimental en `fast-omniasr` y puede alterar los resultados de reconocimiento.
- En CPU, fp16 ahorra memoria pero no es más rápido; ONNX Runtime no tiene kernels bf16 para CPU.
- El WER en kurdo central (25,77 en fp32) es notablemente superior al de otros idiomas evaluados, lo que indica cobertura desigual.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo CTC, la salida está restringida al vocabulario del tokenizador.
- El repositorio ocupa 59 GB; la descarga y verificación del manifiesto requieren espacio en disco y ancho de banda considerables.
- Es una distribución independiente no afiliada ni respaldada por Meta.
- No se especifica la cobertura completa de idiomas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-7B-v2-ONNX
- Repositorio `fast-omniasr`: https://github.com/Emre-Akgul/fast-omniasr
- Repositorio upstream Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
