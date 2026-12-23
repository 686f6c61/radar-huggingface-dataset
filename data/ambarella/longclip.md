# Ambarella/LongCLIP

## Resumen
LongCLIP es una extensión del marco visión-lenguaje CLIP que amplía de forma significativa la longitud de las entradas de texto, manteniendo una alineación imagen-texto sólida. El modelo original fue propuesto por Zhang et al. (2024) en el artículo "Long-CLIP: Unlocking Long-Text Capability in CLIP", y esta ficha corresponde a la variante B/16 empaquetada y distribuida por Ambarella para sus plataformas de hardware (N1-655, X7, CV7, CV72 y CV75).

La variante aquí publicada se basa en un backbone ViT-Base con parches de 16×16 y resolución de entrada 3×224×224. A diferencia de CLIP, cuyo límite de contexto textual es de 77 tokens, LongCLIP permite descripciones y prompts mucho más largos, lo que resulta relevante para recuperación de imágenes, clasificación zero-shot y razonamiento multimodal con textos extensos.

Su interés actual radica en que ofrece pesos ya convertidos para chips de borde de Ambarella, lo que facilita desplegar modelos visión-lenguaje en dispositivos con recursos limitados sin necesidad de recalcular ni reconvertir los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (parches 16×16) + codificador de texto tipo transformer con capacidad de texto largo |
| Parametros totales | no disponible (backbone ViT-Base; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el artículo original extiende el límite de 77 tokens de CLIP; valor exacto no indicado en la ficha) |
| Tipos de cuantizacion | no disponible (los binarios para hardware Ambarella incluyen sufijo "act16", sin detalle de esquema) |
| Idiomas soportados | no disponibles (modelo visión-lenguaje; el artículo original se centra en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt en la implementación de referencia); binarios específicos .bin para N1-655, X7, CV7, CV72 y CV75 |

## Arquitectura y entrenamiento
LongCLIP sigue la arquitectura de dos torres de CLIP: un codificador de imagen ViT-Base con parches de 16×16 y resolución 224×224, y un codificador de texto que se modifica para procesar secuencias más largas que el límite clásico de 77 tokens. La innovación principal del artículo original es un procedimiento de ajuste que permite alinear representaciones de texto largo con las de imagen sin degradar el rendimiento en tareas estándar de CLIP.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (en un modelo de alineación imagen-texto como este no son habituales). Tampoco se documentan innovaciones adicionales más allá de la extensión de la longitud textual. Los binarios publicados por Ambarella corresponden a conversiones de los pesos originales de LongCLIP-B16 para sus aceleradores, con resolución 3×224×224 y compatibilidad con Cooper SDK 3.0.0 y Cooper Foundry 3.0.

## Capacidades
- Generación de embeddings de imagen y de texto alineados en un espacio común.
- Recuperación de imágenes a partir de descripciones textuales largas y detalladas.
- Clasificación zero-shot de imágenes mediante prompts textuales.
- Procesamiento de prompts de texto extensos, superando el límite de 77 tokens de CLIP.
- Razonamiento multimodal básico basado en similitud imagen-texto.
- No es un modelo generativo de texto ni de imagen; no produce respuestas conversacionales.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso
- Recuperación de imágenes en catálogos: indexar imágenes con embeddings y consultar mediante descripciones largas y detalladas, aprovechando la capacidad de texto extendido para consultas con múltiples atributos.
- Clasificación zero-shot en pipelines de visión: etiquetar imágenes sin entrenamiento específico usando prompts descriptivos, útil cuando las clases cambian con frecuencia.
- Búsqueda visual en dispositivos de borde: desplegar los binarios para N1-655, X7, CV7, CV72 o CV75 en cámaras y sistemas embebidos con recursos limitados.
- Moderación de contenido visual: comparar imágenes con descripciones textuales de políticas para filtrar contenido no deseado en flujos automatizados.
- Análisis de imágenes con subtítulos largos: alinear imágenes con descripciones extensas generadas por otros modelos, algo inviable con CLIP estándar por su límite de 77 tokens.
- Sistemas de recomendación visual: combinar embeddings de imagen y de texto para sugerir productos o contenidos a partir de consultas descriptivas.
- Automatización de etiquetado en archivística: asignar metadatos textuales largos a grandes volúmenes de imágenes mediante similitud en el espacio conjunto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El artículo original de Long-CLIP (arXiv:2403.15378) reporta evaluaciones, pero no se incluyen cifras concretas en la ficha proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,9 GB, lo que sugiere que la inferencia en FP32/FP16 cabe en GPUs consumer de gama media.
- GPU recomendadas: no disponibles en la información; por el tamaño del backbone ViT-Base, cabría esperar funcionamiento en RTX 3060/4060 o superiores, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo (ViT-Base), sin confirmación explícita.
- Opciones de despliegue: pesos PyTorch (.pt) para la implementación de referencia; binarios .bin específicos para hardware Ambarella (N1-655, X7, CV7, CV72, CV75) con Cooper SDK 3.0.0 y Cooper Foundry 3.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LongCLIP-B16 (este) | ViT-Base (cifra exacta no disponible) | Extendido más allá de 77 tokens (valor exacto no disponible) | no disponible | Hugging Face (Ambarella/LongCLIP) |
| CLIP ViT-B/16 (OpenAI) | ViT-Base | 77 tokens | MIT (según publicación original) | Amplia |
| LongCLIP-L14 (BeichenZhang) | ViT-Large | Extendido más allá de 77 tokens | no disponible en esta ficha | Hugging Face (BeichenZhang/LongCLIP-B, L) |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias
- La licencia no está especificada en la ficha; debe verificarse antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el artículo original se centra en inglés, por lo que el rendimiento en castellano no está garantizado.
- Al ser un modelo de embeddings y no generativo, no produce texto ni respuestas; no debe usarse como chatbot.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber emparejamientos imagen-texto erróneos en casos ambiguos.
- Los binarios publicados están orientados a hardware Ambarella; su uso en otras plataformas requiere los pesos PyTorch originales.
- No se dispone de información sobre sesgos del modelo en la documentación proporcionada.
- La longitud máxima exacta de texto no está indicada; debe consultarse el artículo original para planificar prompts.

## Enlaces
- Hugging Face: https://huggingface.co/Ambarella/LongCLIP
- Artículo original: https://arxiv.org/abs/2403.15378
- Implementación de referencia: https://github.com/beichenzbc/Long-CLIP
- Pesos originales LongCLIP-B16: https://huggingface.co/BeichenZhang/LongCLIP-B/blob/main/longclip-B.pt
