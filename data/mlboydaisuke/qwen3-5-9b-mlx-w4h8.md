# mlboydaisuke/Qwen3.5-9B-MLX-w4h8

## Resumen

Qwen3.5-9B-MLX-w4h8 es una version cuantizada en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario mlboydaisuke. Se trata de una conversion orientada a la ejecucion en Apple Silicon mediante la libreria mlx-lm, con cuantizacion mixta: 4 bits para todas las capas lineales del cuerpo y 8 bits para el token embedding y la cabeza de salida. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 9.000 millones de parametros y licencia Apache 2.0.

Su relevancia radica en que sirve como artefacto de referencia para el proyecto edge-llm-bench, que compara runtimes solo cuando cada runtime almacena cada grupo de pesos al mismo numero de bits. Esta version iguala las anchuras de cuantizacion de Qwen3.5-9B_mixed_int4.litertlm (LiteRT-LM) y de Qwen3.5-9B-Q4_0-head-emb-Q8_0.gguf (GGUF), lo que permite comparaciones justas de rendimiento entre MLX, LiteRT-LM y llama.cpp sobre el mismo modelo.

Es importante senalar que esta carpeta no incluye el codificador de vision ni la capa de prediccion multi-token (pesos `mtp.`), por lo que el modelo resultante es exclusivamente de texto. El repositorio ocupa 6,6 GB y se distribuye en safetensors con metadatos MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun modelo base) |
| Parametros totales | 9.000 millones (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (cuerpo, group_size 32), 8 bits (embedding y lm_head, group_size 32), bfloat16/float32 (177 tensores pequenos como normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm 0.32.2 |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Tamano del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5 con 9.000 millones de parametros. Esta version concreta es una cuantizacion afin (affine quantization) realizada con mlx-lm 0.32.2 mediante `mlx_lm.convert`, aplicando un predicado de cuantizacion que asigna 4 bits con group_size 32 a todas las capas lineales del cuerpo y 8 bits con group_size 32 al token embedding y a la cabeza de salida. Los 177 tensores pequenos (normas, entre otros) se mantienen en bfloat16 y float32.

Dos componentes del modelo fuente han sido eliminados en esta conversion: el codificador de vision y la capa de prediccion multi-token (pesos `mtp.`). Por tanto, el modelo solo procesa texto y no dispone de decodificacion especulativa basada en MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-9B, aunque no hay datos especificos publicados en esta ficha.
- Modo thinking configurable mediante `chat-template-config` con `enable_thinking: false` (etiquetas think del template de chat de Qwen).
- Ejecucion nativa en Apple Silicon mediante mlx-lm.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada (codificador de vision eliminado en esta conversion).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Benchmarking de runtimes en Apple Silicon: usar este modelo junto con las versiones LiteRT-LM y GGUF equivalentes para comparar latencia, throughput y consumo de memoria de mlx-lm, LiteRT-LM y llama.cpp con anchuras de cuantizacion identicas, que es el proposito declarado del proyecto edge-llm-bench.
- Inferencia local en Mac con chip M: ejecutar el modelo con mlx-lm 0.32.2 en un Apple M4 Max (configuracion probada por el autor) para tareas de generacion de texto conversacional sin conexion a la nube.
- Desarrollo y pruebas de aplicaciones de chat locales: integrar el modelo en prototipos que requieran un LLM de 9.000 millones de parametros cuantizado a 4 bits con cabeza y embeddings en 8 bits para preservar calidad en la proyeccion de salida.
- Evaluacion comparativa de cuantizacion: analizar el impacto de mantener embedding y lm_head a 8 bits frente a cuantizaciones uniformes de 4 bits en tareas de generacion de texto.
- Generacion de texto en entornos con memoria limitada: el formato MLX con group_size 32 y cuantizacion mixta reduce el peso del repositorio a 6,6 GB, adecuado para equipos Apple con memoria unificada de 16 GB o superior.
- Base para fine-tuning ligero o adaptadores: al estar bajo licencia Apache 2.0 y en formato MLX, puede servir como punto de partida para experimentos de ajuste en Apple Silicon, siempre que se acepte la ausencia de vision y de la capa MTP.
- Reproduccion de experimentos de edge-llm-bench: validar resultados publicados del benchmark ejecutando el mismo prompt y configuracion de chat template documentada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo forma parte de edge-llm-bench y que fue probado con mlx-lm 0.32.2 en un Apple M4 Max, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 6,6 GB en disco; en inferencia se requiere memoria adicional para el contexto y las activaciones, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple M4 Max (configuracion probada por el autor). No hay datos para GPUs NVIDIA u otras plataformas, ya que el formato MLX esta disenado para Apple Silicon.
- Compatibilidad con GPU de consumo: si, en chips Apple M con memoria unificada suficiente (16 GB o mas); no aplica a GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: mlx-lm 0.32.2 (unica libreria documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Runtime |
|---|---|---|---|---|---|---|
| mlboydaisuke/Qwen3.5-9B-MLX-w4h8 | 9.000 M (base) | no disponible | 4 bits cuerpo / 8 bits embedding y head | Apache 2.0 | safetensors MLX | mlx-lm |
| litert-community/Qwen3.5-9B (mixed_int4.litertlm) | 9.000 M (base) | no disponible | 4 bits cuerpo (0,1% en float32) / 8 bits embedding y head | Apache 2.0 (heredada) | litertlm | LiteRT-LM |
| mlboydaisuke/edge-llm-bench-files (Q4_0-head-emb-Q8_0.gguf) | 9.000 M (base) | no disponible | Q4_0 cuerpo / Q8_0 embedding y head | Apache 2.0 (heredada) | GGUF | llama.cpp |
| Qwen/Qwen3.5-9B (original) | 9.000 M | no disponible | sin cuantizar | Apache 2.0 | safetensors | transformers, mlx-lm, etc. |

Las tres versiones cuantizadas comparten anchuras de cuantizacion equivalentes por grupo de pesos, lo que las hace directamente comparables en el marco de edge-llm-bench. La diferencia principal es el runtime objetivo (Apple MLX, LiteRT-LM y llama.cpp) y que la version LiteRT-LM conserva un 0,1% de los pesos del cuerpo en float32.

## Limitaciones y advertencias

- El modelo es solo de texto: el codificador de vision del modelo base ha sido eliminado, por lo que no puede procesar imagenes.
- La capa de prediccion multi-token (pesos `mtp.`) no esta incluida, de modo que no se beneficia de decodificacion especulativa basada en MTP.
- El recuento de parametros de 9.000 millones procede del nombre del modelo base y no ha sido verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base Qwen/Qwen3.5-9B para condiciones adicionales.
- El artefacto esta pensado para Apple Silicon con mlx-lm; no es directamente desplegable en GPUs NVIDIA sin conversion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto reciente y sin validacion comunitaria.
- La cuantizacion a 4 bits del cuerpo puede degradar tareas de razonamiento o codigo frente al modelo original sin cuantizar; no se han publicado evaluaciones que cuantifiquen esta perdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-9B-MLX-w4h8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT-LM comparable: https://huggingface.co/litert-community/Qwen3.5-9B
- Version GGUF comparable: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
