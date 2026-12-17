# cloud19/Qwen4-35B-A3B-Unbound-1.4-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-Unbound 1.4 NVFP4+FP8 es una compilación cuantizada del modelo Qwen4-35B-A3B-Unbound 1.4, desarrollado por nokeep a partir de Qwen/Qwen4-35B-A3B, y publicada por el usuario cloud19 en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 40.717.134.483 parámetros totales en el checkpoint (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token), orientado a generación de texto multimodal (image-text-to-text) y conversación.

La relevancia de esta ficha radica en su formato de cuantización: combina NVFP4 (W4A4) en los expertos enrutados con FP8 dinámico en el resto de capas lineales y BF16 en `lm_head`, visión y embeddings n-gram. Está diseñado específicamente para GPUs NVIDIA Blackwell y para su despliegue con vLLM, reduciendo el peso en disco a 61 GB y el consumo de VRAM a unos 21 GiB según el autor. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a casos de uso de rol y conversación sin censura ("uncensored", "roleplay"), con soporte declarado de inglés, ruso, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 40.717.134.483 (metadatos del Hub; etiquetado como 35B) |
| Parametros activos | Aproximadamente 3B (según la denominación A3B) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de vLLM; máximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados, FP8 dinámico en capas lineales y atención, BF16 en lm_head, visión, n-gram embeddings y MTP; KV cache en NVFP4 |
| Idiomas soportados | Inglés, ruso, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 61 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con aproximadamente 40.700 millones de parámetros totales y unos 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo por inferencia. Incluye componentes multimodales (visión) y una cabeza MTP (multi-token prediction) cuyos expertos enrutados se mantienen en FP8 dinámico. La cuantización se realizó con `llm-compressor` mediante GPTQ con el observador `imatrix_mse` para los expertos, siguiendo una receta publicada por Red Hat para RedHatAI/Qwen4-35B-A3B-NVFP4, con dos diferencias: la calibración se ejecutó en lotes de 16 sin barajado y el patrón de objetivos MTP se ajustó a los nombres de capa de este checkpoint. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal de esta compilación es la combinación de precisión mixta NVFP4/FP8/BF16 pensada para Blackwell: los expertos enrutados operan en 4 bits (pesos y activaciones), las capas lineales y de atención en FP8 dinámico, y el resto en BF16. La tabla de embeddings n-gram permanece en RAM del host, lo que reduce la VRAM ocupada por los pesos a unos 21 GiB según el autor. El checkpoint requiere una versión reciente de vLLM nightly (probada con `0.36.0rc1.dev174+gbf3c0e8ac` y CUDA 13.2) y `--trust-remote-code`.

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (32.768 tokens en la configuración recomendada).
- Razonamiento y modo de razonamiento configurable mediante `--reasoning-parser qwen4` en vLLM (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Capacidades multilingües declaradas: inglés, ruso, chino y multilingüe.
- Ajuste orientado a rol y conversación sin censura ("uncensored", "roleplay"), según los tags del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación especulativa: no utilizada en las mediciones del autor; soporte no disponible.
- Predicción multi-token (MTP) presente en la arquitectura, con expertos enrutados en FP8 dinámico.

## Casos de uso

- Chat de rol y narrativa interactiva: el modelo está afinado explícitamente para roleplay sin censura y mantiene conversaciones multi-turno con 32.768 tokens de contexto, lo que permite conservar personajes, escenas y memoria de la conversación durante sesiones largas.
- Atención al cliente automatizada: con 32.768 tokens de contexto y caché de prefijo habilitada (`--enable-prefix-caching --prefix-match-unit 64`), puede gestionar conversaciones multi-turno con historial extenso y reutilizar prefijos comunes entre peticiones, reduciendo el tiempo hasta el primer token.
- Generación de código en producción: el modelo base Qwen4-35B-A3B es de propósito general; esta compilación puede integrarse en pipelines de generación de código siempre que se valide la calidad tras la cuantización, ya que el autor no ha publicado benchmarks de precisión para este build.
- Despliegue de alto rendimiento en Blackwell: con una RTX PRO 6000 Blackwell el autor mide 802 respuestas por minuto con 80 chats concurrentes y 0,93 s de mediana hasta el primer token, lo que lo hace adecuado para servicios de inferencia con alta concurrencia.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Asistentes multilingües para inglés, ruso y chino: el soporte declarado de estos idiomas permite desplegar un único modelo para atención en varios mercados sin cambiar de checkpoint.
- Experimentación en investigación sobre cuantización NVFP4: la receta y el `recipe.yaml` publicados sirven como referencia reproducible para estudiar el impacto de W4A4 en expertos MoE sobre GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión en la información disponible. El autor indica explícitamente que no ha ejecutado benchmarks de accuracy sobre este build y remite a la model card del modelo base para resultados en BF16.

Rendimiento medido por el autor en una RTX PRO 6000 Blackwell, con unos 12.000 tokens de contexto por chat, caché de prompt caliente, 200 tokens nuevos por respuesta, KV cache en NVFP4 y sin decodificación especulativa:

| Chats concurrentes | Respuestas por minuto | Mediana hasta primer token |
|---:|---:|---:|
| 8 | 265 | 0,24 s |
| 40 | 632 | 0,73 s |
| 80 | 802 | 0,93 s |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 21 GiB para los pesos según vLLM (la tabla de embeddings n-gram permanece en RAM del host), más la memoria de la KV cache en NVFP4, que depende de la longitud de contexto y el número de secuencias concurrentes.
- GPU recomendadas: NVIDIA Blackwell, en concreto RTX PRO 6000 Blackwell según las mediciones del autor; el formato NVFP4 requiere hardware Blackwell para ejecutarse en 4 bits.
- Compatibilidad con GPU consumer: no disponible; las GPUs consumer actuales no son Blackwell profesional y el formato NVFP4 no está soportado de forma nativa en arquitecturas anteriores.
- Opciones de despliegue: vLLM nightly (probado con `0.36.0rc1.dev174+gbf3c0e8ac` y CUDA 13.2) con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching --prefix-match-unit 64`, `--kv-cache-dtype nvfp4` y `--reasoning-parser qwen4`. En el log de vLLM debe aparecer `FlashInferExperts [w=nvfp4, a=nvfp4]` para confirmar que los expertos corren en 4 bits.
- Latencia y throughput: 0,24 s de mediana hasta primer token con 8 chats concurrentes y 802 respuestas por minuto con 80 chats concurrentes en una RTX PRO 6000 Blackwell.
- Almacenamiento: 61 GB en disco para el checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cloud19/Qwen4-35B-A3B-Unbound-1.4-NVFP4-FP8 | 40,7B totales / ~3B activos | 32.768 (config. ejemplo) | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face, vLLM nightly |
| nokeepai/Qwen4-35B-A3B-Unbound 1.4 (BF16) | 40,7B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 40,7B totales / ~3B activos | No disponible | NVFP4 | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 40,7B totales / ~3B activos | No disponible | BF16 | No disponible | Hugging Face |

El modelo base BF16 de nokeep ofrece la misma arquitectura sin pérdida por cuantización, pero requiere aproximadamente el triple de VRAM para los pesos. La versión de Red Hat emplea la misma receta NVFP4 y sirve de referencia para la calibración. El modelo original de Qwen no incorpora el ajuste "uncensored" ni el enfoque de rol de la variante Unbound.

## Limitaciones y advertencias

- El autor no ha publicado benchmarks de precisión para este build cuantizado; la degradación por NVFP4/FP8 debe validarse en la tarea concreta antes de producción.
- Advertencia de corrupción de logits: según vllm#74923, en Blackwell algunas builds de vLLM pueden corromper los logits en ciertos tamaños de lote cuando `lm_head` está en BF16, como ocurre en este checkpoint.
- Requiere vLLM nightly reciente y CUDA 13.2; no funciona con versiones estables antiguas ni con hardware no Blackwell en modo 4 bits.
- El modelo está marcado como "uncensored": puede producir contenido sensible o inapropiado sin filtros, lo que exige moderación externa en aplicaciones expuestas al público.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede inventar hechos, especialmente en idiomas distintos del inglés.
- Cobertura de idiomas declarada limitada a inglés, ruso, chino y multilingüe; el rendimiento en español no está documentado.
- La licencia Apache 2.0 obliga a conservar el archivo `NOTICE` al redistribuir y a respetar los términos de atribución para servicios alojados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del build.
- La tabla de embeddings n-gram reside en RAM del host; el despliegue requiere suficiente memoria del sistema además de la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/cloud19/Qwen4-35B-A3B-Unbound-1.4-NVFP4-FP8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de referencia NVFP4: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Sitio de nokeep: https://nokeep.ai
- Issue/PR de vLLM sobre corrupción de logits en Blackwell: https://github.com/vllm-project/vllm/pull/74923
