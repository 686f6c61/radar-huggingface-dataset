# mlboydaisuke/MiniCPM5-2B-MLX-w4e8

## Resumen
MiniCPM5-2B-MLX-w4e8 es una conversion cuantizada en formato MLX del modelo openbmb/MiniCPM5-2B, publicada por el usuario mlboydaisuke. El objetivo no es ofrecer un modelo nuevo, sino una version con anchos de cuantizacion equivalentes a otras distribuciones del mismo modelo base para poder comparar runtimes en condiciones homogeneas dentro del proyecto edge-llm-bench. La conversion se realizo con mlx-lm 0.32.2 mediante cuantizacion afina con group_size 32.

La relevancia es practica: permite ejecutar un modelo de 2B en Macs con Apple Silicon usando mlx-lm, y las notas del autor indican que tambien responde correctamente en una prueba funcional basica sobre CPU x86_64 Linux. El repo ocupa 1,7 GB y se distribuye bajo Apache-2.0, con pesos en safetensors y libreria mlx.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama-family (derivada de openbmb/MiniCPM5-2B) |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; el tag indica MiniCPM5-2B) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en capas lineales (group_size 32), 8 bits en token embedding (group_size 32), salida en 4 bits, tensores pequenos (85, p. ej. norms) en bfloat16 |
| Idiomas soportados | No disponible en el repo; la model card no detalla idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint openbmb/MiniCPM5-2B (revision d51d4c66ed6602a87bb6db31e61f0517e04cac22) realizada con mlx-lm 0.32.2 mediante cuantizacion afina. El pipeline usa una regla por modulo: capas lineales del cuerpo a 4 bits con group_size 32, token embedding a 8 bits con group_size 32, salida a 4 bits y tensores auxiliares de menor tamano en bfloat16. No se modifica la arquitectura ni se reentrena; se conserva la topologia original del modelo base.

No hay informacion en el repo sobre datos de entrenamiento del modelo original, uso de RLHF/DPO, decodificacion especulativa u optimizaciones concretas de atencion. Los anchos de cuantizacion se eligieron para coincidir con los de MiniCPM5-2B_int4.litertlm (litert-community) y MiniCPM5-2B-Q4_0-emb-Q8_0.gguf (mlboydaisuke/edge-llm-bench-files).

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline text-generation).
- Razonamiento basico y respuestas cortas; el autor verifico cuatro preguntas sencillas en CPU Linux x86_64.
- Integracion con mlx-lm para inferencia en Apple Silicon.
- Compatible con la comparativa de runtimes de edge-llm-bench.
- Tool calling, agentes, matemeticas avanzadas o capacidades multimodales: no disponibles en la informacion aportada.

## Casos de uso
- Evaluacion comparativa de runtimes en Apple Silicon: usar este checkpoint como referencia homogenea frente a litertlm y GGUF en edge-llm-bench, asegurando que cuerpo, embedding y cabeza tienen los mismos bits.
- Prototipado local en Mac: ejecutar `mlx_lm.generate` con prompts cortos (256 tokens) para validar pipelines de generacion textual sin depender de GPU dedicada.
- Pruebas de regresion en CPU x86_64 Linux: el autor confirma respuestas correctas a preguntas basicas, util para tests funcionales en entornos sin acelerador.
- Demos de chatbot ligero: modelo conversacional de 2B con cuantizacion 4/8 bits adecuado para interfaces de chat simples en local.
- Integracion en scripts de benchmarking: comparar latencia y calidad frente a las otras cuantizaciones del mismo modelo con configuracion equivalente.
- Validacion educativa de cuantizacion MLX: usar la receta de conversion (convert + quant_predicate) como ejemplo reproducible de cuantizacion afina por modulo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible como cifra oficial. El repo ocupa 1,7 GB, lo que orienta un uso en torno a ese orden de memoria para los pesos.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) via MLX es el entorno objetivo principal.
- Compatibilidad consumer: encaja en Macs con memoria unificada moderada; el autor tambien lo ejecuto en CPU Linux x86_64 (sin datos de latencia).
- Despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`). vLLM, TGI, llama.cpp u Ollama no estan documentados para este formato MLX.
- Latencia y throughput: no disponibles en la informacion aportada.

## Comparativa con modelos similares
| Modelo | Formato | Cuantizacion | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| mlboydaisuke/MiniCPM5-2B-MLX-w4e8 | MLX safetensors | 4 bits cuerpo/salida, 8 bits embedding | No disponible (tag MiniCPM5-2B) | No disponible | Apache-2.0 |
| openbmb/MiniCPM5-2B | Safetensors (original) | Completa (bf16/fp) | No disponible (tag MiniCPM5-2B) | No disponible | Apache-2.0 (segun README) |
| litert-community/MiniCPM5-2B (int4.litertlm) | LiteRT-LM | 4 bits cuerpo/salida, 8 bits embedding | No disponible | No disponible | No indicada en la informacion |
| mlboydaisuke/edge-llm-bench-files (Q4_0-emb-Q8_0.gguf) | GGUF | 4 bits cuerpo/salida, 8 bits embedding | No disponible | No disponible | No indicada en la informacion |

## Limitaciones y advertencias
- Es una cuantizacion, no un modelo nuevo; la calidad puede degradarse respecto al checkpoint original en tareas sensibles.
- No se publican datos de benchmarks ni de idiomas, por lo que no se puede garantizar su comportamiento multilingue.
- El recuento de parametros del hub no esta verificado; no asumir un tamano exacto a partir de la etiqueta del nombre.
- El repositorio del modelo base no tiene archivo de licencia propio; la licencia Apache-2.0 se deduce del texto de su README, lo que conviene verificar antes de uso comercial.
- Requiere mlx-lm 0.32.2 para reproducir el entorno documentado; versiones distintas pueden cambiar el comportamiento.
- Orientado a entornos Apple Silicon; el soporte en otras plataformas solo se menciona de forma anecdotal en CPU Linux.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces
- https://huggingface.co/mlboydaisuke/MiniCPM5-2B-MLX-w4e8
- https://huggingface.co/openbmb/MiniCPM5-2B
- https://huggingface.co/litert-community/MiniCPM5-2B
- https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- https://github.com/john-rocky/edge-llm-bench
- https://huggingface.co/mlboydaisuke/MiniCPM5-2B-MLX-w4e8/blob/main/LICENSE
