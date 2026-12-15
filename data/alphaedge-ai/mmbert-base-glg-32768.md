# alphaedge-ai/mmBERT-base-glg-32768

## Resumen

mmBERT-base-glg-32768 es una versión podada (trimmed) del modelo codificador multilingüe jhu-clsp/mmBERT-base, adaptada específicamente al gallego mediante reducción del vocabulario. Lo publica alphaedge-ai y mantiene la arquitectura ModernBERT del modelo original, con 135.497.472 parámetros totales frente a los 306.939.648 del original, lo que supone una reducción del 55,86 % en tamaño. El vocabulario pasa de 256.000 a 32.768 tokens (una reducción del 87,20 %).

El modelo está pensado para tareas de extracción de características y fill-mask en gallego, no como modelo generativo. Al eliminar los tokens poco frecuentes en gallego del vocabulario, se obtiene un encoder mucho más ligero en memoria y en coste de inferencia, adecuado para despliegues en producción con requisitos de latencia estrictos o en hardware modesto. La contrapartida es que su rendimiento fuera del gallego se degrada notablemente, ya que los tokens de otros idiomas fueron eliminados.

La relevancia actual radica en que el podado de vocabulario es una técnica de compresión práctica para encoders multilingües: reduce el tamaño del embedding y la matriz de salida sin tocar el resto de la red, y permite reutilizar el conocimiento del modelo original en un idioma concreto con un coste de adaptación bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 32.768, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (gl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). ModernBERT es una arquitectura de encoder transformer con mejoras sobre BERT clásico (atención con rotación posicional, capas modernas y mayor eficiencia), orientada a tareas de comprensión y extracción de representaciones.

La adaptación al gallego se realiza mediante podado de vocabulario (trimming), no mediante reentrenamiento completo. Se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en gallego y se recortó el vocabulario de 256.000 a 32.768 tokens. El resto de los pesos del encoder se conserva del modelo original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de ajuste adicionales tras el podado.

## Capacidades

- Extracción de características (embeddings) para texto en gallego, útil como encoder base para clasificación, NER, similitud semántica y retrieval.
- Relleno de máscaras (fill-mask) en gallego.
- Representaciones contextuales de secuencias largas (la arquitectura ModernBERT está diseñada para contextos extendidos; el valor exacto no está confirmado en la documentación disponible).
- No es un modelo generativo: no produce texto libre ni soporta chat.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- Capacidad multilingüe muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del gallego se degrada.

## Casos de uso

- Clasificación de documentos en gallego: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística, MLP) en tareas como moderación de contenido, categorización de noticias o filtrado de spam, aprovechando su reducido tamaño para inferencia de bajo coste.
- Búsqueda semántica y retrieval en corpus gallegos: generar embeddings de documentos y consultas para un motor de búsqueda vectorial, con un encoder mucho más pequeño que el multilingüe original.
- Reconocimiento de entidades nombradas (NER): afinar el modelo con una cabeza de token classification para extraer personas, lugares y organizaciones en textos en gallego.
- Análisis de sentimiento en reseñas y redes sociales en gallego: el modelo sirve como backbone para fine-tuning supervisado en un dominio concreto con pocos recursos computacionales.
- Detección de duplicados y deduplicación de corpus: calcular similitud coseno entre embeddings para identificar documentos repetidos o casi duplicados en un pipeline de curación de datos.
- Relleno de máscaras para evaluación lingüística o prototipado: usar la cabeza fill-mask para probar hipótesis sobre el modelo o para tareas auxiliares de preprocesado.
- Servicio de embeddings en producción con presupuesto de memoria ajustado: al ocupar aproximadamente la mitad que el modelo original, es viable desplegarlo en contenedores pequeños o en CPU con latencias razonables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de compresión (reducción de vocabulario del 87,20 % y de parámetros del 55,86 %) y afirma que el modelo podado "debería rendir de forma similar al original" en gallego, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (135,5 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en fp16/bf16, alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (uso documentado en la model card), y por compatibilidad con el formato safetensors y la arquitectura ModernBERT, debería poder servirse con TGI, vLLM (si soporta ModernBERT en la versión usada) o exportarse a ONNX; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-glg-32768 | 135,5 M | 32.768 | gallego | MIT | Versión podada para gallego |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | multilingüe | no disponible en la información | Modelo original, más grande y multilingüe |
| Otros encoders para gallego (p. ej. variantes de BERT gallego) | no disponible | no disponible | gallego | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más relevante es con su modelo base: el podado reduce el tamaño un 55,86 % y el vocabulario un 87,20 %, a cambio de perder cobertura multilingüe.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas; el modelo no debe usarse para textos multilingües ni para idiomas distintos del gallego.
- Al ser un modelo de tipo encoder, no genera texto ni mantiene conversaciones; no es adecuado para tareas generativas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de representaciones pobres para dominios o terminología ausente del vocabulario recortado (por ejemplo, jerga técnica o préstamos poco frecuentes).
- No hay benchmarks publicados que validen la afirmación de rendimiento similar al modelo original en gallego; conviene evaluar en el dominio concreto antes de usarlo en producción.
- La licencia MIT permite uso comercial sin restricciones significativas, pero el modelo base jhu-clsp/mmBERT-base tiene su propia licencia que conviene verificar.
- El modelo tiene pocas descargas (30) y ningún "like" en el momento de la consulta, lo que sugiere poca validación comunitaria.
- La longitud de contexto efectiva no está documentada en la model card; el sufijo "32768" del nombre sugiere 32.768 tokens, pero debe confirmarse antes de confiar en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-glg-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
