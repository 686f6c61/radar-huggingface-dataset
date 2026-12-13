# Brooooooklyn/Clairic-Flash-NVFP4-MXFP8

## Resumen

Clairic-Flash-NVFP4-MXFP8 es un checkpoint cuantizado del modelo multimodal Cloudflare/clairic-flash (9B), publicado por el usuario Brooooooklyn. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión mixta del modelo original en BF16, orientada a su ejecución en GPUs NVIDIA Blackwell (RTX y DGX Spark) mediante el runtime mlx-node. El modelo base pertenece a la familia qwen3_5 segun los tags del repositorio, y esta especializado en extraccion de informacion estructurada a partir de entradas imagen-texto.

La relevancia de esta publicacion es practica: aplica una receta de cuantizacion mixta que combina NVFP4 (formato de 4 bits E2M1 con grupo de 16) en las proyecciones FFN tempranas y MXFP8 (E4M3 con grupo de 32) en las capas finales, atencion y cabeza de lenguaje, manteniendo en BF16 el encoder de vision y las proyecciones internas de atencion lineal. El resultado es un repositorio de 10,2 GB que reduce el peso respecto al BF16 original y habilita inferencia en hardware consumer de gama alta con soporte nativo para esos formatos.

El modelo resuelve el caso de uso de pipelines de extraccion de informacion multimodal con salida estructurada, y su licencia Apache 2.0 facilita el uso comercial. La informacion publica disponible es escasa: la model card se limita a describir la receta de cuantizacion y el comando de uso, sin detallar datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa (familia qwen3_5), multimodal con encoder de vision |
| Parametros totales | 9B (segun la model card; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16) en FFN capas 0-23; MXFP8 (E4M3, grupo 32) en FFN 24-31, self_attn, linear_attn (in_proj_qkv, in_proj_z, out_proj) y lm_head; BF16 en linear_attn (in_proj_a, in_proj_b), embeddings y encoder de vision; FP32 en layer norms y clair_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de Cloudflare/clairic-flash, un modelo de 9B parametros con arquitectura de la familia qwen3_5 segun los tags del repositorio. La presencia de modulos `linear_attn` junto a `self_attn` indica una arquitectura hibrida que combina capas de atencion lineal con capas de atencion completa, un patron habitual en modelos disenados para reducir el coste computacional en contextos largos. El modelo es multimodal: incorpora un encoder de vision que se mantiene en BF16 tras la cuantizacion, y una cabeza especifica (`clair_head`) conservada en su precision original, lo que sugiere un diseno orientado a tareas de extraccion estructurada.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. La innovacion principal de esta publicacion concreta es la receta de cuantizacion mixta `nvfp4_mxfp8`, que asigna 4 bits a las capas FFN mas tempranas (donde la sensibilidad a la cuantizacion suele ser menor) y 8 bits a las capas finales, atencion y cabeza de salida, preservando en BF16 los componentes mas sensibles como el encoder visual y las proyecciones de atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de imagenes combinadas con texto (pipeline image-text-to-text).
- Extraccion de informacion estructurada y salida estructurada (structured-output), segun los tags del repositorio.
- Razonamiento multimodal orientado a tareas de information-extraction.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento y devuelve campos estructurados (importes, fechas, emisor) gracias a su cabeza de extraccion y su soporte de salida estructurada.
- Digitalizacion de formularios escaneados: conversion de documentos en papel a JSON validado, aprovechando el encoder de vision y la generacion condicionada por esquema.
- Procesamiento de tickets de compra para contabilidad: lectura de imagenes de recibos y normalizacion de lineas de producto y totales en un pipeline automatizado.
- Analisis de capturas de pantalla en herramientas internas: extraccion de tablas o campos de interfaces para tareas de automatizacion y monitorizacion.
- Enriquecimiento de catalogos de producto: a partir de fotos y descripciones breves, generar fichas con atributos estructurados (categoria, materiales, medidas) cuando aparezcan en la imagen o el texto.
- Moderacion y clasificacion de contenido visual con etiquetas estructuradas: salida controlada por esquema para registrar categoria y motivos de forma consistente.
- Despliegue en estaciones de trabajo con GPU Blackwell: al estar cuantizado en NVFP4/MXFP8 y empaquetado para mlx-node, encaja en flujos locales de extraccion de documentos sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 10,2 GB, lo que da una referencia del peso en disco de los pesos cuantizados, pero no debe interpretarse como requisito exacto de VRAM.
- GPU recomendadas: NVIDIA Blackwell, en concreto RTX de esa generacion y DGX Spark, segun la model card, que son las plataformas con soporte nativo de NVFP4 y MXFP8 en mlx-node.
- Cabe en GPU consumer: si, en GPUs Blackwell de gama alta con suficiente memoria; no se especifica el minimo exacto.
- Opciones de despliegue: mlx-node (runtime recomendado y unico documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic-Flash-NVFP4-MXFP8 | 9B (no verificado) | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face (MLX) |
| Cloudflare/clairic-flash (base BF16) | 9B | no disponible | Si | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos alternativos concretos de la misma categoria o tamano.

## Limitaciones y advertencias

- La cuantizacion NVFP4 en las capas FFN tempranas puede introducir degradacion de calidad respecto al modelo BF16 original; no se publican evaluaciones que cuantifiquen esa perdida.
- El checkpoint esta empaquetado para mlx-node y formatos NVFP4/MXFP8, por lo que no es directamente utilizable en runtimes habituales como vLLM, llama.cpp o TGI.
- Requiere hardware NVIDIA Blackwell para aprovechar los formatos cuantizados; en otras GPUs el rendimiento o la compatibilidad no estan garantizados.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- El recuento de parametros (9B) procede de la model card y no ha sido verificado; no debe inferirse el tamano a partir del peso de los archivos.
- El modelo esta orientado a extraccion de informacion y salida estructurada; su uso como asistente general no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Cloudflare/clairic-flash.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Brooooooklyn/Clairic-Flash-NVFP4-MXFP8
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Runtime mlx-node: https://github.com/mlx-node/mlx-node
