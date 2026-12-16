# EmreAkgul/omniASR-CTC-7B-ONNX

## Resumen

omniASR-CTC-7B-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_7B` de Meta, perteneciente a la familia Omnilingual ASR. Se trata de un modelo de reconocimiento automático del habla (ASR) multilingüe con cabeza de salida CTC, convertido desde el checkpoint oficial de fairseq2 mediante `torch.onnx.export` (opset 18) para su uso con la librería `fast-omniasr`. La conversión no implica reentrenamiento ni modificación intencionada de pesos.

El modelo está pensado para inferencia con ONNX Runtime en CPU y GPU, con un grafo dinámico que acepta audio mono de longitud variable y produce logits de forma `[1, frames, 10288]`. El repositorio ocupa 59,0 GB e incluye variantes de precisión fp32, fp16, bf16 e INT8 dinámico, además del tokenizador SentencePiece original de Meta.

Su relevancia radica en que ofrece una vía de despliegue portable (ONNX) para un modelo ASR multilingüe de 7B parámetros, con verificación de integridad mediante hashes SHA-256 en `config.json` y datos de paridad de precisión publicados para varios idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR con cabeza de salida CTC (detalles internos de capas no disponibles) |
| Parametros totales | 7B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de longitud variable, forma de entrada `[1, samples]`) |
| Tipos de cuantizacion | FP32, FP16, BF16, INT8 dinámico (CPU) |
| Idiomas soportados | Multilingüe; paridad verificada en en_us, tr_tr, ckb_iq, de_de, es_419, fr_fr, hi_in, cmn_hans_cn (cobertura completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=False`), con ficheros externos de datos de tensor; tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo subyacente es `omniASR_CTC_7B` de Meta, un sistema de reconocimiento automático del habla multilingüe con cabeza CTC. La exportación a ONNX mantiene la arquitectura original: entrada de audio float32 con forma `[1, samples]` y salida de logits float32 con forma `[1, frames, 10288]`, lo que indica un vocabulario de 10.288 tokens del tokenizador SentencePiece. La conversión se realizó con `torch.onnx.export` en opset 18 con `dynamo=False`, sin reentrenamiento ni modificación intencionada de pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card remite al repositorio upstream de Meta para esos detalles. Como innovación de despliegue, el repositorio ofrece un grafo ONNX dinámico con soporte de precisión mixta: fp16 y bf16 almacenan los pesos de MatMul en media precisión mientras convoluciones, normalización, softmax y entradas/salidas permanecen en float32, reduciendo aproximadamente a la mitad la memoria de pesos y la descarga. También incluye un grafo INT8 dinámico para CPU.

## Capacidades

- Reconocimiento automático del habla multilingüe con salida CTC.
- Transcripción de audio mono de longitud variable (la librería remuestrea a 16 kHz y normaliza).
- Soporte de múltiples precisiones de inferencia: fp32, fp16, bf16 e INT8 dinámico.
- Ejecución en CPU y CUDA mediante ONNX Runtime.
- Verificación de integridad de assets mediante manifiesto SHA-256 en `config.json`.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR (solo CTC).
- Soporte de tool calling, agentes, visión y audio multimodal: no disponible (es un modelo ASR).

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio mono de longitud variable y devuelve texto mediante CTC, adecuado para pipelines de actas automáticas en entornos multilingües.
- Subtitulado y transcripción de vídeo: integrable en flujos de postproducción donde se necesita un modelo ASR portable en ONNX ejecutable en CPU o GPU.
- Atención al cliente con voz: transcripción de grabaciones o streams de audio en varios idiomas (es_419, en_us, fr_fr, de_de, entre otros verificados) para alimentar sistemas de análisis o búsqueda.
- Despliegue en entornos sin GPU: la variante INT8 dinámica permite ejecutar en CPU con degradación medida de WER/CER (por ejemplo, en_us WER 10,21 fp32 frente a 10,90 INT8).
- Investigación en ASR multilingüe: base reproducible para experimentos de paridad de precisión y evaluación en idiomas de bajos recursos (ckb_iq verificado).
- Integración en aplicaciones de escritorio o edge: el formato ONNX con ONNX Runtime facilita el empaquetado en aplicaciones locales sin dependencias de PyTorch.
- Evaluación de calidad por idioma: los informes de paridad incluidos permiten comparar fp32, fp16, bf16 e INT8 antes de elegir la precisión de producción.

## Benchmarks y rendimiento

Datos de paridad INT8 frente a FP32 publicados en el repositorio (WER y CER):

| Idioma | Metrica | FP32 | INT8 | Limite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 10,21 | 10,90 | 11,21 | 0,30 |
| en_us | CER | 4,29 | 4,45 | 4,79 | 0,34 |
| tr_tr | WER | 7,07 | 7,07 | 8,07 | 1,00 |
| tr_tr | CER | 1,99 | 1,91 | 2,49 | 0,57 |
| ckb_iq | WER | 27,45 | 26,33 | 28,82 | 2,49 |
| ckb_iq | CER | 6,18 | 5,99 | 6,68 | 0,68 |
| de_de | WER | 5,64 | 6,13 | 6,64 | 0,51 |
| de_de | CER | 1,36 | 1,44 | 1,86 | 0,42 |
| es_419 | WER | 4,74 | 4,35 | 5,74 | 1,40 |
| es_419 | CER | 2,06 | 1,96 | 2,56 | 0,60 |
| fr_fr | WER | 7,00 | 7,22 | 8,00 | 0,77 |
| fr_fr | CER | 2,20 | 2,27 | 2,70 | 0,42 |
| hi_in | WER | 17,56 | 17,80 | 18,56 | 0,76 |
| hi_in | CER | 14,84 | 15,50 | 15,59 | 0,08 |
| cmn_hans_cn | CER | 12,77 | 12,77 | 13,41 | 0,64 |

Paridad de precisión fp16/bf16 frente a fp32: 3/3 transcripciones idénticas en clips de inglés, turco y kurdo central. No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM residente en CUDA: 26,4 GiB en fp32; 13,4 GiB en fp16; 13,5 GiB en bf16 (Ampere o superior para bf16).
- En CPU, fp16 ahorra memoria pero no es más rápido; ONNX Runtime no tiene kernels bf16 para CPU. La variante INT8 dinámica está orientada a CPU.
- GPU recomendadas: no especificadas en la información; por memoria, fp16/bf16 cabe en GPUs de 16 GB o más (por ejemplo, A100, H100, RTX 4090) y fp32 requiere 32 GB o más (A100 40GB, H100).
- No cabe en GPUs consumer de 8-12 GB en fp32; en fp16/bf16 queda muy ajustado en 16 GB y no cabe en 12 GB.
- Opciones de despliegue: ONNX Runtime mediante `fast-omniasr` (backend `onnx`); TensorRT experimental; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo se referencia un informe de tiempos en `parity/ctc_int8.json` sin cifras en la información proporcionada).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada. Como referencia estructural, el modelo comparte origen con la familia Omnilingual ASR de Meta (`omniASR_CTC_7B`), de la que esta ficha es una conversión de formato; no se han facilitado cifras de modelos alternativos (por ejemplo, Whisper u otros ASR multilingües) para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-7B-ONNX | 7B | No disponible | Paridad INT8 publicada (ver tabla) | Apache-2.0 | ONNX en Hugging Face |
| Alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversión de formato: no cambia capacidades, cobertura de idiomas, precisión ni limitaciones del modelo upstream de Meta.
- Solo soporta la ruta CTC; no soporta la ruta de inferencia LLM/seq2seq de OmniASR.
- La precisión media (fp16/bf16) puede alterar palabras individuales cuando fp32 está cerca de un empate, igual que el bf16 por defecto de upstream.
- El soporte de TensorRT en `fast-omniasr` es experimental.
- ONNX Runtime no tiene kernels bf16 para CPU; bf16 requiere CUDA Ampere o superior.
- La entrada debe ser audio mono; la librería remuestrea a 16 kHz y normaliza.
- Los ficheros externos de datos de tensor referenciados por `model.onnx` son obligatorios y se descargan automáticamente.
- La cobertura completa de idiomas no está documentada en esta ficha; la paridad se verificó solo en ocho idiomas.
- Es una distribución independiente no afiliada ni respaldada por Meta.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos.

## Enlaces

- Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-7B-ONNX
- Repositorio de inferencia `fast-omniasr`: https://github.com/Emre-Akgul/fast-omniasr
- Repositorio upstream Omnilingual ASR de Meta: https://github.com/facebookresearch/omnilingual-asr
- Informe de paridad CPU INT8: `parity/ctc_int8.json` (en el repositorio)
- Informe de paridad de precisión: `parity/precision_agreement.json` (en el repositorio)
