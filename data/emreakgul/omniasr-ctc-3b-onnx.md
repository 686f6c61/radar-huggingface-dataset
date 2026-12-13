# EmreAkgul/omniASR-CTC-3B-ONNX

## Resumen

omniASR-CTC-3B-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_3B` de Meta, parte de la familia Omnilingual ASR. Lo desarrolla el usuario EmreAkgul como distribución independiente, no afiliada a Meta, y su propósito es permitir la inferencia del modelo original mediante ONNX Runtime a través de la librería `fast-omniasr`. No se trata de un modelo nuevo ni reentrenado: es una conversión de formato del checkpoint oficial de fairseq2, sin modificación intencional de pesos.

El modelo resuelve reconocimiento automático de voz (ASR) multilingüe con una cabeza de salida CTC. Con 3 000 millones de parámetros y un vocabulario de salida de 10 288 tokens, está pensado para transcripción en una amplia cobertura de idiomas, aunque la model card no detalla la lista exacta. La conversión usa `torch.onnx.export` con opset 18 y `dynamo=False`, generando un grafo de forma dinámica que acepta audio de longitud variable.

Su relevancia actual radica en que facilita el despliegue en entornos donde ONNX Runtime es preferible a PyTorch/fairseq2, con variantes de precisión verificadas (fp32, fp16, bf16 e INT8 para CPU) y un manifiesto de assets con hashes SHA-256 para verificar la integridad de la descarga. El repositorio ocupa 28,1 GB e incluye los pesos en varias precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC para ASR (exportación ONNX del checkpoint fairseq2 `omniASR_CTC_3B` de Meta) |
| Parametros totales | 3B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de forma dinámica `[1, samples]`) |
| Tipos de cuantizacion | fp32, fp16, bf16, INT8 dinámico (CPU) |
| Idiomas soportados | multilingüe; lista completa no disponible (paridad verificada en en, tr, ckb, de, es-419, fr, hi, cmn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=False`), con tensores externos en ficheros complementarios; tokenizer SentencePiece `tokenizer.model` |
| Entrada | `audio`, float32, forma `[1, samples]`, mono, 16 kHz |
| Salida | `logits`, float32, forma `[1, frames, 10288]` |
| Tamano del repositorio | 28,1 GB |
| Descargas / likes | 3 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `omniASR_CTC_3B` de Meta, un transformer con cabeza de salida CTC para reconocimiento de voz multilingüe. La exportación a ONNX no altera la arquitectura ni los pesos: se convierte el checkpoint oficial de fairseq2 con `torch.onnx.export`, opset 18 y `dynamo=False`, generando un grafo de forma dinámica. Los tensores de gran tamaño se almacenan en ficheros externos referenciados por `model.onnx`, todos ellos necesarios para la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card remite al repositorio upstream de Meta para esos detalles. La innovación técnica de esta distribución es la propia conversión: un manifiesto en `config.json` con tamaños y hashes SHA-256 de cada asset, variantes de precisión con paridad verificada frente a fp32, y una variante INT8 dinámica para CPU con informe de paridad (WER/CER) incluido en el repositorio.

## Capacidades

- Reconocimiento automático de voz multilingüe con salida CTC.
- Transcripción de audio mono, con remuestreo automático a 16 kHz y normalización gestionados por `fast-omniasr`.
- Entrada de audio de longitud variable gracias al grafo ONNX de forma dinámica.
- Inferencia en CPU y CUDA; bf16 disponible en GPU Ampere o superior.
- Variante INT8 para CPU con degradación de calidad medida y acotada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; únicamente la ruta CTC.
- Capacidades de visión, audio generativo o thinking mode: no disponibles.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo acepta audio de duración variable y devuelve texto con puntuación del tokenizer SentencePiece; adecuado para pipelines internos donde se prefiere ONNX Runtime a PyTorch.
- Subtitulado automático de vídeo en varios idiomas: la cobertura multilingüe y la salida CTC por frames permiten alinear transcripciones con marcas temporales en postproceso.
- Despliegue en servidores sin GPU: la variante INT8 dinámica está verificada en CPU con WER prácticamente idéntico a fp32 en en_us, de_de y es_419, lo que permite servir transcripciones en hardware modesto.
- Procesamiento por lotes de archivos de audio en investigación lingüística: el formato ONNX y el manifiesto con hashes facilitan reproducibilidad y auditoría de los pesos usados.
- Integración en aplicaciones de escritorio o edge con ONNX Runtime: el grafo dinámico evita recompilar por cada longitud de audio, simplificando el empaquetado.
- Evaluación comparativa de precisión en producción: las variantes fp16/bf16 reducen la memoria residente en CUDA de 13,5 GiB a 7,4–7,5 GiB, permitiendo desplegar en GPUs de menor capacidad manteniendo transcripciones idénticas en las pruebas de paridad.
- Transcripción de idiomas de bajos recursos: la paridad INT8 incluye kurdo central (ckb_iq) con WER de 24,93 en fp32, útil para proyectos de documentación de lenguas minoritarias, aunque con precisión limitada.

## Benchmarks y rendimiento

La model card no publica benchmarks comparativos con otros modelos, pero sí un informe de paridad INT8 frente a fp32 por idioma (WER y CER):

| Idioma | Metrica | FP32 | INT8 | Limite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 13,23 | 13,23 | 14,23 | 1,00 |
| en_us | CER | 5,00 | 5,00 | 5,50 | 0,50 |
| tr_tr | WER | 7,07 | 7,88 | 8,07 | 0,18 |
| tr_tr | CER | 2,02 | 2,10 | 2,52 | 0,43 |
| ckb_iq | WER | 24,93 | 25,77 | 26,18 | 0,41 |
| ckb_iq | CER | 5,26 | 5,39 | 5,76 | 0,36 |
| de_de | WER | 7,11 | 7,11 | 8,11 | 1,00 |
| de_de | CER | 1,51 | 1,51 | 2,01 | 0,50 |
| es_419 | WER | 4,74 | 4,74 | 5,74 | 1,00 |
| es_419 | CER | 2,19 | 2,19 | 2,69 | 0,50 |
| fr_fr | WER | 7,45 | 7,22 | 8,45 | 1,23 |
| fr_fr | CER | 2,54 | 2,65 | 3,04 | 0,39 |
| hi_in | WER | 14,93 | 15,05 | 15,93 | 0,88 |
| hi_in | CER | 12,26 | 12,56 | 12,87 | 0,31 |
| cmn_hans_cn | CER | 13,84 | 13,84 | 14,53 | 0,69 |

Además, la paridad de precisión fp16/bf16 frente a fp32 se midió sobre tres clips (inglés, turco y kurdo central), con 3/3 transcripciones idénticas en ambos casos. No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM residente en CUDA: 13,5 GiB en fp32; 7,4 GiB en fp16; 7,5 GiB en bf16.
- GPU recomendadas: cualquier GPU con al menos 16 GiB para fp32 (A100, H100, L40S, RTX 4090); con fp16/bf16 basta con 8–10 GiB, por lo que cabe en RTX 3080/4080 y superiores.
- bf16 requiere GPU Ampere o más reciente.
- En CPU, la variante INT8 dinámica es la ruta recomendada; fp16 en CPU ahorra memoria pero no es más rápida y ONNX Runtime no tiene kernels bf16 para CPU.
- Despliegue mediante ONNX Runtime a través de `fast-omniasr` (versión 0.3.0 o superior para selección de precisión); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Soporte TensorRT en `fast-omniasr` es experimental y FP16 puede alterar resultados.
- Latencia y throughput: no disponibles; el repositorio incluye un informe de tiempos para INT8 en `parity/ctc_int8.json`, pero no se detallan cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omniASR-CTC-3B-ONNX | 3B | audio dinámico | multilingüe (lista no disponible) | Apache-2.0 | ONNX |
| Whisper large-v3 | 1,55B | audio de 30 s por ventana | multilingüe (~99 idiomas) | MIT | PyTorch, ONNX, GGUF |
| MMS (Meta) | ~1B (por idioma) | audio variable | ~1 100 idiomas (modelos por idioma) | CC-BY-NC | PyTorch |
| Seamless M4T v2 | ~2,3B | audio variable | multilingüe | CC-BY-NC | PyTorch |

La comparación con Whisper large-v3 es la más directa por licencia permisiva y disponibilidad en ONNX; MMS y Seamless M4T tienen licencias no comerciales. No se dispone de datos de benchmarks que permitan comparar precisión entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todas las limitaciones del `omniASR_CTC_3B` upstream, incluidos sesgos y errores del original.
- Riesgo de alucinación y errores de transcripción, especialmente en idiomas de bajos recursos (WER de 24,93 en kurdo central frente a 4,74 en español latinoamericano).
- Solo soporta la ruta de inferencia CTC; no es compatible con la ruta LLM/seq2seq de OmniASR.
- La entrada debe ser audio mono; el remuestreo a 16 kHz y la normalización dependen de `fast-omniasr`.
- FP16 y bf16 pueden cambiar palabras individuales cuando fp32 está cerca de un empate; INT8 introduce pequeñas degradaciones en algunos idiomas (por ejemplo, turco WER 7,07 → 7,88).
- El soporte TensorRT es experimental y puede alterar resultados.
- Licencia Apache-2.0 permite uso comercial, pero la distribución es independiente y no está respaldada por Meta; conviene verificar la licencia upstream.
- Repositorio con solo 3 descargas y 0 likes: poca validación comunitaria.
- El repositorio de 28,1 GB incluye varias precisiones; la descarga selectiva por precisión requiere `fast-omniasr` 0.3.0 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/EmreAkgul/omniASR-CTC-3B-ONNX
- Repositorio `fast-omniasr`: https://github.com/Emre-Akgul/fast-omniasr
- Repositorio upstream Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Informe de paridad de precisión: `parity/precision_agreement.json` (dentro del repositorio)
- Informe de paridad INT8: `parity/ctc_int8.json` (dentro del repositorio)
