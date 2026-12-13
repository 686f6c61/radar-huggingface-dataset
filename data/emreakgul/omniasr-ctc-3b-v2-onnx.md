# EmreAkgul/omniASR-CTC-3B-v2-ONNX

## Resumen

omniASR-CTC-3B-v2-ONNX es una exportación a formato ONNX del modelo `omniASR_CTC_3B_v2` de Meta, perteneciente a la familia Omnilingual ASR. Se trata de un sistema de reconocimiento automático del habla (ASR) multilingüe con cabeza de salida CTC, pensado para transcripción de audio en múltiples idiomas dentro de un único modelo. La conversión la firma el desarrollador EmreAkgul y está orientada a su uso con la librería `fast-omniasr`, un runtime ligero basado en ONNX Runtime.

El modelo resuelve el problema de la transcripción multilingüe sin necesidad de disponer de un modelo distinto por idioma, algo relevante para aplicaciones que procesan audio de procedencia diversa. La exportación conserva los pesos originales sin reentrenamiento ni modificación intencionada, con opset 18 y un grafo dinámico que acepta longitudes de audio variables. El repositorio ocupa 32,4 GB e incluye variantes de precisión fp32, fp16, bf16 e INT8 para CPU.

Su relevancia actual radica en que ofrece una vía de despliegue en producción sobre ONNX Runtime, con verificación de integridad mediante hashes SHA-256 en `config.json`, y con informes de paridad de precisión publicados. No obstante, es una distribución independiente no afiliada a Meta, y su adopción está condicionada a la madurez de `fast-omniasr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de salida CTC (exportación ONNX del checkpoint fairseq2 `omniASR_CTC_3B_v2`) |
| Parametros totales | 3B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada dinámico, `[1, samples]`) |
| Tipos de cuantizacion | fp32 (por defecto), fp16, bf16, INT8 dinámico para CPU |
| Idiomas soportados | multilingüe; lista completa no disponible (paridad medida en en_us, tr_tr, ckb_iq, de_de, es_419, fr_fr, hi_in, cmn_hans_cn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, `dynamo=False`) con archivos externos de datos de tensor; tokenizer SentencePiece |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder con cabeza CTC, exportado desde el checkpoint oficial de fairseq2 de Meta. La exportación se realizó con `torch.onnx.export`, opset 18 y `dynamo=False`, generando un grafo dinámico cuya entrada es `audio` (float32, forma `[1, samples]`) y cuya salida son `logits` (float32, forma `[1, frames, 10288]`). El vocabulario de salida de 10.288 símbolos corresponde al tokenizer SentencePiece `omniASR_tokenizer_written_v2.model`, incluido sin modificar. Los tensores de gran tamaño se almacenan en archivos externos referenciados por `model.onnx`, todos ellos necesarios para la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card remite al repositorio upstream de Meta para esos detalles. La innovación técnica destacable de esta distribución es la exportación ONNX con soporte de precisión mixta: en fp16 y bf16 solo se almacenan en media precisión los pesos de las MatMul, mientras que convoluciones, normalización, softmax y todas las entradas y salidas permanecen en float32. En la variante INT8, las capas feed-forward interiores del encoder usan INT8, mientras que el primer y último décimo de capas del encoder, la atención y la proyección de salida se mantienen en FP32.

## Capacidades

- Reconocimiento automático del habla multilingüe con un único modelo y cabeza CTC.
- Transcripción de audio mono con remuestreo automático a 16 kHz y normalización previa a la inferencia.
- Entrada de audio de longitud variable gracias al grafo ONNX dinámico.
- Soporte de inferencia en CPU y CUDA, con variantes de precisión fp32, fp16, bf16 e INT8.
- Verificación de integridad de los activos de runtime mediante hashes SHA-256 en `config.json`.
- No soporta la ruta de inferencia LLM/seq2seq de OmniASR; solo la ruta CTC.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio mono de duración variable y generar la transcripción completa, adecuado para equipos con reuniones en varios idiomas dentro de una misma organización.
- Subtitulado automático de vídeo: integrado en un pipeline que extrae la pista de audio, la remuestrea a 16 kHz y llama al modelo, permitiendo generar subtítulos multilingües con una sola instancia desplegada.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para su posterior indexación y búsqueda, con la ventaja de cubrir idiomas como inglés, turco, alemán, español, francés e hindi con el mismo modelo.
- Despliegue en CPU sin GPU: la variante INT8 dinámica permite ejecutar la transcripción en servidores sin acelerador, con una degradación de WER medida y documentada (por ejemplo, 9,28 a 9,51 en en_us).
- Investigación lingüística y corpus: transcripción de grabaciones de campo en lenguas de bajos recursos, dado el enfoque omnilingüe del modelo upstream, aunque la cobertura exacta de idiomas no está documentada en esta ficha.
- Prototipado rápido con ONNX Runtime: el ejemplo de uso con `fast_omniasr` y `backend="onnx"` permite validar un pipeline ASR en pocas líneas antes de invertir en infraestructura.
- Servicios de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva, eligiendo fp16 en GPU para reducir la memoria residente a 7,4 GiB.

## Benchmarks y rendimiento

La model card incluye métricas de paridad de precisión (FP32 frente a INT8) sobre varios idiomas, no benchmarks comparativos con otros modelos. Se reproducen a continuación:

| Idioma | Métrica | FP32 | INT8 | Límite | Margen |
|---|---|---:|---:|---:|---:|
| en_us | WER | 9,28 | 9,51 | 10,28 | 0,77 |
| en_us | CER | 2,85 | 2,97 | 3,35 | 0,38 |
| tr_tr | WER | 8,42 | 8,15 | 9,42 | 1,27 |
| tr_tr | CER | 1,55 | 1,51 | 2,05 | 0,54 |
| ckb_iq | WER | 24,65 | 24,65 | 25,88 | 1,23 |
| ckb_iq | CER | 5,30 | 5,21 | 5,80 | 0,59 |
| de_de | WER | 6,37 | 6,62 | 7,37 | 0,75 |
| de_de | CER | 1,47 | 1,51 | 1,97 | 0,46 |
| es_419 | WER | 4,55 | 4,94 | 5,55 | 0,60 |
| es_419 | CER | 1,46 | 1,53 | 1,96 | 0,43 |
| fr_fr | WER | 5,87 | 5,64 | 6,87 | 1,23 |
| fr_fr | CER | 1,40 | 1,40 | 1,90 | 0,50 |
| hi_in | WER | 7,05 | 6,69 | 8,05 | 1,36 |
| hi_in | CER | 3,24 | 3,09 | 3,74 | 0,65 |
| cmn_hans_cn | CER | 13,25 | 13,25 | 13,91 | 0,66 |

En paridad de media precisión, la model card indica que fp16 produjo 3 de 3 transcripciones idénticas frente a fp32 y bf16 2 de 3, medidas sobre clips en inglés, turco y kurdo central. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp32: 13,4 GiB residentes en CUDA; en fp16: 7,4 GiB; en bf16: 7,5 GiB (solo en Ampere o superior).
- La variante INT8 dinámica está pensada para CPU y no requiere GPU.
- GPU recomendadas: no se especifican modelos concretos; por memoria, fp16 encaja en tarjetas con 8 GB o más (RTX 3070/4060 Ti, RTX 4090), mientras que fp32 requiere 16 GB o más (A100, H100, RTX 4090 con margen ajustado).
- En GPU de consumo: sí cabe en fp16 y bf16; fp32 es ajustado en tarjetas de 16 GB.
- Opciones de despliegue: ONNX Runtime a través de `fast-omniasr` (backend `onnx`); soporte TensorRT experimental.
- Latencia y throughput: no disponibles; la model card solo indica que en CPU fp16 ahorra memoria pero no es más rápido y que ONNX Runtime no tiene kernels bf16 para CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa con alternativas como Whisper large-v3, MMS o SeamlessM4T. A continuación se ofrece una comparación cualitativa limitada a los datos disponibles de este modelo:

| Modelo | Parámetros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| omniASR-CTC-3B-v2-ONNX | 3B | audio dinámico mono | Apache-2.0 | ONNX | Hugging Face |
| Alternativas ASR multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversión de formato: no modifica capacidades, cobertura de idiomas, precisión ni limitaciones del modelo upstream.
- Solo soporta la ruta CTC; no implementa la inferencia LLM/seq2seq de OmniASR.
- La lista completa de idiomas soportados no está documentada en esta ficha; la cobertura real debe consultarse en el repositorio upstream.
- ONNX FP32 es la ruta verificada; TensorRT es experimental y FP16 puede alterar resultados de reconocimiento en palabras donde fp32 está cerca de un empate.
- En CPU, fp16 ahorra memoria pero no acelera la inferencia, y bf16 no está disponible en CPU en ONNX Runtime.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; deben evaluarse en el modelo upstream.
- El repositorio es una distribución independiente no afiliada ni respaldada por Meta.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de los datos de entrenamiento.
- El tamaño del repositorio (32,4 GB) y la necesidad de descargar archivos externos de tensor pueden complicar despliegues con ancho de banda limitado.
- Las métricas de paridad se midieron sobre un conjunto reducido de idiomas y clips, por lo que no garantizan el mismo comportamiento en otros dominios o acentos.

## Enlaces

- [Hugging Face: EmreAkgul/omniASR-CTC-3B-v2-ONNX](https://huggingface.co/EmreAkgul/omniASR-CTC-3B-v2-ONNX)
- [Repositorio fast-omniasr](https://github.com/Emre-Akgul/fast-omniasr)
- [Repositorio upstream Omnilingual ASR (Meta)](https://github.com/facebookresearch/omnilingual-asr)
