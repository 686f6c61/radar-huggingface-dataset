# allen-li1231/treehop-rag

## Resumen

TreeHop-rag es un modelo ligero de reescritura de consultas a nivel de embedding, desarrollado por allen-li1231, diseñado para mejorar la recuperación multi-hop en sistemas de generación aumentada por recuperación (RAG). A diferencia de los reescritores de consultas basados en LLM, que requieren múltiples llamadas iterativas a un modelo generativo, TreeHop opera directamente sobre los embeddings de la consulta, eliminando la necesidad de generación de texto intermedia y reduciendo drásticamente la latencia del proceso de recuperación.

El modelo se construye sobre BAAI/bge-m3 como modelo base y cuenta con 176,3 millones de parámetros, lo que lo sitúa en un orden de magnitud inferior a los reescritores basados en LLM de miles de millones de parámetros. Implementa un flujo de trabajo "Retrieve-Embed-Retrieve" con actualizaciones dinámicas de embeddings de consulta y estrategias de poda, lo que permite manejar preguntas complejas que requieren múltiples saltos de recuperación sin sacrificar precisión.

Su relevancia actual radica en que ofrece una alternativa eficiente en coste y latencia para pipelines RAG industriales, con reducciones de latencia del 92,8% al 97,8% frente a enfoques iterativos basados en LLM, manteniendo un recall competitivo en benchmarks como HotpotQA, 2WikiMultihop, MuSiQue y MultiHop-RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embedding basado en transformer (fine-tuning de BAAI/bge-m3) para reescritura de consultas a nivel de embedding |
| Parametros totales | 176.300.032 (0,18B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TreeHop se construye sobre BAAI/bge-m3, un modelo de embedding multilingüe, y se entrena mediante fine-tuning para la tarea específica de reescritura de consultas multi-hop. La innovación principal reside en sustituir la reescritura iterativa basada en LLM por una actualización dinámica del embedding de la consulta en el espacio vectorial, combinada con estrategias de poda (redundant pruning y layer-wise top pruning) que controlan el número de pasajes recuperados en cada salto.

El entrenamiento utiliza bases de datos de embeddings precalculadas con BGE-m3 sobre los conjuntos de datos HotpotQA, 2WikiMultihop, MuSiQue y MultiHop-RAG. La versión de diciembre de 2026 incorpora un objetivo adicional de matching de embeddings respecto a la revisión anterior (`a649826`), lo que según la model card mejora el recall y el chain recall en los cuatro benchmarks mientras reduce el número de pasajes recuperados. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de los conjuntos de evaluación mencionados.

## Capacidades

- Recuperación multi-hop: actualiza dinámicamente el embedding de la consulta a través de múltiples saltos de recuperación sin generar texto intermedio.
- Reescritura de consultas a nivel de embedding: transforma la representación vectorial de la consulta para mejorar la recuperación en cada salto.
- Poda de resultados: aplica criterios de parada basados en redundancia y poda por capas para controlar el número de pasajes recuperados.
- Integración en pipelines RAG: sustituye módulos de reescritura basados en LLM en sistemas de recuperación aumentada.
- Multilingüismo: heredado potencialmente del modelo base BGE-m3, aunque no se detalla en la información disponible.
- No es un modelo generativo: no produce texto, razonamiento explícito ni código; su función es exclusivamente de recuperación y reescritura de consultas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Sistemas de preguntas y respuestas multi-hop: el modelo permite recuperar cadenas de pasajes relacionados con preguntas que requieren varios saltos de inferencia, como las de HotpotQA o MuSiQue, reduciendo la latencia frente a reescritores LLM.
- Atención al cliente con base de conocimiento fragmentada: en escenarios donde la respuesta requiere combinar información de varios documentos, TreeHop recupera los pasajes relevantes en dos saltos con un número controlado de resultados (k ≈ 8-9), lo que facilita la construcción de respuestas completas.
- Búsqueda empresarial sobre documentación interna: integrado en un pipeline RAG, permite que consultas complejas sobre políticas, procedimientos o contratos recuperen todos los documentos de soporte necesarios sin llamadas iterativas a un LLM.
- Investigación académica asistida: para consultas que requieren relacionar conceptos de múltiples artículos, el modelo recupera las referencias encadenadas con alta tasa de recall (0,776 en HotpotQA y 0,817 en 2WikiMultihop).
- Verificación de hechos y fact-checking: la recuperación multi-hop permite localizar las fuentes que sustentan una afirmación compuesta, con criterios de poda que evitan la sobrecarga de pasajes irrelevantes.
- Pipelines RAG de baja latencia en producción: al eliminar las llamadas iterativas a LLM, el modelo es adecuado para aplicaciones donde el tiempo de respuesta es crítico, con reducciones de latencia de hasta el 97,8%.
- Construcción de grafos de conocimiento: la recuperación encadenada de pasajes puede alimentar la extracción de relaciones entre entidades para la construcción de grafos.

## Benchmarks y rendimiento

Resultados de la model card (dos saltos, top 5 por salto, umbral 0, tau 2, con ambos criterios de parada), sobre conjuntos de desarrollo bajo el protocolo de evaluación de TreeHop:

| Dataset | Preguntas | TreeHop + BGE-m3 (recall / chain recall / k) | TreeHop + Qwen3-Embedding-0.6B (recall / chain recall / k) |
|---|---|---|---|
| HotpotQA (distractor) | 5.918 | 0,776 / 0,607 / 8,78 | 0,779 / 0,595 / 8,60 |
| 2WikiMultihop | 9.536 | 0,817 / 0,627 / 9,13 | 0,892 / 0,746 / 9,27 |
| MuSiQue | 2.417 | 0,502 / 0,229 / 8,53 | 0,547 / 0,260 / 8,13 |
| MultiHop-RAG | 816 | 0,634 / 0,254 / 8,01 | 0,648 / 0,237 / 7,26 |

La model card indica que la versión de diciembre de 2026 mejora el recall y el chain recall respecto a la revisión anterior (`a649826`) en los cuatro benchmarks, con menos pasajes recuperados. Los valores de la revisión anterior fueron: 0,755 / 0,570 (HotpotQA), 0,782 / 0,589 (2WikiMultihop), 0,477 / 0,201 (MuSiQue) y 0,590 / 0,215 (MultiHop-RAG).

## Requisitos de hardware

- VRAM estimada: no se especifica un requisito de VRAM concreto; el modelo tiene 176,3 millones de parámetros, por lo que en precisión completa ocuparía aproximadamente 0,7 GB en pesos.
- RAM del sistema: la model card indica un mínimo de 32 GB de RAM (Nvidia GPU o Apple Metal) para el uso del framework; 16 GB para reproducción y 64 GB para entrenamiento.
- GPU recomendadas: no se detallan modelos concretos; se menciona compatibilidad con Nvidia GPU y Apple Metal.
- Cabe en GPU de consumo: por el tamaño del modelo (0,18B), es probable que quepa en GPUs de consumo, aunque la información disponible no lo confirma explícitamente.
- Opciones de despliegue: la librería propia `treehop-rag`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card reporta reducciones de latencia del 92,8% al 97,8% frente a reescritores iterativos basados en LLM, sin cifras absolutas de latencia o throughput.
- Espacio en disco: 50 GB de espacio libre recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TreeHop-rag (BGE-m3) | 0,18B | No disponible | Reescritura de consultas a nivel de embedding | MIT | Hugging Face |
| TreeHop-rag (Qwen3-Embedding-0.6B) | ~0,6B | No disponible | Reescritura de consultas a nivel de embedding | MIT (según repo) | Hugging Face |
| Reescritores iterativos basados en LLM | Miles de millones | Variable | Reescritura de consultas mediante generación de texto | Variable | Variable |

La comparación con reescritores LLM genéricos no dispone de cifras concretas de rendimiento en la información proporcionada; la model card solo indica que TreeHop mantiene estado del arte con menor latencia y menor número de parámetros.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir respuestas, razonamiento explícito ni código; su uso está restringido a recuperación y reescritura de consultas.
- El rendimiento en MuSiQue es notablemente inferior al de otros benchmarks (recall 0,502, chain recall 0,229), lo que sugiere dificultades con preguntas de múltiples saltos especialmente complejas.
- Los resultados se han evaluado bajo el protocolo de TreeHop, que excluye preguntas de comparación en HotpotQA y 2WikiMultihop, y consultas de comparación, temporales y nulas en MultiHop-RAG; el rendimiento en esos subconjuntos no se reporta.
- No se documentan sesgos conocidos, riesgos de alucinación (no genera texto) ni limitaciones idiomáticas específicas más allá de las heredadas del modelo base.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base BGE-m3.
- Requiere bases de datos de embeddings precalculadas con BGE-m3, lo que añade dependencia de infraestructura y espacio en disco (50 GB recomendados).
- La información sobre cuantización, longitud de contexto e idiomas soportados no está disponible en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allen-li1231/treehop-rag
- Modelo TreeHop con Qwen3-Embedding-0.6B: https://huggingface.co/allen-li1231/treehop-rag-qwen3
- Paper TreeHop (arXiv:2504.20114): https://arxiv.org/abs/2504.20114
- Paper BGE-m3 (arXiv:2402.03216): https://arxiv.org/abs/2402.03216
- Paper adicional referenciado (arXiv:2401.15391): https://arxiv.org/abs/2401.15391
- Modelo base BGE-m3: https://huggingface.co/BAAI/bge-m3
- Datos de entrenamiento y evaluación (Google Drive): https://drive.google.com/drive/folders/1xW6uTl1WfqpcAdSVymf3EVjyAnjE9Lbh
