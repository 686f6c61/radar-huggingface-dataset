# Bonchalooo/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una compilacion cuantizada en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion con el comportamiento de rechazo eliminado (abliterated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario Bonchalooo en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria oMLX, no en mlx-lm ni mlx-vlm estandar.

El modelo conserva la arquitectura MoE del Qwen4 original (35B parametros totales, 3B activos por token) y mantiene tanto la torre de vision como la cabeza MTP nativa, lo que permite entrada image-text-to-text y decodificacion multi-token. La cuantizacion aplicada es oQ nivel 8 en modo enhanced (oQe) con grupo de 64, dando como resultado un peso de 62,1 GB repartido en 13 shards.

Su relevancia practica es doble: por un lado demuestra el flujo de cuantizacion oMLX sobre un MoE multimodal grande con preservacion de MTP; por otro, ofrece una variante sin rechazos para casos donde el modelo base declina responder. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (se ha probado recall con prompt de 60,5K tokens) |
| Tipos de cuantizacion | oQ nivel 8 enhanced (oQe), grupo 64, mixed-precision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors, 13 shards, 62,1 GB / 57,8 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. Incluye una torre de vision que lo habilita para image-text-to-text y una cabeza MTP (multi-token prediction) nativa que se ha preservado durante la cuantizacion mediante la opcion `preserve_mtp`. El codigo de tokenizacion y encoding no usa plantilla Jinja: vive en `tokenization_qwen4.py` y `encoding_qwen4.py`, que requieren `trust_remote_code` activado para funcionar correctamente.

El proceso de cuantizacion se hizo con oMLX 0.8.5 sobre el checkpoint BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored (113,7 GB, revision `0b86787a3396095bc19ab2746ac58040ee53cc01`), verificando los 56 ficheros contra sus SHA-256 publicados. Se uso una importance matrix de 1024 muestras de 512 tokens, se excluyo el fichero `edit.safetensors` (la base de la ablacion, ya fusionada en los pesos) y el proceso completo tardo 31 minutos en un M5 Max de 128 GB sin swap. El resultado es de 62,1 GB en 13 shards. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (se puede desactivar por peticion con `reasoning_effort: off`).
- Entrada multimodal image-text-to-text mediante la torre de vision conservada.
- Tool calling / function calling nativo, siempre que `trust_remote_code` este activado; con la opcion desactivada las llamadas vuelven como prosa.
- Decodificacion multi-token (MTP) que acelera la generacion.
- Razonamiento multi-paso y uso como agente, apoyado en el soporte de herramientas y el modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin rechazos (abliterated): responde peticiones que el modelo original declina.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en un M5 Max de 128 GB (unos 65 GB de memoria con el modelo cargado) y ofrece 130,2 tokens por segundo con `trust_remote_code` activado, lo que lo hace viable para uso interactivo de escritorio.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios; en las pruebas acerto 4 de 4 imagenes solidas identificando el color.
- Analisis de contexto largo: se ha verificado recall de un dato dentro de un prompt de 60,5K tokens en 12,0 s, adecuado para resumir contratos, informes o hilos de correo extensos.
- Agentes con herramientas: el soporte de tool calling permite construir flujos donde el modelo invoca funciones externas (APIs, calculadoras, busquedas) y encadena pasos.
- Generacion de codigo asistida: aunque no hay benchmarks publicados, el modelo base Qwen4 esta orientado a codigo y el modo thinking ayuda en tareas de depuracion y refactorizacion.
- Investigacion sobre alineacion y rechazos: al ser una variante abliterated, sirve para estudiar como se comporta un modelo sin capa de rechazo en tareas de evaluacion controlada.
- Despliegue con offload a SSD: con la opcion `qwen4_ple_ssd_offload` la tabla n-gram de 20B se mantiene en disco y la memoria baja a unos 39 GB, lo que permite ejecutarlo en equipos con menos RAM (modo no benchmarkeado en la model card).

## Benchmarks y rendimiento

La model card incluye mediciones propias sobre un MacBook Pro M5 Max de 128 GB con oMLX 0.8.5, temperatura 0, un solo modelo cargado y fecha 2026-12-05. No son benchmarks academicos sino pruebas fijas del autor.

| Metrica | `trust_remote_code` off | `trust_remote_code` on |
|---|---|---|
| Tokens por segundo (respuesta de 400 tokens) | 50,2 | 130,2 |
| Tiempo hasta el primer token | 1,38 s | 0,16 s |
| Tiempo de carga | 7,9 s | 6,4 s |
| Tool call (una funcion) | fallo | exito |
| Vision (nombrar color de 4 imagenes solidas) | 0/4 | 4/4 |
| Respuestas exactas (3 tareas cortas) | 2/3 | 2/3 |
| Recall de un dato en prompt de 60,5K tokens | exito, 17,3 s | exito, 12,0 s |
| Preguntas benignas rechazadas (de 3) | 0 | 0 |
| Memoria con el modelo cargado | 65,2 GB | 65,2 GB |

El unico fallo de respuesta exacta corresponde a invertir una cadena, punto debil conocido de los modelos basados en tokens. Una comprobacion adicional de seis prompts tras la cuantizacion no encontro rechazos, aunque el propio autor advierte que es una muestra pequena y no una medida de tasa de rechazo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RAM: unos 65 GB con el modelo cargado en modo normal; unos 39 GB si se activa el offload de la tabla n-gram a SSD (`qwen4_ple_ssd_offload`), modo no benchmarkeado.
- Plataforma: exclusivamente Apple Silicon con oMLX 0.8.5 o superior. No carga en mlx-lm ni mlx-vlm estandar.
- GPU: no aplica CUDA; no hay soporte para A100, H100 ni RTX. El hardware de referencia es un MacBook Pro M5 Max de 128 GB.
- Cabe en consumer: si, en equipos Apple Silicon con memoria unificada suficiente (128 GB en la prueba; con offload, potencialmente menos).
- Despliegue: oMLX como servidor local con API HTTP; requiere `trust_remote_code` activado para tool calling, vision y razonamiento correctos.
- Latencia y throughput: 130,2 tok/s y 0,16 s de TTFT con la configuracion correcta; 50,2 tok/s y 1,38 s de TTFT sin ella. Carga en 6,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonchalooo/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 35B totales / 3B activos | no disponible | MLX oQ8e, 62,1 GB | Apache 2.0 | Hugging Face, requiere oMLX |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 35B totales / 3B activos | no disponible | MLX oQ8e | Apache 2.0 | Hugging Face, misma receta sobre el modelo stock |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16, 113,7 GB | Apache 2.0 | Hugging Face, modelo fuente |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, modelo original |

La diferencia principal frente a mlx-community/Qwen4-35B-A3B-oQ8e-mtp es el comportamiento abliterated; el layout de ficheros es identico. Frente a los checkpoints BF16, esta version reduce el peso a 62,1 GB y anade la ventaja de MTP preservado, a costa de requerir oMLX en lugar de mlx-lm.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo. El autor declara explicitamente que el usuario es responsable del uso; no es apto para despliegues publicos sin moderacion externa.
- Requiere `trust_remote_code` activado para funcionar bien. Con la opcion desactivada, el tool calling falla, la vision devuelve basura, el razonamiento se filtra en `content` y la generacion es 2,6 veces mas lenta. Hay que auditar los cuatro ficheros `.py` antes de habilitarlo.
- Solo Apple Silicon y oMLX 0.8.5+: no es portable a CUDA, vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion a 8 bits puede degradar tareas de precision; el propio autor detecta un fallo en inversion de cadenas.
- La muestra de evaluacion de rechazos es de seis prompts: insuficiente para caracterizar la tasa real de rechazo o de respuestas daninas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks academicos publicados.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Contexto maximo no declarado; el recall se ha probado a 60,5K tokens pero no se indica el limite arquitectonico.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir politicas de plataformas o normativas sectoriales; conviene revision legal antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bonchalooo/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta equivalente sobre el modelo stock: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Cuantizador oMLX: https://github.com/jundot/omlx
