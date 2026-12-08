# fastforks/siglip2-g16-384-fp16

## Resumen

siglip2-g16-384-fp16 es una conversion a float16 del checkpoint SigLIP 2 ViT-g/16 a resolucion 384, publicado originalmente por Google en timm como `vit_giantopt_patch16_siglip_384.v2_webli`. El modelo original es un codificador de vision y texto (vision-language encoder) de tipo SigLIP 2, disenado para producir representaciones conjuntas imagen-texto de alta calidad que sirven como base para tareas de recuperacion, clasificacion zero-shot y como torre visual en modelos multimodales. Esta version concreta la publica el proyecto fastforks, que se limita a convertir los pesos de float32 a float16 sin reentrenar ni modificar la arquitectura.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un lanzamiento de Google, sino de un artefacto derivado (una cuantizacion fp16) de un checkpoint ya existente. El repositorio tiene 2,3 GB frente a los 4,65 GB del original, lo que practicamente reduce a la mitad el espacio en disco y la memoria necesaria para cargar los pesos. La conversion preserva nombres de claves, formas y tensores enteros, y mantiene en float32 un subconjunto de 167 de los 498 tensores flotantes (estadisticas de normalizacion, embeddings de posicion y token, tensores 0-d/1-d y matrices sensibles a la precision).

Es, por tanto, un modelo de features (no generativo) pensado para extraer embeddings de imagen y texto. No incluye cabezas de generacion ni pipeline declarado en Hugging Face. Su utilidad practica depende de integrarse en un stack que sepa cargar safetensors con nombres de timm y aplicar la torre de texto correspondiente, que no forma parte de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) tipo SigLIP 2, patch 16, resolucion 384, con optimizador de parametros tipo giant (ViT-g), variante webli |
| Parametros totales | no disponible (el checkpoint pesa 2330,8 MB en fp16 y 4654,7 MB en fp32; el recuento exacto no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/texto por pares, no autoregresivo) |
| Tipos de cuantizacion | float16 (unica variante publicada en este repo); el original esta en float32 |
| Idiomas soportados | no disponible (entrenado sobre WebLI, multilingue en la practica pero sin listado declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`siglip2-g16-384-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un ViT de tipo SigLIP 2 con patch de 16x16 y entrada de 384x384, perteneciente a la familia de codificadores contrastivos imagen-texto de Google. SigLIP 2 sustituye la perdida sigmoidea original por una formulacion mejorada (SigLIP 2 combina perdida sigmoidea con tecnicas de entrenamiento tipo captioning y destilacion, segun la documentacion publica de la familia). El sufijo "webli" indica que el preentrenamiento se realizo sobre el dataset WebLI de Google, y "giantopt" hace referencia a la configuracion de optimizacion de parametros del ViT-gigante en timm. La variante `.v2` corresponde a la segunda generacion de SigLIP.

Sobre el entrenamiento no se aportan en esta informacion datos de numero de tokens, composicion del dataset ni si hubo RLHF o DPO; al ser un codificador contrastivo, no aplica un ajuste de preferencias. La innovacion tecnica de esta publicacion concreta es la conversion determinista a float16 mediante el script `convert_fp16.py` de fastforks (commit `5151c55e1`): cada valor float16 es el redondeo del float32 original, y se conservan en float32 los tensores cuya conversion introduciria error relativo superior a 1e-3 o valores fuera del rango representable (|x| > 65504). La verificacion reportada compara la salida del archivo fp16 contra el original en CUDA (RTX 5060 Ti, torch 2.14.1+cu130) y obtiene salidas identicas en modo portable y en modo kernels, con errores medios/maximos de 0,01693/0,1843 y 0,04305/0,4289 respectivamente sobre `last_hidden_state`.

## Capacidades

- Extraccion de embeddings de imagen a 384x384 con patch 16, utiles para similitud y recuperacion.
- Codificacion de texto emparejada (torre de texto SigLIP 2), aunque la torre de texto no se incluye en este repositorio y debe obtenerse del checkpoint base.
- Clasificacion zero-shot de imagenes mediante similitud coseno entre embeddings de imagen y de texto.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text-to-image retrieval).
- Base para tareas de vision-language: sirve como torre visual en pipelines multimodales que combinen este encoder con un decoder de lenguaje.
- No soporta tool calling ni function calling (no es un modelo generativo de instrucciones).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas explicitamente; hereda el comportamiento del preentrenamiento WebLI, pero no hay listado oficial de idiomas.
- No dispone de modo thinking, vision generativa, audio ni salida de texto libre.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes extrayendo embeddings con este encoder y recuperar por consulta textual usando la torre de texto de SigLIP 2; la resolucion 384 y el patch 16 ofrecen un buen equilibrio entre detalle y coste.
- Moderacion y filtrado de contenido visual: calcular similitud entre la imagen y un conjunto de prompts de texto predefinidos para clasificar categorias sin entrenar un clasificador especifico.
- Etiquetado zero-shot en pipelines de datos: generar etiquetas preliminares sobre grandes volumenes de imagenes antes de una revision humana, aprovechando que el modelo no requiere fine-tuning por categoria.
- Deduplicacion y clustering visual: agrupar imagenes por similitud de embeddings para limpiar datasets de entrenamiento o detectar duplicados casi identicos.
- Componente de torre visual en un sistema multimodal: conectar las features de imagen a un decoder de lenguaje para tareas de captioning o VQA, sustituyendo la torre visual de un modelo mayor por este encoder mas ligero en fp16.
- Recuperacion aumentada en asistentes sobre documentacion grafica: indexar capturas, diagramas o fotos de producto y recuperar la imagen relevante ante una consulta en lenguaje natural.
- Prototipado en una sola GPU consumer: al ocupar 2,3 GB en fp16, permite cargar el modelo completo en tarjetas de 8 GB o superiores y experimentar con recuperacion y clasificacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion de equivalencia numerica entre el archivo fp16 y el original float32:

| Modo | Error medio / maximo (last_hidden_state) | Salida fp16 vs original | Resultado |
|---|---|---|---|
| portable | 0,01693 / 0,1843 (cota 0,026 / 0,28) | identica | PASS |
| kernels | 0,04305 / 0,4289 (cota 0,065 / 0,65) | identica | PASS |

No se aportan cifras de MMLU, HumanEval, GSM8K ni de recuperacion (Recall@k) para el modelo base en esta informacion.

## Requisitos de hardware

- VRAM estimada: unos 2,3 GB solo para los pesos en fp16; con activaciones y buffers de inferencia a 384x384, el consumo realista parte de 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia comoda; RTX 3060/4060/5060 Ti, RTX 4090, A100, H100. En A100/H100 se puede aumentar el batch para throughput alto.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas; en 6 GB puede requerir batch pequeno o resolucion reducida.
- Opciones de despliegue: carga directa con timm y `load_state_dict` (el archivo es safetensors plano con nombres de timm); tambien via fastforks, que lo usa directamente cuando el modelo corre en fp16 sobre CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; la verificacion se realizo en una RTX 5060 Ti pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-g16-384-fp16 (este) | no disponible (ViT-g) | 384x384, patch 16 | safetensors fp16 (2,3 GB) | Apache-2.0 | Hugging Face, 0 descargas |
| timm/vit_giantopt_patch16_siglip_384.v2_webli (base) | no disponible (ViT-g) | 384x384, patch 16 | safetensors fp32 (4,65 GB) | Apache-2.0 | Hugging Face (timm) |
| SigLIP 2 variantes menores (p. ej. base/large) | no disponible | 256/384 | safetensors | Apache-2.0 | Hugging Face (timm / Google) |

Los datos de parametros exactos y de rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la comparativa se limita a tamano de checkpoint, formato y licencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; solo embeddings. No debe evaluarse como un LLM.
- La torre de texto de SigLIP 2 no se incluye en este repositorio; sin ella no se pueden hacer comparaciones imagen-texto.
- La conversion fp16 introduce un error pequeno pero no nulo (hasta 0,4289 de error maximo en modo kernels sobre `last_hidden_state`); para tareas de altisima precision puede ser preferible el checkpoint float32 original.
- Riesgo de sesgo heredado del dataset WebLI, que no se documenta en esta informacion; puede reflejar sesgos de representacion de la web.
- No hay listado oficial de idiomas soportados; el rendimiento multilingue no esta garantizado ni medido.
- Licencia Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales y la conversion es de los mantenedores de fastforks; se debe conservar el aviso `NOTICE`.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, lo que desaconseja usarlo en produccion sin verificar la equivalencia por cuenta propia.
- fastforks no esta afiliado a los autores del modelo base; la trazabilidad depende de la verificacion publicada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/siglip2-g16-384-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_giantopt_patch16_siglip_384.v2_webli
- Commit del modelo base referenciado: https://huggingface.co/timm/vit_giantopt_patch16_siglip_384.v2_webli/tree/4776c4a3e299fc5c8545608474c92d8b3a748040
- Proyecto fastforks: https://github.com/kleinicke/fastforks
- Referencia de licencia en timm (ejemplo de checkpoint SigLIP): https://huggingface.co/timm/vit_base_patch16_siglip_256.v2_webli
