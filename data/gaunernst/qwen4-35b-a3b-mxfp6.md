# gaunernst/Qwen4-35B-A3B-MXFP6

## Resumen

Qwen4-35B-A3B-MXFP6 es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario gaunernst en Hugging Face. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor aplica cuantización sin calibración sobre el modelo base y redistribuye los pesos en distintos formatos de baja precisión (MXFP6, MXFP8, MXFP4, NVFP4 y BF16) según la capa. El resultado ocupa 41,7 GB en el repositorio, con un modelo de 28,1 GiB más una tabla PLE de 10,7 GiB que vLLM mantiene en memoria de host.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de la familia Qwen4 con requisitos de memoria sensiblemente menores que el checkpoint original en BF16, manteniendo una parte de las capas en precisión completa para preservar calidad. El autor proporciona el script `quantize.py` para reproducir el checkpoint bit a bit y una configuración de servicio para vLLM con decodificación especulativa MTP, offload de CPU y caché KV en NVFP4.

No obstante, la información disponible es escasa: el repositorio tiene 35 descargas y 1 like, no se publican resultados de benchmarks, no se detallan idiomas soportados ni el número de parámetros activos, y la propia model card advierte de que el alcance del recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención, GDN, MTP y módulo de visión; detalles completos no disponibles |
| Parametros totales | 35B según el nombre del modelo base; recuento sin verificar |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, pero no está confirmado en la información) |
| Longitud de contexto | No disponible; la configuración de vLLM usa `--max-model-len auto` y `longest_edge` de 2.097.152 píxeles para visión |
| Tipos de cuantizacion | MXFP6, MXFP8, MXFP4, NVFP4 y BF16 (precisión mixta por capa); formato `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de la familia Qwen4. La cuantización de gaunernst distribuye la precisión de forma heterogénea: los expertos enrutados y compartidos y el `lm_head` se almacenan en MXFP6 con activaciones MXFP8; las proyecciones q/k/v de atención y `in_proj_qkv`/`in_proj_z` de GDN en MXFP8; `o_proj` de atención y `out_proj` de GDN en BF16; los expertos enrutados del módulo MTP en MXFP4 con activaciones MXFP8; la atención y el experto compartido de MTP en MXFP8; las capas de visión (`attn.qkv`, `mlp.linear_fc1`/`fc2`) en MXFP8; la tabla PLE en NVFP4; y el resto en BF16.

La cuantización es "calibration-free", es decir, no requiere un conjunto de calibración para determinar escalas. El script `quantize.py` incluido en el repositorio reconstruye el checkpoint bit a bit a partir del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La presencia de un módulo MTP (multi-token prediction) en la arquitectura permite decodificación especulativa, que el autor habilita en la configuración de vLLM con 3 tokens especulativos.

## Capacidades

- Generación de texto y razonamiento, con parser de razonamiento `qwen4` configurado en vLLM.
- Soporte de tool calling / function calling, con `--enable-auto-tool-choice` y parser `qwen4`.
- Capacidades multimodales de visión: el repositorio incluye capas de visión y la configuración de vLLM define `--mm-processor-kwargs` con límites de imagen y `--limit-mm-per-prompt` para imagen.
- Decodificación especulativa mediante MTP con 3 tokens especulativos e `index_share_for_mtp_iteration`.
- Soporte de agentes y razonamiento multi-paso inferido del soporte de tool calling y reasoning parser, aunque no se detalla explícitamente en la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de inferencia en producción con vLLM: el checkpoint está diseñado para servirse con vLLM (requiere la PR 73950 o posterior), con offload de CPU para `embed_tokens` y la tabla PLE, lo que permite desplegar el modelo en GPUs con menos VRAM que el checkpoint BF16.
- Asistentes con tool calling: la configuración incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen4`, adecuada para agentes que invocan funciones externas en flujos de automatización.
- Razonamiento con modo thinking: el parser `qwen4` de razonamiento permite separar la traza de razonamiento de la respuesta final en aplicaciones de análisis y resolución de problemas.
- Procesamiento de imágenes: las capas de visión en MXFP8 y los límites de imagen configurados permiten tareas de comprensión visual, aunque la configuración de ejemplo limita a una imagen por prompt y desactiva vídeo.
- Decodificación especulativa de baja latencia: el módulo MTP en MXFP4 con 3 tokens especulativos está pensado para reducir la latencia en generación autoregresiva con `--max-num-seqs 2`.
- Evaluación e investigación de cuantización: el script `quantize.py` reproducible bit a bit permite estudiar el impacto de la precisión mixta (MXFP6/MXFP8/MXFP4/NVFP4) en la calidad del modelo base.
- Despliegue con caché KV comprimida: `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8` reducen la memoria de la caché KV, útil en entornos con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 28,1 GiB y la tabla PLE 10,7 GiB; la configuración de vLLM usa `--cpu-offload-gb 1.5` y `--cpu-offload-params embed_tokens`, con `--kv-cache-memory 1.2g` y caché KV en NVFP4. El repositorio completo pesa 41,7 GB.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del checkpoint (28,1 GiB de pesos más caché y activaciones) se requiere una GPU con al menos ~32-40 GB de VRAM si se mantiene todo en dispositivo, o menos con el offload de CPU configurado.
- Cabe en consumer GPU: no disponible; el tamaño de los pesos (28,1 GiB) supera la VRAM de las GPU de consumo habituales (24 GB), por lo que no cabría en una RTX 4090 sin offload adicional.
- Opciones de despliegue: vLLM (requiere main tras la PR 73950), con `VLLM_USE_RUST_FRONTEND=1`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, `--enable-prefix-caching`, `--speculative-config` con método `mtp`, `--reasoning-parser qwen4` y `--tool-call-parser qwen4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP6 (este) | 35B (sin verificar), MoE | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (sin verificar), MoE | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea); la información proporcionada solo cubre el modelo base y este checkpoint cuantizado.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado, según advierte la propia información del repositorio; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado benchmarks que cuantifiquen la pérdida de calidad respecto al modelo base en BF16.
- La cuantización es calibration-free, lo que puede implicar mayor degradación en capas sensibles frente a métodos con calibración.
- El repositorio tiene muy poca tracción (35 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- Requiere una versión de vLLM posterior a la PR 73950, no disponible en releases estables en el momento de la publicación.
- La configuración de ejemplo limita a una imagen por prompt y desactiva vídeo (`--limit-mm-per-prompt '{"image":1,"video":0}'`).
- No se detallan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de la licencia del modelo original.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gaunernst/Qwen4-35B-A3B-MXFP6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM requerida: https://github.com/vllm-project/vllm/pull/73950
