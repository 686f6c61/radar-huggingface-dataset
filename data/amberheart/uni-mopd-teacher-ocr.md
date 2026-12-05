# AmberHeart/Uni-MOPD-Teacher-OCR

## Resumen

Uni-MOPD-Teacher-OCR es un especialista de dominio en comprension de documentos, OCR y graficos (charts), desarrollado por el grupo AmberHeart en el marco del proyecto Uni-MOPD. Se trata de uno de los cinco modelos "profesor" del banco de especialistas descrito en el articulo "Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists". Todos ellos parten del mismo checkpoint base, Qwen/Qwen3-VL-30B-A3B-Instruct, un modelo vision-lenguaje con arquitectura mixture-of-experts e instruido, y siguen rutas de post-entrenamiento distintas que terminan en aprendizaje por refuerzo sobre su propio dominio.

Este especialista concreto cubre la comprension de documentos, OCR y graficos, y segun la model card lidera su propio dominio entre los cinco especialistas del banco. Es relevante porque forma parte de una tecnica de destilacion multi-profesor on-policy (MOPD) que busca integrar capacidades especializadas en un unico modelo estudiante, y porque puede utilizarse de forma individual como extractor y razonador visual especializado en documentos.

El modelo se distribuye en formato safetensors con pesos en bfloat16, ocupa 62,2 GB en el repositorio y cuenta con 31.070.754.032 parametros totales segun los metadatos de safetensors. La licencia es Apache 2.0 y la libreria de referencia es transformers (version 4.57.1 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con mixture-of-experts (clase Qwen3VLMoeForConditionalGeneration) |
| Parametros totales | 31.070.754.032 |
| Parametros activos | no disponible (etiqueta A3B en el modelo base sugiere aproximadamente 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 14 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-VL-30B-A3B-Instruct: un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto y genera texto. Segun la model card, este especialista se obtiene mediante post-entrenamiento desde el checkpoint base compartido, siguiendo la ruta propia de su dominio (documentos, OCR y graficos) y culminando en una fase de aprendizaje por refuerzo sobre ese dominio. La variante Uni-MOPD-Teacher-OCR-Bank2, en cambio, parte de un SFT y RL exclusivamente del dominio OCR, mientras que este modelo inicia su RL desde un checkpoint SFT multi-dominio, lo que le otorga una cobertura mas amplia segun el autor.

El marco Uni-MOPD combina un "arranque fuerte" (una fusion uniforme sin entrenamiento de los especialistas del mismo modelo base) con una "receta simple" de destilacion on-policy multi-profesor: el estudiante genera respuestas a las consultas de entrenamiento y el profesor del dominio correspondiente las supervisa, usando muestreo uniforme de dominios y divergencia KL inversa sobre el vocabulario completo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles de la fase de RL (algoritmo, recompensas, hiperparametros).

## Capacidades

- Comprension de documentos: lectura y extraccion de contenido de imagenes de documentos, formularios y paginas escaneadas.
- OCR: reconocimiento de texto impreso en imagenes, presumiblemente en multiples idiomas aunque no se documenta la lista.
- Comprension de graficos: interpretacion de charts, ejes, leyendas y valores numericos representados.
- Generacion de texto y razonamiento multimodal a partir de imagenes y preguntas en lenguaje natural.
- Conversacion multi-turno con imagenes como entrada (pipeline image-text-to-text).
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, audio, etc.): no documentadas.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede recibir la imagen de un documento y extraer campos estructurados (importes, fechas, emisores) como texto, aprovechando su especializacion en OCR y comprension documental.
- Procesamiento de formularios administrativos: conversion de formularios escaneados en datos estructurados para su ingestion en sistemas de gestion, gracias a la capacidad de leer y razonar sobre la disposicion del documento.
- Extraccion de tablas de informes anuales: lectura de tablas y graficos financieros en PDFs renderizados como imagen para obtener series de datos y comentarios asociados.
- Analisis de graficos en articulos cientificos: interpretacion de figuras y charts en publicaciones para resumir tendencias o recuperar valores representados.
- Accesibilidad documental: generacion de descripciones textuales de documentos e infografias para lectores de pantalla, usando la entrada multimodal imagen-texto.
- Enriquecimiento de pipelines RAG: uso del modelo como extractor visual de contenido en un pipeline de recuperacion aumentada, convirtiendo paginas escaneadas en texto indexable antes de la busqueda.
- Moderacion y verificacion de documentos: comprobacion de coherencia entre el texto visible y los datos declarados en imagenes de documentos, apoyandose en el razonamiento multimodal del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62 GB solo para los pesos, mas memoria para el procesador de vision, cache KV y activaciones; en la practica se recomienda un minimo de 80 GB.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map="auto".
- Cabe en GPU de consumo: no en bfloat16; no se documentan cuantizaciones que permitan reducir el requisito a 24 GB o menos.
- Opciones de despliegue: transformers >= 4.57.1 (clase Qwen3VLMoeForConditionalGeneration); el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-MOPD-Teacher-OCR (este modelo) | 31,07 B | no disponible | Documentos, OCR y graficos | Apache 2.0 | Hugging Face y ModelScope |
| Uni-MOPD-Teacher-OCR-Bank2 | no disponible | no disponible | Documentos, OCR y graficos (SFT y RL solo de dominio) | Apache 2.0 | Hugging Face y ModelScope |
| Uni-MOPD-Teacher-STEM | no disponible | no disponible | Razonamiento STEM | Apache 2.0 | Hugging Face y ModelScope |
| Qwen/Qwen3-VL-30B-A3B-Instruct | no disponible en la informacion | no disponible | Vision-lenguaje general (modelo base) | no disponible en la informacion | Hugging Face |

Los datos de rendimiento comparativo entre estos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un especialista de dominio: su rendimiento fuera de documentos, OCR y graficos puede ser inferior al de un modelo generalista, aunque parte de un checkpoint SFT multi-dominio.
- Riesgo de alucinacion en la extraccion de texto y valores numericos de imagenes, especialmente con documentos de baja calidad, rotados o con tipografias poco habituales.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto, lo que impide garantizar el procesamiento de documentos muy extensos o de multiples imagenes por consulta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-30B-A3B-Instruct, que pueden imponer requisitos adicionales.
- El modelo tiene 0 likes y 116 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se publican benchmarks en la informacion disponible, por lo que no es posible verificar empiricamente las afirmaciones de liderazgo en su dominio.
- El requisito de memoria (aproximadamente 62 GB en bfloat16) limita su despliegue a infraestructura profesional.

## Enlaces

- Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Articulo: https://arxiv.org/abs/2611.34397
- Codigo: https://github.com/AmberHeart/Uni-MOPD
- Pagina del proyecto: https://amberheart.github.io/Uni-MOPD/
- Coleccion en Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Coleccion en ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Modelo unificado: https://huggingface.co/AmberHeart/Uni-MOPD
- Fusion inicial: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista VQA: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Especialista OCR alternativo: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista GUI: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
- Especialista embodied: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
