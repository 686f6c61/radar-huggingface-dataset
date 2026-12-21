# mlboydaisuke/Qwen3.5-4B-MLX-w4h8

## Resumen

Qwen3.5-4B-MLX-w4h8 es una version cuantizada en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario mlboydaisuke. Se trata de un artefacto derivado pensado para ejecutar el modelo base en Apple silicon mediante la libreria mlx-lm, con una cuantizacion mixta de 4 bits en las capas lineales del cuerpo y 8 bits en el embedding de tokens. El modelo se distribuye bajo licencia Apache 2.0 y con pipeline de text-generation.

La relevancia de esta publicacion es fundamentalmente de evaluacion de runtimes: forma parte del proyecto edge-llm-bench, que compara distintos motores de inferencia solo cuando cada runtime almacena los grupos de pesos al mismo numero de bits. Para ello, la cuantizacion replica las anchuras de Qwen3.5-4B_mixed_int4.litertlm (LiteRT-LM) y de la variante GGUF Q4_0-head-emb-Q8_0, lo que permite comparaciones justas entre MLX, LiteRT-LM y llama.cpp sobre el mismo modelo.

El repositorio ocupa 3,0 GB y ha sido verificado con mlx-lm 0.32.2 en un Apple M4 Max. Es importante senalar que esta version no incluye el encoder de vision ni la capa de prediccion multi-token (pesos mtp.) del modelo original, por lo que solo procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (segun el identificador del modelo base Qwen/Qwen3.5-4B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion afina MLX: 4 bits (group_size 32) en capas lineales del cuerpo; 8 bits (group_size 32) en token embedding; output head atado al embedding; tensores pequenos (177, como normas) en bfloat16 y float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) realizada con mlx-lm 0.32.2 mediante cuantizacion afina. Un predicado personalizado (`quant_predicate`) aplica 8 bits con group_size 32 a `embed_tokens` y `lm_head`, y 4 bits con group_size 32 al resto de modulos cuantizables del cuerpo. Los tensores pequenos, como las 177 normas, se mantienen en bfloat16 y float32.

Dos componentes del modelo original han sido eliminados en esta conversion: el encoder de vision y la capa de prediccion multi-token (pesos `mtp.`). Por tanto, la arquitectura efectiva es solo de texto, sin las capacidades multimodales ni de decodificacion especulativa multi-token que pudiera tener el modelo base. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation, tag conversational).
- Soporte de modo thinking configurable mediante la plantilla de chat, con la opcion `enable_thinking` (etiquetas think).
- Inferencia en Apple silicon mediante mlx-lm.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no soportada en esta version (el encoder de vision fue eliminado).
- Prediccion multi-token (MTP): no soportada en esta version (pesos `mtp.` eliminados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de runtimes en Apple silicon: el modelo esta disenado especificamente para edge-llm-bench, que compara MLX, LiteRT-LM y llama.cpp con anchuras de bits identicas por grupo de pesos, permitiendo medir diferencias reales de rendimiento entre motores sin sesgo por cuantizacion.
- Prototipado local de asistentes conversacionales en Mac: con mlx-lm y un prompt de chat se puede ejecutar un modelo de 4B en un Apple M4 Max para pruebas de generacion de texto en local.
- Generacion de texto offline en portatiles Apple: al ocupar 3,0 GB en disco y usar cuantizacion de 4 bits, es viable ejecutarlo en equipos con memoria unificada moderada sin conexion a red.
- Integracion en pipelines de desarrollo con mlx-lm: la API de linea de comandos (`mlx_lm.generate`) permite incorporarlo a scripts de evaluacion o generacion por lotes en entornos macOS.
- Benchmarking de calidad tras cuantizacion: permite comparar la calidad de salida de la cuantizacion mixta w4h8 frente al modelo base Qwen3.5-4B en tareas de texto.
- Validacion de plantillas de chat y modo thinking: el parametro `--chat-template-config '{"enable_thinking": false}'` permite probar el comportamiento del modelo con y sin modo razonamiento en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag "benchmark" del repositorio hace referencia a la inclusion del modelo en el proyecto edge-llm-bench, no a resultados numericos publicados en la model card.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,0 GB en disco; la memoria necesaria para inferencia sera del orden de ese tamano mas la cache KV, aunque no se proporcionan cifras exactas.
- Hardware verificado: Apple M4 Max con mlx-lm 0.32.2.
- Compatibilidad: exclusivamente Apple silicon (formato MLX); no es ejecutable en GPU NVIDIA/AMD sin reconversion.
- Cabe en consumer hardware: si, en equipos Apple silicon con memoria unificada suficiente (el tamano de pesos es de aproximadamente 3 GB).
- Opciones de despliegue: mlx-lm 0.32.2 (unica libreria indicada en la informacion proporcionada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/Qwen3.5-4B-MLX-w4h8 | 4B (no verificado) | no disponible | MLX w4h8 (4 bits cuerpo, 8 bits embedding) | apache-2.0 | Hugging Face, solo Apple silicon |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base sin cuantizar | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B_mixed_int4.litertlm (litert-community/Qwen3.5-4B) | 4B | no disponible | int4 mixta (0,01% del cuerpo en float32) | no disponible en la informacion | Hugging Face, runtime LiteRT-LM |
| Qwen3.5-4B-Q4_0-head-emb-Q8_0.gguf (mlboydaisuke/edge-llm-bench-files) | 4B | no disponible | GGUF Q4_0 con head/embedding Q8_0 | no disponible en la informacion | Hugging Face, runtime llama.cpp |

Las tres variantes cuantizadas comparten anchuras de bits equivalentes por grupo de pesos, lo que las hace directamente comparables en rendimiento de runtime.

## Limitaciones y advertencias

- Solo texto: el encoder de vision del modelo base ha sido eliminado; no admite entradas de imagen.
- Sin prediccion multi-token: los pesos `mtp.` no estan incluidos, por lo que no se dispone de esa capacidad de decodificacion.
- Exclusivo de Apple silicon: el formato MLX no es portable a otras plataformas sin reconversion.
- Recuento de parametros no verificado: el tamano de 4B proviene del identificador del modelo base, no de un recuento verificado de pesos.
- Sin datos de benchmarks: no hay resultados publicados que permitan estimar la perdida de calidad frente al modelo base sin cuantizar.
- Sin informacion sobre idiomas, contexto, sesgos ni alucinacion en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion reciente, sin validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-4B-MLX-w4h8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Variante LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B
- Variante GGUF: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
