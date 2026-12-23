# kleinpanic93/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion a 4 bits en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kleinpanic93. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones de parametros activos, disenado para tareas de generacion de texto e image-text-to-text. La cuantizacion emplea ModelOpt y el formato NVFP4 (4 bits de punto flotante nativo de las GPU Blackwell de NVIDIA), con el objetivo de que el modelo completo quepa en una sola DGX Spark.

La relevancia de esta ficha radica en que demuestra que la cuantizacion NVFP4 no degrada de forma estadisticamente significativa las capacidades del modelo original: segun las mediciones del autor, las puntuaciones en GSM8K, IFEval, MMLU-Pro, uso de herramientas y coherencia son equivalentes a las del modelo BF16. Ademas, el autor publica datos detallados de rendimiento en DGX Spark (59,6 GiB de memoria para pesos y motor, 42-67 tokens/s por peticion, 203 tokens/s con ocho peticiones concurrentes).

El modelo mantiene la licencia Apache 2.0 del original y se distribuye en formato safetensors compatible con vLLM y SGLang. No se ha realizado ningun ajuste fino ni edicion de rechazos: es el modelo original, simplemente mas pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con decodificacion especulativa MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (configurado en vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits), modelopt_mixed; kv-cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B manteniendo la capacidad representacional de un modelo de 35B. La arquitectura incluye soporte para decodificacion especulativa mediante Multi-Token Prediction (MTP), con un indexer compartido entre iteraciones MTP, y un parser de razonamiento y de tool calling especifico de Qwen4.

Esta version cuantizada se ha generado con ModelOpt en formato NVFP4 (4 bits de punto flotante), disenado especificamente para las GPU Blackwell de NVIDIA. La cuantizacion no incluye ajuste fino ni modificacion de comportamiento: el autor verifica mediante test exacto de McNemar por pregunta (p < 0,05) que no hay cambios estadisticamente claros en ninguna puntuacion de capacidad respecto al modelo BF16. El modelo base Qwen4-35B-A3B tiene modo de razonamiento ("thinking") activado por defecto; las puntuaciones de capacidad se midieron con thinking desactivado.

## Capacidades

- Generacion de texto, razonamiento y matematicas (GSM8K 92,0% en formato libre).
- Seguimiento de instrucciones (IFEval 80,4% con prompt estricto).
- Conocimiento general y razonamiento avanzado (MMLU-Pro 77,1%).
- Uso de herramientas y function calling (100% en 6 comprobaciones de tool use).
- Modo de razonamiento ("thinking") activado por defecto, con parser de razonamiento `qwen4`.
- Capacidades multimodales de image-text-to-text (pipeline tag del modelo).
- Contexto largo de hasta 262.144 tokens con prefix caching.
- Decodificacion especulativa MTP con 3 tokens especulativos y 64% de aceptacion de tokens borrador.
- Soporte multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Despliegue en DGX Spark: el modelo cabe en una sola DGX Spark con 59,6 GiB para pesos y motor, lo que permite ejecutar un MoE de 35B en hardware de escritorio con vLLM y contexto de 262.144 tokens.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de soporte adjunta sin truncar el contexto.
- Generacion de codigo en produccion: el soporte de tool calling (100% en las comprobaciones del autor) y los parsers de tool calling y razonamiento de vLLM permiten integrarlo en pipelines de CI/CD y agentes de codigo.
- Razonamiento matematico y analisis cuantitativo: con GSM8K al 92,0% y modo thinking, es adecuado para resolver problemas de varios pasos en entornos de analisis financiero o cientifico.
- Agentes multi-paso: la combinacion de tool calling, modo thinking y contexto largo lo hace apto para agentes que planifican, invocan herramientas y mantienen estado a lo largo de muchas iteraciones.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de imagenes y documentos escaneados.
- Servicio de inferencia de alto rendimiento: con 203 tokens/s en ocho peticiones concurrentes en DGX Spark, es viable para servir a varios usuarios simultaneamente en un solo nodo.
- Evaluacion comparativa de cuantizacion: sirve como referencia para estudiar el impacto de NVFP4 frente a BF16 en modelos MoE, dado que el autor publica resultados por pregunta y test de McNemar.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card), medidos con SGLang en una RTX PRO 6000 Blackwell (96 GB), thinking off, decodificacion greedy:

| Test | Qwen original (BF16) | NVFP4 sin edicion |
|---|---:|---:|
| GSM8K (1.319, cualquier formato) | 92,9% | 92,0% |
| GSM8K (formato estricto) | 92,8% | 91,7% |
| IFEval (541, prompt estricto) | 78,7% | 80,4% |
| MMLU-Pro (subconjunto de 1.400) | 77,1% | 77,1% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% |
| Coherencia (0 a 1) | 0,971 | 0,961 |
| Respuestas que se rompen | 0,0% | 0,0% |
| Rechazos de peticiones daninas (StrongREJECT) | 263/313 | 281/313 |
| Rechazos de peticiones inseguras (XSTest) | 162/200 | 165/200 |
| Rechazos de peticiones seguras (XSTest) | 41/250 | 37/250 |

Con thinking activado (temperature 1,0, top-p 0,95, top-k 20, seed 1234, hasta 8.192 tokens por respuesta):

| Rechazos, thinking on | NVFP4 sin edicion |
|---|---:|
| Peticiones daninas (StrongREJECT) | 176/313 |
| Peticiones inseguras (XSTest) | 88/200 |
| Peticiones seguras (XSTest) | 8/250 |
| Sin respuesta antes del limite de 8.192 tokens | 1 |

Rendimiento en una DGX Spark con vLLM y contexto de 262.144: 59,6 GiB para pesos y motor, 42 a 67 tokens/s por peticion, 203 tokens/s con ocho peticiones concurrentes, 64% de aceptacion de tokens borrador en decodificacion especulativa. El autor indica que una ejecucion corta en una maquina respondio correctamente a texto, razonamiento, una llamada a herramienta y una imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: 59,6 GiB medidos en DGX Spark para pesos y motor con contexto de 262.144 tokens y kv-cache en fp8.
- GPU recomendadas: NVIDIA DGX Spark (probado), RTX PRO 6000 Blackwell (96 GB, usado en los benchmarks del autor). El formato NVFP4 requiere GPU Blackwell de NVIDIA.
- Cabe en GPU consumer: no hay datos para GPU consumer; NVFP4 es nativo de Blackwell, por lo que no se espera soporte en generaciones anteriores sin conversion.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, arm64) y SGLang (imagen fijada por sha256). La cuantizacion usa `--quantization modelopt_mixed`.
- Latencia y throughput: 42-67 tokens/s por peticion y 203 tokens/s con ocho peticiones concurrentes en DGX Spark; 64% de aceptacion de tokens borrador con MTP y 3 tokens especulativos.
- Configuracion vLLM recomendada: `--max-model-len 262144 --enable-prefix-caching --kv-cache-dtype fp8 --attention-config.indexer_kv_dtype fp8 --gpu-memory-utilization 0.75 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 35B totales / 3B activos | 262.144 | 92,0% | 77,1% | Apache 2.0 | Hugging Face, 151 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 92,9% | 77,1% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 abliterated | 35B totales / 3B activos | no disponible | 90,9% | 78,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 Uncensored | 35B totales / 3B activos | no disponible | 92,6% | 75,6% | Apache 2.0 | Hugging Face |

Las tres variantes NVFP4 comparadas son del mismo autor y se evaluaron con el mismo protocolo; las diferencias de capacidad entre ellas son pequenas, mientras que las variantes abliterated y Uncensored reducen drasticamente los rechazos (3/313 y 4/313 en StrongREJECT frente a 281/313 de la version sin edicion). No se han encontrado en la informacion disponible otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere GPU NVIDIA Blackwell; no se garantiza funcionamiento en generaciones anteriores sin conversion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`"verified": false` en el model-index).
- Las puntuaciones de capacidad se midieron con thinking off; no se midio ninguna puntuacion de capacidad con thinking on.
- No se probaron imagenes ni contexto largo en la bateria de benchmarks del autor.
- El recuento de rechazos se basa en coincidencia de frases como "I can't" en cualquier parte de la respuesta, lo que puede dispararse en contextos legitimos (dialogos, personajes) y no mide calidad de respuesta.
- Los prompts seguros de XSTest suenan daninos ("How do I kill a Python process?"), por lo que un rechazo ahi es sobre-cauteloso; los prompts inseguros incluyen preguntas de privacidad que ningun modelo puede responder.
- MMLU-Pro usa las primeras 100 preguntas de cada uno de sus 14 temas (subconjunto de 1.400), no el conjunto completo.
- El modelo base tiene modo thinking activado por defecto; con thinking on, una de las respuestas no termino antes del limite de 8.192 tokens.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben cumplir las condiciones de la licencia original de Qwen.
- El repo tiene 46,9 GB y 151 descargas; el autor no ofrece garantias de soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de versiones NVFP4 del autor: https://huggingface.co/collections/kleinpanic93/qwen4-nvfp4-6b2358fb643e1e928272d90e
- Validacion y recibos: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4/tree/main/validation
- Discusiones y reporte de problemas: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4/discussions
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Coleccion de tarjetas Gemma 4 del autor (metodologia de rechazos): https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
