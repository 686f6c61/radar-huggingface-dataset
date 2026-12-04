# loom-fun/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar Qwen4-35B-A3B, publicado por el usuario loom-fun. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada del modelo base `ggml-org/Qwen4-35B-A3B-GGUF` para GPUs AMD concretas: el Ryzen AI Max+ 395 (Strix Halo, `gfx1151`) y la Radeon AI PRO R9700 (`gfx1201`, 32 GB). El modelo subyacente es un transformer MoE de Qwen con vision, 35B parametros totales y 3B activos, en cuantizacion Q4_K_M.

El paquete resuelve un problema de despliegue: hacer que un checkpoint de 37,3 GB quepa y funcione con buen rendimiento en hardware AMD consumer y profesional mediante el runtime `hrx-loom 0.3.0`. Incluye decodificacion especulativa nativa por Multi-Token Prediction (MTP) a profundidad 3, soporte de vision via `mmproj` en BF16 y una estrategia de streaming del embedding Per-Layer N-gram (PLE) de 20,5B parametros con una cache hash en GPU de 50 MiB para la R9700.

Es relevante ahora porque demuestra la viabilidad de servir modelos MoE multimodales de 35B en GPUs AMD con memoria limitada, con cifras concretas de throughput (hasta 166,3 tok/s en decodificacion en R9700) y sin depender de CUDA. La licencia del paquete es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con vision (image-text-to-text); paquete Loom sobre GGUF |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 131.072 tokens (Strix Halo); 32.768 tokens (R9700, 32 GB) |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q5_0 (embedding PLE), BF16 (proyector de vision `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en programas `.loom`); tokenizer.json con vocabulario de 248.320 tokens |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos por token, mas un proyector de vision BF16 que habilita la entrada de imagenes (`image-text-to-text`). El paquete Loom no modifica los pesos: distribuye los ficheros GGUF originales (`Qwen4-35B-A3B-Q4_K_M.gguf` de 36,01 GB, `mtp-Qwen4-35B-A3B-Q4_K_M.gguf` de 1,29 GB y `mmproj-Qwen4-35B-A3B-BF16.gguf` de 0,90 GB) verificados por sha256, junto con programas de ejecucion especificos por GPU.

La innovacion tecnica del paquete es de despliegue, no de entrenamiento. Para la R9700 de 32 GB, el runtime hace streaming del embedding Per-Layer N-gram (PLE) de 20,5B parametros en `Q5_0` (14,08 GB) mediante `parameters.file` y `experimental.hal.file read_indirect`, apoyado en una cache hash lock-free de 524.288 slots y 50 MiB en la GPU, lo que permite que el checkpoint de 37,3 GB quepa en 32 GB de VRAM. Ademas incorpora decodificacion especulativa nativa por MTP a profundidad 3 y, en la variante R9700, kernels FP8 WMMA para RDNA4. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento separado en `reasoning_content` y `content` mediante etiquetas think.
- Entrada de imagenes estilo OpenAI (`image_url`) en el preset `chat` de Strix Halo, con respuestas descriptivas verificadas.
- Decodificacion especulativa nativa por Multi-Token Prediction a profundidad 3, que acelera la generacion.
- API compatible con OpenAI (`/v1/chat/completions`), con parametros de muestreo `temperature`, `top_p`, `top_k` y `seed`.
- Soporte de contexto largo: 131.072 tokens en Strix Halo y 32.768 en R9700.
- Multiplexacion de hasta 4 streams concurrentes en Strix Halo.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de pensamiento lo habilita parcialmente.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto en Strix Halo, adecuado para entornos donde no se permite enviar datos a la nube.
- Analisis de documentos largos: con prefill de 1.910 a 2.002 tok/s en Strix Halo y 6.086 a 7.315 tok/s en R9700, es viable procesar informes de decenas de miles de tokens y resumirlos o extraer datos.
- Procesamiento de imagenes en flujo de texto: el preset `chat` acepta imagenes via `image_url`, util para descripcion de capturas, extraccion de texto de figuras o clasificacion visual en pipelines internos.
- Servicio de inferencia para equipos pequenos: la API compatible con OpenAI y los 4 streams concurrentes permiten montar un endpoint compartido en una unica GPU AMD sin infraestructura CUDA.
- Razonamiento tecnico y resolucion de problemas: el modo de pensamiento separado facilita tareas de calculo y explicacion paso a paso (verificado con un problema de fisica resuelto correctamente).
- Prototipado en hardware AMD de gama profesional: la R9700 con 32 GB y 166,3 tok/s de decodificacion sirve para evaluar modelos MoE de 35B antes de escalar a infraestructura mayor.
- Despliegue en entornos con memoria unificada: Strix Halo con 91 GiB de RAM unificada permite mantener el modelo y el contexto largo residentes sin GPU discreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son de rendimiento de inferencia del runtime Loom 0.3.0:

| Metrica | Strix Halo (gfx1151, 85 W) | Radeon AI PRO R9700 (32 GB) |
|---|---|---|
| Decodificacion tok/s, prompt corto (MTP d=3) | 77,0 | 166,3 |
| TTFT, prompt corto | 97,8 ms | 33,6 ms |
| Prefill tok/s, documento 1k | 1.910 | 6.086 |
| Prefill tok/s, documento 8k | 2.002 | 7.315 |
| Prefill tok/s, documento 30k-32k | 1.699 | 6.354 |
| Decodificacion tok/s, contexto 30k | no disponible | 180,6 |

Verificacion funcional: el problema de fisica del balon desde 10 m se resuelve correctamente (1,43 s) en ambas GPUs; la prueba de vision con PNG sintetico pasa en Strix Halo.

## Requisitos de hardware

- VRAM/RAM: el checkpoint completo ocupa 37,3 GB. En Strix Halo se usa memoria unificada (91 GiB LPDDR5X) con `--memory_bytes=72000000000`. En R9700 se ajusta a 32 GB GDDR6 mediante streaming del PLE y cache GPU, con `--memory_bytes=33800000000`.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (`gfx1151`) y AMD Radeon AI PRO R9700 (`gfx1201`, 32 GB).
- GPU consumer: no se documenta soporte para GPUs consumer convencionales; el paquete esta orientado a las dos plataformas AMD citadas.
- Despliegue: runtime `hrx-loom 0.3.0` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servir la API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT de 97,8 ms (Strix Halo) y 33,6 ms (R9700) en prompt corto; decodificacion de 77,0 y 166,3 tok/s respectivamente con MTP a profundidad 3.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~35B con vision) ni sus benchmarks, por lo que no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- El paquete esta ligado al runtime propietario de facto `hrx-loom 0.3.0` y a dos GPUs AMD concretas; no es portable a otras plataformas sin adaptacion.
- En R9700 el contexto se limita a 32.768 tokens (frente a 131.072 en Strix Halo) por restricciones de VRAM, y el preset es solo texto (sin vision).
- El rendimiento depende del streaming del embedding PLE y de la cache hash; desviaciones de configuracion pueden degradar el throughput o provocar fallos de memoria.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base en la documentacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `ggml-org/Qwen4-35B-A3B-GGUF` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- Los resultados de busqueda web no aportan informacion adicional: corresponden a servicios no relacionados (Loom de grabacion de video y una marca de ropa).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Informe de rendimiento: REPORT.md (incluido en el repositorio)
- Metadatos: info.json (incluido en el repositorio)
