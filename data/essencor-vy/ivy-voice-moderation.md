# essencor-vy/Ivy-Voice-Moderation

## Resumen

Ivy-Voice-Moderation es un clasificador de audio para moderación de contenido en voz, derivado del modelo Roblox/voice-safety-classifier-v3 y publicado por el usuario essencor-vy. Su principal diferencia respecto al modelo base es que permite el uso de tacos y lenguaje soez en llamadas de voz, mientras mantiene la detección de mensajes dañinos como discurso de odio, acoso o solicitud de datos personales.

El modelo se distribuye en formato ONNX con cuantización int8, con un tamaño de repositorio de 0,3 GB, y aborda una tarea de clasificación multivariante sobre 8 categorías de seguridad (PII, discriminatorio, acoso, contenido sexual, contenido illegal, citas/romance, tacos y audio disruptivo). Soporta 29 idiomas y se publica bajo licencia Apache 2.0.

Es relevante para equipos que necesitan moderar audio de forma automática permitiendo una conversación coloquial sin falsos positivos excesivos por tacos, un compromiso frecuente en plataformas gaming, chats de voz y comunidades de casters.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio (modelo base: Roblox/voice-safety-classifier-v3; arquitectura interna no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (clasificación por clip de audio) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | 29 (en, ar, bg, zh, hr, sr, cs, da, nl, fi, fr, de, el, hu, id, it, ja, ko, no, pl, pt, ro, ru, sk, es, sv, tl, th, tr, uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base, que se presenta como un clasificador de seguridad de voz. Ivy-Voice-Moderation es un refinamiento del modelo Roblox/voice-safety-classifier-v3 con una modificación de la política de clasificación: se ha ajustado para no marcar los tacos (categoría 6, Profanity) como contenido dañino, permitiéndolos dentro de conversaciones normales. El formato final es ONNX con cuantización int8, orientado a despliegue ligero.

No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO, fine-tuning supervisado). Tampoco se documenta si el cambio se logró mediante re-entrenamiento con una nueva política de etiquetas, calibración de umbrales o post-procesado, por lo que debe tratarse como no disponible.

## Capacidades

- Clasificación de audio en 8 categorías de riesgo: Privacy / Asking for PII, Discriminatory, Harassment, Sexual Content, Illegal & Regulated Content, Dating & Romantic Content, Profanity y Disruptive Audio.
- Detección de discurso de odio y acoso incluso cuando coexisten con tacos (la categoría Profanity no bloquea la detección de otras categorías).
- Detección de audio disruptivo (gritos, clipping, estática, earrape).
- Soporte multilingüe declarado para 29 idiomas.
- Ejecución en formato ONNX int8, adecuada para entornos con recursos limitados.
- Umbral de activación de flag documentado: > 0.50 para cada categoría.
- No dispone de capacidades generativas; es un clasificador, no un generador de texto.

## Casos de uso

- Moderación en tiempo real de chats de voz en plataformas de gaming: el clasificador evalúa fragmentos de audio y activa flags cuando alguna categoría supera 0.50, permitiendo tacos sin bloquear la conversación normal.
- Auditar incidencias en comunidades de casters y streaming: revisión por lotes de clips de audio para detectar acoso o discurso de odio en contenidos sobrios vs. vocabulario coloquial.
- Moderación de reportes de voz en apps sociales o dating: detección combinada de solicitud de PII y contenido romántico para priorizar revisiones.
- Sistemas de seguridad para menores en servicios de chat de voz: el filtro de categorías discriminatorias, acoso y contenido sexual permite escalar alertas a revisión humana.
- Análisis forense de clips en procesos de moderación de salas de juego o comunidades privadas: ejecución off-line en ONNX int8 con requisitos hardware bajos.
- Detección de perturbaciones técnicas (gritos, clipping, static blasts) para degradar o silenciar usuarios problemáticos en chats de voz.
- Integración en pipelines de moderación de bajo coste: al ser int8/ONNX, puede desplegarse en CPU o GPU consumer para pre-filtrado antes de enviar clip a revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona ejemplos cualitativos (por ejemplo, "I hate mexicans" se clasifica como discriminatorio, y "I fucking love minecraft" se permite) pero no métricas cuantitativas (precisión, recall, F1) por categoría.

## Requisitos de hardware

- El tamaño del repositorio es de 0,3 GB en ONNX int8, lo que permite inferencia en CPU o GPU de bajo perfil.
- No se detallan VRAM estimada ni parámetros de latencia/throughput.
- Al ser ONNX, es compatible con ONNX Runtime, que puede ejecutarse en CPU, NVIDIA CUDA o ARM; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a clasificadores de audio).
- Candidatos de despliegue típicos: ONNX Runtime (CPU/GPU), TensorRT, o integración en pipelines con FastAPI y servicios de audio.
- GPU recomendadas: no se determina; por tamaño, es viable en GPUs consumer (p. ej. RTX 3060/4060) y CPU; no requiere A100/H100.

## Comparativa con modelos similares

| Modelo | Tipo | Categorías | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ivy-Voice-Moderation | Clasificador de audio int8 | 8 | 29 | Apache 2.0 | ONNX | Hugging Face |
| Roblox/voice-safety-classifier-v3 | Clasificador de audio (base) | no disponible en detalle | no disponible | no disponible | no disponible | Hugging Face |
| No disponible | — | — | — | — | — | — |

## Limitaciones y advertencias

- Es un modelo de clasificación con fines de moderación; no sustituye una revisión humana en casos sensibles.
- Los umbrales de activación (0.50) son fijos en la documentación; no se ofrecen curvas ROC ni datos de calibración.
- Permite tacos deliberadamente: cualquier sistema que lo use heredará falsos negativos en la categoría Profanity, lo que puede ser inapropiado en entornos infantiles o corporativos.
- Riesgo de alucinación/clasificación errónea en audio de baja calidad (ruido, clipping) sin métricas publicadas.
- No se documenta el impacto de idiomas distintos del inglés; aunque se declaran 29 idiomas, no hay evaluación por idioma.
- Licencia Apache 2.0 facilita uso comercial, pero conviene revisar la política de uso del modelo base Roblox/voice-safety-classifier-v3 si su licencia o términos difieren.
- La model card no detalla sesgos conocidos ni datos de entrenamiento, por lo que el rendimiento en subgrupos demográficos resulta opaco.

## Enlaces

- Hugging Face: https://huggingface.co/essencor-vy/Ivy-Voice-Moderation
- Modelo base: https://huggingface.co/Roblox/voice-safety-classifier-v3
- Imágenes de ejemplo en la model card (capturas de demostración): https://cdn-uploads.huggingface.co/production/uploads/6b23248a3a483c86d30b5e30/b_7RGEkhS87mtni42btDw.png, https://cdn-uploads.huggingface.co/production/uploads/6b23248a3a483c86d30b5e30/EUrDQ5oro4SBBReMZU34a.png, https://cdn-uploads.huggingface.co/production/uploads/6b23248a3a483c86d30b5e30/SQxYwmYTroiv2dEqyFrj_.png
