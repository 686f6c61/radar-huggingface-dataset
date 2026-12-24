# mlboydaisuke/G9v3-3B-MLX-w4h8

## Resumen

G9v3-3B-MLX-w4h8 es una version cuantizada en formato MLX del modelo ai9stars/G9v3-3B, publicada por el usuario mlboydaisuke. El modelo esta pensado para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-lm, y su proposito principal es servir como punto de comparacion en el proyecto edge-llm-bench, que evalua distintos runtimes de inferencia sobre el mismo modelo asegurandose de que cada grupo de pesos se almacena con el mismo numero de bits en todos los formatos.

La cuantizacion emplea cuantizacion afin con grupos de 32 elementos: 4 bits para todas las capas lineales del cuerpo y 8 bits para el embedding de tokens y la cabeza de salida, dejando los tensores pequenos (como las normalizaciones, 105 en total) en bfloat16. El repo ocupa 2,1 GB y se distribuye bajo licencia Apache-2.0.

El modelo es relevante ahora para desarrolladores que trabajan en inferencia local en hardware Apple y necesitan un artefacto MLX reproducible, con anchos de cuantizacion alineados con variantes equivalentes en GGUF y LiteRT-LM, lo que permite comparar latencia y rendimiento entre runtimes sin que la precision de los pesos introduzca sesgos en la comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta "llama" en el repo) |
| Parametros totales | 3B segun el nombre del modelo; recuento sin verificar |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX con cuantizacion afin: 4 bits (capas lineales), 8 bits (embedding y head), bfloat16 (tensores pequenos), grupo de 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente, ai9stars/G9v3-3B, es un transformer etiquetado como "llama" en los metadatos del repositorio, con un tamano nominal de 3.000 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion de los pesos originales (revision d9553445ff92dbce667381954c9699fbcbc924f9) mediante mlx-lm 0.32.2 con cuantizacion afin y un predicado que asigna 8 bits con grupo de 32 a embed_tokens y lm_head, y 4 bits con grupo de 32 al resto de capas lineales. Este esquema coincide con los anchos de cuantizacion de G9v3-3B_int4.litertlm en litert-community/G9v3-3B y de G9v3-3B-Q4_0-head-emb-Q8_0.gguf en mlboydaisuke/edge-llm-bench-files, lo que permite comparaciones justas entre runtimes. Las capas de normalizacion (105 tensores pequenos) se conservan en bfloat16.

## Capacidades

- Generacion de texto en modo conversacional (pipeline tag: text-generation, etiqueta conversational).
- Compatibilidad con plantillas de chat configurables mediante `--chat-template-config`.
- Soporte de modo thinking desactivable mediante la opcion `enable_thinking: false`, segun el ejemplo de la model card.
- Compatibilidad nativa con el ecosistema MLX de Apple (mlx-lm).
- Capacidad de ejecucion local en Apple silicon, sin necesidad de servidores GPU.
- Capacidades de codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo puede ejecutarse mediante `mlx_lm.generate` con `pip install mlx-lm==0.32.2`, lo que permite generar texto y mantener conversaciones sin conexion a internet ni GPU dedicada, aprovechando el ecosistema Metal de Apple.
- Benchmarking de runtimes edge: es el proposito declarado del modelo; se usa en edge-llm-bench para comparar MLX, LiteRT-LM y GGUF bajo anchos de cuantizacion equivalentes y medir latencia y throughput relativos.
- Prototipado de asistentes conversacionales ligeros: al generarse con plantilla de chat, puede emplearse para probar flujos multi-turno en desarrollo local antes de desplegar en un servidor.
- Pruebas de cuantizacion y evaluacion de calidad: sirve para analizar el efecto de la mezcla 4/8 bits sobre la calidad de generacion frente a variantes GGUF o LiteRT con cuantizacion equivalente.
- Aplicaciones de escritorio en macOS: con 2,1 GB de repo y ejecucion en M4 Max (probado por el autor), es viable integrarlo en apps de escritorio con asistente de texto integrado.
- Educacion e investigacion: adecuado para estudiar el formato MLX, la cuantizacion afin y el proceso de conversion desde un modelo base, gracias al script de conversion reproducible que publica la model card.
- Comparacion de formatos de pesos en pipelines CI: el script de conversion y las instrucciones permiten automatizar la regeneracion del modelo en pipelines de integracion continua interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni metricas similares; unicamente menciona que el modelo fue probado con mlx-lm 0.32.2 en un Apple M4 Max, sin cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM unificada: el repo ocupa 2,1 GB, por lo que la inferencia requiere del orden de 2 a 3 GB de memoria unificada en Apple silicon (estimacion a partir del tamano del repo; no confirmada por el autor).
- GPU compatibles: procesadores Apple silicon (M1, M2, M3, M4 y familia, con ejecucion verificada en M4 Max). No es un modelo MLX ejecutable directamente en CUDA, A100, H100 o RTX 4090.
- Consumer GPU: compatible con Macs de gama alta y probablemente con Macs con 8 GB o mas de memoria unificada, aunque no hay datos confirmados para equipos de gama baja.
- Opciones de despliegue: mlx-lm (version 0.32.2 verificada), `mlx_lm.generate`; otros runtimes como vLLM, llama.cpp u Ollama no aplican a este formato MLX (existen variantes GGUF con cuantizacion equivalente en mlboydaisuke/edge-llm-bench-files).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| G9v3-3B-MLX-w4h8 (este) | MLX | 3B (nominal) | 4 bits cuerpo, 8 bits embedding/head | MLX safetensors | Apache-2.0 | HF, 2,1 GB |
| G9v3-3B_int4.litertlm | LiteRT-LM | 3B (nominal) | 4 bits con equivalencia declarada | litertlm | Apache-2.0 (source: litert-community/G9v3-3B) | HF |
| G9v3-3B-Q4_0-head-emb-Q8_0.gguf | GGUF | 3B (nominal) | 4 bits cuerpo, 8 bits embedding/head | GGUF | Apache-2.0 | HF (mlboydaisuke/edge-llm-bench-files) |
| ai9stars/G9v3-3B | Original | 3B (nominal) | Sin cuantizar | safetensors | Apache-2.0 | HF |

Las tres variantes cuantizadas comparten arquitectura y solo difieren en runtime y formato de pesos. No hay datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Apple con soporte MLX; no es utilizable en GPUs NVIDIA ni en servidores Linux convencionales sin conversion adicional.
- No se dispone de informacion sobre el dataset de entrenamiento, idiomas soportados, sesgos ni tasas de alucinacion del modelo base.
- El modelo base ai9stars/G9v3-3B no incluye archivo de licencia en el repositorio; el autor indica que el README declara Apache-2.0, y la licencia copiada en este repo es el texto estandar de Apache 2.0. Conviene verificar el cumplimiento legal antes de uso comercial.
- El recuento de parametros no esta verificado; no deben inferirse tamanos exactos de pesos a partir del nombre "3B".
- Es un modelo cuantizado; la perdida de precision por la cuantizacion a 4 bits en el cuerpo puede afectar a tareas que requieren razonamiento numerico o codigo.
- No hay evidencia de soporte de tool calling, agentes ni vision; la ausencia de datos no equivale a soporte.
- El numero de descargas (40) y el de likes (0) sugieren una adopcion muy baja y escasa validacion por la comunidad.
- La longitud de contexto es desconocida, lo que limita su uso en tareas que exijan ventanas largas sin verificar previamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/G9v3-3B-MLX-w4h8
- Modelo base: https://huggingface.co/ai9stars/G9v3-3B
- Variante LiteRT-LM: https://huggingface.co/litert-community/G9v3-3B
- Variante GGUF: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Licencia: https://huggingface.co/mlboydaisuke/G9v3-3B-MLX-w4h8/blob/main/LICENSE
