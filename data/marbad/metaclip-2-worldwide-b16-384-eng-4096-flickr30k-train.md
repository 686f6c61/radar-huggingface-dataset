# MarBad/metaclip-2-worldwide-b16-384-eng-4096-flickr30k-train

## Resumen

metaclip-2-worldwide-b16-384-eng-4096-flickr30k-train es una variante del modelo MetaCLIP 2 Worldwide B/16 384 de Meta (facebook), publicada por el usuario MarBad en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una poda de vocabulario (vocabulary trimming) sobre el tokenizador de texto del modelo base: se conservan 4.096 tokens seleccionados a partir de su frecuencia en el split de entrenamiento de flickr30k, y el resto de pesos del modelo permanece idéntico al original.

El modelo pertenece a la familia MetaCLIP 2, orientada a alineamiento imagen-texto (contrastive vision-language) con cobertura multilingüe y entrenamiento a gran escala sobre pares imagen-texto procedentes de la web. La arquitectura es un par dual encoder: un vision transformer ViT-B/16 con resolución de entrada 384x384 y un text encoder transformer, entrenados con un objetivo de contraste tipo CLIP. El checkpoint contiene 126.712.832 parámetros totales según los pesos en safetensors, con un tamaño de repositorio de 0,5 GB.

La relevancia de esta variante es práctica: al reducir el vocabulario del tokenizador a 4.096 tokens, se recorta el tamaño de la matriz de embeddings de texto y se acelera ligeramente la codificación textual, manteniendo supuestamente los mismos vectores para aquellos textos cuyos tokens quedan cubiertos por el vocabulario reducido. Es un artefacto de interés para pipelines de búsqueda o clasificación imagen-texto en inglés donde el vocabulario completo resulta innecesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder contrastivo imagen-texto (ViT-B/16 a 384x384 + text transformer) |
| Parametros totales | 126.712.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa 77 tokens de texto; no confirmado para esta variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (la variante se etiqueta como "eng" y el vocabulario se selecciono sobre flickr30k, mayoritariamente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base facebook/metaclip-2-worldwide-b16-384: un image encoder ViT-B/16 con parches de 16x16 y resolución de 384x384, y un text encoder transformer que produce embeddings alineados en un espacio compartido mediante pérdida contrastiva. MetaCLIP 2 se entrena sobre pares imagen-texto recolectados de la web con una estrategia de curación de datos jerárquica y multilingüe; no se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset ni si hubo etapas de RLHF o DPO (en modelos contrastivos este último no aplica habitualmente).

La modificación introducida por MarBad es exclusivamente de tokenización: se calculó la frecuencia de tokens sobre flickr30k-train, se retuvieron 4.096 tokens y se recortó la matriz de embeddings de texto en consecuencia, manteniendo el resto de pesos sin cambios. El autor afirma que los textos íntegramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se documenta el proceso de remapeo de índices ni si se reentrenó la capa de proyección textual.

## Capacidades

- Generación de embeddings de imagen y de texto en un espacio vectorial compartido (retrieval imagen-texto y texto-imagen).
- Clasificación zero-shot de imágenes mediante comparación con prompts textuales.
- Búsqueda semántica multimodal y deduplicación de pares imagen-texto.
- Similitud imagen-texto para filtrado de datasets y curación de datos.
- Capacidades multilingües heredadas del modelo base, aunque el vocabulario recortado está sesgado hacia el inglés de flickr30k.
- No soporta tool calling, function calling, agentes ni generación de texto libre: es un modelo de representación, no un LLM generativo.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras capacidades de los modelos de lenguaje.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar imágenes con el image encoder y consultas de texto con el text encoder reducido; el vocabulario de 4.096 tokens cubre consultas cortas en inglés y reduce el coste de la matriz de embeddings.
- Filtrado y curación de datasets imagen-texto: calcular similitud coseno entre pares para descartar pares mal alineados antes de entrenar otros modelos, aprovechando el recorte de vocabulario para acelerar el paso de codificación textual.
- Clasificación zero-shot de imágenes en pipelines de moderación o etiquetado: comparar el embedding de la imagen con descripciones textuales predefinidas, sin necesidad de reentrenar.
- Deduplicación semántica de imágenes: agrupar imágenes por similitud de embeddings para eliminar duplicados en repositorios multimedia.
- Prototipado rápido en entornos con recursos limitados: el checkpoint de 0,5 GB y 126,7 M de parámetros cabe en GPU de consumo y permite experimentar con retrieval multimodal sin infraestructura pesada.
- Evaluación de técnicas de poda de vocabulario: servir como caso de estudio reproducible para medir la degradación de rendimiento al recortar el tokenizador de un modelo CLIP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones; en fp16 alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para throughput alto: A100, H100 o L40S para procesamiento por lotes a gran escala; RTX 4090 para prototipado.
- Opciones de despliegue: PyTorch/Hugging Face Transformers (open_clip o el código de MetaCLIP 2), exportación a ONNX Runtime; no se han publicado variantes GGUF ni integraciones en Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| metaclip-2-worldwide-b16-384-eng-4096-flickr30k-train | 126,7 M | no disponible | no disponible | Hugging Face (MarBad) |
| facebook/metaclip-2-worldwide-b16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (Meta) |
| OpenAI CLIP ViT-B/16 | ~150 M | 77 tokens | MIT (pesos originales) | Hugging Face, open_clip |
| OpenCLIP ViT-B/32 | ~151 M | 77 tokens | MIT (según checkpoint) | Hugging Face, open_clip |

La comparación con CLIP ViT-B/16 y OpenCLIP es orientativa por tamaño y tarea; no se dispone de métricas de rendimiento de esta variante que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos con tokens fuera de los 4.096 retenidos; el propio autor solo garantiza equivalencia para textos íntegramente cubiertos.
- El vocabulario se seleccionó sobre flickr30k-train, un corpus mayoritariamente en inglés y de dominio fotográfico; el sesgo hacia ese dominio y hacia el inglés es probable.
- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings.
- Riesgo de alucinación no aplicable en el sentido de los LLM, pero sí de falsos positivos en similitud semántica y clasificación zero-shot.
- Licencia no especificada en la información disponible: verificar los términos del modelo base antes de cualquier uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- No se documenta el proceso de remapeo de índices del tokenizador ni posibles inconsistencias entre el tokenizer y la matriz de embeddings recortada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
