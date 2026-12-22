# mlboydaisuke/LFM2.5-1.2B-Instruct-MLX-w4h8

## Resumen

LFM2.5-1.2B-Instruct-MLX-w4h8 es una version cuantizada en formato MLX del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario mlboydaisuke. Se trata de un modelo de generacion de texto de aproximadamente 1.200 millones de parametros, disenado para ejecucion en Apple silicon mediante la libreria mlx-lm, y orientado a tareas de conversacion e instrucciones.

La relevancia de esta version concreta no reside en una mejora de capacidades, sino en su esquema de cuantizacion mixta: las capas lineales del cuerpo se almacenan a 4 bits, mientras que el token embedding se mantiene a 8 bits y los tensores pequenos (normas, 55 en total) permanecen en bfloat16. Esta configuracion reproduce exactamente los anchos de cuantizacion de otras distribuciones del mismo modelo (LiteRT y GGUF Q4_0 con embedding Q8_0), lo que permite comparar runtimes en igualdad de condiciones dentro del proyecto edge-llm-bench.

El repositorio ocupa 0,8 GB y se distribuye bajo la licencia LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares. Es, por tanto, una pieza pensada para benchmarking y despliegue en local sobre hardware Apple, no un modelo nuevo entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5-1.2B-Instruct); detalles internos no disponibles |
| Parametros totales | Aproximadamente 1.200 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en capas lineales (grupo 32), 8 bits en token embedding (grupo 32), bfloat16 en tensores pequenos (55) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de LiquidAI/LFM2.5-1.2B-Instruct, realizada con mlx-lm 0.32.2 mediante cuantizacion afin con un predicado personalizado que asigna 4 bits a las capas lineales y 8 bits a embed_tokens y lm_head, con group_size de 32 en ambos casos. La cabeza de salida esta atada al embedding (tied), por lo que hereda su precision de 8 bits. Los tensores de menor tamano, como las normas, se conservan en bfloat16.

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones), ni sobre el dataset de entrenamiento, el numero de tokens procesados o si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia cuantizacion mixta. La unica validacion funcional reportada por el autor es que, con mlx-lm 0.32.2 sobre CPU Linux x86_64, el modelo respondio correctamente a cuatro preguntas cortas en una comprobacion basica.

## Capacidades

- Generacion de texto conversacional e instrucciones, segun la pipeline declarada (text-generation).
- Razonamiento basico y respuesta a preguntas cortas, validado de forma cualitativa por el autor.
- Ejecucion local en Apple silicon mediante mlx-lm.
- Reproduccion exacta de los anchos de cuantizacion de otras distribuciones del mismo modelo para comparacion de runtimes.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Benchmarking de runtimes en Apple silicon: el modelo permite comparar mlx-lm frente a LiteRT y llama.cpp con anchos de cuantizacion identicos (cuerpo a 4 bits, embedding a 8 bits), eliminando la variable de precision en las mediciones de velocidad y memoria.
- Prototipado de asistentes conversacionales en local: al caber en un Mac con Apple silicon y ocupar 0,8 GB en disco, sirve para validar prompts y flujos de chat antes de pasar a modelos mayores.
- Generacion de texto en aplicaciones de escritorio para macOS: se integra via mlx-lm en herramientas nativas que requieran inferencia sin conexion y sin depender de APIs externas.
- Educacion e investigacion sobre cuantizacion: el esquema w4h8 (4 bits en cuerpo, 8 bits en embedding) es un caso practico para estudiar el impacto de mantener el embedding a mayor precision en modelos pequenos.
- Filtrado y clasificacion de texto de baja latencia: tareas de etiquetado o resumen corto donde un modelo de 1.200 millones de parametros cuantizado ofrece respuestas rapidas en hardware de consumo.
- Evaluacion de calidad post-cuantizacion: comparar las respuestas de esta version MLX con las de las versiones LiteRT y GGUF del mismo modelo base para detectar divergencias introducidas por cada runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobacion funcional cualitativa (cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 sobre CPU Linux x86_64) y no incluye metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB en disco; la memoria en ejecucion sera del mismo orden mas la sobrecarga del runtime MLX, aunque no se proporciona una cifra exacta.
- GPU recomendadas: Apple silicon (serie M) es el entorno objetivo declarado; el autor tambien verifico ejecucion en CPU Linux x86_64.
- GPU de consumo: cabe holgadamente en cualquier Mac con Apple silicon; no se documenta soporte para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-w4h8 (este) | ~1.200 M | 4 bits cuerpo / 8 bits embedding | No disponible | LFM Open License v1.0 | MLX safetensors |
| LFM2.5-1.2B-Instruct_int4.litertlm (litert-community) | ~1.200 M | 4 bits cuerpo / 8 bits embedding | No disponible | LFM Open License v1.0 | LiteRT |
| LFM2.5-1.2B-Instruct-Q4_0-head-emb-Q8_0.gguf (edge-llm-bench-files) | ~1.200 M | 4 bits cuerpo / 8 bits embedding | No disponible | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM2.5-1.2B-Instruct (original) | ~1.200 M | Sin cuantizar | No disponible | LFM Open License v1.0 | safetensors |

Las tres versiones cuantizadas comparten exactamente los mismos anchos de bits, de modo que la comparativa relevante es de runtime (MLX frente a LiteRT y llama.cpp) y no de capacidades. No se dispone de datos de rendimiento comparado entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos del modelo base ni de la version cuantizada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 1.200 millones de parametros, la fiabilidad en tareas de conocimiento factual sera limitada, aunque no hay datos publicados que lo confirmen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: la LFM Open License v1.0 permite copias y obras derivadas bajo las condiciones de su seccion 4 (incluida la entrega de una copia de la licencia a cada receptor) y solo autoriza uso comercial a personas o entidades con ingresos anuales inferiores a 10 millones de dolares (secciones 1 y 5); debe leerse antes de cualquier uso comercial.
- Caveat de produccion: esta carpeta difiere del modelo fuente unicamente en la cuantizacion descrita; no es un modelo reentrenado ni afinado. La validacion reportada es minima (cuatro preguntas) y no hay benchmarks que respalden su calidad en produccion.
- Dependencia de runtime: esta pensado para mlx-lm 0.32.2; versiones distintas de la libreria pueden no cargar el formato correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Instruct-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Ficheros GGUF de comparacion: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia: LICENSE incluido en el repositorio de Hugging Face
