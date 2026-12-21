# IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 30.000 millones de parametros totales con 3.300 millones activos por token, ventana de contexto nativa de 256.000 tokens y licencia Apache-2.0. La ficha corresponde al trabajo de cuantizacion de IteraCompute, no al modelo original de Qwen.

El objetivo de esta build es reducir el checkpoint BF16 de 56,87 GiB a 18,07 GiB (-68,2 %) para permitir despliegue en una sola GPU de 24-32 GB (RTX 5090, RTX 4090 o L4) sin renunciar a la fidelidad numerica: las 18.432 proyecciones Lineales 2D se cuantizan con NVFP4 E2M1 (group_size=16) y escalas FP8-E4M3, mientras que todas las capas de atencion, los routers MoE, los QK-Norms y los embeddings quedan protegidos en BF16 nativo.

Es relevante ahora porque el modelo base Qwen3-30B-A3B-Instruct-2507 es una referencia de codigo abierto para tareas de codigo, razonamiento y contexto largo, y esta cuantizacion permite servirlo con vLLM en hardware consumer o de gama media, algo inviable con el checkpoint BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 48 capas, 128 expertos enrutados, GQA con QK-Norm |
| Parametros totales | 30.000 millones (30B-A3B) |
| Parametros activos | 3.300 millones por token |
| Longitud de contexto | 256.000 tokens (256K) |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16), group_size=16, escalas FP8-E4M3, weight_global_scale FP32; modulo de atencion, routers, QK-Norms y embeddings en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 5 shards, 55.731 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas y 128 expertos enrutados por capa, de los cuales se activan 3.300 millones de parametros por token (arquitectura 30B-A3B). Incluye atencion con QK-Norm y GQA, y una ventana de contexto nativa de 256.000 tokens. El checkpoint tiene 18.432 matrices de experto 2D desplegadas que se cuantizan en esta build.

La cuantizacion de IteraCompute aplica NVFP4 (W4A16) con grupo de 16 elementos y escalas FP8-E4M3 por bloque, mas una escala global FP32 por peso. Se protegen en BF16 nativo las 48 capas de autoatencion (q, k, v, o), los 96 QK-Norms, los 48 routers MoE (mlp.gate), los embeddings sin atar (embed_tokens y lm_head, 152.000 entradas) y todos los RMSNorms. El checkpoint se construye desde el commit fijado 0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe con cuantizacion en streaming, validacion estructural previa y fichero SHA256SUMS. La fidelidad declarada es de 20,455 dB de SQNR medio (minimo 20,41 dB, RMSE aproximado del 9,49 %). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de instrucciones (variante Instruct-2507).
- Razonamiento multi-paso y resolucion de problemas.
- Generacion y edicion de codigo.
- Matematicas y tareas de logica.
- Contexto largo de hasta 256.000 tokens, con recall preservado gracias a la atencion en BF16.
- Capacidades multilingues, con soporte declarado de ingles y chino.
- Uso en pipelines de inferencia con vLLM (libreria declarada en la model card).
- Compatibilidad con formatos compressed-tensors, pensada para kernels NVFP4 en GPUs Blackwell.
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 256.000 tokens de contexto, el modelo puede ingerir varios ficheros de codigo y documentacion en una sola pasada para revision, refactorizacion o generacion de tests.
- Asistente de codigo en produccion: desplegado con vLLM en una RTX 5090 o L4, sirve peticiones de autocompletado y explicacion de codigo con latencia baja gracias a los 3.300 millones de parametros activos por token.
- Atencion al cliente multilingue: conversaciones multi-turno en ingles y chino con historial largo, aprovechando la ventana de 256K y el formato Instruct.
- Resumen y extraccion de informacion de documentos extensos: informes, contratos o articulos que superan la ventana tipica de 8K-32K, sin necesidad de trocear el contenido.
- Prototipado en estaciones de trabajo con GPU consumer: investigadores que quieren evaluar un MoE de 30B en una unica RTX 4090 o 5090 sin infraestructura de datacenter.
- Generacion aumentada por recuperacion (RAG) con contexto amplio: el modelo puede recibir muchos fragmentos recuperados simultaneamente y razonar sobre ellos.
- Evaluacion comparativa de cuantizaciones: la build incluye telemetria de SQNR y validacion estructural, util para estudios de impacto de NVFP4 frente a MXFP4 o BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de pesos Lineales | 20,455 dB |
| SQNR minimo | 20,41 dB |
| RMSE | aproximadamente 9,49 % |
| Tamano del checkpoint | 18,07 GiB (19,40 GB) |
| Reduccion frente a BF16 | -68,2 % (56,87 GiB de referencia) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 18,07 GiB; con cache KV y overhead de vLLM, el despliegue practico encaja en una GPU de 24-32 GB.
- GPU recomendadas: RTX 5090, RTX 4090 o L4 (una sola unidad). El formato NVFP4 esta orientado a GPUs NVIDIA Blackwell (RTX 5090, PRO 6000, B200).
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB).
- Opciones de despliegue: vLLM (libreria declarada), con soporte de compressed-tensors y kernels NVFP4; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Para GPUs no Blackwell (Hopper, Ampere con Marlin o AMD ROCm), la model card recomienda la build hermana MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Fidelidad | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, 3,3B activos | 256K | BF16, 56,87 GiB | Referencia | Apache-2.0 |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales, 3,3B activos | 256K | NVFP4 W4A16, 18,07 GiB | 20,455 dB SQNR | Apache-2.0 |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4 | 30B totales, 3,3B activos | 256K | MXFP4, 17,22 GiB | 18,947 dB SQNR | Apache-2.0 |

La build NVFP4 prioriza fidelidad (group_size=16, escalas FP8-E4M3) y rendimiento en Blackwell; la MXFP4 prioriza portabilidad entre Blackwell, Hopper/Ampere con Marlin y AMD ROCm. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medida (RMSE aproximado del 9,49 % en pesos Lineales); puede afectar a tareas sensibles a precision numerica.
- Los kernels NVFP4 estan orientados a GPUs Blackwell; en Hopper o Ampere el rendimiento puede degradarse o requerir la build MXFP4.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de esta build cuantizada.
- Soporte idiomatico declarado limitado a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base.
- El checkpoint se ha validado estructuralmente y con SHA256SUMS, pero no se han publicado benchmarks de calidad downstream para esta cuantizacion concreta.
- El recuento de parametros de la ficha de Hugging Face aparece como no verificado; los datos de arquitectura proceden de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
