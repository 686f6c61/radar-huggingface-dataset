# ai-forever/SMITH-v1

## Resumen

SMITH-v1 es un agente de búsqueda especializado en tareas de MultiHopQA y DeepResearchQA, desarrollado por ai-forever y publicado en Hugging Face. Resuelve consultas complejas que requieren recuperación iterativa de información y razonamiento multi-paso, como las de los benchmarks BrowseComp+, TRuST y MuSiQue, y destaca especialmente en preguntas en ruso gracias al preentrenamiento a gran escala de su modelo base.

El modelo se construye sobre GigaChat 3.1 Lightning, una arquitectura de mezcla de expertos (MoE) con 10B parámetros totales y 1,8B parámetros activos. Se distribuye en BF16 con licencia Apache 2.0 y soporta un contexto máximo de 262.144 tokens, con una asignación de 31,2 GiB de memoria GPU en la configuración de servicio recomendada (incluyendo la caché KV).

Su relevancia actual radica en que puede usarse como agente autónomo o como subagente especializado al que un agente principal delega consultas difíciles, liberando capacidad para otras peticiones. El autor recomienda usar el harness nativo SMITH para garantizar el rendimiento reportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia deepseek_v3 |
| Parametros totales | 10B |
| Parametros activos | 1,8B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (pesos publicados en bf16); no se detallan otras cuantizaciones |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SMITH-v1 es un ajuste fino (finetune) del modelo base ai-sage/GigaChat3.1-10B-A1.8B-bf16, un transformer de mezcla de expertos con 10B parámetros totales y 1,8B activos por token. La arquitectura corresponde a la familia deepseek_v3 y se sirve en BF16. El modelo hereda del base un preentrenamiento a gran escala en ruso, lo que explica su rendimiento en benchmarks de MultiHopQA específicos de ruso como TRuST y RUMBA.

El ajuste está orientado a un bucle de recuperación con tool calling: el modelo llama repetidamente a `search_index` y finalmente a `answer` con `supporting_corpus_ids`. En las evaluaciones reportadas, el modelo ve su presupuesto de búsqueda restante en cada turno. El autor indica que cambios en prompts, herramientas, parsing o lógica de parada pueden afectar al rendimiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso para preguntas complejas.
- Recuperación iterativa mediante tool calling: llamadas repetidas a `search_index` y cierre con `answer` y `supporting_corpus_ids`.
- Soporte de agentes: funciona como agente autónomo o como subagente al que se delegan consultas difíciles.
- Razonamiento multi-hop y DeepResearchQA sobre topologías complejas de pregunta.
- Capacidades multilingües en ruso e inglés, con especial rendimiento en ruso.
- Contexto largo de hasta 262.144 tokens para manejar corpus recuperados extensos.
- Integración con enrutadores externos (FRIDA-Decisions) para decidir cuándo delegar la consulta a SMITH-v1.

## Casos de uso

- Búsqueda multi-hop en corpus documentales: el modelo encadena llamadas a `search_index` hasta reunir evidencia suficiente y responde con los identificadores del corpus de soporte, adecuado para preguntas que requieren combinar varias fuentes.
- Investigación profunda automatizada (DeepResearchQA): gestiona consultas complejas con contexto de hasta 262.144 tokens, lo que permite mantener en ventana los documentos recuperados durante toda la sesión.
- Subagente de recuperación delegada: un agente principal enruta a SMITH-v1 las preguntas de recuperación difíciles mediante FRIDA-Decisions, liberando capacidad del agente principal para otras tareas.
- Atención al cliente sobre base de conocimiento en ruso: aprovecha el preentrenamiento en ruso y el bucle de recuperación para responder consultas que exigen localizar información en documentación interna.
- Verificación de hechos con evidencia trazable: al devolver `supporting_corpus_ids`, permite auditar qué documentos sustentan cada respuesta en pipelines de control de calidad.
- Evaluación de sistemas RAG: sirve como agente de referencia para medir Recall@10 en benchmarks como BrowseComp-Plus, TRuST o MuSiQue dentro de pipelines de evaluación internos.
- Búsqueda conversacional con memoria: su rendimiento en RUMBA (benchmark de memoria conversacional en ruso) lo hace adecuado para asistentes que deben recordar y recuperar información de turnos anteriores.

## Benchmarks y rendimiento

Recall@10 (%) reportado por el autor en seis benchmarks:

| Modelo | Media | BrowseComp-Plus (830) | TRuST (324) | MuSiQue (300) | DRAGON (100) | Interno | RUMBA (157) |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 68,1 | 65,4 | 46,3 | 77,1 | 61,5 | 67,3 | 90,8 |
| DeepSeek V4.1 Flash + FRIDA-Decisions + SMITH-v1 | 68,6 (44,2 %) | 61,2 (18,1 %) | 44,3 (17,6 %) | 78,8 (21,3 %) | 65,7 (82,0 %) | 71,4 (81,0 %) | 90,5 (100 %) |
| SMITH-v1 | 62,5 | 41,3 | 27,7 | 79,5 | 63,2 | 72,7 | 90,5 |
| SMITH-Exp | 58,1 | 27,6 | 19,9 | 79,7 | 64,5 | 67,8 | 89,2 |
| Embedder single-shot | 42,5 | 20,7 | 13,1 | 54,6 | 32,0 | 58,1 | 76,4 |

Notas del autor: los porcentajes entre paréntesis indican la proporción de preguntas enrutadas a SMITH-v1; en la columna Media, el Recall@10 pondera los seis datasets por igual. La actualización del checkpoint de recuperación de 2026-11-28 elevó el Recall@10 en modo agente autónomo en 14,13 puntos porcentuales en BrowseComp-Plus y 7,75 puntos en TRuST sobre las cohortes de evaluación compartidas.

## Requisitos de hardware

- VRAM estimada: 31,2 GiB de memoria GPU en configuración BF16 para el contexto máximo de 262.144 tokens, incluyendo la caché KV.
- GPU recomendadas: el ejemplo de servicio del autor usa una H100 de 80 GB compartida entre el embedder (Qwen3-Embedding-4B), SMITH-v1 y el enrutador; el agente principal corre en ocho H100.
- GPU de consumo: no disponible en la información proporcionada; el modelo se publica en BF16 y no se documentan cuantizaciones para GPU de consumo.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles; el autor recomienda el harness nativo SMITH (https://github.com/ai-forever/SMITH/tree/main) y advierte de que el rendimiento no está garantizado con otros harnesses.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media Recall@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMITH-v1 | 10B totales / 1,8B activos (MoE) | 262.144 tokens | 62,5 | Apache 2.0 | Hugging Face (ai-forever/SMITH-v1) |
| DeepSeek V4.1 Flash | no disponible | no disponible | 68,1 | no disponible | no disponible en la información |
| SMITH-Exp | 10B totales / 1,8B activos (MoE, mismo base) | no disponible | 58,1 | no disponible | Hugging Face (ai-forever/SMITH-Exp) |
| Embedder single-shot (Qwen3-Embedding-8B/4B, FRIDA) | no disponible | no disponible | 42,5 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El rendimiento reportado se obtuvo con el harness nativo SMITH y con el modelo viendo su presupuesto de búsqueda restante en cada turno; cambios en prompts, herramientas, parsing o lógica de parada pueden degradar los resultados.
- SMITH-v1 rinde mejor cuando la pregunta nombra explícitamente la entidad a buscar; si la entidad debe inferirse a partir de pistas, el autor recomienda enrutar con FRIDA-Decisions.
- Idiomas soportados limitados a ruso e inglés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación: no se documentan tasas de alucinación en la información disponible; el modelo depende de la calidad del corpus recuperado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del autor sobre el rendimiento fuera del harness recomendado.
- El tamaño del repositorio (42,7 GB) y los 31,2 GiB de VRAM en BF16 implican requisitos de hardware de datacenter; no hay cuantizaciones documentadas para entornos con menos memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/SMITH-v1
- Pesos v1: https://huggingface.co/ai-forever/SMITH-v1/tree/v1
- Harness SMITH (v1): https://github.com/ai-forever/SMITH/tree/v1
- Harness SMITH (exp): https://github.com/ai-forever/SMITH/tree/exp
- README del harness con métricas: https://github.com/ai-forever/SMITH/blob/v1/README.md#metrics
- Modelo base GigaChat 3.1 Lightning: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- SMITH-Exp: https://huggingface.co/ai-forever/SMITH-Exp/tree/exp
- FRIDA-Decisions: https://huggingface.co/ai-forever/FRIDA-Decisions
- FRIDA: https://huggingface.co/ai-forever/FRIDA
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- Dataset TRuST: https://huggingface.co/datasets/t-tech/TRuST
- Dataset MuSiQue: https://github.com/StonyBrookNLP/musique
- Dataset DRAGON: https://huggingface.co/datasets/ai-forever/hist-rag-bench-private-qa/tree/1.15.0
- Dataset RUMBA: https://huggingface.co/datasets/ai-forever/RUMBA
- Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
