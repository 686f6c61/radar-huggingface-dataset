# Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16

## Resumen

Marrow-1.5-30B-EXL3-4.0bpw-H6-V16 es una cuantización EXL3 de 4,0 bits por peso del modelo multimodal meepen/Marrow-1.5-30B, realizada por Lazm0 y publicada en Hugging Face. El modelo base es un post-entrenamiento en tres etapas, anclado por KL y sin "hereticación", de meta-models/Muse-Glimmer-1.5-30B, un transformer denso híbrido de 29,6B parámetros con atención deslizante de 4096 tokens, 13 capas de atención completa NoPE, contexto nativo de 1M tokens y un codificador visual ViT-G/14 de 50 capas.

La receta de cuantización está diseñada para ejecutarse en una única GPU de 24 GB manteniendo contexto largo (256K-512K), visión en BF16 sin cuantizar y decodificación especulativa DFlash-2 de forma simultánea. El decodificador usa 4,00 bpw con codebook `mul1`, el `lm_head` se mantiene a 6,00 bpw, y tanto la torre de visión como `embed_tokens` permanecen en BF16 completo, con opciones de offload a RAM y streaming desde disco para no consumir VRAM en reposo.

Su relevancia radica en que permite desplegar un modelo de 30B con capacidades multimodales y ventana de contexto muy extensa en hardware de consumo de gama alta (una RTX 4090 o similar), algo inviable con los pesos BF16 originales (~59 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con atención deslizante (SWA 4096) y 13 capas de atención completa NoPE; codificador visual ViT-G/14 de 50 capas |
| Parametros totales | 29,6B (modelo base); 10.070.229.888 pesos en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M nativo en el modelo base; configurado para 256K-524.288 tokens en GPU de 24 GB |
| Tipos de cuantizacion | EXL3: 4,00 bpw en decodificador, 6,00 bpw en `lm_head`, 16,00 bpw (BF16) en visión y `embed_tokens` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (EXL3, librería `exllamav3`), 3 shards, 18,76 GiB totales |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un transformer denso híbrido que combina capas con atención de ventana deslizante de 4096 tokens y 13 capas de atención completa sin codificación posicional (NoPE). El vocabulario es de 202.048 tokens con embeddings y `lm_head` sin atar (untied). Incluye un codificador visual ViT-G/14 de 50 capas y un adaptador/proyección multimodal, con 809 tensores dedicados a visión. Marrow-1.5-30B es un post-entrenamiento en tres etapas anclado por KL sobre ese modelo base, orientado a escritura creativa, prosa, roleplay y conversación multimodal.

La cuantización EXL3 se realizó con ExLlamaV3 v1.7.5 (commit `4a6d9e22`) sobre el commit BF16 `9ce6d2dddea4` del modelo base, con calibración de 250 muestras de 2048 tokens (512.000 tokens) del corpus multidominio incluido en ExLlamaV3. El decodificador (52 capas, 416 matrices) se cuantizó a 4,00 bpw con escalado Hessian LDLQ y codebook `mul1`, con SQNR por capa entre 30,16 dB y 37,32 dB (mediana 33,02 dB). El `lm_head` a 6,00 bpw alcanzó 46,37 dB de SQNR. La torre de visión y `embed_tokens` se mantuvieron en BF16 para preservar fidelidad en OCR y embeddings exactos, con soporte de `vision_offload` y `embed_stream_from_disk` para reducir la VRAM en reposo a ~0 GiB. El proceso de conversión tardó 45,9 minutos (2.753 s).

## Capacidades

- Generación de texto y conversación multi-turno con contexto muy largo (hasta 512K tokens en configuración de 24 GB).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con codificador visual BF16 sin pérdida de fidelidad en OCR.
- Escritura creativa, prosa y roleplay, según los tags del modelo base.
- Modo de razonamiento configurable mediante etiquetas think, con `reasoning_budget_tokens` y `reasoning_effort` ajustables en TabbyAPI.
- Soporte de tool calling / function calling mediante el formato `muse_glimmer`.
- Decodificación especulativa con drafters DFlash-2 (por ejemplo, Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw) para acelerar la inferencia.
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está afinado específicamente para prosa y conversación creativa, y su contexto de hasta 512K tokens permite mantener personajes, tramas y memoria de sesiones largas sin truncar el historial.
- Atención al cliente multimodal: puede recibir capturas de pantalla o documentos escaneados gracias al codificador visual BF16 y responder en conversaciones multi-turno con contexto extenso, manteniendo el hilo completo de la interacción.
- Procesamiento de documentos largos con OCR: la torre de visión sin cuantizar preserva caracteres finos en OCR, útil para extraer texto de facturas, informes o formularios y resumirlos en una sola pasada de contexto largo.
- Asistente de escritura en producción editorial: generación y revisión de prosa con consistencia de estilo a lo largo de capítulos extensos, aprovechando la ventana de 256K-512K para mantener el contexto de la obra.
- Agentes con tool calling: integración en flujos de automatización donde el modelo invoca funciones mediante el formato `muse_glimmer`, con modo de razonamiento activable para tareas de varios pasos.
- Despliegue local en estación de trabajo con GPU de 24 GB: inferencia de un modelo de 30B multimodal con contexto largo en una RTX 4090 o similar mediante ExLlamaV3 o TabbyAPI, sin necesidad de hardware de centro de datos.
- Aceleración de inferencia con decodificación especulativa: uso conjunto con un drafter EXL3 de 3,0 bpw para reducir la latencia en generación interactiva manteniendo el modelo principal a 4,0 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización: SQNR por capa del decodificador entre 30,16 dB y 37,32 dB (mediana 33,02 dB), SQNR del `lm_head` de 46,37 dB (con `rfn 0.004718` y `cos 0.000021`), y el hecho de que la inferencia posterior a la conversión y la codificación visual BF16 se probaron en ExLlamaV3 v1.7.5.

## Requisitos de hardware

- VRAM activa estimada: ~12,8-13,0 GiB para el decodificador con `embed_stream_from_disk: true` y `vision_offload: true`; quedan ~4,5-5,0 GiB libres en una GPU de 24 GB incluso a 512K con caché Q4 (o 256K con Q8) y un drafter DFlash-2 activo.
- Caché KV: ~0,46 GiB por cada 131K tokens en Q4 y ~0,86 GiB por cada 131K en Q8, gracias a que solo 13 capas de atención completa generan caché (2 cabezas KV × 128 de dimensión).
- GPU recomendadas: RTX 4090 o cualquier GPU de 24 GB (objetivo declarado de la receta); también compatible con CUDA o ROCm/HIP mediante ExLlamaV3 v1.7.5+.
- Tamaño en disco: 18,76 GiB repartidos en 3 shards safetensors (7,92 GiB, 7,99 GiB y 2,85 GiB).
- Opciones de despliegue: ExLlamaV3 v1.7.5+ y TabbyAPI con backend ExLlamaV3; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible; la model card menciona el uso de decodificación especulativa DFlash-2 con `draft_num_tokens: 4` y `sparse_draft_head: 16384` como mecanismo de aceleración, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marrow-1.5-30B-EXL3-4.0bpw-H6-V16 (este) | 29,6B (10.070.229.888 pesos en Hub) | 1M nativo; 256K-512K en 24 GB | EXL3 4,0 bpw (safetensors) | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| meepen/Marrow-1.5-30B (base) | 29,6B | 1M nativo | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base del base) | 29,6B | 1M nativo | BF16 | No disponible | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw (drafter) | No disponible | No disponible | EXL3 3,0 bpw | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: los metadatos del Hub declaran únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Requiere ExLlamaV3 v1.7.5+ (CUDA o ROCm/HIP) o TabbyAPI con ese backend; no es utilizable directamente con llama.cpp, Ollama, vLLM o TGI según la información disponible.
- La cuantización a 4,0 bpw introduce pérdida de fidelidad respecto al BF16 (SQNR mediano de 33,02 dB en el decodificador), aunque la model card la sitúa en el "quality knee" del modelo base.
- El modo de razonamiento consume tokens adicionales (presupuesto por defecto de 1200 tokens en el perfil recomendado), lo que afecta al throughput efectivo.
- La decodificación especulativa DFlash-2 requiere un drafter adicional compatible y consume VRAM extra.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual del modelo base ni de la cuantización.
- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base ni del proceso de post-entrenamiento.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la model card no detalla restricciones adicionales del modelo base más allá de la licencia declarada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- La torre de visión y `embed_tokens` en BF16 elevan el tamaño en disco a 18,76 GiB; sin `vision_offload` y `embed_stream_from_disk` la VRAM requerida aumenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Commit BF16 del modelo base: https://huggingface.co/meepen/Marrow-1.5-30B/commit/9ce6d2dddea496cc5b4b78dcdc0580baca35ade6
- Modelo base del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
- Drafter DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
