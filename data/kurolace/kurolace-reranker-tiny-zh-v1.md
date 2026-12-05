# kurolace/kurolace-reranker-tiny-zh-v1

## Resumen

Kurolace Reranker Tiny ZH v1 es un modelo de reranking (cross-encoder) en chino, desarrollado por el usuario independiente kurolace, disenado especificamente para despliegue en dispositivo (movil y CPU). Se construye sobre el encoder BAAI/bge-small-zh-v1.5 y anade una cabeza de clasificacion para puntuar pares consulta-documento, con 23.954.433 parametros totales y un peso cuantizado INT8 de solo 23,2 MB.

El modelo resuelve dos problemas concretos en pipelines RAG y de memoria de companero (companion AI): el reordenamiento fino (Stage-2) de candidatos recuperados en una primera fase, y la funcion de compuerta para rechazar cambios de tema no relacionados (evitar falsos positivos de recuperacion). Esta pensado para ejecutarse en CPU de movil con latencia de decenas de milisegundos.

Es relevante por su enfoque de destilacion desde profesores grandes (Qwen3-Reranker-4B y bge-reranker-v2-m3) hacia un modelo diminuto de 4 capas, con licencia Apache-2.0 y entrenamiento exclusivamente sobre datos publicos. Su contexto de entrada se trunca a 384 tokens, coherente con su uso como reranker de fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (cross-encoder), 4 capas |
| Parametros totales | 23.954.433 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (truncacion indicada en el ejemplo de uso) |
| Tipos de cuantizacion | FP32 (safetensors), ONNX FP16, ONNX INT8 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch FP32), ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BAAI/bge-small-zh-v1.5, con 4 capas y una cabeza de clasificacion por secuencia (text-classification) que produce un logit de relevancia por par consulta-documento. La entrada sigue el formato estandar BERT `[CLS] query [SEP] doc [SEP]` con `token_type_ids` (0 para consulta, 1 para documento) y truncacion a 384 tokens.

El entrenamiento se realizo por destilacion desde dos profesores: Qwen/Qwen3-Reranker-4B y BAAI/bge-reranker-v2-m3, sobre 29.684 slates publicos de 4 vias y 32.000 pares de contraste lexico duro LCQMC sin fuga de datos. El autor declara que no se usaron filas de conversaciones privadas. Los datos publicos citados incluyen NaturalConv, SoulChat, PsyQA, LCQMC y LCCC. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Reranking de pares consulta-documento en chino mediante cross-encoder, devolviendo un logit de relevancia.
- Reordenamiento fino (Stage-2) de candidatos recuperados por un modelo de embedding de primera fase.
- Compuerta de rechazo de cambio de tema: umbral recomendado de logit < -2.0 para descartar candidatos no relacionados.
- Puntuacion de memoria a largo plazo compuesta (combinacion de similitud bi-encoder y reranker).
- Inferencia en CPU de movil con ONNX Runtime INT8.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo de clasificacion, no generativo.
- Capacidad multilingue limitada al chino.

## Casos de uso

- RAG en chino sobre dispositivo: reordenar el Top-15 de fragmentos recuperados por un bi-encoder antes de pasarlos al generador, con latencia de 42,7 ms para frases cortas en CPU de 4 hilos.
- Memoria de agente conversacional: puntuar recuerdos a largo plazo almacenados y seleccionar los mas relevantes para el contexto actual, combinando similitud bi-encoder (0,40) y reranker (0,60) segun la receta del autor.
- Compuerta anti-alucinacion por cambio de tema: descartar recuperaciones cuando el logit cae por debajo de -2,0, evitando inyectar contexto irrelevante en el prompt.
- Atencion al cliente en chino embebida en movil: filtrar respuestas de una base de conocimiento sin conexion a servidor, gracias al peso INT8 de 23,2 MB.
- Busqueda semantica local en aplicaciones moviles: reordenar resultados de busqueda interna en chino con inferencia offline.
- Filtrado de pares en pipelines de datos: usar el logit como criterio de calidad para descartar pares consulta-documento poco relacionados en la construccion de datasets.
- Moderacion de relevancia en asistentes de companero (companion AI): decidir si una entrada del usuario sigue el hilo de la conversacion o abre un tema nuevo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Memoria compuesta (3B-Sent + TinyRR, 0,40 Bi + 0,60 RR) Top-1 | 10/10 (MRR 1,0000) |
| Memoria compuesta, baseline bge-small | 5/10 (MRR 0,6256) |
| Dialogo multiturno no visto (0,45 Bi + 0,55 RR) Top-1 | 61,5% |
| Dialogo multiturno no visto Top-5 | 84,6% (MRR 0,7234) |
| NaturalConv R@1 | 37,0% |
| SoulChat R@1 | 20,0% |
| PsyQA R@1 | 84,3% |
| LCQMC AUC (reranker puro) | 0,8852 |
| Compuerta de rechazo ROC-AUC | 0,9426 |

Latencia declarada en CPU de 4 hilos con micro-batch=4: 42,7 ms para 15 memorias de una frase y 68,2 ms para 15 fragmentos de chat.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (peso de 91,4 MB); el modelo cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta desde una GTX 1050 en adelante es suficiente.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) con margen amplio.
- Despliegue: transformers (PyTorch), ONNX Runtime (FP16 e INT8), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles. No se menciona soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia: 42,7-68,2 ms para Top-15 en CPU movil de 4 hilos con INT8; en GPU la latencia seria muy inferior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| kurolace-reranker-tiny-zh-v1 | 23,95 M | 384 | zh | Apache-2.0 | Cross-encoder INT8 de 23,2 MB, orientado a movil |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | multilingue | Apache-2.0 | Profesor de destilacion; mayor tamano y coste |
| Qwen/Qwen3-Reranker-4B | 4 B (aprox.) | no disponible | multilingue | Apache-2.0 | Profesor de destilacion; requiere GPU |
| BAAI/bge-small-zh-v1.5 | 24 M (aprox.) | no disponible | zh | MIT | Modelo base; usado como bi-encoder en la comparativa del autor |

## Limitaciones y advertencias

- Solo soporta chino; no es adecuado para otros idiomas.
- Ventana de contexto de 384 tokens: los documentos mas largos se truncan, lo que puede degradar la puntuacion.
- Es un modelo de clasificacion, no generativo: no produce texto, solo logits de relevancia.
- Riesgo de sesgo heredado de los datos publicos de entrenamiento (NaturalConv, SoulChat, PsyQA, LCQMC, LCCC) y de los profesores de destilacion.
- El umbral de rechazo (-2,0) es una recomendacion del autor y debe calibrarse por caso de uso; un umbral mal ajustado produce falsos rechazos o falsos positivos.
- Aunque la licencia es Apache-2.0, el autor indica que esta pensado principalmente para investigacion, aprendizaje y proyectos personales de companion AI; conviene revisar las condiciones de los datos de entrenamiento para uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.
- No se han publicado resultados de benchmarks independientes; las cifras provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
- Repositorio del autor (arquitectura, scripts ONNX y guia de portado a movil): https://github.com/bxybfy-hash/kurolace-memory-models
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Profesor de destilacion: https://huggingface.co/BAAI/bge-reranker-v2-m3
