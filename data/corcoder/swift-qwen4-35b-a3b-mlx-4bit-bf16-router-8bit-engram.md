# corcoder/Swift-Qwen4-35B-A3B-MLX-4bit-BF16-router-8bit-engram

## Resumen

Swift-Qwen4-35B-A3B-MLX-4bit-BF16-router-8bit-engram es un checkpoint cuantizado de precisión mixta publicado por el usuario corcoder, derivado de la familia Qwen4-35B-A3B de Alibaba Cloud y de las cuantizaciones MLX originales de UkisAI. Combina un cuerpo principal en 4 bits con routers MoE en BF16 y una tabla de n-gramas PLE (engram) almacenada en 8 bits, todo empaquetado para la librería MLX de Apple y compatible con el motor de inferencia Splash en Apple silicon.

El modelo resuelve un problema práctico de despliegue: reducir el tamaño en disco de un MoE de 35B parámetros totales (A3B, es decir, aproximadamente 3B activos por token) hasta 44,11 GB sin degradar los componentes sensibles a la precisión, como los routers de enrutamiento y la tabla de engramas. La mezcla de precisiones busca preservar la calidad del enrutamiento (BF16) y de la recuperación de n-gramas (8 bits) mientras el resto del cuerpo permanece en 4 bits con grupos de 64.

Es relevante ahora porque permite, en teoría, ejecutar un modelo multimodal de tipo image-text-to-text con arquitectura MoE en equipos Apple con 24 GB de memoria unificada mediante streaming desde SSD, aunque el propio autor advierte de que el ajuste real, la calidad y la velocidad en ese hardware no se han verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión, hiper-conexiones, indexador y tabla PLE de n-gramas |
| Parametros totales | 35B (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupos de 64) en cuerpo, 8-bit affine (grupos de 64) en tabla PLE y gates de expertos compartidos, BF16 en routers, escalas y biases |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF (etiqueta del repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incluye routers principales en 40 capas (`mlp.gate`), expertos enrutados y compartidos, proyecciones de atención, hiper-conexiones, un indexador, proyecciones clave/valor de PLE, embeddings de tokens y LM head. Además incorpora una torre de visión (de ahí el pipeline image-text-to-text), una cabeza MTP (multi-token prediction) y una tabla PLE de n-gramas distribuida en 128 shards. La cuantización es mixta: el cuerpo usa 4 bits con grupos de 64; los routers principales se mantienen en BF16 tomados de la fuente Swift; la tabla PLE (384 tensores) y los 40 gates de expertos compartidos usan 8 bits con grupos de 64; las escalas y biases affine son BF16 convertidos exactamente desde F16; y la torre de visión, la cabeza MTP, las normas y las convoluciones permanecen en BF16 original.

La verificación reportada por el autor indica que los 384 tensores de engram coinciden byte a byte con el build de 8 bits, los 2.830 tensores restantes coinciden con el build 4-bit BF16-router, y los tres buffers de hash de n-gramas son idénticos entre ambas fuentes. El índice mapea 3.214 tensores únicos con un payload total de 44.112.189.944 bytes. Las 31 convoluciones depthwise usan forma `[8192, 4, 1]` en lugar de `[8192, 1, 4]` sin cambiar los valores almacenados, siguiendo la incidencia #1172 de Splash. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante torre de visión (se puede desactivar con `--language-only` para uso solo de texto).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (capacidades no verificadas específicamente en esta variante cuantizada).
- Enrutamiento MoE con routers en BF16 para preservar la selección de expertos.
- Recuperación de n-gramas mediante tabla PLE en 8 bits (engram), pensada para memorización léxica y de secuencias.
- Decodificación especulativa mediante draft Qwen4 DFlash2 (soportada por Splash si se proporciona `--draft-model`).
- Streaming de la tabla PLE y de los expertos enrutados desde SSD para reducir el uso de memoria residente.
- Soporte de tool calling y agentes: no disponible (no se menciona en la información proporcionada).

## Casos de uso

- Inferencia local en Mac con 24 GB de memoria unificada: el checkpoint está diseñado para ejecutarse con Splash manteniendo `streamed_table` y `streamed_experts` en `auto`, de modo que la tabla PLE (21,76 GB) y los expertos enrutados se transmitan desde SSD y solo permanezcan en memoria las filas en caché, los expertos residentes, los pesos del draft y los buffers de KV y scratch.
- Asistentes conversacionales bilingües inglés-chino: el modelo declara soporte para en y zh, lo que lo hace adecuado para chatbots en esos dos idiomas siempre que se acepte la calidad de una cuantización de 4 bits.
- Aplicaciones de visión-lenguaje en local: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un equipo Apple, con la opción de desactivar la torre de visión cuando solo se necesita texto.
- Prototipado de agentes con decodificación especulativa: el uso de un draft Qwen4 DFlash2 reduce el coste de generación autoregresiva en Splash, útil para iterar rápido en entornos de desarrollo.
- Evaluación de técnicas de cuantización mixta: el checkpoint sirve como referencia reproducible para estudiar el impacto de mantener routers en BF16 y engrams en 8 bits frente a cuantizar todo a 4 bits, gracias a la verificación byte a byte documentada.
- Despliegue en entornos con restricciones de disco y memoria: al separar el payload en un cuerpo de 4 bits y una tabla PLE de 8 bits con streaming, encaja en máquinas donde un checkpoint BF16 completo no cabría, a costa de latencia dependiente del SSD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las puntuaciones del model card original de UkisAI no son resultados de esta variante, y que el ajuste, la calidad de generación y la velocidad en un Mac de 24 GB no se han probado.

## Requisitos de hardware

- Tamaño en disco: 44,11 GB (41,08 GiB) repartidos en diez archivos de pesos, de los cuales 21,76 GB corresponden a engrams. Es tamaño de disco, no requisito de RAM.
- Memoria unificada recomendada: 24 GB en Mac con streaming activado (`streamed_table` y `streamed_experts` en `auto`), aunque el ajuste real no está verificado.
- Memoria adicional necesaria: filas en caché de la tabla PLE, expertos residentes, pesos del draft, KV cache y buffers scratch.
- GPU recomendadas: no disponible para CUDA; el checkpoint es MLX y está orientado a Apple silicon.
- Cabe en GPU de consumo: no verificado; el autor no confirma que quepa ni que funcione correctamente en un Mac de 24 GB.
- Opciones de despliegue: Splash (`splash serve --model ... --model-dir ...`), con `--draft-model` para el draft Qwen4 DFlash2 y `--language-only` para omitir la torre de visión. Compatible con MLX; el repo también incluye etiqueta GGUF, pero no se documenta su uso.
- Latencia y throughput: no disponibles; dependen del streaming desde SSD y no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MLX-4bit-BF16-router-8bit-engram | 35B totales / ~3B activos | no disponible | 4-bit cuerpo, BF16 routers, 8-bit engram | Apache-2.0 | Variante mixta con engrams en 8 bits y streaming en Splash |
| corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router | 35B totales / ~3B activos | no disponible | 8-bit cuerpo, BF16 routers | Apache-2.0 | Fuente de la tabla PLE de 8 bits; mayor tamaño en disco |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit | 35B totales / ~3B activos | no disponible | 4-bit | Apache-2.0 | Cuerpo 4-bit original de UkisAI; sin engrams en 8 bits |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | BF16 original | Apache-2.0 (según copyright 2026 Alibaba Cloud) | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El ajuste, la calidad de generación y la velocidad en un Mac de 24 GB no se han probado; el autor lo advierte explícitamente.
- El tamaño de 35B parámetros y A3B activos proviene del nombre del checkpoint y no está verificado; no se deben inferir pesos ni VRAM a partir del recuento.
- La cuantización a 4 bits del cuerpo y a 8 bits de la tabla PLE puede degradar la calidad respecto al modelo base BF16, especialmente en tareas de razonamiento y código.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no está disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los benchmarks del model card original de UkisAI no son válidos para esta variante.
- El despliegue depende de Splash y de MLX; no hay documentación de uso con vLLM, llama.cpp, Ollama o TGI, pese a la etiqueta GGUF del repo.
- El streaming desde SSD introduce latencia variable según el almacenamiento y el estado de la caché.
- Las convoluciones depthwise usan una forma distinta (`[8192, 4, 1]`) por compatibilidad con Splash; herramientas que no apliquen ese cambio pueden interpretar mal esos tensores.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base tiene copyright 2026 Alibaba Cloud y conviene revisar las condiciones upstream.

## Enlaces

- Hugging Face: https://huggingface.co/corcoder/Swift-Qwen4-35B-A3B-MLX-4bit-BF16-router-8bit-engram
- Modelo base 4-bit de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit/tree/128dfe69b4d6847795f60bc70ebced8ba08907c9
- Build 8-bit BF16-router: https://huggingface.co/corcoder/Swift-Qwen4-35B-A3B-MLX-8bit-BF16-router/tree/4be41eb42a09df8a5b7d8e0f0edcce640cdcf050
- Fuente Swift BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil de UkisAI: https://huggingface.co/ukisai
- Documentación de Splash (streaming de PLE y expertos): https://github.com/incoai/splash/blob/main/docs/server.md
- Incidencia de Splash #1172: https://github.com/incoai/splash/issues/1172
