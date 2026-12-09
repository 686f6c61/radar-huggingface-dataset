# kurolace/kurolace-reranker-tiny-zh-v1

## Resumen

Kurolace Reranker Tiny ZH v1 es un modelo de reranking (cross-encoder) en chino, desarrollado por kurolace, disenado especificamente para despliegue en dispositivos moviles y sistemas de memoria de companero con recursos muy limitados. Se construye sobre el backbone BAAI/bge-small-zh-v1.5 y consta de tan solo 23,95 millones de parametros, lo que lo convierte en uno de los rerankers mas pequenos disponibles para la tarea de text-ranking en chino.

El modelo aborda dos problemas concretos: la trampa de alta coincidencia lexica con significado opuesto (pares con muchas palabras en comun pero semantica contradictoria) y el reordenamiento de contextos largos en conversaciones multi-turno. Para ello combina un cross-encoder de 4 capas con destilacion de dos profesores de mayor tamano (Qwen3-Reranker-4B y bge-reranker-v2-m3) sobre datos exclusivamente publicos.

Su relevancia actual radica en el nicho de la IA en dispositivo (on-device AI): ofrece pesos en ONNX INT8 de solo 23,2 MB, con latencias de 34,9 ms para reordenar 15 fragmentos en CPU de 4 hilos, y una estrategia de omision condicionada por margen (Margin-Gated Skip) que evita entre el 41,1% y el 48,0% de las peticiones de reranking en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (4 capas), derivado de BAAI/bge-small-zh-v1.5 |
| Parametros totales | 23.954.433 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (max_length usado en inferencia; no se especifica el maximo de entrenamiento) |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (ONNX), INT8 (ONNX) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp16 e int8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 4 capas construido sobre el backbone de BAAI/bge-small-zh-v1.5, con una cabeza de clasificacion de secuencias que produce un logit de relevancia por par (consulta, documento). La arquitectura shallow (4 capas) es intencionada: reduce el coste computacional para permitir inferencia en CPU movil, a costa de capacidad de representacion frente a cross-encoders mas profundos.

El entrenamiento combina destilacion de dos profesores (Qwen/Qwen3-Reranker-4B y BAAI/bge-reranker-v2-m3) sobre 29.684 slates publicos de 4 vias, con un 12% de senuelos adversariales de emojis y frases gancho para desensibilizar el modelo frente a coincidencias superficiales. Ademas, se anaden 32.000 pares de contraste lexico duro de LCQMC sin fuga de datos (zero-leakage). No se menciona el uso de RLHF o DPO. La innovacion operativa destacable es el esquema Margin-Gated Skip, que decide dinamicamente si invocar el reranker segun la separacion de puntuaciones de la etapa de recuperacion previa.

## Capacidades

- Reranking de pares consulta-documento en chino mediante cross-encoder.
- Discriminacion de trampas de alta coincidencia lexica con semantica opuesta (evaluado en el conjunto HardTrap de LCQMC).
- Reordenamiento de contextos largos de conversacion multi-turno para sistemas de memoria.
- Ejecucion en dispositivo: ONNX INT8 de 23,2 MB apto para Android y CPU movil.
- Inferencia por lotes (micro_batch=4) con latencias de decenas de milisegundos.
- Integracion con pipelines RAG como etapa de reordenamiento (Stage-2) tras un retriever denso.
- Compatibilidad con text-embeddings-inference y endpoints (segun tags).
- No soporta tool calling, function calling, agentes, vision ni audio (no documentado).

## Casos de uso

- Reordenamiento en RAG movil: actuar como segunda etapa tras un retriever denso en aplicaciones Android, usando el ONNX INT8 de 23,2 MB para reordenar los 15 mejores fragmentos en 34,9 ms en CPU de 4 hilos.
- Memoria de companero conversacional: reordenar recuerdos de un asistente personal en dispositivos con recursos limitados, aprovechando el filtro Margin-Gated Skip para evitar el 41,1%-48,0% de las peticiones de reranking.
- Filtrado de trampas lexicas en busqueda: descartar documentos con alta coincidencia de palabras pero significado opuesto, gracias al entrenamiento con pares de contraste duro de LCQMC.
- Reordenamiento de historial en dialogos multi-turno: mejorar la recuperacion de turnos relevantes en conversaciones largas, con ganancias documentadas en NaturalConv y LCCC.
- Despliegue en el borde sin GPU: servir el modelo en navegador o movil mediante ONNX Runtime, sin necesidad de acelerador dedicado.
- Pre-filtrado en pipelines de atencion al cliente en chino: reducir el coste de reranking en produccion aplicando el modelo solo cuando la etapa previa no separa claramente las puntuaciones.
- Complemento de retrievers densos: combinarse con los modelos de embedding de kurolace (kurolace-embed-base-zh-v1, kurolace-embed-small-zh-v1/v1.1) para mejorar la precision de recuperacion en sistemas de memoria.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LCQMC HardTrap (981 pares) | ROC-AUC | 0,7164 |
| LCQMC HardTrap | TPR@FPR5% | 18,56% |
| D1 PsyQA Stage-2 (con kurolace-base) | R@1 / R@5 / MRR | 74,40% / 85,60% / 0,7941 |
| D3 NaturalConv (Iso 0,75u/0,25a) | R@1 / R@5 | 30,93% / 60,70% |
| D3 LCCC | R@1 | 21,88% |
| D7 Margin-Gated Skip | Peticiones omitidas / R@5 retenido | 41,1%-48,0% / 92,8%-99,0% |
| Latencia CPU 4 hilos (Top-15, batch=4) | ms | 34,9 |
| Latencia CPU 4 hilos (b=15) | ms | 39,6 |

Comparativas citadas en la model card: en LCQMC HardTrap supera a Qwen3-Embedding-0.6B FP16 (0,6667) e INT8 (0,6134); en D1 PsyQA supera a Qwen3-0.6B FP16 (58,20%) por 16,2 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (pesos de 91,4 MB); aproximadamente 46 MB en ONNX FP16 y 23,2 MB en ONNX INT8.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en CPUs moviles de 4 hilos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP16/INT8), text-embeddings-inference.
- Latencia: 34,9 ms para reordenar 15 fragmentos en CPU de 4 hilos con micro_batch=4; 39,6 ms con batch de 15.
- Throughput: no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue movil | Rendimiento (LCQMC HardTrap) |
|---|---|---|---|---|---|
| kurolace-reranker-tiny-zh-v1 | 23,95 M | 384 | Apache-2.0 | Si (INT8 23,2 MB) | ROC-AUC 0,7164 |
| Qwen3-Embedding-0.6B (FP16) | 0,6 B | no disponible | Apache-2.0 | Limitado | ROC-AUC 0,6667 |
| Qwen3-Embedding-0.6B (INT8) | 0,6 B | no disponible | Apache-2.0 | Parcial | ROC-AUC 0,6134 |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | Apache-2.0 | No | no disponible (profesor de destilacion) |

## Limitaciones y advertencias

- Solo soporta chino; no se ha validado su rendimiento en otros idiomas.
- Ventana de contexto de 384 tokens, insuficiente para documentos largos sin truncado.
- Arquitectura de solo 4 capas: en asociaciones metaforicas muy cortas sin solapamiento lexico (caso D6), el autor recomienda usar un modelo base de mayor profundidad en lugar de este reranker.
- Riesgo de alucinacion no aplicable directamente (es un clasificador de relevancia, no generativo), pero puede producir puntuaciones erroneas en dominios fuera de distribucion.
- Sesgos: entrenado con datos publicos chinos (LCQMC, LCCC, PsyQA, NaturalConv, SoulChat); puede heredar sesgos de esos corpus.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base BAAI/bge-small-zh-v1.5 (MIT) y a los profesores de destilacion.
- El rendimiento publicado procede de la suite del propio autor; no se han verificado de forma independiente.
- El esquema Margin-Gated Skip requiere umbrales calibrados (Top1 < 0,78 o Gap < 0,14) que pueden no transferirse a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
- Repositorio de benchmarks y guia on-device: https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Profesor de destilacion 1: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilacion 2: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Modelo de embedding complementario: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Modelo de embedding complementario: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Modelo de embedding complementario: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1.1
