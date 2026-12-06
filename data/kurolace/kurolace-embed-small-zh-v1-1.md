# kurolace/kurolace-embed-small-zh-v1.1

## Resumen

Kurolace Embed Small ZH v1.1 es un modelo de embeddings de frases en chino desarrollado por el autor independiente kurolace, publicado bajo licencia Apache-2.0. Se trata de un fine-tuning por destilación del modelo BAAI/bge-small-zh-v1.5, con 23,95 millones de parámetros y una dimensión de embedding de 512, orientado a recuperación semántica de baja latencia en dispositivos. Su propuesta central es ofrecer un rendimiento competitivo en dominios concretos (memoria conversacional, narrativa psicológica, recuperación de múltiples hechos en párrafos largos) con un coste computacional muy inferior al de modelos de embedding mucho mayores.

El modelo se distribuye en tres formatos: pesos PyTorch FP32 (91,4 MB), ONNX FP16 (45,3 MB) y ONNX INT8 cuantizado (22,9 MB). Según la model card, la versión INT8 alcanza una latencia de 1,85 ms por frase (p50) en CPU de 4 hilos, lo que lo sitúa como candidato para despliegue en móvil, embebidos y sistemas de memoria de asistentes conversacionales.

La versión 1.1 se diferencia de la v1 en el énfasis: mejora la recuperación en párrafos largos con múltiples hechos y la narrativa psicológica, a costa de un menor rendimiento en la tarea de detección de cambio de tema (gating). Está entrenado exclusivamente con datos académicos chinos públicos y su uso está pensado para pipelines RAG y sistemas de memoria de agentes en idioma chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 4 capas, dimensión de embedding 512 |
| Parametros totales | 23.953.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (ONNX), INT8 (ONNX cuantizado) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 4 capas con salida de embedding de 512 dimensiones, derivado de BAAI/bge-small-zh-v1.5 (licencia MIT). La arquitectura es la estándar de sentence-transformers para similitud semántica: se codifica el texto y se aplica normalización L2 sobre el vector resultante para usar similitud coseno.

El entrenamiento se realizó mediante destilación con dos profesores: Qwen/Qwen3-Reranker-4B y BAAI/bge-reranker-v2-m3 (ambos Apache-2.0). Según la model card, se usó una estrategia de destilación de listas en 4 buckets sobre datos de entrenamiento compuestos íntegramente por datasets académicos chinos públicos: NaturalConv, SoulChat, PsyQA, LCQMC y LCCC. No se documenta el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (en un modelo de embedding no serían de aplicación directa). La innovación principal declarada es la destilación de rerankers grandes hacia un encoder pequeño, con el objetivo de preservar capacidad de ordenación fina en un modelo de 22,9 MB.

## Capacidades

- Generación de embeddings de frases y párrafos en chino para similitud semántica y recuperación.
- Feature extraction para pipelines de sentence-transformers y transformers.
- Recuperación de múltiples hechos dentro de párrafos largos (destacado en la model card con el conjunto D7 de 1.500 entradas).
- Recuperación en narrativa psicológica y conversación de acompañamiento (PsyQA).
- Recuperación en diálogo coloquial (LCCC) y conversaciones largas (NaturalConv).
- Inferencia en CPU y en dispositivos (ONNX INT8, 22,9 MB).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo: es un modelo de representación, no generativo.
- Capacidad multilingüe: no disponible; solo chino.

## Casos de uso

- Memoria de asistentes conversacionales: almacenar y recuperar recuerdos de conversaciones previas en forma de embeddings de 512 dimensiones; el modelo está optimizado para párrafos con múltiples hechos, lo que encaja con memorias compuestas de varios datos.
- RAG en dispositivos móviles: indexar documentos y consultas localmente con el modelo INT8 de 22,9 MB, sin conexión y con latencia de milisegundos en CPU.
- Búsqueda semántica en aplicaciones de acompañamiento emocional en chino: el ajuste sobre PsyQA y SoulChat lo hace adecuado para recuperar respuestas empáticas o material de apoyo en conversaciones de bienestar.
- Deduplicación y agrupación de textos: calcular similitud coseno entre frases para agrupar mensajes, reseñas o entradas de un corpus chino.
- Filtrado previo (coarse ranking) en pipelines de recuperación de dos etapas: usar el modelo como primera fase barata y un reranker mayor como segunda fase, aprovechando su bajo coste.
- Clasificación y clustering de conversaciones: generar embeddings para alimentar clasificadores ligeros o algoritmos de clustering sobre diálogos de atención al cliente.
- Detección de cambio de tema en diálogos: aunque la v1.1 está menos especializada que la v1 en esta tarea (TPR@FPR5% de 20,17% frente a 27,00%), sigue siendo utilizable como señal complementaria.

## Benchmarks y rendimiento

Datos publicados en la model card (CPU de 4 hilos, ONNX):

| Modelo | PsyQA 1500 | LCCC 1074 | NaturalConv 514 | D6 128x368 | D7 1500 | D5 TPR@FPR5% | Latencia p50 |
|---|---|---|---|---|---|---|---|
| bge-small-zh-v1.5 (22,9M) | 54,60% | 18,44% | 20,82% | 59,38% | 56,11% | 8,17% | 3,38 ms |
| Qwen3-Embedding-0.6B (~1,14G FP16) | 58,20% | 17,97% | 21,79% | 78,91% | 56,94% | 12,67% | 66,2 ms (INT8, 585M) |
| kurolace-embed-small-zh-v1 (22,9M) | 52,47% | 20,76% | 26,46% | 53,91% | 49,72% | 27,00% | 1,99 ms |
| kurolace-embed-small-zh-v1.1 (22,9M) | 63,20% | 22,91% | 27,63% | 60,16% | 66,39% | 20,17% | 1,85 ms |

Estos resultados proceden del autor y no han sido verificados de forma independiente. La model card indica que los informes completos y los JSON originales están en el repositorio de GitHub del autor, en el directorio `benchmarks/`.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en FP32; menos de 500 MB en FP16 y menos de 250 MB en INT8 (estimación a partir del tamaño de los pesos, no publicada por el autor).
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo y en CPU: el formato INT8 de 22,9 MB está pensado para móvil y embebidos.
- Opciones de despliegue: sentence-transformers, transformers, ONNX Runtime, text-embeddings-inference; llama.cpp y Ollama no aplican a un modelo de embedding BERT de este tipo.
- Latencia: 1,85 ms p50 por frase en CPU de 4 hilos con ONNX INT8, según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| kurolace-embed-small-zh-v1.1 | 23,9M | 512 | no disponible | Apache-2.0 | Embedding chino ligero, destilado de rerankers |
| BAAI/bge-small-zh-v1.5 | 23,9M | 512 | no disponible | MIT | Embedding chino generalista (modelo base) |
| Qwen3-Embedding-0.6B | ~600M | no disponible | no disponible | Apache-2.0 | Embedding multilingüe de mayor tamaño |
| kurolace-embed-small-zh-v1 | 23,9M | 512 | no disponible | Apache-2.0 | Variante orientada a detección de cambio de tema |

La comparativa de rendimiento entre estos modelos aparece en la tabla de benchmarks; los datos son del autor y no verificados de forma independiente.

## Limitaciones y advertencias

- Solo soporta chino; no está entrenado para otros idiomas.
- Es un modelo de embedding, no generativo: no produce texto, no hace tool calling ni razonamiento.
- Los benchmarks son del propio autor y no han sido replicados por terceros; deben tomarse con cautela.
- La tarea de detección de cambio de tema (gating) es peor que en la v1 (20,17% frente a 27,00% en TPR@FPR5%); si ese es el caso de uso principal, la v1 es preferible.
- Entrenado con datasets académicos chinos públicos; puede heredar sesgos de esos corpus (PsyQA, SoulChat, LCCC, etc.).
- Riesgo de alucinación no aplica directamente al ser un modelo de representación, pero sí puede producir similitudes engañosas en dominios alejados de los datos de entrenamiento.
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo con párrafos muy largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es MIT y los profesores de destilación son Apache-2.0; conviene revisar las atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1.1
- Repositorio de benchmarks y guía de despliegue: https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Profesor de destilación 1: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilación 2: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Variante v1: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Variante base: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Reranker companion: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
