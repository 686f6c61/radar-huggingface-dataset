# AlanHuang99/gemma-4-31B-it-w3a16-g64-ct

## Resumen

`AlanHuang99/gemma-4-31B-it-w3a16-g64-ct` es una cuantizacion a 3 bits de los pesos de Google Gemma 4 31B en su variante instruction-tuned, generada por el usuario AlanHuang99 con GPTQ y empaquetada en el formato compressed-tensors para su uso en vLLM. El modelo parte de los pesos de 16 bits procedentes del proceso de quantization-aware training de Google (`google/gemma-4-31B-it-qat-q4_0-unquantized`) y reduce el peso en disco de 23,3 GB (version oficial de 4 bits) a 18,7 GB.

La ficha tecnica es relevante porque documenta una cuantizacion de terceros con mediciones empiricas en hardware AMD (Radeon AI PRO R9700, 32 GB) mediante el plugin `r9700-vllm`, que aporta kernels de 3 bits sobre ROCm. El autor reporta una perdida minima de calidad frente a la version oficial de 4 bits en GSM8K (486/500 frente a 487/500) y una mejora de velocidad con decodificacion especulativa (hasta 80 tokens/s en un solo request frente a 31,9 sin drafter). Es, por tanto, una alternativa orientada a despliegues con VRAM ajustada y GPUs AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 31B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 81.920 tokens (configuracion medida en vLLM con `--max-model-len 81920`) |
| Tipos de cuantizacion | Pesos 3 bits simetricos (W3A16, grupos de 64); activaciones en bfloat16; capas de embedding, output head y encoder de vision en 16 bits |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors en formato compressed-tensors (GPTQ), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GPTQ capa a capa realizada con llm-compressor 0.15.0 y compressed-tensors 0.20.1 sobre los pesos de 16 bits de `google/gemma-4-31B-it-qat-q4_0-unquantized` (revision `1e4d8beecacb8b7590c1d8bedd7335f687bf311f`). Los pesos se almacenan como enteros con signo de 3 bits, simetricos, con una escala por grupo de 64 valores de entrada; el observador es min-max con ordenacion estatica de activaciones, damping de 0,01 y tamano de bloque de 128. La calibracion se realizo con 128 secuencias de 2.048 tokens del split de entrenamiento de WikiText-2, cada una envuelta en la plantilla de chat del modelo.

Se mantienen en 16 bits el output head, los embeddings y el encoder de vision, y las activaciones se ejecutan en bfloat16. El autor indica que solo se ha probado el camino de texto; el encoder de vision no ha sido validado en esta cuantizacion. Los ficheros `recipe.yaml` y `CALIBRATION.json` del repositorio contienen los ajustes exactos y `SHA256SUMS` lista las sumas de verificacion de cada archivo (`model.safetensors`: `870a0aa8de1cf5f575a4162544e479102b0eadcd62cf7cb7ca31bd2db756e065`).

## Capacidades

- Generacion de texto conversacional en formato chat (modelo instruction-tuned).
- Razonamiento aritmetico, evaluado con GSM8K (486/500 respuestas correctas en los primeros 500 problemas del test).
- Generacion de codigo y redaccion, presentes en el conjunto de prompts usado para medir velocidad.
- Capacidad multimodal image-text-to-text declarada en la pipeline tag, aunque el autor solo ha probado el camino de texto y el encoder de vision permanece en 16 bits sin validar.
- Modo de razonamiento ("thinking") desactivado en todas las mediciones reportadas; no se documenta su comportamiento con el modo activo.
- Soporte de decodificacion especulativa en vLLM mediante el drafter `google/gemma-4-31B-it-qat-q4_0-unquantized-assistant` (metodo MTP, 4 tokens especulados), con una tasa de aceptacion del 65 % (3,6 tokens por pasada de verificacion).
- Soporte de prefix caching y KV cache en fp8 en vLLM.
- Soporte de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU AMD de 32 GB: el modelo esta pensado para ejecutarse en una Radeon AI PRO R9700 con el plugin `r9700-vllm` y vLLM 0.35.0, aprovechando que los 18,7 GB de pesos dejan unos 4,6 GB adicionales para cache de atencion frente a la version oficial de 4 bits.
- Servicio de chat con contexto largo: con `--max-model-len 81920` y KV cache en fp8 cabe una ventana de 81.920 tokens en una tarjeta de 32 GB, adecuada para conversaciones multi-turno extensas o analisis de documentos largos.
- Inferencia de baja concurrencia con decodificacion especulativa: en un solo request el drafter eleva el rendimiento de 31,9 a 78,8-80,0 tokens/s, util para asistentes interactivos con pocos usuarios simultaneos.
- Evaluacion de cuantizaciones de 3 bits: el repositorio incluye receta, calibracion y sumas de verificacion, lo que permite reproducir y auditar el proceso de cuantizacion antes de adoptarlo.
- Razonamiento aritmetico en produccion ligera: la perdida de precision en GSM8K frente a la version de 4 bits es de un unico problema (486 frente a 487 de 500), por lo que sirve para tareas de resolucion de problemas matematicos con requisitos de VRAM estrictos.
- Entornos de laboratorio con ROCm: como referencia para validar kernels de 3 bits sobre AMD y comparar su comportamiento con el kernel Triton mas lento cuando los lotes de verificacion superan las 8 filas del kernel HIP.

## Benchmarks y rendimiento

Calidad (vLLM 0.35.0 con el plugin r9700-vllm, solo texto, decodificacion greedy, thinking desactivado):

| Prueba | Este archivo (3 bits) | google/gemma-4-31B-it-qat-w4a16-ct (4 bits) |
|---|---:|---:|
| GSM8K, primeros 500 problemas del test, respuestas correctas | 486 | 487 |
| Perdida en respuestas de referencia: NLL medio por token de las respuestas greedy de vLLM sin plugin con el archivo de 4 bits sobre 16 prompts de chat (3.352 tokens) | 0,200 | 0,066 |
| Texto de test de WikiText-2, 16 fragmentos de 1.024 tokens: NLL medio por token | 7,21 | 6,95 |

El autor advierte que los valores de WikiText-2 son altos en ambos archivos porque se puntua un modelo de chat sobre texto plano fuera de su formato de chat, y solo sirven para comparar los dos ficheros.

Velocidad (una Radeon AI PRO R9700 a 300 W por defecto, imagen `vllm/vllm-openai-rocm` con vLLM 0.35.0 y el plugin r9700-vllm con `R9700_W4=1 R9700_W3_HIP=1`; 16 prompts de chat, greedy, hasta 256 tokens nuevos, ventana de 4.096 tokens; drafter `google/gemma-4-31B-it-qat-q4_0-unquantized-assistant` en int8 con 4 tokens especulados):

| Configuracion | Un request: tokens/s sobre todos los prompts | Mediana por prompt | 4 requests simultaneos: tokens/s totales | 8 requests simultaneos |
|---|---:|---:|---:|---:|
| Sin drafter, cache de atencion en 16 bits | 31,9 | 31,9 | 92,5 | 133,0 |
| Con drafter, cache de atencion en 16 bits | 78,8 | 84,8 | 61,1 | 130,0 |
| Con drafter, cache de atencion en 8 bits, prefix caching, maximo 4 secuencias | 80,0 | 88,0 | 59,6 | no disponible |

Con 4 requests simultaneos el drafter empeora el total (61,1 frente a 92,5 tokens/s) porque los lotes de verificacion superan las 8 filas que sirve el kernel HIP de 3 bits del plugin y caen al kernel Triton, mas lento.

## Requisitos de hardware

- VRAM estimada: 18,7 GB de pesos en disco; el autor indica que en una tarjeta de 32 GB con `--gpu-memory-utilization 0.92` y KV cache en fp8 caben 81.920 tokens de contexto y sobran unos 4,6 GB de cache de atencion frente a la version oficial de 4 bits (23,3 GB).
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB), unica configuracion probada por el autor. Otras GPU y runtimes estan sin probar.
- GPU consumer: no disponible; no se han publicado pruebas en tarjetas consumer como la RTX 4090.
- Opciones de despliegue: vLLM 0.35.0 con la imagen ROCm y el plugin `r9700-vllm` (kernels de 3 bits sobre ROCm). Otros motores (llama.cpp, Ollama, TGI) no han sido probados y el formato compressed-tensors no es directamente portable a GGUF.
- Latencia y throughput: 31,9 tokens/s por request sin drafter y 78,8-80,0 tokens/s con drafter en un solo request; 133,0 tokens/s totales con 8 requests simultaneos sin drafter. La tasa de aceptacion del drafter es del 65 % (3,6 tokens por pasada de verificacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlanHuang99/gemma-4-31B-it-w3a16-g64-ct | 31B (no verificado) | 81.920 tokens en la configuracion medida | 3 bits GPTQ, compressed-tensors (18,7 GB) | Apache 2.0 | Hugging Face; 0 descargas |
| google/gemma-4-31B-it-qat-w4a16-ct | 31B (no verificado) | no disponible en la informacion | 4 bits, compressed-tensors (23,3 GB) | Apache 2.0 | Hugging Face, release oficial de Google |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B (no verificado) | no disponible en la informacion | 16 bits (base de la cuantizacion) | Apache 2.0 | Hugging Face, release oficial de Google |

Frente a la version oficial de 4 bits, este archivo reduce el peso en 4,6 GB a cambio de una perdida de calidad pequena en GSM8K (1 problema de 500) y un aumento de la NLL media en respuestas de referencia (0,200 frente a 0,066). No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha probado el camino de texto; el encoder de vision se mantiene en 16 bits pero no ha sido validado, por lo que el uso multimodal no esta garantizado.
- Las pruebas se limitaron a una unica GPU (Radeon AI PRO R9700) con vLLM 0.35.0 y el plugin `r9700-vllm`; el comportamiento en otras GPU, en CUDA o en otros motores es desconocido.
- Con 4 requests simultaneos el rendimiento con drafter cae por debajo del modo sin drafter (61,1 frente a 92,5 tokens/s), por lo que la decodificacion especulativa solo compensa con baja concurrencia.
- La NLL media en respuestas de referencia es mas de tres veces mayor que la del archivo oficial de 4 bits (0,200 frente a 0,066), lo que sugiere mayor deriva en la distribucion de probabilidades aunque el acierto en GSM8K sea casi identico.
- El modo de razonamiento ("thinking") se desactivo en todas las mediciones; no hay datos sobre su calidad con thinking activado.
- Los idiomas soportados no estan documentados en la informacion proporcionada.
- La licencia se declara Apache 2.0, pero el enlace de licencia apunta a los terminos de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de Gemma 4 antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros sin soporte oficial de Google.
- El recuento de parametros de 31B procede del nombre del modelo base y no esta verificado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlanHuang99/gemma-4-31B-it-w3a16-g64-ct
- Modelo base (16 bits, QAT): https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Release oficial de 4 bits: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- Drafter para decodificacion especulativa: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Plugin vLLM para ROCm: https://github.com/AlanHuang99/r9700-vllm
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
