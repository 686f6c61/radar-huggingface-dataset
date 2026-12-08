# MC7ever/pe-single-L14

## Resumen

pe-single-L14 es un modelo de extracción de características multimodal desarrollado por el usuario independiente MC7ever. Fusiona en un único archivo de pesos cuatro miembros de la familia Meta Perception Encoder (PE-AV base, PE A-Frame base, PE-Core-L14-336 y PE-Spatial-L14-448) para construir un espacio de embeddings conjunto de 1024 dimensiones que cubre audio, imagen/vídeo y texto. El modelo no genera texto: su función es producir representaciones vectoriales para tareas de recuperación y clasificación zero-shot.

La relevancia del proyecto reside en la técnica de fusión: en lugar de integrar los cuatro modelos mediante un router o un ensemble en tiempo de inferencia, promedia los pesos de las torres de audio y visión en el punto de la familia donde comparten anchura, profundidad y tamaño de parche (L/14: 1024 canales, 24 capas, patch 14). Esto reduce el despliegue a un solo checkpoint de 1.033 millones de parámetros y 14,8 GB.

La revisión v3 (octubre de 2026) añade un ajuste contrastivo solo de cabezas sobre COCO-train, que eleva la recuperación texto-imagen de 0,013 a 0,727 en R@1 y la recuperación imagen-texto de 0,720 a 0,827, manteniendo la precisión de audio en ESC-50. El modelo se distribuye con licencia Apache 2.0 y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de doble torre (vision ViT L/14 + audio encoder) con cabezas de proyeccion a espacio conjunto de 1024 dimensiones |
| Parametros totales | 1.033.701.580 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, fp32 durante el ajuste) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de PE-AV base como andamiaje completo y sustituye dos subsistemas. La torre de audio se obtiene mediante un promedio de sufijos con mapeo exacto de formas entre AV-audio y A-Frame-audio (ambas `pe_audio_encoder` de 1024 canales, 16 capas y 8 cabezas; 422 de 422 tensores coinciden), con un peso de mezcla de 0,25 para el donante A-Frame. El tronco de visión se reconstruye mediante un mapeo explícito de claves nativas PE a timm (patch_embed, cls_token, pos_embed a 336 px, normas, QKV y MLP en 24 bloques), conservando pool, cabeza y proyección del ancla. Los pesos de mezcla se eligieron mediante una búsqueda en rejilla 3×3 sobre rodajas de recuperación COCO y ESC-50, no por intuición: el peso del donante de visión degradaba monótonamente la recuperación t2i (de 0,766 a 0,64), por lo que la etiqueta ganadora conserva la visión del ancla.

Sobre esa inicialización congelada, la revisión v3 aplica un ajuste contrastivo únicamente de cabezas (4000 pares de COCO-train, 2 épocas, torres congeladas, fp32 sobre MPS de Apple Silicon). El ajuste desbloqueó la dirección texto-imagen, que ningún blend de pesos había tocado. El modelo es solo codificador: no genera texto, no detecta objetos y no produce descripciones. La model card documenta además tres ejecuciones anuladas por contaminación de estado compartido, `load_state_dict` silencioso y desajuste de audio en la ruta conjunta, corregidas antes de validar los números.

## Capacidades

- Extracción de embeddings conjuntos de audio, imagen/vídeo y texto en un espacio compartido de 1024 dimensiones.
- Recuperación texto-imagen y imagen-texto mediante producto escalar (`video_embeds @ text_video_embeds.T`).
- Recuperación audio-texto y clasificación zero-shot de audio con prompts del tipo "the sound of {label}".
- Procesamiento de vídeo (secuencias de fotogramas) y audio (formas de onda) en una sola llamada al processor.
- Diagnósticos conjuntos audio-vídeo-texto (métricas J5 en la suite del autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un codificador puro.
- Sin modo thinking, sin visión generativa y sin capacidades de audio generativo.

## Casos de uso

- Búsqueda semántica de vídeo: indexar fotogramas con `video_embeds` y consultar en lenguaje natural con `text_video_embeds`, aprovechando la R@1 de 0,827 en la rodaja COCO del autor para recuperación t2i.
- Clasificación de eventos sonoros sin entrenamiento: usar los prompts "the sound of {label}" y el argmax sobre `audio_embeds @ text_audio_embeds.T` para etiquetar clips de ESC-50 con un 0,895 de precisión reportada.
- Moderación de contenido multimodal: generar embeddings de audio y vídeo y compararlos contra un conjunto de referencia de contenido prohibido mediante similitud coseno.
- Deduplicación de archivos multimedia: agrupar vídeos o audios near-duplicate comparando sus embeddings conjuntos en el espacio de 1024 dimensiones.
- Construcción de un índice vectorial unificado: al compartir espacio audio/vídeo/texto, permite una única base de datos vectorial para consultas cruzadas entre modalidades.
- Anotación automática de archivos audiovisuales: recuperar las leyendas de texto más próximas a cada clip para preetiquetar datasets antes de una revisión humana.
- Prototipado en estación de trabajo Apple Silicon: el ajuste del autor se ejecutó en MPS con fp32, lo que indica viabilidad de experimentación local con el checkpoint completo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Las cifras de la primera tabla corresponden a la validación de corte completo (COCO n=150, ESC-50 n=200) en la revisión v3; las de la segunda, a la suite de 15 métricas (COCO n=300, ESC-50 5×120) frente al ancla.

| Modelo | COCO t2i R@1 / R@5 | COCO i2t R@1 / R@5 | ESC-50 acc |
|---|---|---|---|
| facebook/pe-av-base (ancla) | 0,720 / 0,953 | 0,013 / 0,073 | 0,885 |
| Fusion congelada (tag anterior) | 0,713 / 0,953 | 0,013 / 0,047 | 0,895 |
| v3 tuned (esta revision) | 0,827 / 0,980 | 0,727 / 0,973 | 0,895 |

| Metrica (suite 15) | pe-single-L14 | Ancla |
|---|---|---|
| V1 t2i R@1 | 0,613 | 0,617 |
| V4 min | 0,527 | 0,547 |
| V5 | 0,637 | 0,643 |
| Audio (4 de 5 folds) | +0,017 a +0,025 | referencia |
| Fold3 audio | -0,017 | referencia |
| Prompt-mean audio | +0,008 | referencia |
| J5 diagnostico conjunto | +0,033 | referencia |

El model-index declara además t2i R@1 de 0,766 y R@5 de 0,95 sobre una rodaja de búsqueda de COCO (n=64), y 0,96 de accuracy en una rodaja de ESC-50 (100 clips). El autor advierte que estas cifras son comparativas ancla-frente-a-variante y no equivalen a las cifras oficiales de MMEB ni del paper de PE.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,8 GB en safetensors; en fp32 requiere aproximadamente 4,1 GB solo de pesos (1,03B parámetros), más activaciones según resolución y número de fotogramas. En fp16 rondaría 2,1 GB de pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y evaluación de corte completo; RTX 4090 (24 GB) suficiente para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en fp16, y en Apple Silicon vía MPS (el autor entrenó e infirió en MPS con fp32).
- Opciones de despliegue: transformers con `trust_remote_code=True` (vía documentada); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un codificador de embeddings esas herramientas no son el cauce natural.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pe-single-L14 | 1,03B | No disponible | Audio, imagen/vídeo, texto | Apache 2.0 | Hugging Face (52 descargas) |
| facebook/pe-av-base | No disponible | No disponible | Audio, vídeo, texto | No disponible en la informacion | Hugging Face |
| facebook/PE-Core-L14-336 | No disponible | No disponible | Imagen, texto | No disponible en la informacion | Hugging Face |
| facebook/PE-Spatial-L14-448 | No disponible | No disponible | Imagen, texto | No disponible en la informacion | Hugging Face |

La comparativa directa con alternativas de terceros (por ejemplo, CLAP para audio-texto o CLIP para imagen-texto) no está cubierta en la información proporcionada; el autor solo compara contra los modelos Meta de los que deriva.

## Limitaciones y advertencias

- Solo codificador: no genera texto, no detecta objetos ni produce descripciones; cualquier caso de uso generativo queda fuera de su alcance.
- Idioma: únicamente inglés; no hay evidencia de soporte multilingüe.
- Las métricas son rodajas pequeñas (COCO n=64 a n=300, ESC-50 n=100 a 5×120) ejecutadas en CPU/MPS y comparativas contra el ancla, no cifras oficiales de MMEB o del paper de PE.
- La recuperación i2t sobre leyendas COCO similares se sitúa cerca del suelo tanto en el ancla como en las variantes; la señal la portan t2i y audio.
- El ajuste de audio-texto está pendiente: la v3 solo entrenó vídeo-texto, por lo que la precisión de audio en ESC-50 no mejoró (0,895 frente a 0,885 del ancla).
- La fusión de pesos por sí sola no supera al ancla en estas pruebas; las ganancias medidas proceden del ajuste de alineación.
- La lectura ingenua de capas intermedias no mejora la salida conjunta (R@1 ≤ 0,06 frente a 0,79), lo que limita las opciones de extracción de características sin un pooling entrenado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en recuperación y clasificación cuando los embeddings caen cerca en el espacio.
- Sesgos: no documentados en la información disponible; al derivar de modelos Meta y entrenar sobre COCO, hereda los sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos Meta de origen antes de redistribuir pesos derivados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- Repositorio con 52 descargas y 0 likes: validación externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MC7ever/pe-single-L14
- PE-AV base (ancla): https://huggingface.co/facebook/pe-av-base
- PE A-Frame base: https://huggingface.co/facebook/pe-a-frame-base
- PE-Core-L14-336: https://huggingface.co/facebook/PE-Core-L14-336
- PE-Spatial-L14-448: https://huggingface.co/facebook/PE-Spatial-L14-448
- Repositorio GitHub con suite.json y scripts de búsqueda de pesos: no disponible (la model card lo menciona sin enlace)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
