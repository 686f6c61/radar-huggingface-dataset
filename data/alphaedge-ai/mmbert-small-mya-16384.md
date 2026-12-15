# alphaedge-ai/mmBERT-small-mya-16384

## Resumen

mmBERT-small-mya-16384 es una versión podada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, optimizada específicamente para el idioma birmano (código ISO `my`) mediante la reducción del vocabulario. El modelo lo publica la organización alphaedge-ai y deriva del trabajo original de JHU CLSP sobre mmBERT, un encoder moderno multilingüe presentado en el artículo arXiv:2509.06888.

La poda reduce el vocabulario de 256.000 a 16.384 tokens (un 93,60% menos) y el número de parámetros de 140.493.696 a 48.481.152 (un 65,49% menos), lo que se traduce en una huella de memoria mucho menor (el repositorio ocupa 0,2 GB). El modelo conserva la arquitectura ModernBERT del original y se distribuye con licencia MIT, lo que facilita su uso comercial.

Es relevante porque demuestra una técnica práctica de especialización de encoders multilingües: en lugar de reentrenar desde cero, se recorta el vocabulario a los tokens relevantes para un idioma concreto, manteniendo el rendimiento esperado en ese idioma a cambio de sacrificar cobertura en el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 16384 corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (`my`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | fill-mask / feature-extraction |
| Vocabulario | 16.384 tokens |
| Modelo base | jhu-clsp/mmBERT-small |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del original jhu-clsp/mmBERT-small, un encoder transformer multilingüe con atención modernizada (RoPE, atención con ventana deslizante y alternancia de capas globales/locales según la familia ModernBERT). No se ha reentrenado desde cero: la adaptación consiste en la técnica de *trimming* descrita por Hugging Face, que elimina del vocabulario los tokens poco frecuentes en birmano y reindexa las matrices de embeddings y de salida.

El proceso de selección de tokens se realizó minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del idioma birmano. El resultado es un modelo con 16.384 tokens de vocabulario, un 93,60% menos que los 256.000 del original. No se dispone de información sobre si hubo ajuste fino posterior a la poda, ni sobre el número de tokens de entrenamiento del modelo base.

## Capacidades

- Extracción de características (embeddings) para texto en birmano, gracias a la cabecera de encoder.
- Relleno de máscaras (fill-mask) en birmano.
- Codificación de texto para tareas de recuperación, clasificación y clustering semántico.
- Modelo encoder sin generación autoregresiva: no produce texto libre.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del birmano será degradado.

## Casos de uso

- Búsqueda semántica en birmano: el modelo genera embeddings para indexar y recuperar documentos en birmano con una huella de memoria reducida (0,2 GB), adecuado para despliegues con recursos limitados.
- Clasificación de textos birmanos: usar la salida del encoder como entrada para un clasificador ligero (sentimiento, categorización de noticias, moderación) con fine-tuning mínimo.
- Relleno de máscaras en herramientas de asistencia de escritura en birmano: la cabecera fill-mask permite sugerir tokens en contextos incompletos.
- Deduplicación y clustering de corpus birmanos: calcular embeddings para agrupar documentos similares en pipelines de curación de datos.
- Sistemas de recuperación aumentada (RAG) para birmano: como encoder de consultas y documentos en un pipeline RAG con un modelo generativo aparte.
- Filtrado de contenido en plataformas birmanas: clasificación rápida de textos con un modelo de 48M de parámetros que cabe en CPU o GPU de gama baja.
- Análisis de similitud y detección de duplicados en datasets de fineweb-2 en birmano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (48M de parámetros, ~0,2 GB de pesos); menos de 0,5 GB en fp16.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y al ser un encoder estándar de la librería transformers, es compatible con servidores de inferencia basados en transformers como TGI; no se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por el tamaño reducido se espera baja latencia en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mya-16384 | 48.481.152 | 16.384 | birmano | MIT | Versión podada del mmBERT-small |
| jhu-clsp/mmBERT-small | 140.493.696 | 256.000 | multilingüe | no disponible en la informacion | Modelo base original |
| Otros encoders birmanos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas: el rendimiento fuera del birmano será degradado y no debe usarse como encoder multilingüe general.
- Riesgo de alucinación no aplica directamente (es un encoder, no un generador), pero sí puede producir representaciones pobres para texto fuera de dominio.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del corpus fineweb-2 y del mmBERT original.
- Restricciones de licencia: MIT permite uso comercial con atribución; no obstante, conviene revisar la licencia del modelo base jhu-clsp/mmBERT-small (no disponible en la información proporcionada).
- El sufijo 16384 del nombre indica el tamaño de vocabulario, no la longitud de contexto; no confundir con ventanas de 16K tokens.
- No hay benchmarks publicados que confirmen que el rendimiento en birmano se mantiene respecto al original; la model card lo describe como expectativa ("should perform similarly").
- El modelo tiene un número muy bajo de descargas (28) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mya-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Artículo mmBERT: https://arxiv.org/abs/2509.06888
