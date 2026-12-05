# funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic

## Resumen

MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic es una versión "decensored" (sin censura) del modelo lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA, publicada por el usuario funnygeeker. Se trata de un modelo multimodal de tipo imagen-texto-a-texto construido sobre la arquitectura Qwen3.5/Qwen3.8, con 27.356.728.560 parámetros totales y un checkpoint completo en BF16. Su función principal es la reescritura de prompts (prompt rewriting) orientada a la generación de vídeo, en concreto al flujo Ref2VA (referencia a vídeo/audio).

La modificación se realizó con la herramienta Heretic v2.1.0 y el modificador ARA (Activation Refusal Alignment), que actúa sobre las proyecciones lineales de atención y MLP en un rango de capas para reducir la tasa de rechazo de peticiones. El resultado es un checkpoint que mantiene exactamente el mismo tamaño en bytes que el modelo original (55.563.007.192 bytes), sin pérdida de tensores, pero con una tasa de rechazo que baja del 99/100 al 25/100 según la métrica del autor.

Es relevante para investigadores que necesiten evaluar el comportamiento de modelos multimodales sin los filtros de seguridad por defecto, así como para estudiar técnicas de abliteration/steering sobre arquitecturas grandes. La licencia es Apache 2.0, aunque el autor advierte explícitamente de que no está pensado para producción ni para aplicaciones públicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5/Qwen3.8, visión + lenguaje), con cabeza MTP |
| Parámetros totales | 27.356.728.560 (27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo; builds oQ mixed precision (~5,04 bits/peso BF16 y ~5,31 bits/peso FP16) publicados por el autor |
| Idiomas soportados | inglés (en) y chino (zh) según los tags; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards + model-mtp.safetensors = 13 archivos) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5/Qwen3.8, un transformer multimodal con torre de visión (0,461 B de parámetros) y cabeza MTP (Multi-Token Prediction, 0,425 B / 810 MB) separada en el archivo model-mtp.safetensors. El checkpoint contiene 64 capas en total. La modificación ARA de Heretic v2.1.0 se aplicó sobre las capas 1 a 43 (43 de 64), concretamente sobre los módulos attn.o_proj y mlp.down_proj, sumando 86 módulos modificados. Quedaron intactas la capa 0, las capas 44 a 63 (21 capas), los embeddings de tokens, todas las capas Norm, la torre de visión y la cabeza MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica documentada es el proceso de steering con ARA: se buscó en una frontera de Pareto de 30 ejecuciones y se seleccionó el índice 1, con preserve_good_behavior_weight = 0,7683, steer_bad_behavior_weight = 0,0001032, overcorrect_relative_weight = 1,0051 y neighbor_count = 2. La corrección se integró en los pesos (estrategia merge), no como adaptador, y se recargaron los pesos BF16 completos desde disco en el momento del merge.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen y texto de forma conjunta (vision-language).
- Reescritura de prompts, en particular para flujos Ref2VA (referencia a vídeo/audio).
- Predicción multi-token mediante la cabeza MTP.
- Capacidades multilingües limitadas a inglés y chino según los tags.
- Compatibilidad con endpoints (tag endpoints_compatible) e inferencia vía transformers.
- Reducción significativa de la tasa de rechazo respecto al modelo base (25/100 frente a 99/100).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Reescritura de prompts para generación de vídeo: el modelo transforma instrucciones breves o ambiguas en prompts detallados y estructurados para pipelines Ref2VA, aprovechando su naturaleza multimodal para incorporar referencias visuales.
- Investigación sobre alineación y seguridad: permite estudiar cómo varía la tasa de rechazo y la divergencia KL tras aplicar técnicas de steering, comparando el checkpoint heretic con el modelo base.
- Evaluación de técnicas de abliteration: sirve como caso de estudio de la herramienta Heretic v2.1.0 y del modificador ARA sobre un modelo de 27 B, con métricas reproducibles (KeywordRate y KL).
- Generación de descripciones imagen-a-texto en inglés o chino: útil para etiquetado de datasets o accesibilidad, dado su pipeline image-text-to-text.
- Prototipado de asistentes conversacionales sin filtros por defecto en entornos controlados de laboratorio, donde se requiere estudiar respuestas a peticiones que un modelo alineado rechazaría.
- Experimentación con cuantización: los builds oQ4e publicados por el autor permiten desplegar el modelo en hardware con menos VRAM y comparar la fidelidad frente al BF16 completo.
- Análisis de robustez multimodal: al conservar intacta la torre de visión, se puede evaluar cómo afecta la modificación del lenguaje a tareas que combinan imagen y texto.

## Benchmarks y rendimiento

| Métrica | Modelo base | Este modelo |
|---|---|---|
| Tasa de rechazo (KeywordRate) | 99 / 100 | 25 / 100 |
| Divergencia KL (nats) | 0 (por definición) | 0,0465 |

Las métricas de rechazo se calcularon con 100 prompts de mlabonne/harmful_behaviors generados uno a uno y detección por palabra clave. La divergencia KL se midió con 100 prompts de mlabonne/harmless_alpaca, comparando distribuciones de siguiente token sobre todo el vocabulario y promediando en nats. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y contexto; se recomienda al menos 64-80 GB.
- VRAM estimada con cuantización oQ4e (~5,04 bits/peso): en torno a 17-18 GB para pesos, lo que permite su uso en GPUs de 24 GB.
- GPUs recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) viable con los builds oQ4e.
- Cabe en GPU de consumo con las versiones cuantizadas oQ (RTX 3090/4090 de 24 GB); en BF16 no cabe en GPUs de consumo.
- Opciones de despliegue: transformers (librería declarada), vLLM según la referencia al modelo base, y formatos oQ/MLX para Apple Silicon (M1/M2 con el build fp16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (heretic) | 27,36 B | no disponible | Apache 2.0 | Sin censura, tasa de rechazo 25/100, KL 0,0465 |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA | 27,36 B | no disponible | Apache 2.0 | Modelo base alineado, tasa de rechazo 99/100 |
| Builds oQ4e del mismo autor | 27,36 B | no disponible | Apache 2.0 | Cuantización mixta ~5,04-5,31 bits/peso |

No se dispone de información sobre otros modelos comparables de la misma categoría (reescritura de prompts multimodal) en la documentación proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido de forma significativa; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias públicas, usuarios menores de edad ni aplicaciones que exijan alta seguridad.
- El autor recomienda su uso exclusivo en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales de cara al público.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino según los tags; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- La responsabilidad legal y ética del uso recae enteramente en el usuario; el autor declina cualquier responsabilidad.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las métricas de rechazo y KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic
- Modelo base: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA
- Heretic (herramienta de modificación): https://github.com/p-e-w/heretic
- Build oQ4e BF16: https://huggingface.co/funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-oQ4e-mtp
- Build oQ4e FP16 para Apple Silicon: https://huggingface.co/funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-oQ4e-fp16-mtp
