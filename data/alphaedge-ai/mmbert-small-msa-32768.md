# alphaedge-ai/mmBERT-small-msa-32768

## Resumen

mmBERT-small-msa-32768 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, desarrollada por alphaedge-ai y optimizada específicamente para el idioma malayo (código ms). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 32.768, lo que elimina los tokens poco frecuentes en malayo y disminuye el tamaño del modelo de 140,5 millones a 54,8 millones de parámetros (un 61,01% menos), con un repositorio de 0,2 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye como encoder para tareas de extracción de características y fill-mask, no como modelo generativo. Su relevancia radica en que permite desplegar un codificador multilingüe moderno en entornos con memoria muy limitada y para una única lengua, manteniendo un rendimiento esperado similar al modelo completo en malayo. Está publicado con licencia MIT y es compatible con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized en los metadatos) |
| Idiomas soportados | malayo (ms) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno multilingüe presentado en el artículo arXiv:2509.06888 (mmBERT: A Modern Multilingual Encoder with Annealed Language Learning). No se ha entrenado desde cero: es un derivado por recorte de vocabulario del modelo base, con la relación `base_model_relation: quantized` en los metadatos.

El proceso de trimming se aplicó sobre 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en malayo. El vocabulario resultante de 32.768 tokens supone una reducción del 87,20% respecto al original, y el tamaño total del modelo baja un 61,01%. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo fases de ajuste con RLHF o DPO.

## Capacidades

- Extracción de características (embeddings) para textos en malayo, adecuada para clasificación, recuperación semántica y clustering.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de contexto para tareas de comprensión lectora y similitud semántica.
- Soporte multilingüe limitado: el recorte de vocabulario degrada el rendimiento fuera del malayo.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Clasificación de textos en malayo: usar los embeddings del encoder como entrada a un clasificador ligero para moderación de contenido o categorización de noticias, aprovechando el bajo coste de memoria del modelo recortado.
- Búsqueda semántica en corpus malayos: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con un modelo de 0,2 GB desplegable en CPU.
- Rellenado de huecos en plantillas: emplear la cabeza fill-mask para autocompletar términos en formularios o textos administrativos en malayo.
- Análisis de sentimiento en redes sociales: fine-tuning del encoder sobre reseñas o publicaciones en malayo para un pipeline de monitorización.
- Deduplicación y agrupamiento de documentos: calcular similitud coseno entre embeddings para detectar duplicados en bases documentales malayas.
- Extracción de entidades con modelos de cabecera: conectar el encoder a una cabeza de token classification para reconocimiento de entidades nombradas en textos en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,22 GB solo de pesos; en fp16, alrededor de 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Despliegue recomendado con transformers (AutoModel/AutoTokenizer); también es compatible con endpoints de inferencia del Hub.
- Opciones adicionales como ONNX Runtime o servidores de embeddings (por ejemplo, Text Embeddings Inference) son viables por el tamaño reducido, aunque no se documentan en la ficha del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-msa-32768 | 54,8 M | no disponible | ms | MIT | Recorte de vocabulario a 32.768 tokens |
| jhu-clsp/mmBERT-small | 140,5 M | no disponible | multilingüe | no disponible en la informacion | Modelo base original, vocabulario de 256.000 tokens |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 | multilingüe | Apache 2.0 | Encoder multilingüe clásico, sin optimización para malayo |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en malayo, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Al ser un modelo de tipo encoder, no sirve para generación de texto ni para tareas conversacionales.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones fill-mask incorrectas en dominios especializados.
- No se han publicado evaluaciones de rendimiento que confirmen la equivalencia con el modelo base en malayo.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-small, no indicada en la información disponible.
- El modelo tiene muy pocas descargas (29) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-msa-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
