# bshang17/smt-n3-sift-hybrid1x-post

## Resumen

`smt-n3-sift-hybrid1x-post` es un modelo de lenguaje experimental del tipo chat, publicado por el usuario bshang17 en Hugging Face. Se trata de un ajuste (post-training) sobre el checkpoint base `wcs2024/smt-sp-safemid-sift` (revisión `0d72e608`, descrito como SP + Safe-Mid, SIFT), entrenado durante una época con datos estándar de post-training de chat y texto de seguridad en formato de completado.

El objetivo del experimento (identificado como N3) es validar una receta híbrida de alineamiento que combina 891.332 ejemplos de chat (UltraChat-200k, WildGuardMix y WildJailbreak) con ventanas crudas de 2.048 tokens de texto de seguridad (RefuseWeb, MoralEd y SafeWeb), sin plantilla de chat y con pérdida calculada en todos los tokens. Esto apunta a un modelo orientado a seguridad y rechazo de contenido dañino manteniendo el formato conversacional.

Por su tamaño de repositorio (3,6 GB) y la referencia explícita a los ficheros del tokenizador de SmolLM2-1.7B-Instruct, el modelo se situaría en el rango de los 1.700 millones de parámetros en precisión bf16. No obstante, la model card no publica de forma explícita la arquitectura, los parámetros totales ni la longitud de contexto final, por lo que estos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint base: `wcs2024/smt-sp-safemid-sift`, revisión `0d72e608`) |
| Parámetros totales | No disponible (inferidos ~1,7 × 10⁹ por el repositorio de 3,6 GB en bf16 y el tokenizador de SmolLM2-1.7B-Instruct) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (las ventanas de entrenamiento de completado usan 2.048 tokens) |
| Tipos de cuantización | No disponible (pesos distribuidos en bf16; cuantizaciones GGUF, AWQ o GPTQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`final-hf/`, bf16) |
| Tokenizador | SmolLM2-1.7B-Instruct (ficheros y plantilla de chat) |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | No disponible |
| Tamaño del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del backbone; únicamente identifica el checkpoint base `wcs2024/smt-sp-safemid-sift (revisión 0d72e608, SP + Safe-Mid, SIFT)` y el uso del tokenizador y la plantilla de chat de SmolLM2-1.7B-Instruct. El repositorio incluye `final-hf/` con el modelo de chat en bf16 y `logs/train_log.jsonl` con el registro de entrenamiento.

El post-training se realizó durante una época con un conjunto híbrido de dos componentes: (1) 891.332 ejemplos de chat estándar procedentes de UltraChat-200k, WildGuardMix y WildJailbreak; y (2) texto de seguridad en formato de completado a partir de ventanas crudas de 2.048 tokens de RefuseWeb, MoralEd y SafeWeb (dataset `wcs2024/smt-post-hybrid-completion`), sin plantilla de chat y con la pérdida aplicada sobre todos los tokens. El entrenamiento usó fp32 con autocast en bf16, optimizador AdamW (betas 0,9 y 0,999), lr 2e-5, warmup del 3 %, decaimiento coseno hasta 0, sin weight decay, clipping de gradiente 1.0, batch global 56, semilla 42 y 16.522 pasos. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en formato conversacional gracias a la plantilla de chat de SmolLM2-1.7B-Instruct.
- Alineamiento orientado a seguridad y rechazo de contenido dañino, reforzado con WildGuardMix, WildJailbreak, RefuseWeb, MoralEd y SafeWeb.
- Instrucciones de varios turnos (los datos de chat de UltraChat-200k son orientados a diálogo multi-turno).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, razonamiento multi-paso ni think mode.
- Soporte multilingüe no disponible.

## Casos de uso

- Filtro de seguridad en prototipos: el modelo puede colocarse por delante de un clasificador de contenido para generar respuestas de rechazo consistentes, gracias al entrenamiento específico con WildGuardMix, WildJailbreak y RefuseWeb.
- Simulador de conversación segura en investigación de alignment: permite comparar la receta híbrida (chat + completado sin plantilla) frente a modelos de post-training estándar usando el log de entrenamiento incluido.
- Generación de respuestas de moderación en cuadernos de evaluación: los ejemplos de WildGuardMix permiten alternar entre clasificación de prompt y respuesta de chat como base de experimentación.
- Pruebas de red-teaming internas: el modelo actúa como objetivo para medir tasas de cumplimiento y rechazo de jailbreaks, aprovechando los datos de WildJailbreak.
- Caso de estudio de seguridad educativa: a partir de MoralEd y SafeWeb, el modelo sirve para analizar cómo el post-training en texto de seguridad sin plantilla afecta al tono de las respuestas.
- Inferencia en local en equipos modestos: ~1,7 × 10⁹ parámetros en bf16 (3,6 GB de repositorio) caben en GPU de consumo y permiten prototipar sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 3,4–4 GB para los pesos del modelo, más la caché KV y los buffers de activación; en fp16 el uso es el mismo.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ; las conversiones a int8 o 4 bits requerirían generarlas desde los safetensors con herramientas como llama.cpp o bitsandbytes, lo que reduciría el consumo a ~1–2 GB de pesos en 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090, A10, A100, H100) debería ser suficiente para bf16 si el backbone se confirma en el rango de 1,7 × 10⁹ parámetros.
- Consumer GPU: sí cabe, con estimación aproximada de 4 GB de VRAM para pesos en bf16 y margen adicional para el contexto.
- Despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con safetensors de Hugging Face, aunque el repo no incluye ficheros GGUF ya convertidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bshang17/smt-n3-sift-hybrid1x-post` | ~1,7 × 10⁹ (inferido) | No disponible | Sin benchmarks publicados | No disponible | HF, 0 descargas |
| SmolLM2-1.7B-Instruct (tokenizador de referencia) | 1,7 × 10⁹ | 8.192 tokens (referencia conocida) | No disponible en esta ficha | Apache 2.0 (referencia conocida) | HF |
| SmolLM2-1.7B (base) | 1,7 × 10⁹ | 8.192 tokens (referencia conocida) | No disponible en esta ficha | Apache 2.0 (referencia conocida) | HF |
| `wcs2024/smt-sp-safemid-sift` (checkpoint base) | No disponible | No disponible | No disponible | No disponible | HF |

No hay datos públicos suficientes para comparar el rendimiento numérico de este checkpoint con modelos equivalentes de 1,7 × 10⁹ parámetros.

## Limitaciones y advertencias

- Es un experimento de investigación con 0 descargas y 0 likes en Hugging Face; no se recomienda su uso en producción sin validación propia.
- No se indica licencia, por lo que el uso comercial y la redistribución no están autorizados explícitamente.
- No se publican benchmarks; no es posible cuantificar la tasa de rechazo, la utilidad conversacional ni las regresiones frente al checkpoint base.
- Riesgo de alucinación estándar en modelos de ~1,7 × 10⁹ parámetros; el sesgo del post-training hacia el rechazo puede provocar falsos positivos en consultas legítimas.
- El entrenamiento en texto de seguridad sin plantilla de chat (loss sobre todos los tokens) puede filtrar patrones de texto de seguridad en respuestas conversacionales si no se controla con el formato de chat.
- El modelo base usa el nombre SIFT y no queda documentado si el post-training afecta a capacidades de retrieval o selección de features.
- El contexto efectivo no está documentado; no debe asumirse más allá de las ventanas de entrenamiento de 2.048 tokens.
- No se documentan idiomas; probablemente sesgado hacia inglés por los datasets (UltraChat, WildGuardMix, RefuseWeb), pero no es un dato confirmado.

## Enlaces

- [Hugging Face: bshang17/smt-n3-sift-hybrid1x-post](https://huggingface.co/bshang17/smt-n3-sift-hybrid1x-post)
- Checkpoint base referenciado en la model card: `wcs2024/smt-sp-safemid-sift`, revisión `0d72e608` (no se ha proporcionado URL directa en la información disponible)
- Dataset referenciado en la model card: `wcs2024/smt-post-hybrid-completion` (no se ha proporcionado URL directa en la información disponible)
