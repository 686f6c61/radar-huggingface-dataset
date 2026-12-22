# mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8

## Resumen
Ministral-3-8B-Instruct-2512-MLX-w4e8 es una cuantizacion en formato MLX del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, publicada por el usuario mlboydaisuke. El objetivo es disponer de una version de 4 bits (con embedding de tokens en 8 bits) ejecutable con mlx-lm sobre Apple silicon, manteniendo anchos de cuantizacion identicos a los de otros runtimes del proyecto edge-llm-bench (LiteRT y GGUF) para poder comparar rendimiento de forma justa.

El paquete ocupa 5,6 GB e incluye solo la parte de texto: el codificador de vision del modelo original no esta presente, ya que mlx-lm 0.32.2 lo descarta al cargar el modelo. La cuantizacion se realizo con cuantizacion afin de mlx-lm, con grupo de 32 y 4 bits para todas las capas lineales del cuerpo y la cabeza de salida, 8 bits para el embedding de tokens y bfloat16 para 69 tensores pequenos como las normas.

Es relevante para desarrolladores que quieran evaluar modelos de 8B en Mac con memoria unificada, o que necesiten una referencia reproducible de cuantizacion mixta 4/8 bits para benchmarks de runtimes de inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun tags del repo); detalles internos no disponibles |
| Parametros totales | 8B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en capas lineales del cuerpo y cabeza de salida; 8 bits en embedding de tokens; bfloat16 en 69 tensores pequenos (normas); group_size 32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento
La ficha no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que deriva de mistralai/Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2) y que la cuantizacion se hizo con mlx-lm 0.32.2 mediante cuantizacion afin. La regla aplicada asigna 8 bits y group_size 32 al modulo `language_model.model.embed_tokens` y 4 bits con group_size 32 al resto de modulos cuantizables. Los tensores pequenos (69, como las normas) se mantienen en bfloat16. El codificador de vision del modelo original se excluye en esta conversion.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). Tampoco se describen innovaciones tecnicas especificas del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en modo instruct (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a preguntas: la model card indica que respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica con mlx-lm 0.32.2 sobre CPU Linux x86_64.
- Ejecucion en Apple silicon mediante mlx-lm.
- Capacidades de vision: no disponibles en esta version (el codificador de vision fue excluido).
- Soporte de tool calling, agentes, modo thinking, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac con Apple silicon: el modelo se ejecuta con `mlx_lm.generate` en Macs de memoria unificada, aprovechando el backend MLX para prototipado y pruebas de concepto sin GPU dedicada.
- Benchmarking de runtimes de inferencia: forma parte de edge-llm-bench, donde se compara con las versiones LiteRT (`int4.litertlm`) y GGUF (`Q4_0-emb-Q8_0`) del mismo modelo con identicos anchos de cuantizacion, permitiendo medir latencia y throughput de forma controlada.
- Asistente conversacional de texto en local: adecuado para chat de proposito general en entornos sin conexion o con requisitos de privacidad, dado su caracter instruct y su tamano de 8B.
- Evaluacion de calidad de cuantizacion: sirve como referencia para estudiar el impacto de cuantizar el embedding a 8 bits mientras el resto del cuerpo va a 4 bits, en comparacion con cuantizaciones uniformes.
- Integracion en pipelines de desarrollo en macOS: puede invocarse desde scripts Python con mlx-lm para tareas de generacion de texto en herramientas internas de desarrollo.
- Pruebas de portabilidad multiplataforma: la model card documenta ejecucion en CPU Linux x86_64 con mlx-lm, lo que permite validar el mismo artefacto en entornos no Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional basica (cuatro preguntas cortas respondidas correctamente en CPU Linux x86_64 con mlx-lm 0.32.2), sin metricas numericas.

## Requisitos de hardware
- El repositorio ocupa 5,6 GB, lo que da una cota superior del espacio en disco necesario; la VRAM/RAM requerida para inferencia no esta documentada.
- Ejecutable en Apple silicon con mlx-lm 0.32.2 (requisito explicito de la model card).
- La model card indica que funciona en CPU Linux x86_64 con mlx-lm 0.32.2, aunque sin datos de latencia.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible; el formato MLX esta orientado a Apple silicon.
- Opciones de despliegue documentadas: mlx-lm (`mlx_lm.generate`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas por este formato segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512-MLX-w4e8 (este) | 8B | no disponible | MLX safetensors, 4/8 bits | apache-2.0 | Solo texto; para mlx-lm |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | safetensors BF16 | apache-2.0 | Incluye codificador de vision |
| Ministral-3-8B-Instruct-2512_int4.litertlm (litert-community) | 8B | no disponible | LiteRT, 4 bits | no disponible | Mismos anchos de cuantizacion que este modelo |
| Ministral-3-8B-Instruct-2512-Q4_0-emb-Q8_0.gguf (mlboydaisuke) | 8B | no disponible | GGUF, 4/8 bits | no disponible | Mismos anchos de cuantizacion que este modelo |

## Limitaciones y advertencias
- Sin vision: el codificador de vision del modelo base no esta incluido; solo procesa texto.
- Sin datos de idiomas, contexto ni benchmarks: no se puede garantizar el comportamiento en tareas especificas sin evaluacion propia.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo BF16 original; no hay mediciones publicadas del impacto.
- La licencia del repositorio fuente no tiene archivo LICENSE propio; la model card cita el texto del README del modelo base que declara Apache 2.0, y este repositorio incluye el texto estandar de Apache 2.0. Conviene verificar los terminos antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de benchmark mas que un modelo mantenido.
- Dependencia de una version concreta de mlx-lm (0.32.2) para la carga; otras versiones podrian no ser compatibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a cualquier modelo de 8B cuantizado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Ministral-3-8B-Instruct-2512-MLX-w4e8
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Version GGUF: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
