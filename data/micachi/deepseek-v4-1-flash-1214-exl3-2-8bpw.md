# micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion EXL3 de muy bajo peso (2.8003 bits por peso) del modelo DeepSeek-V4.1-Flash-1214, un transformer de tipo mixture-of-experts (MoE) publicado por DeepSeek el 14 de diciembre de 2026. La cuantizacion la firma el usuario micachi y sigue la asignacion de bits por experto y el diseno de despliegue en 2 x NVIDIA DGX Spark (GB10, 128 GB cada uno, TP = 2) pioneros de jayleaton.

El problema que resuelve es permitir servir un modelo MoE de gran tamano en hardware de escritorio/estacion de trabajo (dos DGX Spark) reduciendo el peso de 203,79 GB en disco frente a los pesos BF16/FP8 y MXFP4 del modelo base. Es relevante porque demuestra que un modelo de la familia DeepSeek-V4.1 puede ejecutarse con cuantizacion ragged por experto (2-6 bpw) manteniendo capas densas a mayor precision (5-6 bpw) y soportando vision, tool calling y decodificacion especulativa (MTP).

La arquitectura es deepseek_v41 (transformer MoE con 40 capas de decoder, capas MTP de draft, torre de vision y tablas Engram), cuantizada con exllamav3 v1.5.4 y servida mediante el motor Zig de TensorFold (formato dsq-1). No se dispone de datos publicados sobre numero de parametros totales/activos ni longitud de contexto del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer MoE, 40 capas de decoder, capas MTP de draft, torre de vision, tablas Engram) |
| Parametros totales | no disponible (el recuento de 101.835.423.954 elementos que muestra Hugging Face es auto-calculado y no verificado; subrepresenta el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 ragged por experto, 2.8003 bpw efectivos (expertos enrutados 2-5 bpw; atencion 5.0 bpw; expertos compartidos 5.38 bpw; CSA2 5.0 bpw; proyeccion Engram 5.0 bpw; output head 6.0 bpw; capas MTP 4.0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato dsq-1 de TensorFold, 50 ficheros de pack/metadatos + SHA256SUMS), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas de decoder con expertos enrutados, expertos compartidos, atencion con CSA2, proyeccion Engram en las capas 1 y 14, capas MTP de draft para decodificacion especulativa y una torre de vision con aligner y sesgos de enrutamiento de imagen (bias_vl). El checkpoint base combina pesos densos en BF16/FP8 y expertos enrutados MXFP4, descomprimidos capa por capa durante la cuantizacion.

La cuantizacion se realizo con exllamav3 v1.5.4 (quantize_exl3, codebook mul1, apply_out_scales=True) mediante el forward de referencia de DeepSeek-V4.1 de jayleaton, con acumulacion exacta de Hessian y cuantizacion distribuida de expertos en 3 GPU (2 x DGX Spark GB10 + 1 x RTX 4070 Ti). La calibracion uso 1.279 secuencias (1.219.780 tokens) en formato chat de DeepSeek-V4.1 con mezcla de dominios: 24% codigo, 24% razonamiento matematico y cientifico, 30% tool calls, 9% chat, 5% prosa enciclopedica, 4% texto web y 4% multilingue. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matematicas: la mezcla de calibracion incluye un 24% de razonamiento matematico y cientifico, lo que indica soporte esperado en estas tareas.
- Generacion de codigo: 24% de la calibracion es codigo.
- Tool calling / function calling: 30% de la calibracion corresponde a tool calls.
- Entrada de imagen: la torre de vision, el aligner y los sesgos bias_vl de la release 1214 se incluyen sin modificar en native.safetensors; se activa con TF_DSV41_IMAGES=native y TF_DSV41_BIAS_VL=/model.
- Decodificacion especulativa mediante capas MTP de draft (TF_DSV41_TREE=2).
- Capacidades multilingues: la calibracion incluye un 4% multilingue, aunque no se detallan idiomas concretos.
- Memoria/contexto extendido mediante tablas Engram (capas 1 y 14) y KV mirror (TF_DSV41_KV_MIRROR=131072).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a las tablas Engram y al KV mirror configurable (TF_DSV41_KV_MIRROR=131072); el 9% de chat en la calibracion favorece este uso.
- Generacion de codigo en produccion: con un 24% de calibracion en codigo y soporte de tool calling, puede integrarse en pipelines de asistencia a programadores y revision de codigo.
- Agentes con function calling: el 30% de la calibracion en tool calls lo hace adecuado para agentes que invocan APIs y herramientas en varios pasos.
- Razonamiento matematico y cientifico: el 24% de la calibracion en matematica y ciencia permite usarlo en resolucion de problemas tecnicos y apoyo a investigacion.
- Analisis de imagenes: gracias a la torre de vision incluida en native.safetensors, puede procesar entradas de imagen junto con texto (por ejemplo, extraccion de informacion de documentos escaneados).
- Despliegue local en estacion de trabajo: con dos DGX Spark (GB10, 128 GB) y TP = 2 se sirve el modelo en local, evitando dependencia de la nube para cargas sensibles.
- Asistente de documentacion y prosa enciclopedica: el 5% de calibracion en prosa enciclopedica lo hace util para resumenes y generacion de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de rendimiento de serving en 2 x DGX Spark con TP = 2 (Single-Turn 9-Cell Decode Suite) y parametros de ejecucion (TF_DSV41_POOL_TOKENS=2100000, TF_DSV41_EXPERT_TOPP=0.85, TF_DSV41_KV_MIRROR=131072, TF_DSV41_TREE=2, TF_DSV41_HYBRID_SPARK=1, TF_DSV41_FORESPARK=1, TF_DSV41_L2PF=1, TF_DSV41_SESSION_LCP_RESUME=1), pero los valores numericos de la tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el repositorio ocupa 203,79 GB (189,80 GiB) en disco y el diseno de serving requiere 2 x DGX Spark (GB10, 128 GB cada uno), es decir, 256 GB de memoria unificada en total con TP = 2.
- GPU recomendadas: 2 x NVIDIA DGX Spark (GB10, 128 GB), enlazados por RoCE a 200 Gb/s, con TP = 2. Ambas nodos requieren una copia identica byte a byte del repositorio (SHA256SUMS incluido).
- Cabe en GPU consumer: no en una sola; el modelo completo no cabe en una GPU consumer. La cuantizacion se genero usando ademas una RTX 4070 Ti junto a las dos DGX Spark.
- Opciones de despliegue: exclusivamente el motor Zig de TensorFold para DeepSeek-V4.1 (formato dsq-1). Stock exllamav3 o vLLM no pueden cargar este pack directamente por la arquitectura DeepSeek-V4.1 y los anchos de bits ragged por experto.
- Latencia y throughput estimados: no disponible (los valores de la tabla de serving no estan en la informacion proporcionada).
- Requisitos adicionales: las tablas Engram (capas 1 y 14, ~95 GiB cada una) no se incluyen en el repositorio y deben descargarse del modelo base (model-00047-of-00048.safetensors y model-00048-of-00048.safetensors) y empaquetarse con scripts/pack_engram.py; tambien hay que regenerar engram-token-map.bin con tf-dsv41-token-map.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible (base MoE de 40 capas) | no disponible | no disponible | MIT | Hugging Face, 793 descargas, 4 likes |
| jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia de asignacion de bits y receta de serving) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base, pesos BF16/FP8 + MXFP4) |

La comparativa se limita a estos tres modelos porque son los unicos citados en la informacion disponible; no se dispone de datos de benchmarks ni de especificaciones de parametros/contexto para comparar con otras familias.

## Limitaciones y advertencias

- El recuento de parametros que muestra Hugging Face (101.835.423.954 elementos) es auto-calculado y no verificado; subrepresenta el modelo base porque los pesos EXL3 se empaquetan en tensores I16 y las tablas Engram (~95 GiB cada una) no estan en el repositorio.
- El pack no se puede cargar con exllamav3 stock ni con vLLM; requiere el motor Zig de TensorFold en formato dsq-1.
- Las tablas Engram no estan incluidas: hay que descargarlas del modelo base y empaquetarlas, y regenerar engram-token-map.bin contra el tokenizer.json y config.json de este pack.
- Hay que usar directorios de estado nuevos (PREPARED_DIR, STATE_DIR, CACHE_DIR); no se deben reutilizar los pesos preparados ni los ficheros de calibracion de flash17 (1017).
- La cuantizacion a 2.8 bpw con expertos enrutados a 2-3 bits puede degradar la calidad frente al modelo base en tareas sensibles; no se han publicado benchmarks que lo cuantifiquen.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (caveat general de los modelos de lenguaje, sin datos especificos).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; solo se indica un 4% multilingue en la calibracion.
- Restricciones de licencia: licencia MIT segun la model card, lo que permite uso comercial, pero debe verificarse la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de produccion.
- Requiere hardware especifico (2 x DGX Spark GB10, TP = 2, RoCE 200 Gb/s) y copia byte a byte del repositorio en ambos nodos.

## Enlaces

- Hugging Face: https://huggingface.co/micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion de referencia (flash17): https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- Motor TensorFold para DeepSeek-V4.1 en 2 x DGX Spark: https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- Receta de cuantizacion: https://github.com/micachi/deepseek-v41-flash-1214-exl3-recipe
- exllamav3: https://github.com/turboderp-org/exllamav3
