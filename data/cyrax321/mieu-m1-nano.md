# Cyrax321/MIEU-M1-Nano

## Resumen

MIEU-M1-Nano es un codificador compacto de 149 millones de parametros desarrollado por Cyrax321 como pieza central de la arquitectura de memoria de agente bitemporal MIEU. Se trata de un fine-tuning de Alibaba-NLP/gte-modernbert-base, construido sobre la arquitectura ModernBERT, que cumple tres funciones simultaneas dentro del pipeline de memoria: filtro de saliencia (gatekeeper), bi-encoder denso para recuperacion y reranker de conflictos entre turnos conversacionales y recuerdos almacenados.

El modelo resuelve un problema concreto en sistemas de agentes con memoria a largo plazo: decidir que informacion de una conversacion merece consolidarse en un almacen persistente y cual es redundante o contradictoria, sin invocar a un LLM grande en cada turno. Para ello proyecta representaciones CLS de 768 dimensiones a un espacio denso L2-normalizado de 256 dimensiones y anade cabezas auxiliares que puntuan saliencia, conflicto y novedad condicionada por el estado del almacen.

Su relevancia actual radica en que permite desacoplar la ingesta de memoria (rapida y barata, en el edge) de la consolidacion estructurada (delegada al modelo mayor MIEU-M1-Mini). Con 149M de parametros, contexto de 1024 tokens y distribucion en FP32, FP16 y ONNX INT8, esta pensado para ejecutarse en entornos con recursos limitados manteniendo recuperacion hibrida BM25 + densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de Alibaba-NLP/gte-modernbert-base |
| Parametros totales | 149.014.272 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | FP32, FP16, ONNX INT8 |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32/, fp16/), ONNX (onnx-int8/), memgate.pt |

## Arquitectura y entrenamiento

El modelo parte de un encoder ModernBERT y anade tres cabezas sobre la representacion CLS de 768 dimensiones. La primera, `salience_head`, calcula la saliencia del turno. La segunda, `embedding_proj`, proyecta a un vector denso de 256 dimensiones con normalizacion L2 para recuperacion. La tercera, `conflict_head`, puntua por pares la probabilidad de contradiccion entre un turno y un candidato recuperado. Finalmente, `state_gate_head` es un MLP de 4 a 16 a 1 con activacion GELU que decide la escritura combinando saliencia, similitud densa maxima, conflicto maximo y la brecha entre las dos similitudes superiores.

El entrenamiento es multitarea y combina cuatro objetivos: Asymmetric Focal Loss (alpha 0.65, gamma 2.0) para saliencia y gating de estado, BCE para el scorer de conflicto, InfoNCE en batch (tau 0.05) para la recuperacion densa y una perdida de anclaje coseno (peso 0.25) contra un profesor preentrenado congelado. Los datos provienen de los datasets nayohan/multi_session_chat, AlekseyKorshuk/persona-chat y YuWangX/Memalpha-full. No se detalla el numero exacto de tokens de entrenamiento ni la composicion cuantitativa del dataset en la informacion disponible.

## Capacidades

- Generacion de embeddings densos de 256 dimensiones L2-normalizados para busqueda semantica.
- Puntuacion de saliencia de turnos conversacionales para decidir si merecen consolidarse.
- Reranking de conflictos por pares entre turnos y recuerdos candidatos.
- Gating de novedad condicionado por el estado del almacen (evita escrituras redundantes).
- Recuperacion hibrida combinable con BM25 mediante Reciprocal Rank Fusion.
- Inferencia en CPU y edge via ONNX Runtime (variante INT8).
- Capacidad multilingue limitada al ingles segun la model card.
- No soporta tool calling, agentes multi-paso ni generacion de texto: es un encoder de extraccion de caracteristicas.

## Casos de uso

- Memoria a largo plazo en agentes conversacionales: el modelo filtra cada turno antes de pasarlo al consolidador MIEU-M1-Mini, reduciendo el coste de invocar un LLM grande en cada escritura.
- Deteccion de contradicciones en bases de conocimiento conversacional: la cabeza de conflicto puntua pares turno-candidato para marcar hechos que se contradicen con lo almacenado.
- Recuperacion hibrida en RAG: sus embeddings de 256 dimensiones se combinan con FTS5 BM25 mediante RRF (k=60) para alimentar el contexto del agente.
- Deduplicacion de escrituras: el state_gate_head evita almacenar hechos ya capturados, controlando el crecimiento del almacen SQLite.
- Despliegue en edge o dispositivos con recursos limitados: la variante ONNX INT8 permite ejecutar el modelo en CPU sin GPU dedicada.
- Preprocesado de datasets de dialogo: la cabeza de saliencia puede usarse para anotar que turnos de un corpus multi-sesion son relevantes para memoria.
- Pipeline de atencion al cliente con memoria persistente: el modelo decide que datos del cliente (preferencias, incidencias) consolidar entre sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las metricas de evaluacion aun no se han adjuntado al bundle y que deben generarse ejecutando `evaluation/evaluate.py`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en FP32, 0,3 GB en FP16 y 0,15 GB en ONNX INT8 para los pesos; el consumo real depende del tamano de batch y de la longitud de secuencia (maximo 1024 tokens).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (variante INT8), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formatos |
|---|---|---|---|---|---|
| MIEU-M1-Nano | 149M | 1024 | 256 (proyectada desde 768) | Apache-2.0 | safetensors, ONNX |
| Alibaba-NLP/gte-modernbert-base | no disponible | no disponible | no disponible | no disponible | no disponible |
| MIEU-M1-Mini (misma familia) | 600M (749M pipeline) | no disponible | no disponible | no disponible | FP32, FP16, GGUF |

No se dispone de datos de rendimiento comparativo con otros encoders de recuperacion en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto maximo de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas en una sola pasada.
- Soporte unicamente en ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad en recuperacion, saliencia o deteccion de conflictos.
- Riesgo de falsos negativos en el gating: un umbral tau mal calibrado puede descartar informacion relevante o permitir escrituras redundantes.
- Modelo especializado en el pipeline MIEU: fuera de ese contexto su utilidad como encoder generico no esta validada.
- Riesgo de sesgo heredado de los datasets de conversacion utilizados (persona-chat, multi_session_chat, Memalpha).
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- No es un modelo generativo: no debe emplearse para producir texto, razonar ni invocar herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrax321/MIEU-M1-Nano
- Modelo hermano MIEU-M1-Mini: https://huggingface.co/Cyrax321/MIEU-M1-Mini
- Codigo fuente y pipeline: https://github.com/Cyrax321/mieu
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Dataset nayohan/multi_session_chat: https://huggingface.co/datasets/nayohan/multi_session_chat
- Dataset AlekseyKorshuk/persona-chat: https://huggingface.co/datasets/AlekseyKorshuk/persona-chat
- Dataset YuWangX/Memalpha-full: https://huggingface.co/datasets/YuWangX/Memalpha-full
