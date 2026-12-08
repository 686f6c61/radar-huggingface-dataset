# jeonghyeon00/Qwen4-35B-A3B-Uncensored-FP8-MTP-Updated

## Resumen

Qwen4-35B-A3B-Uncensored-FP8-MTP-Updated es una cuantizacion FP8 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jeonghyeon00. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), disenado para generacion de texto, razonamiento y comprension de imagenes. Esta variante concreta aplica una "abliteracion" (eliminacion de las direcciones de rechazo) sobre el modelo original, lo que da lugar a una version sin los filtros de rechazo habituales, y anade los pesos actualizados de prediccion multi-token (MTP) publicados por Qwen el 2026-12-07.

La relevancia de esta ficha reside en dos aspectos tecnicos. Por un lado, el modelo incorpora decodificacion especulativa nativa mediante MTP, que acelera la generacion al permitir que un cabezal prediga varios tokens por paso. La actualizacion del cabezal MTP, copiada de forma literal (byte a byte) desde los pesos oficiales, eleva la velocidad de decodificacion un 21,9 % (de 193,75 a 236,11 tok/s) y multiplica por 2,8 la tasa de aceptacion en la posicion 2 del borrador. Por otro lado, el formato FP8 con escalas de bloque de 128x128 reduce el peso en GPU a unos 38 GiB, lo que permite desplegarlo en una unica GPU Ampere de 80 GiB con contexto de hasta 1M tokens.

El modelo declara soporte para ingles, coreano y chino, licencia Apache 2.0 y un tamano de repositorio de 60,2 GB. Los parametros totales reales registrados en safetensors son 56.823.261.843, aunque la nomenclatura comercial del modelo base lo denomine "35B-A3B" (aproximadamente 35B totales con 3B activos por token en la arquitectura MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabezal MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); nomenclatura comercial del base: 35B-A3B |
| Parametros activos | aproximadamente 3B por token (segun denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens (1M, configurado en vLLM) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas de bloque 128x128 (weight_scale_inv en fp32) y escalas de activacion dinamicas; KV cache en FP8 |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards), float8_e4m3fn |

## Arquitectura y entrenamiento

El modelo es una cuantizacion FP8 de un transformer MoE multimodal del linaje Qwen4. La arquitectura combina atencion estandar con expertos dispersos (mezcla de expertos), de modo que solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. El pipeline image-text-to-text indica que el modelo acepta imagenes ademas de texto. La cuantizacion emplea el formato float8_e4m3fn con escalas de bloque de 128x128 y escalas de activacion dinamicas, un esquema habitual para preservar precision en pesos MoE de gran tamano.

La innovacion tecnica principal de esta variante es la incorporacion de los pesos MTP actualizados. El cabezal MTP permite decodificacion especulativa: el modelo genera borradores de varios tokens que luego se verifican, acelerando la generacion. En esta publicacion se sustituyeron 1.565 tensores `mtp.*` (29 en BF16, 768 pesos FP8 y 768 escalas FP32) copiados byte a byte desde los pesos oficiales de Qwen, sin recuantizar, con verificacion de 0 discrepancias. El resto de tensores y los shards 1-30 se mantienen identicos a la version previa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activado por defecto y desactivable por peticion.
- Comprension de imagenes (vision): verificacion de entrada visual confirmada (imagen PNG roja de 64x64 devuelve "red").
- Razonamiento aritmetico y matematico basico (verificado con una suma en coreano).
- Soporte de tool calling / function calling (parser `qwen4` en vLLM, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento `qwen4`.
- Capacidades multilingues en ingles, coreano y chino.
- Decodificacion especulativa nativa con MTP (hasta 3 tokens de borrador por paso).
- Contexto largo de hasta 1M tokens con cache KV en FP8.
- Modo sin censura (abliterated): el modelo no aplica los rechazos del base en las capas 8-33.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo gestiona conversaciones multi-turno en ingles, coreano y chino con hasta 1M tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con decodificacion especulativa que reduce la latencia en tareas de codigo (hasta 260,99 tok/s en pruebas en ingles).
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinados con texto en un flujo unico.
- Asistentes de investigacion con contexto largo: la ventana de 1M tokens permite cargar articulos completos o bases de conocimiento extensas para resumen y preguntas y respuestas.
- Despliegue en una unica GPU Ampere de 80 GiB: con FP8 y offload del PLE a disco, el modelo cabe en un solo acelerador con 8 secuencias concurrentes, adecuado para entornos de laboratorio o equipos pequenos.
- Generacion de contenido creativo sin restricciones de rechazo: la variante abliterated es util para investigacion sobre sesgos y alineacion, o para tareas creativas donde el base rechazaria peticiones.
- Prototipado rapido de agentes: el razonamiento multi-paso con modo thinking y tool calling permite construir agentes que planifican y ejecutan acciones sobre APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de velocidad y aceptacion de la decodificacion especulativa MTP, comparando la version anterior con la actualizada:

| Metrica | MTP antiguo | MTP actualizado | Cambio |
|---|---:|---:|---:|
| Velocidad media de decodificacion | 193,75 tok/s | 236,11 tok/s | +21,9 % |
| Codigo (EN) | 211,13 tok/s | 260,99 tok/s | +23,6 % |
| Prosa (EN) | 176,00 tok/s | 197,96 tok/s | +12,5 % |
| Prosa (KO) | 194,13 tok/s | 249,37 tok/s | +28,5 % |
| Tasa de aceptacion MTP global | 49,2 % | 66,3 % | +17,1 pp |
| Longitud media de aceptacion | 2,475 tok/paso | 2,990 tok/paso | +20,8 % |
| Aceptacion pos. 0 / 1 / 2 | 84,9 % / 45,4 % / 17,2 % | 84,2 % / 65,8 % / 49,0 % | pos. 2 x2,8 |

Las mediciones se realizaron en la misma GPU, build de vLLM y prompts (temperature=0, max_tokens=512, thinking desactivado, num_speculative_tokens=3, KV cache FP8, contexto 1M, PLE con offload a disco).

## Requisitos de hardware

- VRAM estimada: aproximadamente 38 GiB para los pesos en GPU en FP8, segun la model card.
- GPU recomendadas: Ampere de 80 GiB (por ejemplo A100 80GB), donde el MoE FP8 se ejecuta mediante kernels Marlin W8A16; tambien H100 y GPUs Hopper en general.
- Cabe en consumer GPU: no de forma completa; 38 GiB de pesos exceden las RTX 4090 (24 GB) y RTX 3090 (24 GB). Requiere GPU profesional de 80 GiB o reparto multi-GPU.
- Opciones de despliegue: vLLM (recomendado, con `--speculative-config` para MTP), con soporte de `--engram-config '{"disk_offload":true}'` para descargar la tabla PLE a disco y mantenerse en unos 18 GiB de RAM de host. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 236,11 tok/s de media en decodificacion (hasta 260,99 tok/s en codigo en ingles) con 3 tokens especulativos y 8 secuencias concurrentes en una GPU Ampere de 80 GiB.
- Nota de compatibilidad: en Ampere (sm_80) evitar `--attention-config.indexer_kv_dtype fp8` en Triton por falta de soporte `fp8e4nv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8-MTP-Updated (este) | 56,8B totales / ~3B activos | 1M | FP8 | Apache 2.0 | MTP actualizado, abliterated, multimodal |
| cloud19/Qwen4-35B-A3B-Uncensored-FP8 | mismo base | 1M | FP8 | Apache 2.0 | Version previa, MTP antiguo (193,75 tok/s) |
| Qwen/Qwen4-35B-A3B-FP8 | mismo base | 1M | FP8 | Apache 2.0 | Version oficial con alineacion intacta, MTP actualizado |

La comparacion con modelos de otros linajes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, puede producir informacion falsa con apariencia de veracidad; no se han publicado evaluaciones de factualidad.
- Sesgos: la abliteracion elimina los rechazos del modelo base, lo que puede aumentar la produccion de contenido sesgado, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin moderacion externa.
- Limitaciones de idioma: solo se declaran ingles, coreano y chino; el rendimiento en castellano no esta verificado y podria ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; conviene revisar la licencia del modelo base de Qwen.
- Caveat de produccion: el modo thinking esta activado por defecto; debe desactivarse explicitamente por peticion con `{"chat_template_kwargs": {"enable_thinking": false}}` o `{"reasoning_effort": "off"}` para reducir latencia.
- Requisito de hardware elevado: 38 GiB de pesos en GPU y offload del PLE a disco implican al menos una GPU de 80 GiB y configuracion cuidadosa de RAM de host (18 GiB).
- Compatibilidad limitada: el despliegue documentado se centra en vLLM; no se confirma soporte en llama.cpp, Ollama u otros motores.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/jeonghyeon00/Qwen4-35B-A3B-Uncensored-FP8-MTP-Updated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos MTP oficiales: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version previa sin MTP actualizado: https://huggingface.co/cloud19/Qwen4-35B-A3B-Uncensored-FP8
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
