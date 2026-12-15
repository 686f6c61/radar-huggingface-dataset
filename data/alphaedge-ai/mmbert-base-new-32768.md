# alphaedge-ai/mmBERT-base-new-32768

## Resumen

mmBERT-base-new-32768 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada específicamente para el idioma newari mediante reducción de vocabulario. El modelo pasa de un vocabulario de 256.000 tokens a 32.768 tokens, lo que se traduce en una reducción del 87,20% en el tamaño del vocabulario y del 55,86% en el número de parámetros totales (de 306.939.648 a 135.497.472).

La reducción se realizó con el método de trimming documentado por Hugging Face, usando 89.471 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del newari. El resultado es un modelo de extracción de características y fill-mask con una huella de memoria notablemente menor, pensado para despliegues donde el multilingüismo amplio no es necesario y prima la eficiencia.

Es relevante ahora porque demuestra una vía práctica para adaptar encoders multilingües de gran vocabulario a lenguas de bajos recursos sin reentrenar desde cero, manteniendo un rendimiento esperado similar al original en el idioma objetivo con una fracción de los parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 (metadatos del Hub: 123.650.304) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos en el repo); no se detallan esquemas de cuantizacion adicionales |
| Idiomas soportados | newari (new); el resto de idiomas puede degradarse al haberse eliminado tokens |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingüe presentado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha reentrenado desde cero: la adaptación consiste en un recorte de vocabulario (trimming) que elimina los tokens poco frecuentes en newari y conserva 32.768 tokens.

El proceso de selección de tokens se apoyó en 89.471 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre datos de entrenamiento adicionales, número de tokens de preentrenamiento, ni sobre si hubo ajuste fino posterior, RLHF o DPO. Tampoco se detallan innovaciones técnicas propias más allá del propio método de trimming.

## Capacidades

- Extracción de características (feature-extraction) para representaciones vectoriales de texto.
- Relleno de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Procesamiento de texto en newari, idioma para el que se optimizó el vocabulario.
- Codificación de secuencias para tareas downstream de clasificación, NER o similitud semántica (uso típico de un encoder).
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara soporte de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe reducida: el autor advierte que puede no funcionar bien en otros idiomas.

## Casos de uso

- Búsqueda semántica en newari: usar las representaciones del encoder para indexar y recuperar documentos en newari con un modelo mucho más ligero que el original.
- Clasificación de textos en newari: ajustar una cabeza de clasificación sobre las representaciones del modelo para tareas como detección de temáticas o moderación.
- Relleno de máscaras para corrección o autocompletado: aprovechar el pipeline fill-mask en herramientas de asistencia de escritura en newari.
- Reconocimiento de entidades nombradas: emplear el encoder como base para NER en corpus de newari con recursos limitados.
- Despliegue en entornos con memoria restringida: al reducir los parámetros un 55,86%, el modelo cabe en infraestructura más modesta que el mmBERT-base original.
- Experimentación académica con lenguas de bajos recursos: servir de punto de partida para estudiar el impacto del trimming en el rendimiento por idioma.
- Servicio de embeddings para aplicaciones web: el tamaño reducido del repo (0,5 GB) facilita su carga en servicios de inferencia ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 135,5 millones de parámetros, la inferencia en precisión completa ronda los 0,5-0,6 GB de pesos, y en fp16 aproximadamente 0,3 GB, sin contar activaciones.
- GPU recomendadas: no se especifican; por tamaño, el modelo es apto para GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3060, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-new-32768 | 135.497.472 | 32.768 | no disponible | MIT | Trimmed para newari |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Modelo base multilingüe |
| Otros encoders multilingües (p. ej. familia XLM-R) | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en newari, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- El autor advierte explícitamente de que el modelo "puede no funcionar bien para otros idiomas".
- No hay benchmarks publicados que confirmen el rendimiento real frente al modelo original.
- Riesgo de alucinación no aplicable de forma directa (es un encoder, no un generador), pero sí riesgo de representaciones pobres en dominios fuera de los datos de mining.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base jhu-clsp/mmBERT-base, no indicada en la información disponible.
- El modelo tiene muy poca tracción en el Hub (2 descargas, 0 likes) y fue creado en 2026; no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-new-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
