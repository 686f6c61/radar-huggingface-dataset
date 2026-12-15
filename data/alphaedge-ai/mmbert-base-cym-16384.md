# alphaedge-ai/mmBERT-base-cym-16384

## Resumen

mmBERT-base-cym-16384 es una versión recortada (trimming) del encoder multilingüe jhu-clsp/mmBERT-base, especializada en galés (cym) mediante la reducción de su vocabulario de 256.000 a 16.384 tokens. El modelo lo publica alphaedge-ai y conserva la arquitectura ModernBERT del modelo original, pero elimina los tokens poco frecuentes en galés, lo que reduce el tamaño del modelo un 59,96% (de 306.939.648 a 122.914.560 parámetros) y el vocabulario un 93,60%.

El resultado es un encoder de extracción de características y fill-mask con una huella de memoria mucho menor, pensado para tareas de comprensión del lenguaje en galés donde el coste de despliegue importa. Es relevante porque demuestra una técnica práctica de compresión de vocabulario para lenguas de bajos recursos: mantiene el rendimiento esperado en el idioma objetivo a cambio de perder cobertura en otras lenguas. El repositorio ocupa 0,5 GB y se distribuye en formato safetensors bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | galés (cy) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder multilingüe presentado en el paper mmBERT (arXiv:2509.06888) con entrenamiento mediante "annealed language learning". Sobre ese modelo se aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en galés y se recorta el vocabulario de 256.000 a 16.384 entradas, eliminando los tokens poco usados en ese idioma.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste como RLHF o DPO. El modelo se distribuye con el pipeline fill-mask y como feature-extraction, lo que indica su uso como encoder de representaciones y para tareas de relleno de máscaras.

## Capacidades

- Generación de representaciones vectoriales (feature extraction) para texto en galés.
- Relleno de máscaras (fill-mask) para tareas de predicción de tokens.
- Comprensión del lenguaje en galés: clasificación de texto, NER, similitud semántica y otras tareas downstream basadas en embeddings.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo de instrucciones).
- No soporta razonamiento multi-paso ni modo de agentes.
- Capacidades multilingües limitadas: el recorte de vocabulario degrada el rendimiento en idiomas distintos del galés.
- No dispone de visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de documentos en galés: usar los embeddings del modelo como entrada para un clasificador ligero (regresión logística o MLP) en tareas como detección de spam, categorización temática o moderación de contenido, aprovechando su huella reducida de 122,9 M de parámetros.
- Búsqueda semántica en corpus galeses: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con un coste de almacenamiento muy inferior al del modelo original de 306,9 M de parámetros.
- Extracción de entidades nombradas (NER): ajustar el modelo con una cabeza de clasificación de tokens sobre textos en galés para identificar personas, lugares y organizaciones en documentos administrativos o periodísticos.
- Relleno de máscaras para corrección o autocompletado: emplear el pipeline fill-mask para sugerir tokens en textos galeses incompletos, útil en herramientas de edición o validación lingüística.
- Análisis de similitud y agrupamiento: calcular similitud coseno entre frases galesas para deduplicación de corpus, clustering de noticias o detección de paráfrasis.
- Despliegue en entornos con recursos limitados: al reducir el tamaño un 59,96% respecto al modelo base, es adecuado para servir en CPU o GPU de gama baja en aplicaciones de procesamiento de lenguaje en galés con presupuesto de memoria restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión de 32 bits para los pesos (122,9 M de parámetros); menos de 0,25 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (librería indicada en la model card), y por su arquitectura ModernBERT es compatible con librerías de inferencia que soporten ese tipo de encoder; no se especifican opciones adicionales en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-cym-16384 | 122.914.560 | 16.384 | galés | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible | Hugging Face |
| Modelos encoder específicos de galés | no disponible | no disponible | galés | no disponible | no disponible |

El modelo comparativo principal es su base jhu-clsp/mmBERT-base: mismo origen arquitectónico, pero con vocabulario completo y mayor tamaño. No se dispone de datos de benchmarks para comparar rendimiento numérico entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en galés, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Es un encoder (fill-mask / feature-extraction), no un modelo generativo de instrucciones; no debe esperarse generación de texto libre ni seguimiento de instrucciones.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones de máscara incorrectas en contextos ambiguos.
- No se han publicado resultados de benchmarks que validen el rendimiento tras el trimming.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no figura en la información disponible.
- La información sobre longitud de contexto y cuantizaciones no está disponible; debe consultarse la model card del modelo base para esos detalles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-cym-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
