# fastforks/siglip2-b16-512-fp16

## Resumen

siglip2-b16-512-fp16 es una conversion a float16 del checkpoint SigLIP 2 ViT-B/16 con resolucion de 512 pixeles, publicado originalmente por Google en timm bajo el identificador `timm/vit_base_patch16_siglip_512.v2_webli`. El modelo es un codificador de vision (image encoder) de tipo Vision Transformer con patch size 16, pensado para extraccion de caracteristicas visuales y para tareas de vision-lenguaje cuando se empareja con un codificador de texto. Esta version concreta la mantiene el proyecto fastforks, que se limita a reducir la precision de los pesos de float32 a float16 sin reentrenar ni modificar la arquitectura.

La relevancia de esta ficha es acotada y conviene ser explicito: no se trata de un modelo nuevo ni de un ajuste fino, sino de un artefacto de pesos cuantizados a fp16 que ocupa 188,9 MB frente a los 374,1 MB del original. No incorpora decodificador de texto, no genera lenguaje y no soporta tool calling; es un componente de representacion visual que se usa dentro de pipelines multimodales o de recuperacion de imagenes. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-07.

El contexto de uso tipico es el de un encoder SigLIP 2 base que alimenta un modelo de lenguaje multimodal o un sistema de busqueda semantica de imagenes. La ventana de contexto en el sentido de longitud de secuencia de tokens no aplica igual que en un LLM: el modelo procesa una imagen de 512x512 dividida en parches de 16x16, lo que produce 1024 tokens visuales de entrada al transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, patch size 16, SigLIP 2 |
| Parametros totales | no disponible (repo de 188,9 MB en fp16, coherente con un ViT-B de ~93 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; entrada de imagen 512x512 con parches 16x16 (1024 tokens visuales) |
| Tipos de cuantizacion | float16 (55 de 162 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (encoder visual, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`siglip2-b16-512-fp16.safetensors`) |
| Tamano del checkpoint | 188.889.400 bytes (188,9 MB) |
| SHA-256 | `cbc962d9bb7d80ff1118da808c5c488555bfa17a29698a8b85f30d455663e248` |
| Modelo base | `timm/vit_base_patch16_siglip_512.v2_webli` (revision `3c4b2d3989d7cfae00a09fff172c0a6cf8cbb32a`) |
| Libreria | fastforks |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de SigLIP 2 en configuracion base con patch size 16 y resolucion de entrada 512x512. SigLIP 2 es la segunda generacion del enfoque Sigmoid Loss for Language-Image Pre-training de Google, que sustituye la perdida contrastiva softmax de CLIP por una perdida sigmoide por pares, lo que permite entrenar con batches mayores y mejora la calidad de los embeddings imagen-texto. El checkpoint `webli` indica que el preentrenamiento se realizo sobre el dataset WebLI, un corpus web multilingue a gran escala. No se dispone en la informacion proporcionada del numero exacto de tokens de imagen vistos, de la composicion detallada del dataset ni de si hubo etapas de ajuste fino posteriores al preentrenamiento contrastivo.

La innovacion tecnica de esta publicacion concreta no esta en el modelo sino en el proceso de conversion. fastforks convierte cada valor float32 a float16 por redondeo, pero mantiene en float32 107 de los 162 tensores flotantes: estadisticas de normalizacion, embeddings de posicion y de tokens, tensores de dimension 0 y 1, y cualquier matriz que float16 alteraria de forma apreciable (valores con magnitud superior a 65504 o error relativo mayor que 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian. El script `convert_fp16.py` es determinista. La verificacion reportada compara la salida del archivo fp16 con la del original en CUDA sobre una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, y ambas son identicas en modo portable y en modo kernels, con errores medios y maximos de `last_hidden_state` de 0,01141 / 0,04365 en modo portable y 0,0262 / 0,1006 en modo kernels, dentro de los limites del test golden.

## Capacidades

- Extraccion de caracteristicas visuales: genera embeddings de imagen de 512x512 listos para tareas de retrieval, clasificacion lineal o clustering.
- Representacion imagen-texto: al ser un encoder SigLIP 2, sus embeddings estan alineados con los de un codificador de texto SigLIP 2 compatible, lo que permite similitud coseno entre imagen y texto.
- Base para modelos multimodales: se usa como torre de vision en arquitecturas tipo LLaVA, PaliGemma o similares que emparejan un encoder visual con un LLM.
- Clasificacion zero-shot: mediante prompts de texto y comparacion de embeddings, sin reentrenamiento.
- Busqueda semantica de imagenes: indexacion vectorial de un catalogo de imagenes y consulta por texto o por imagen.
- Sin generacion de texto: el modelo no produce lenguaje, no tiene cabeza de lenguaje y no soporta tool calling ni razonamiento multi-paso.
- Sin capacidades de audio ni de video nativas en esta configuracion.
- Capacidades multilingues: no disponibles como tales; el componente multilingue de SigLIP 2 reside en el encoder de texto, no en este checkpoint.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se extraen embeddings de 512 dimensiones (segun la configuracion base de SigLIP 2) para cada imagen y se indexan en una base vectorial como FAISS o pgvector; las consultas en lenguaje natural se codifican con el encoder de texto SigLIP 2 correspondiente y se recuperan las imagenes mas proximas por similitud coseno.
- Moderacion de contenido visual: se entrena un clasificador lineal ligero sobre los embeddings congelados del encoder para detectar categorias prohibidas, lo que requiere mucho menos datos y computo que un ajuste fino completo del modelo.
- Torre de vision en un VLM: se conecta la salida del encoder a un proyector y a un LLM para construir un asistente que responda preguntas sobre imagenes; el checkpoint fp16 reduce a la mitad la memoria del componente visual.
- Deduplicacion y agrupamiento de imagenes: se calculan embeddings de un corpus y se aplica clustering (k-means, HDBSCAN) para agrupar imagenes visualmente similares, util en gestion de activos digitales o en limpieza de datasets de entrenamiento.
- Etiquetado automatico de imagenes a escala: se compara el embedding de cada imagen contra un vocabulario de etiquetas codificadas como texto y se asignan las mas probables, lo que sirve para preanotar datasets antes de una revision humana.
- Recuperacion aumentada para agentes: un agente que necesita consultar documentacion visual o capturas de pantalla puede usar el encoder para recuperar la imagen relevante antes de pasarsela a un LLM con vision.
- Filtrado de calidad en pipelines de datos: se descartan imagenes duplicadas, corruptas o fuera de dominio comparando su embedding contra un conjunto de referencia, integrado en un pipeline de preprocesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de equivalencia numerica entre el archivo fp16 y el original float32, resumida en la tabla siguiente.

| Modo | Error medio / maximo de `last_hidden_state` (este archivo) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,01141 / 0,04365 (limite 0,018 / 0,066) | 0,01141 / 0,04365 (limite 0,018 / 0,066) | identica | PASS |
| kernels | 0,0262 / 0,1006 (limite 0,04 / 0,16) | 0,0262 / 0,1006 (limite 0,04 / 0,16) | identica | PASS |

No se aportan cifras de ImageNet, COCO retrieval, zero-shot classification ni de ningun otro benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 188,9 MB en disco; en memoria, con activaciones para un batch pequeno a 512x512, se puede estimar un consumo del orden de 1 a 2 GB, aunque no se dispone de una medicion publicada en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con soporte de float16, incluidas RTX 3060, RTX 4060, RTX 4090, RTX 5060 Ti (usada en la verificacion), A100 y H100. El modelo es pequeno y no requiere GPU de datacenter.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 4 GB de VRAM.
- Despliegue: el archivo es safetensors plano cargable con `load_state_dict`, que convierte los tensores fp16 al dtype del modelo. La model card indica que fastforks lo usa directamente cuando el modelo corre en float16 en CUDA. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un encoder visual de este tipo.
- Latencia y throughput: no disponibles. La verificacion se realizo sobre una RTX 5060 Ti pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fastforks/siglip2-b16-512-fp16 | ViT-B/16 (~93 M, no confirmado) | 512x512 | Apache-2.0 | safetensors fp16 (188,9 MB) | Conversion fp16 del checkpoint timm |
| timm/vit_base_patch16_siglip_512.v2_webli | ViT-B/16 (~93 M, no confirmado) | 512x512 | Apache-2.0 | safetensors fp32 (374,1 MB) | Modelo original, sin conversion |
| SigLIP 2 ViT-B/16 a 256 px (variante de la familia) | ViT-B/16 | 256x256 | Apache-2.0 | safetensors | Menor resolucion, menor coste por imagen; datos de rendimiento no disponibles en esta ficha |
| CLIP ViT-B/16 de OpenAI | ViT-B/16 (~86 M) | 224x224 | MIT | safetensors / PyTorch | Referencia clasica de vision-lenguaje; sin datos comparativos en la informacion disponible |

No se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa fiable entre estas opciones dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas por si solo y no soporta tool calling, agentes ni razonamiento multi-paso. Cualquier expectativa de ese tipo es un error de uso.
- Sesgos: al derivar de un preentrenamiento sobre WebLI, hereda los sesgos de representacion del corpus web, incluyendo sesgos de genero, etnia y geografia. No se documentan evaluaciones de sesgo en la informacion disponible.
- Alucinacion: no aplica en el sentido de generacion de texto, pero los embeddings pueden producir similitudes espurias entre imagenes y textos no relacionados; conviene calibrar umbrales por dominio.
- Limitaciones de contexto e idioma: la resolucion de entrada esta fijada en 512x512; imagenes muy pequenas o con texto fino pueden perder detalle. El soporte multilingue depende del encoder de texto emparejado, no de este checkpoint.
- Licencia: Apache-2.0 permite uso comercial, pero los derechos de autor siguen siendo de los autores originales; la conversion fp16 la mantienen los responsables de fastforks. El repo incluye `NOTICE` describiendo el cambio, requisito habitual de Apache-2.0.
- Reputacion del artefacto: 0 descargas y 0 likes, creado y actualizado el mismo dia, sin pipeline declarado. Es un artefacto de conveniencia, no un checkpoint de referencia; para produccion conviene partir del original de timm o verificar la equivalencia por cuenta propia.
- Precaucion con la fecha: la fecha de creacion indicada (2026-12-07) es posterior a la fecha habitual de publicacion de SigLIP 2; conviene confirmar la procedencia y la integridad del archivo mediante el SHA-256 antes de desplegarlo.
- Mezcla de precisiones: al mantener 107 tensores en float32, el ahorro de memoria es menor que el de una conversion fp16 completa; no debe asumirse que todo el modelo corre en fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/siglip2-b16-512-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_base_patch16_siglip_512.v2_webli
- Revision concreta del modelo base: https://huggingface.co/timm/vit_base_patch16_siglip_512.v2_webli/tree/3c4b2d3989d7cfae00a09fff172c0a6cf8cbb32a
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
- Referencia de licencia en el re-host de timm: https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
