# diarizeapp/canary-qwen-2.5b-onnx-qnn

## Resumen

Canary-Qwen-2.5B ONNX QNN es una build precompilada del modelo de reconocimiento automático del habla nvidia/canary-qwen-2.5b, publicada por diarizeapp, orientada a ejecutar la inferencia sobre la NPU Hexagon HTP de los SoC Qualcomm Snapdragon X Elite (SM8380). El paquete incluye tres grafos ONNX con contexto de ejecución (EPContext) para el encoder FastConformer, el adaptador de modalidad y el decoder Qwen3 con LoRA fusionado, dividido en prefill y decode, cuantizados en w8a16 y ligados a la versión QAIRT 2.50.40.260831140417.

El modelo combina un encoder de audio FastConformer con un decoder de lenguaje Qwen3 de aproximadamente 2.500 millones de parámetros, lo que permite transcribir audio en inglés con un componente lingüístico de tipo LLM. La relevancia de esta build concreta es que traslada ese pipeline a hardware de PC con NPU, sin GPU dedicada, mediante un bucle de host documentado paso a paso (log-mel, ventanas de 8 s, KV cache y decodificación greedy).

El repositorio ocupa 10,0 GB e incluye pesos ONNX, bins QNN, tokenizer, embeddings en fp16, filtros mel y metadatos de construcción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + adaptador de modalidad + decoder Qwen3 (LoRA fusionado), exportado a ONNX con EPContext para QNN |
| Parametros totales | 2.500 millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de encoder fijas de 8 s; KV cache de 384 posiciones (2 x 28 capas, 8 cabezas, 128 dimensiones) |
| Tipos de cuantizacion | w8a16 en NPU (HTP); embeddings en fp16; grafos de referencia fp32 en CPU |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (EPContext) + bins QNN (`*_ctx_qnn.bin`), `embeddings_fp16.npy`, `mel_filters.npy`, `mel_window.npy`, `tokenizer.json` |

## Arquitectura y entrenamiento

El pipeline consta de tres grafos: `audio_encoder_ctx.onnx` (FastConformer), un adaptador de modalidad y el decoder Qwen3 con LoRA fusionado, separado en `decoder_prefill_ctx.onnx` y `decoder_decode_ctx.onnx`. El encoder procesa ventanas fijas de 8 s (mel de `[1,128,800]`) y produce `audio_embeds[1,100,2048]` por ventana; la atención del encoder nunca cruza el límite de ventana. El decoder usa 28 capas, 8 cabezas de atención y dimensión de cabeza 128, con KV cache de 384 posiciones y vocabulario de 151.936 tokens.

El prompt sigue la plantilla de chat de Qwen con el texto `Transcribe the following: ` más una etiqueta de localización, e intercala los tokens de audio con los embeddings del encoder. El prefill se hace en bloques de 32 tokens y la decodificación es greedy con parada en los ids EOS 151643 y 151645 o tras 24 tokens idénticos consecutivos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden al modelo base nvidia/canary-qwen-2.5b y no se detallan en esta ficha.

La innovación principal de esta build es la compilación a EPContext de QNN para el Hexagon HTP con cuantización w8a16, lo que permite ejecutar el pipeline completo en la NPU de un Snapdragon X Elite sin GPU. Para otros dispositivos o versiones de SDK hay que reconstruir con `canary_qwen_pipeline.py`.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de transcripción plana.
- Procesamiento de audio en ventanas de 8 s con concatenación de embeddings entre ventanas.
- Decodificación autorregresiva con KV cache y prefill por bloques de 32 tokens.
- Ejecución en NPU Qualcomm Hexagon HTP (Snapdragon X Elite, SM8380) mediante QNN.
- Bucle de host documentado: log-mel con preemphasis 0.97, STFT n_fft 512, hop 160, normalización por característica y padding a ventanas completas.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local en portátiles con Snapdragon X Elite: el pipeline corre íntegramente en la NPU con RTF medio de 0,377, lo que permite transcribir audio sin GPU ni conexión a la nube.
- Subtitulado y actas de reuniones en inglés: las ventanas de 8 s y la concatenación de embeddings permiten procesar grabaciones largas por pasadas de 2 x 8 s con memoria acotada.
- Procesamiento por lotes en dispositivos de borde: el formato ONNX QNN y los bins precompilados facilitan el despliegue en equipos Windows ARM sin cadena de compilación adicional.
- Integración en aplicaciones de dictado: el bucle de host detalla exactamente las entradas y salidas de cada grafo, lo que simplifica envolver el modelo en un servicio local.
- Evaluación comparativa frente a CPU fp32: la model card reporta CER macro de 0,1095 y peor clip de 0,4199 frente a los grafos fp32 de CPU del mismo pipeline, útil como referencia de calidad.
- Prototipado de ASR sobre NPU para investigación: permite medir throughput (11,0 tokens/s) y latencia en hardware Qualcomm antes de portar a otros SDK o dispositivos.

## Benchmarks y rendimiento

Datos medidos en 6 clips contra los grafos fp32 de CPU del mismo pipeline:

| Metrica | Valor |
|---|---|
| CER macro | 0,1095 |
| Peor clip (CER) | 0,4199 |
| RTF medio | 0,377 |
| Throughput | 11,0 tokens/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech WER, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP en Snapdragon X Elite (SM8380), con QAIRT 2.50.40.260831140417.
- Tamaño del repositorio: 10,0 GB; los grafos QNN w8a16 reducen el peso en ejecución respecto a fp32, pero no se detalla la VRAM o memoria NPU exacta necesaria.
- No cabe en GPU consumer convencional como build QNN: está ligado a la NPU Qualcomm; para GPU o CPU habría que reconstruir con `canary_qwen_pipeline.py`.
- Despliegue: runtime ONNX Runtime con ejecución QNN (EPContext) y los bins `*_ctx_qnn.bin` junto a cada wrapper; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF medio 0,377 y 11,0 tokens/s medidos en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/canary-qwen-2.5b-onnx-qnn | 2.500 M | Ventanas de 8 s, KV 384 | Inglés | Apache 2.0 | ONNX QNN para Snapdragon X Elite |
| nvidia/canary-qwen-2.5b | 2.500 M | no disponible | Inglés | Apache 2.0 | Modelo base en Hugging Face |
| Whisper large-v3 | no disponible en la información | no disponible | Multilingüe | no disponible en la información | no disponible en la información |

La comparativa se limita al modelo base y a una referencia genérica; no se dispone de datos de rendimiento de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La build está ligada a QAIRT 2.50.40.260831140417 y al SoC SM8380; otras versiones de SDK o dispositivos requieren reconstrucción.
- El encoder usa ventanas fijas de 8 s, por lo que la atención no cruza ventanas y puede afectar a la coherencia en audio continuo.
- El peor clip alcanza CER 0,4199, lo que indica variabilidad notable según la calidad del audio.
- Riesgo de alucinación propio de un decoder de tipo LLM; la decodificación greedy con parada por 24 tokens idénticos mitiga bucles, pero no los elimina.
- La licencia Apache 2.0 debe verificarse en la model card del modelo base antes de redistribuir.
- No se documentan sesgos conocidos ni restricciones de uso comercial adicionales más allá de la licencia.

## Enlaces

- https://huggingface.co/diarizeapp/canary-qwen-2.5b-onnx-qnn
- https://huggingface.co/nvidia/canary-qwen-2.5b
