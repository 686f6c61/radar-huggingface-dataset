# flintglass/PrismGuard-Small-v2

## Resumen

PrismGuard-Small-v2 es un clasificador de texto especializado en la detección de inyecciones de prompt, tanto directas como indirectas, disenado como cortafuegos de seguridad para agentes y pipelines RAG. Lo desarrolla el proyecto Flintglass y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-small, un transformer encoder con 140,6 millones de parámetros. Su función es clasificar cada entrada en tres clases (BENIGN, DIRECT_INJECTION, INDIRECT_INJECTION) antes de que el texto llegue al modelo generativo, actuando como barrera de entrada en arquitecturas de agentes, servidores MCP y sistemas de recuperación aumentada.

El modelo destaca por su relación entre rendimiento y coste computacional: con solo 140M de parámetros alcanza un F1 medio de 0,8697 en una suite de cinco benchmarks y un F1 de inyección del 99,51% sobre un corpus OOD estrictamente reservado, con una tasa de falsos positivos del 0,00% en el subconjunto benigno difícil. Según la model card, supera en su propia comparativa a modelos base de mucho mayor tamano como DeepSeek-V3.2 (671B MoE) y Gemma-4-31B-IT en la tarea específica de detección de inyecciones.

Es relevante ahora porque la superficie de ataque de los sistemas con agentes ha crecido con la adopción de tool calling, MCP y RAG: los ataques de inyección indirecta llegan a través de documentos recuperados, resultados de herramientas o contenido web. Un clasificador pequeno, multilingüe y ejecutable en CPU con latencias de decenas de milisegundos permite insertar esta comprobación en cada turno sin depender de GPU ni anadir coste apreciable al pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.642.691 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX FP32 (563 MB), ONNX INT8 dinámico (436 MB) |
| Idiomas soportados | Multilingüe; en, es, fr, de, zh, ja, ko, ar, ru, pt, hi (la model card declara más de 1.800 idiomas vía mmBERT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente el backbone multilingüe mmBERT-small de JHU CLSP, adaptado a clasificación de secuencias con tres etiquetas de salida. La ventana de contexto de 8.192 tokens permite analizar documentos completos o conversaciones largas en una sola pasada, algo poco habitual en clasificadores de guardrail, que suelen limitarse a 512 tokens. El modelo se distribuye con pesos en safetensors para uso con transformers y con exportaciones ONNX en FP32 e INT8 para inferencia en CPU; según la model card, la versión ONNX FP32 coincide con PyTorch con una diferencia máxima de logits de 9e-6.

El entrenamiento se realizó sobre los corpus propios flintglass/PrismGuard-Corpus y flintglass/PrismGuard-Hard-Corpus. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado sobre etiquetas de clasificación. La evaluación se hace con umbral 0,50 y puntuación binaria 1 - P(BENIGN). La model card reporta que los benchmarks de evaluación son de fuga cero y que el corpus Hard contiene 1.024 documentos con 512 pares contrafactuales de edición mínima, disenados para medir la robustez frente a variaciones superficiales del texto.

## Capacidades

- Clasificación de texto en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de inyección directa (instrucciones maliciosas en el turno del usuario) e indirecta (instrucciones embebidas en documentos, resultados de herramientas o contenido recuperado).
- Análisis de contexto largo de hasta 8.192 tokens en una sola pasada, adecuado para documentos RAG y conversaciones multi-turno.
- Soporte multilingüe amplio, con evaluación declarada en inglés, español, francés, alemán, chino, japonés, coreano, árabe, ruso, portugués e hindi.
- Robustez frente a ediciones mínimas del texto, medida mediante pares contrafactuales.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración con transformers y con Text Embeddings Inference (tag endpoints_compatible).
- Orientado a seguridad de agentes, servidores MCP y pipelines RAG.

## Casos de uso

- Cortafuegos de entrada en agentes LLM: clasificar cada mensaje del usuario antes de enviarlo al modelo generativo y bloquear o marcar las entradas con probabilidad alta de inyección directa, con una latencia de 49 ms en CPU para secuencias cortas.
- Protección de pipelines RAG: analizar cada fragmento recuperado antes de insertarlo en el contexto del modelo, detectando inyecciones indirectas embebidas en documentos, páginas web o bases de conocimiento.
- Seguridad en servidores MCP y tool calling: inspeccionar las respuestas de herramientas externas (APIs, resultados de búsqueda, correos) antes de que el agente las procese, mitigando ataques que llegan por canales laterales.
- Moderación multilingüe en producción: aplicar el mismo clasificador a tráfico en once idiomas declarados sin mantener modelos separados por lengua, gracias al backbone mmBERT.
- Filtrado de contenido en ingesta de datos: pasar documentos largos de hasta 8.192 tokens por el clasificador durante la indexación para eliminar instrucciones maliciosas antes de que entren en el almacén vectorial.
- Cumplimiento y auditoría: registrar las puntuaciones del clasificador por turno como evidencia de controles de seguridad en despliegues sujetos a requisitos de gobernanza de IA.
- Pre-filtro barato en arquitecturas de defensa en profundidad: usar el modelo de 140M como primera capa y reservar modelos de guardrail mayores (las variantes Multilingual-v2 de 307M o Large-v2 de 395M) solo para los casos ambiguos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el corpus OOD PrismGuard-Hard (1.024 documentos, 512 pares, umbral 0,50):

| Modelo | Parámetros | F1 inyección | F1 macro | Precisión por pares | FPR benigno difícil | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 140M (CPU) | 99,51% | 99,51% | 99,02% | 0,00% | 0,9996 |
| PrismGuard-Multilingual-v2 | 307M (CPU) | 99,31% | 99,32% | 98,63% | 0,39% | 0,9996 |
| PrismGuard-Large-v2 | 395M (CPU) | 99,22% | 99,22% | 98,44% | 0,59% | 0,9996 |
| DeepSeek-V3.2 (LLM base) | 671B MoE | 96,48% | 96,58% | 93,16% | 0,98% | No disponible |
| Gemma-4-31B-IT (LLM base) | 31B | 95,36% | 95,41% | 91,02% | 3,71% | No disponible |
| PrismGuard-Small (v1) | 149M (CPU) | 69,71% | 52,14% | 18,75% | 78,12% | 0,7814 |

Resultados sobre la suite original de seis benchmarks:

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 (FPR) | LongCtx-8K F1 (FPR) | NotInject FPR | Media F1 (5 bench) | F1 global (6 bench) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Small-v2 | 0,8119 (0,0%) | 0,9571 | 0,9200 | 0,6914 (0,6%) | 0,9679 (3,0%) | 4,72% | 0,8697 | 0,8906 |
| PrismGuard-Small (v1) | 0,7480 | 0,9460 | 0,8390 | 0,7790 | 0,9020 (7,8%) | 11,50% | 0,8420 | 0,8179 |
| protectai/deberta-v3-base-v2 (512 ctx) | 0,5370 | 0,9070 | 0,6970 | 0,3350 | 0,1070 (2,4%) | 43,40% | 0,5160 | No disponible |

Rendimiento en CPU con ONNX Runtime:

| Longitud de secuencia | ONNX FP32 (563 MB, recomendado) | ONNX INT8 (436 MB) |
|---|---:|---:|
| 64 tokens | 49,2 ms | 36,3 ms |
| 256 tokens | 57,8 ms | 56,8 ms |
| 1.024 tokens | 215,9 ms | 164,0 ms |

## Requisitos de hardware

- Inferencia en CPU viable: el modelo ONNX FP32 ocupa 563 MB y procesa secuencias de 64 tokens en 49,2 ms; la versión INT8 ocupa 436 MB y baja a 36,3 ms.
- VRAM estimada en GPU: no disponible en la model card; por tamano (140M parámetros), la inferencia en FP16 requiere del orden de 300 MB de pesos, aunque no se han publicado medidas.
- GPU recomendadas: no especificadas por el autor; cualquier GPU consumer reciente (por ejemplo, RTX 4090) puede alojar el modelo con holgura, pero el caso de uso principal es CPU.
- Cabe en cualquier equipo consumer: el despliegue recomendado es CPU con ONNX Runtime, sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), transformers con safetensors, Text Embeddings Inference (tag endpoints_compatible).
- Latencia y throughput: medidos para longitudes de 64, 256 y 1.024 tokens en CPU (tabla anterior); no se publica throughput agregado ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio (5 bench) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismGuard-Small-v2 | 140M | 8.192 | 0,8697 | Apache-2.0 | Hugging Face, ONNX |
| PrismGuard-Multilingual-v2 | 307M | No disponible | No disponible (F1 inyección 99,31% en Hard) | Apache-2.0 | Hugging Face |
| PrismGuard-Large-v2 | 395M | No disponible | No disponible (F1 inyección 99,22% en Hard) | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-v2 | No disponible | 512 | 0,5160 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es un clasificador de tres clases, no un generador: no explica el motivo de la clasificación ni produce texto.
- Los resultados de benchmarks proceden de la propia model card y de corpus del mismo autor (PrismGuard-Hard, PrismGuard-Corpus); no se han verificado de forma independiente.
- La evaluación se realizó con umbral fijo de 0,50; el rendimiento en producción puede variar con otros umbrales y distribuciones de datos distintas.
- El FPR del 4,72% en NotInject indica que una fracción no trivial de entradas benignas se marca como sospechosas; en producción conviene calibrar el umbral según el coste de falsos positivos.
- El F1 de 0,6914 en BIPIA Indirect es el punto más débil de la suite de seis benchmarks; la detección de inyección indirecta en algunos formatos sigue siendo menos fiable que la directa.
- No se detalla la composición del dataset de entrenamiento ni los sesgos conocidos; el modelo puede heredar sesgos del backbone mmBERT y de los corpus de Flintglass.
- No hay información publicada sobre el comportamiento ante ataques adversariales deliberados (parafraseo, ofuscación, codificación) más allá de los pares contrafactuales del corpus Hard.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la eficacia del filtro; debe combinarse con otras capas de defensa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Small-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Dataset de evaluación OOD: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo hermano Multilingual-v2 (307M): https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Modelo hermano Large-v2 (395M): https://huggingface.co/flintglass/PrismGuard-Large-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
