# Chungulus/Qwen4-35B-A3B-IMATRIX-GGUF

## Resumen

Qwen4-35B-A3B IMATRIX GGUF es una coleccion de cuantizaciones GGUF de tipo importance-matrix (imatrix) generadas a partir del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Chungulus. El modelo base es un transformer multimodal de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba, orientado a tareas de imagen-texto-a-texto, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta ficha describe el artefacto cuantizado, no el modelo original.

El interes de esta publicacion reside en que ofrece variantes de muy baja precision (IQ2_XXS, IQ2_XS, IQ3_XXS, IQ3_XS e IQ3_M) construidas con matrices de importancia calculadas sobre el modelo original mediante llama.cpp, lo que permite ejecutar un modelo de 35B en hardware con recursos limitados manteniendo una calidad superior a la de las cuantizaciones k-quants clasicas de bit equivalente. Incluye ademas un proyector de vision en F16, un objetivo Q4_K_M y una cabeza MTP en Q8_0.

La licencia del repositorio es Apache 2.0, heredada del modelo base. El repositorio ocupa 126,5 GB y esta dividido en 11 shards por cuantizacion, mas ficheros PLE (per-layer embeddings) asociados. No se han publicado resultados de benchmarks ni especificaciones detalladas del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); 97.310.637 en el recuento safetensors del repo |
| Parametros activos | ~3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_XXS, IQ3_XS, IQ3_M (imatrix); proyector vision F16; MTP head Q8_0; PLE en Q4_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard, 11 ficheros por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion multimodal, disenado para entrada de imagen y texto y salida de texto. La variante aqui publicada no modifica la arquitectura: aplica cuantizacion por matrices de importancia sobre los pesos originales usando llama.cpp (commit 59b7165), lo que preserva los tensores mas sensibles en mayor precision (BF16 cuando no existe estadistica de importancia) y comprime el resto segun la variante elegida.

El proceso de cuantizacion imatrix calcula una matriz de calibracion cuya huella SHA-256 es bd4c409505b8062f87b5262a5d3ea50d31c972548384e7bfe9b758c640868910, empleada para ponderar la importancia de cada tensor durante la compresion. El repositorio incluye comprobaciones de integridad de tensores y sumas de verificacion remotas para todos los ficheros. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante proyector de vision incluido en F16.
- Soporte de decodificacion especulativa mediante cabeza MTP (multi-token prediction) en Q8_0.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas en esta cuantizacion).
- Soporte multilingue: no disponible en la informacion.
- Tool calling y function calling: no confirmado para esta variante.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Despliegue en hardware de gama alta de consumo: las variantes IQ2 e IQ3 permiten ejecutar un MoE de 35B con ~3B activos en GPUs con 16-24 GB de VRAM, aprovechando que solo se activa una fraccion de los expertos por token.
- Inferencia local con llama.cpp: el formato multi-shard y la instruccion de abrir el primer shard con `llama-cli -m` y pasar el fichero PLE con `--shard` facilitan la ejecucion en entornos de escritorio sin infraestructura de servidor.
- Prototipado de pipelines vision-lenguaje: el proyector F16 incluido permite probar tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos en maquinas modestas.
- Evaluacion comparativa de cuantizaciones: al ofrecer cinco niveles IQ2/IQ3 con la misma matriz de calibracion, sirve para medir la degradacion de calidad frente al coste de memoria en un mismo modelo.
- Investigacion sobre cuantizacion imatrix: util para estudiar el impacto de las matrices de importancia en modelos MoE multimodales.
- Servicio de bajo coste con vLLM o llama.cpp server: para cargas donde el throughput importa mas que la precision absoluta, las variantes IQ3_M ofrecen un equilibrio razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependera de la variante; IQ2_XXS e IQ2_XS son las mas ligeras (del orden de 10-14 GB para los pesos, mas overhead de contexto y proyector), mientras que IQ3_M se acerca a 16-18 GB. Cifras orientativas, no confirmadas por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_M; RTX 4080/4070 Ti (16 GB) para IQ2; A100/H100 para despliegues con contexto largo o batching.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas para las variantes IQ2, y 24 GB para IQ3_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF multi-shard y PLE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Referencia de calidad |
| Esta cuantizacion imatrix | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF IQ2/IQ3 | Menor VRAM, cierta perdida de calidad |
| Cuantizaciones k-quants estandar de Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M, Q5_K_M | Mayor tamano, calidad mas cercana al original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones IQ2 e IQ3 introducen perdida de calidad medible frente al modelo en BF16, especialmente en tareas de razonamiento y codigo.
- El repositorio no documenta sesgos, alucinaciones ni limitaciones idiomaticas del modelo base.
- El recuento de parametros safetensors del repo (97.310.637) no coincide con los 35B nominales del modelo base; conviene verificar la integridad de los ficheros antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion al modelo base Qwen.
- El uso de decodificacion especulativa con la cabeza MTP requiere soporte especifico en el runtime; no todos los forks de llama.cpp lo implementan.
- No hay informacion sobre el contexto maximo soportado, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-IMATRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
