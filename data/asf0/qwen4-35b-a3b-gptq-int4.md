# asf0/Qwen4-35B-A3B-GPTQ-Int4

## Resumen

Qwen4-35B-A3B-GPTQ-Int4 es una cuantizacion de solo pesos a 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario asf0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con capacidades multimodales (image-text-to-text) y un total de 56.823.261.843 parametros almacenados en safetensors, de los cuales aproximadamente 3.000 millones se activan por token segun la nomenclatura A3B. Esta version cuantizada reduce el espacio en disco a unos 45,4 GB en el repositorio (unos 43 GB efectivos), de los cuales cerca de 20 GB corresponden a la tabla n-gram (PLE) en FP8.

La relevancia de este checkpoint radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware con memoria unificada o GPUs de gama alta, manteniendo una calidad muy cercana al modelo en bf16. Solo los expertos enrutados (w13 y w2) se almacenan en int4 con GPTQ simetrico, grupo 128 y escalas bf16 mediante `compressed-tensors` en formato `pack-quantized`; el resto de pesos (atencion, GDN, expertos compartidos, routers, hyper-connections, `lm_head`, embeddings y torre de vision) permanecen en bf16.

El checkpoint esta pensado para su despliegue con vLLM (requiere `--trust-remote-code`) y aprovecha el decodificador especulativo MTP del modelo base. Su licencia Apache 2.0 facilita el uso comercial, y los datos de calidad publicados muestran una degradacion contenida frente al modelo original, con una perplexity que pasa de 3,717 a 3,819 en contexto de 2k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion, GDN, expertos compartidos, routers y hyper-connections; incluye torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominacion A3B; no se detalla el desglose exacto) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio medida) |
| Tipos de cuantizacion | GPTQ int4 W4A16 simetrico, grupo 128, escalas bf16, solo en expertos enrutados; resto en bf16; tabla n-gram en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes adicionales: capas de atencion, GDN, expertos compartidos, routers, hyper-connections y una torre de vision que habilita la entrada de imagenes junto con texto. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram (PLE) que en este checkpoint se toma byte a byte de la version FP8 oficial. La cuantizacion no modifica la arquitectura: solo cambia el almacenamiento de los pesos de los expertos enrutados.

El proceso de cuantizacion aplica GPTQ exclusivamente a los expertos enrutados, con una matriz Hessian por experto calculada a partir de los tokens de calibracion enrutados a cada uno. Las proyecciones gate y up comparten la Hessian de los estados ocultos, mientras que down usa la Hessian de `silu(gate) * up` calculada con gate y up ya cuantizados. Las columnas se cuantizan de izquierda a derecha con grupos estaticos (sin reordenacion de activaciones) y la escala de cada grupo se obtiene mediante busqueda de recorte por error cuadratico. Los expertos sin tokens de calibracion caen a round-to-nearest. La calibracion se realizo registrando entradas de expertos en prefill sobre 12 ventanas de 16.384 tokens, alternando entre el split de entrenamiento de WikiText-2 y conversaciones de UltraChat renderizadas con la plantilla de chat del modelo; el enrutamiento durante la captura proviene de una conversion int4 round-to-nearest del mismo modelo.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento con modo thinking: el modelo base soporta modo de razonamiento, con parsers dedicados (`--reasoning-parser qwen4`) en vLLM.
- Tool calling y function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Razonamiento multi-paso y agentes: la ventana de 131.072 tokens y el soporte de tool calling permiten flujos agenticos con contexto largo.
- Decodificacion especulativa MTP: la cabeza MTP incluida acelera la generacion (hasta 85,6 tok/s en la configuracion medida).
- Capacidades matematicas: resultados medidos en GSM8K con thinking desactivado (245/250 en el conjunto de prueba evaluado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o imagenes adjuntas por el usuario junto con texto y mantener conversaciones multi-turno gracias a su ventana de 131.072 tokens, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante el parser de tool calling de vLLM, con contexto suficiente para incluir repositorios o diffs extensos en el prompt.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre graficos, tablas escaneadas y diagramas combinados con texto largo, adecuado por su torre de vision y contexto extendido.
- Agentes autonomos multi-paso: la combinacion de tool calling, modo thinking y decodificacion MTP permite bucles de razonamiento y accion con latencia reducida (84,7 tok/s a 1 peticion en el hardware medido).
- Asistencia matematica y resolucion de problemas: los resultados en GSM8K (245/250) lo hacen util para tutoria o verificacion de calculos paso a paso.
- Despliegue en hardware con memoria unificada: su tamano de unos 43 GB y el soporte de vLLM permiten servirlo en estaciones como AMD Strix Halo con 128 GB de memoria unificada, sin necesidad de un cluster de GPUs.
- Prototipado de investigacion en cuantizacion: la publicacion de metricas detalladas de KLD y agreement frente al modelo bf16 lo convierte en una referencia para estudiar el impacto de GPTQ en MoE.

## Benchmarks y rendimiento

Calidad frente a Qwen/Qwen4-35B-A3B en bf16, greedy, vLLM estandar con cache KV fp8, KLD top-20 con renormalizacion de union sobre continuaciones de WikiText-2 de 512 tokens:

| Run | Profundidad | Top-1 agreement | Perplexity (bf16 → run) | KLD media | KLD p95 |
|---|---:|---:|---|---:|---:|
| Este checkpoint | 2k | 90,3 % | 3,717 → 3,819 (+2,7 %) | 0,0628 | 0,258 |
| Round-to-nearest int4, mismo layout | 2k | 89,9 % | 3,717 → 3,863 (+3,9 %) | 0,0740 | 0,294 |
| Qwen/Qwen4-35B-A3B-FP8 | 2k | 93,1 % | 3,717 → 3,731 | 0,0290 | 0,123 |
| bf16 de nuevo (suelo run-to-run) | 2k | 94,9 % | 3,717 → 3,758 | 0,0174 | 0,070 |
| Este checkpoint | 32k | 92,8 % | 3,478 → 3,526 (+1,4 %) | 0,0419 | 0,136 |
| Round-to-nearest int4, mismo layout | 32k | 91,3 % | 3,478 → 3,525 (+1,4 %) | 0,0563 | 0,177 |
| Qwen/Qwen4-35B-A3B-FP8 | 32k | 95,0 % | 3,478 → 3,488 | 0,0206 | 0,074 |
| bf16 de nuevo (suelo run-to-run) | 32k | 95,7 % | 3,478 → 3,485 | 0,0119 | 0,044 |

GSM8K (primeras 250 preguntas de test, zero-shot, greedy, thinking desactivado, hasta 768 tokens):

| Run | Correctas |
|---|---:|
| Este checkpoint | 245 / 250 |
| Este checkpoint, kernels estandar de vLLM | 244 / 250 |
| Round-to-nearest int4, mismo layout | 243 / 250 |

Las diferencias en GSM8K no son estadisticamente significativas (McNemar pareado p ≥ 0,69).

Velocidad medida en AMD Strix Halo (Radeon 8060S, gfx1151, 128 GB de memoria unificada) con builds de desarrollo de libstrix, decodificacion greedy servida por API OpenAI, contexto 131.072, cache KV fp8 y `--gpu-memory-utilization 0.85`:

| Configuracion | 1 peticion | 8 peticiones | Tokens por paso | Cache KV |
|---|---:|---:|---:|---:|
| MTP, 2 tokens draft | 84,7 tok/s | 216,9 tok/s | 2,52 | 3.542.304 tokens |
| MTP, 3 tokens draft | 85,6 tok/s | 213,2 tok/s | 3,0 | 3.390.289 tokens |
| Sin draft | 56,0 tok/s | 177,6 tok/s | — | 4.778.666 tokens |

Como referencia, Qwen/Qwen4-35B-A3B-FP8 en la misma maquina y build alcanza 73,5 / 171,7 tok/s con MTP 2 (1 / 8 peticiones).

## Requisitos de hardware

- VRAM estimada: unos 43 GB de pesos en disco; en inferencia hay que sumar la cache KV. Con cache KV fp8 y contexto 131.072 se midieron entre 3,39 y 4,78 millones de tokens de cache segun configuracion, lo que exige memoria adicional considerable.
- GPU recomendadas: no se han probado otras GPU que la AMD Strix Halo (Radeon 8060S, 128 GB de memoria unificada) con builds de libstrix. Para GPUs dedicadas se necesitarian al menos 48 GB de VRAM para los pesos, mas espacio para cache KV (A100 80 GB, H100 80 GB o similares).
- GPU de consumo: no cabe en RTX 4090 (24 GB) por el tamano de los pesos; requiere hardware con memoria unificada grande o multiples GPU.
- Opciones de despliegue: vLLM (requiere `--trust-remote-code` y, segun el autor, el fork strix-vllm para el hardware medido). No se ha probado con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,7 tok/s con 1 peticion y 216,9 tok/s con 8 peticiones usando MTP con 2 tokens draft en el hardware medido; 56,0 / 177,6 tok/s sin draft.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Calidad (KLD 2k) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este checkpoint (GPTQ int4) | 56,8 B | 131.072 | 0,0628 | Apache 2.0 | Hugging Face (asf0) |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | 131.072 (medido) | 0,0290 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen/Qwen4-35B-A3B (bf16) | No disponible | No disponible | Referencia (suelo 0,0174) | Apache 2.0 | Hugging Face (Qwen) |
| Round-to-nearest int4, mismo layout | 56,8 B | No disponible | 0,0740 | Depende del autor | No disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria. El checkpoint GPTQ int4 ofrece menor calidad que la version FP8 oficial (KLD 0,0628 frente a 0,0290 a 2k) pero un tamano en disco menor y velocidad medida superior en el hardware probado (84,7 frente a 73,5 tok/s con MTP 2 a 1 peticion).

## Limitaciones y advertencias

- Solo se han probado vLLM (concretamente el fork strix-vllm) y el hardware AMD Strix Halo; otros motores de inferencia y otras GPU no han sido validados.
- Requiere `--trust-remote-code` por el tokenizador y el codigo de chat propios de Qwen4.
- La calidad es inferior a la del modelo en bf16 y a la version FP8 oficial: perplexity +2,7 % a 2k y +1,4 % a 32k, con KLD media de 0,0628 frente a 0,0174 del suelo bf16.
- Los expertos sin tokens de calibracion se cuantizaron con round-to-nearest, lo que puede degradar mas su comportamiento.
- Los idiomas soportados no estan documentados en la informacion disponible.
- No hay datos publicados sobre sesgos ni sobre tasas de alucinacion especificas de este checkpoint.
- El rendimiento en GSM8K se midio con thinking desactivado y sobre las primeras 250 preguntas de test; no es extrapolable a otros conjuntos.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad sobre el modelo base; todos los creditos corresponden al equipo Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/asf0/Qwen4-35B-A3B-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio libstrix: https://github.com/asf0/libstrix
