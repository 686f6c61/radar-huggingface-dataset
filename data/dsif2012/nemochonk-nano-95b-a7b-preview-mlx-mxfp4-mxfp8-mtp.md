# dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP es una conversión cuantizada para Apple Silicon (formato MLX) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario dsif2012. Se trata de un modelo de lenguaje de arquitectura híbrida MoE con 95.000 millones de parámetros totales y 7.000 millones activos, pensado para inferencia local en equipos Mac con memoria unificada de 96 GB o superior.

La conversión preserva los 512 expertos enrutados por capa MoE en MXFP4 nativo sin pérdida (repack bit-exacto desde OCP MXFP4), cuantiza las proyecciones densas, GDP, DSA y la cabeza LM a MXFP8 (bloque 32, UE8M0) y conserva la cabeza MTP nativa de profundidad 3 para decodificación especulativa. El resultado ocupa 51,9 GiB en 13 shards y elimina los tensores del codificador de visión (~3,11 GiB) para inferencia solo de texto.

Su relevancia radica en que permite ejecutar un modelo de 95B en un Mac Studio de 128 GB con velocidades de decodificación de entre 69 y 95,8 tok/s según el motor y el modo de decodificación especulativa, algo inalcanzable con cuantizaciones genéricas de 4 bits que degradarían los expertos ya nativos en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas GDP (num_householder=3) + 8 capas DSA (topk=2048, NoPE, MQA 16:1), 3-stream Wide Residual, 4 FFN densas con squared-ReLU, 30 capas Latent MoE (512 expertos, top-10, latente de 768 dimensiones) |
| Parametros totales | 95B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | No disponible explícitamente; las capas DSA usan topk=2048 con atención dispersa |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, bits=4) + MXFP8 (proyecciones densas/GDP/DSA/LM-head, group_size=32, bits=8, UE8M0); embed_tokens y routers MoE en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other") |
| Formato de pesos | safetensors (MLX), 13 shards, 1.546 tensores, 51,9 GiB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas GDP (con `num_householder=3`) y capas DSA (atención dispersa con `topk=2048`, sin codificación posicional y MQA con ratio 16:1). Incluye un bloque 3-stream Wide Residual, cuatro FFN densas con activación squared-ReLU y 30 capas Latent MoE con 512 expertos enrutados, top-10 y dimensión latente de 768. La cabeza MTP nativa tiene profundidad 3 y se conserva bajo el prefijo `mtp.*` para decodificación especulativa.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). La conversión realizada por dsif2012 es un repack sin pérdida de los expertos desde OCP MXFP4 (`uint8` E2M1 + `uint8` UE8M0) a `QuantizedSwitchLinear` de MLX con `mode="mxfp4"`, con diferencia máxima absoluta de 0,0 frente a la referencia FP32. Las proyecciones no expertas se cuantizan con `mx.quantize` a MXFP8. El tokenizador es `tekken.json` original con la plantilla de chat de Mistral V15, verificado token a token frente a `mistral_common` V15.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y matemáticas (el ejemplo de uso incluido es "What is 17 * 23?").
- Decodificación especulativa nativa mediante la cabeza MTP de profundidad 3, con ganancias de hasta 1,38× en velocidad de decodificación.
- Atención dispersa DSA con `topk=2048`, adecuada para contextos largos con crecimiento reducido de la caché KV.
- Compatible con `mlx-lm` (línea base) y `oMLX` (con decodificación especulativa MTP nativa).
- No incluye capacidades de visión: los tensores del codificador visual fueron omitidos en esta conversión.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Studio: ejecutar el modelo en un Mac Studio M5 Max de 128 GB con `mlx-lm` o `oMLX`, obteniendo entre 69 y 95,8 tok/s de decodificación en contexto corto. Es adecuado porque el checkpoint está optimizado para memoria unificada de Apple Silicon y cabe en ~52 GiB.
- Decodificación especulativa de alto rendimiento: activar `mtp_enabled: true` con `mtp_draft_tokens` 1 o 2 en `oMLX` para alcanzar 95,8 tok/s, un 38% más que la línea base sin MTP.
- Procesamiento de documentos largos con atención dispersa: aprovechar las capas DSA con `topk=2048` para tareas de needle-in-a-haystack y recuperación en contextos extensos, donde la caché KV crece muy poco (prefill medido de 1.547,7 tok/s en 2.751 tokens con 100% de recall).
- Asistentes conversacionales privados sin conexión: desplegar el modelo en local para conversaciones multi-turno sin enviar datos a la nube, gracias a su formato MLX y a la ausencia de dependencias de servidores externos.
- Evaluación de arquitecturas MoE híbridas: usar el checkpoint como referencia para investigar el comportamiento de capas GDP, DSA y Latent MoE con 512 expertos en hardware consumer de Apple.
- Integración en pipelines de desarrollo con `mlx-lm`: generar texto desde línea de comandos con `python -m mlx_lm generate` para pruebas rápidas de prompting y temperatura.
- Comparación de variantes de cuantización: el autor publica cuatro builds (MXFP4+MXFP8 y MXFP4+BF16, en versiones Preview y Uncensored) para evaluar el equilibrio entre tamaño en disco y fidelidad.

## Benchmarks y rendimiento

Medidos en un Mac Studio M5 Max (128 GB) con el build `Uncensored-MXFP4-MXFP8-MTP` (el autor advierte de que otros servicios locales estaban residentes durante las pruebas):

| Motor / Modo | Contexto | Prefill | Decode | Memoria Metal pico |
|---|---|---:|---:|---:|
| `mlx-lm` (línea base) | Corto | 105,8 tok/s | 72,8 tok/s | 50,3 GiB (54,0 GB) |
| `oMLX` (`mtp_enabled=False`) | Corto | — | 69,2 tok/s | 50,4 GiB |
| `oMLX` (`mtp_enabled=True, depth=1`) | Corto | — | 95,8 tok/s (1,38×) | 52,1 GiB |
| `oMLX` (`mtp_enabled=True, depth=2`) | Corto | — | 95,6 tok/s (1,38×) | 52,1 GiB |
| `oMLX` (`mtp_enabled=True, depth=3`) | Corto | — | 91,6 tok/s (1,32×) | 52,1 GiB |
| DSA dispersa needle-in-a-haystack (S > topk=2048) | 2.751 tok | 1.547,7 tok/s | 53,2 tok/s | 52,2 GiB (100% recall) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 51,9 GiB en disco; el pico de memoria Metal medido es de 50,3–52,2 GiB.
- Mac recomendados: 96 GB o superior, con 128 GB como configuración ideal, asumiendo el límite por defecto de memoria cableada a GPU de macOS (~75% de la RAM: 96 GB → ~72 GB, 128 GB → ~96 GB).
- No cabe en GPU consumer NVIDIA de 24 GB ni en Mac de 64 GB.
- Motores de despliegue: `mlx-lm` (rama con soporte NemoChonk, PR ml-explore/mlx-lm#2203) y `oMLX` (rama `feat/nemochonk-support`, PR jundot/omlx#6564).
- Throughput: 69,2–95,8 tok/s en decodificación en contexto corto; prefill de 105,8 tok/s en contexto corto y 1.547,7 tok/s en el caso DSA dispersa.
- Latencia: no disponible de forma explícita.
- Tiempo de conversión: ~92 s en M5 Max con conversión streaming mmap.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño en disco | Licencia | Plataforma |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP (este) | 95B totales / 7B activos | MXFP4 expertos + MXFP8 densos | 51,9 GiB | mistral-5-ecosystem-open-weight | Apple Silicon (MLX) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP | 95B / 7B activos | MXFP4 expertos + BF16 densos | 55,7 GiB | mistral-5-ecosystem-open-weight | Apple Silicon (MLX) |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP | 95B / 7B activos | MXFP4 expertos + MXFP8 densos | 51,9 GiB | mistral-5-ecosystem-open-weight | Apple Silicon (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | Nativa (MXFP4 + BF16) | 58,98 GiB | mistral-5-ecosystem-open-weight | Multiplataforma |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; se trata de un modelo Preview y no se publican benchmarks de calidad.
- Contexto e idioma: la longitud máxima de contexto no está especificada; los idiomas soportados figuran como no disponibles.
- Licencia: `mistral-5-ecosystem-open-weight` (etiquetada como "other"); es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones de uso comercial.
- Solo texto: los tensores del codificador de visión fueron omitidos, por lo que no hay capacidades multimodales en este build.
- Requiere versiones específicas de software: `mlx-lm` y `oMLX` con soporte para la arquitectura NemoChonk (ramas de PR aún no fusionadas en el momento de la publicación).
- El recuento de parámetros del nombre (95B/7B) no está verificado por la plataforma; no debe inferirse VRAM a partir de él.
- Las mediciones de rendimiento se realizaron con otros servicios residentes en la máquina, por lo que pueden variar en condiciones limpias.
- El modelo base es una versión Preview, sujeta a cambios y sin garantías de estabilidad para producción.
- Descargas: 0 en el momento de la consulta; el ecosistema de herramientas es incipiente.

## Enlaces

- Hugging Face (este build): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Uncensored-MXFP4-MXFP8-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Build Uncensored-MXFP4-BF16-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Build Preview-MXFP4-BF16-MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- PR de `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de `oMLX`: https://github.com/jundot/omlx/pull/6564
- Rama de `mlx-lm` con soporte NemoChonk: https://github.com/dsif2012/mlx-lm/tree/add-nemochonk
- Rama de `oMLX` con soporte NemoChonk: https://github.com/dsif2012/omlx/tree/feat/nemochonk-support
