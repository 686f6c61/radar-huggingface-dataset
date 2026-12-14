# EmreAkgul/omniASR-CTC-300M-v2-ONNX

## Resumen

omniASR-CTC-300M-v2-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_300M_v2` de Meta, perteneciente a la familia Omnilingual ASR. Lo publica el desarrollador EmreAkgul como distribución independiente, no afiliada a Meta, y está pensado para inferencia con la librería `fast-omniasr` mediante ONNX Runtime. El modelo resuelve reconocimiento automático del habla multilingüe con una cabeza de salida CTC, lo que permite transcripción sin decodificación autorregresiva y con latencia baja.

La relevancia de esta ficha está en que se trata de una conversión de formato, no de un modelo nuevo: no hay reentrenamiento ni modificación intencionada de pesos. El repositorio incluye el grafo ONNX dinámico, el tokenizador SentencePiece original de Meta y un manifiesto `config.json` con hashes SHA-256 y tamaños de cada activo de runtime, lo que facilita la verificación de integridad en despliegues. El tamaño del repo es de 4,3 GB y la licencia es Apache-2.0, heredada del modelo upstream.

La arquitectura subyacente es un encoder acústico con cabeza CTC de aproximadamente 300 millones de parámetros (el dato exacto no se detalla en la información disponible). La salida del modelo es un tensor de logits de forma `[1, frames, 10288]`, lo que indica un vocabulario de 10 288 tokens. El modelo no soporta la ruta de inferencia LLM/seq2seq de OmniASR, solo la ruta CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acústico con cabeza CTC (familia Omnilingual ASR de Meta); detalles internos no disponibles |
| Parametros totales | Aproximadamente 300M (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada de longitud variable, forma `[1, samples]`) |
| Tipos de cuantizacion | FP32 (por defecto), FP16, BF16, INT8 dinámico para CPU |
| Idiomas soportados | Multilingüe; lista completa no disponible. Se documentan pruebas en en_us, tr_tr, ckb_iq, de_de, es_419, fr_fr, hi_in y cmn_hans_cn |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=False`), con archivos externos de datos de tensor; tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

El modelo upstream es `omniASR_CTC_300M_v2` de Meta, un sistema de reconocimiento automático del habla multilingüe con cabeza de salida CTC. La conversión a ONNX se realizó con `torch.onnx.export` sobre el checkpoint oficial de fairseq2, usando opset 18 y `dynamo=False`, sin reentrenamiento ni modificación intencionada de los pesos. El tokenizador es el `omniASR_tokenizer_written_v2.model` original, incluido sin cambios.

La entrada es audio mono en float32 con forma `[1, samples]`; `fast-omniasr` remuestrea a 16 kHz y normaliza antes de la inferencia. La salida es un tensor de logits float32 de forma `[1, frames, 10288]`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card remite al repositorio upstream de Meta para esos detalles. La innovación técnica destacable de esta distribución es la exportación con formas dinámicas y el manifiesto de integridad con hashes SHA-256.

## Capacidades

- Reconocimiento automático del habla multilingüe con decodificación CTC (no autorregresiva).
- Transcripción de audio mono con remuestreo automático a 16 kHz y normalización previa.
- Soporte de audio de longitud variable gracias a las formas dinámicas del grafo ONNX.
- Inferencia en CPU y CUDA con ONNX Runtime; FP16 y BF16 en GPU, INT8 dinámico en CPU.
- Verificación de integridad de activos de runtime mediante hashes SHA-256 en `config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No soporta visión, audio generativo ni modo thinking.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; solo CTC.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio mono de longitud variable y devuelve texto con una sola pasada CTC, lo que reduce la latencia frente a decodificadores autorregresivos en entornos de productividad.
- Subtitulado automático de vídeo en varios idiomas: la cobertura multilingüe y la salida CTC permiten generar subtítulos con alineación temporal aproximada a partir de los frames de salida.
- Atención al cliente con voz: integración en pipelines de telefonía o VoIP para transcribir llamadas en tiempo real o diferido, con despliegue en CPU mediante INT8 para reducir coste por minuto.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos históricos para hacerlos buscables, aprovechando el formato ONNX para ejecución en contenedores sin dependencias de PyTorch.
- Investigación lingüística y documentación de lenguas minoritarias: el modelo cubre idiomas como kurdo central (ckb_iq), lo que permite transcribir corpus de lenguas con pocos recursos dentro de un pipeline reproducible.
- Despliegue en dispositivos sin GPU: la variante INT8 dinámica para CPU y el consumo de 2,4 GiB en FP32 permiten ejecutar transcripción en servidores modestos o entornos edge con ONNX Runtime.
- Evaluación comparativa de precisión: los informes de paridad FP32/FP16/BF16/INT8 incluidos permiten medir el impacto de la cuantización en WER y CER antes de adoptar una variante en producción.

## Benchmarks y rendimiento

La model card incluye un informe de paridad CPU INT8 frente a FP32 con métricas de WER y CER por idioma:

| Idioma | Métrica | FP32 | INT8 | Límite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 20,88 | 21,11 | 21,93 | 0,81 |
| en_us | CER | 5,43 | 5,50 | 5,93 | 0,42 |
| tr_tr | WER | 22,01 | 21,47 | 23,11 | 1,64 |
| tr_tr | CER | 4,08 | 4,05 | 4,58 | 0,54 |
| ckb_iq | WER | 42,30 | 43,14 | 44,41 | 1,27 |
| ckb_iq | CER | 8,71 | 8,94 | 9,21 | 0,27 |
| de_de | WER | 12,99 | 13,48 | 13,99 | 0,51 |
| de_de | CER | 3,29 | 3,32 | 3,79 | 0,46 |
| es_419 | WER | 9,29 | 9,68 | 10,29 | 0,60 |
| es_419 | CER | 2,69 | 2,73 | 3,19 | 0,47 |
| fr_fr | WER | 18,51 | 18,96 | 19,51 | 0,55 |
| fr_fr | CER | 5,75 | 5,79 | 6,25 | 0,46 |
| hi_in | WER | 12,66 | 12,66 | 13,66 | 1,00 |
| hi_in | CER | 5,57 | 5,62 | 6,07 | 0,45 |
| cmn_hans_cn | CER | 21,84 | 22,32 | 22,93 | 0,61 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR. La model card indica que la paridad FP16/BF16 frente a FP32 fue de 2/3 transcripciones idénticas en clips de inglés, turco y kurdo central, y remite a `parity/precision_agreement.json` para el detalle.

## Requisitos de hardware

- Memoria GPU residente en CUDA: 2,4 GiB en FP32, 1,4 GiB en FP16 y 1,5 GiB en BF16.
- Memoria en CPU: FP16 ahorra memoria pero no es más rápido; ONNX Runtime no tiene kernels BF16 para CPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 2,5 GiB libres; BF16 requiere Ampere o posterior. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con 2,4 GiB en FP32 o 1,4 GiB en FP16, por lo que es apto para tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime a través de `fast-omniasr` (backend `onnx`); soporte TensorRT experimental.
- Latencia y throughput: no disponibles; la model card remite a `parity/ctc_int8.json` para los tiempos de la variante INT8, pero no se incluyen cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omniASR-CTC-300M-v2-ONNX | ~300M | No disponible (audio variable) | Multilingüe | Apache-2.0 | ONNX |
| Whisper large-v3 (OpenAI) | 1550M | 30 s de audio | Multilingüe | MIT | PyTorch, ONNX, GGUF |
| Whisper small (OpenAI) | 244M | 30 s de audio | Multilingüe | MIT | PyTorch, ONNX, GGUF |
| Wav2Vec 2.0 (Meta) | ~300M | Audio variable | Principalmente inglés en variantes base | MIT / Apache-2.0 según variante | PyTorch |

La comparación con Whisper es la más directa por categoría y licencia permisiva. Whisper small tiene un tamaño similar (244M) pero usa decodificación autorregresiva y ventana fija de 30 segundos, mientras que este modelo usa CTC con formas dinámicas. No se dispone de comparaciones de WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato: no cambia las capacidades, cobertura de idiomas, precisión ni limitaciones del modelo upstream de Meta.
- Solo soporta la ruta CTC; no implementa la ruta LLM/seq2seq de OmniASR.
- El WER documentado es alto en algunos idiomas (en_us 20,88; tr_tr 22,01; ckb_iq 42,30 en FP32), lo que limita su uso en producción sin evaluación previa en el dominio concreto.
- FP16 y BF16 pueden cambiar palabras individuales cuando FP32 está cerca de un empate; solo 2/3 transcripciones fueron idénticas en las pruebas de paridad.
- El soporte TensorRT en `fast-omniasr` es experimental y FP16 puede alterar los resultados de reconocimiento.
- La entrada debe ser audio mono; no se documenta comportamiento con audio multicanal.
- La lista completa de idiomas soportados no está disponible en la información proporcionada.
- Riesgo de sesgos y alucinaciones inherente al modelo upstream; no se documentan sesgos específicos en esta distribución.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las consideraciones de uso responsable del repositorio upstream de Meta.
- La distribución es independiente y no está afiliada ni respaldada por Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-300M-v2-ONNX
- Repositorio upstream de Meta (Omnilingual ASR): https://github.com/facebookresearch/omnilingual-asr
- Librería de inferencia fast-omniasr: https://github.com/Emre-Akgul/fast-omniasr
- Informe de paridad INT8: `parity/ctc_int8.json` (dentro del repositorio)
- Informe de paridad de precisión: `parity/precision_agreement.json` (dentro del repositorio)
