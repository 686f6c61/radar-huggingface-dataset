# mlx-community/Youtu-Embedding-fp16

## Resumen

Youtu-Embedding-fp16 es la conversion al formato MLX del modelo de embeddings Youtu-Embedding desarrollado por Tencent. Se trata de un modelo de representacion densa (embedding) orientado a recuperacion de informacion y similitud semantica, distribuido originalmente como modelo de sentence-transformers y adaptado aqui para ejecutarse de forma nativa en silicio Apple mediante la libreria mlx-embeddings. El modelo resuelve la tarea de generar vectores densos para consultas y documentos, de modo que la similitud coseno entre ellos permita ordenar pasajes por relevancia.

La relevancia de esta version concreta es practica: permite ejecutar un modelo de embeddings de 2.410 millones de parametros en Macs con chip Apple Silicon sin depender de CUDA ni de PyTorch, manteniendo una paridad numerica muy alta con el modelo original en fp16. Es un modelo bilingue chino-ingles, con licencia propia (youtu-embedding) que no es de codigo abierto permisivo, lo que condiciona su uso comercial.

El repositorio pesa 4,8 GB y los pesos se distribuyen en safetensors en precision fp16. La model card documenta una verificacion de paridad frente al modelo oficial en PyTorch fp16 sobre 840 documentos de noticias (chino e ingles, hasta 1.000 caracteres) y 14 consultas de recuperacion, con una coincidencia top-1 del 100 por cien en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings basado en transformer; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.410.289.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso aplica max_length=1024 a documentos |
| Tipos de cuantizacion | fp16 (esta version); la model card menciona tambien una variante 8-bit con metricas de paridad |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | youtu-embedding (licencia propia de Tencent, etiquetada como "other") |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx / mlx-embeddings |
| Modelo base | tencent/Youtu-Embedding |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo original; se limita a indicar que se trata de un modelo de sentence-similarity y feature-extraction convertido desde tencent/Youtu-Embedding mediante `mlx_embeddings.convert` en fp16. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Toda esa informacion remite a la model card original de Tencent.

La innovacion tecnica relevante en esta version es el mecanismo de pooling con prefijo de instruccion: las consultas llevan un prefijo de instruccion que se excluye del pooling mediante el parametro `prompt_length`, mientras que los documentos se codifican sin prefijo. Este diseno, habitual en modelos de embeddings de recuperacion asimetrica, permite que la representacion de la consulta capture la intencion de busqueda sin contaminar el vector con el texto de la instruccion. La conversion elimina `auto_map` de `config.json` y los ficheros `configuration_youtu.py` y `modeling_youtu.py`, ya que MLX no los ejecuta y su presencia forzaba a `transformers` a solicitar `trust_remote_code` al cargar el tokenizador.

## Capacidades

- Generacion de embeddings densos para consultas y documentos, orientados a similitud coseno y recuperacion.
- Recuperacion de informacion asimetrica: prefijo de instruccion en consultas excluido del pooling, documentos sin prefijo.
- Similitud semantica entre pares de textos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para pipelines de clasificacion, clustering o deduplicacion aguas abajo.
- Soporte bilingue chino-ingles.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de tensores MLX en el tokenizador (`return_tensors="mlx"`).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica bilingue chino-ingles: indexar un corpus de documentos con `generate(...)` y codificar la consulta con el prefijo de instruccion y `prompt_length`, para despues ordenar por producto escalar. Adecuado por su paridad top-1 del 100 por cien con el modelo original en fp16.
- Motor RAG en aplicaciones locales para Mac: generar embeddings de fragmentos de documentacion y recuperar los pasajes mas relevantes antes de pasarlos a un LLM, todo sin salir del equipo.
- Deduplicacion y clustering de noticias: la model card valida el modelo sobre 840 documentos de noticias en chino e ingles, escenario directamente alineado con agrupar piezas periodisticas por similitud.
- Clasificacion de tickets o correos por similitud con prototipos: codificar cada categoria como documento y asignar la etiqueta del vecino mas cercano.
- Filtrado de candidatos en pipelines de moderacion o curacion de contenido: recuperar primero por embedding y aplicar despues un modelo mas costoso solo a los mejores candidatos.
- Evaluacion de calidad de traduccion o parafrasis: comparar la similitud coseno entre original y variante como metrica auxiliar.
- Prototipado rapido en entornos Apple: al requerir solo MLX y el fork de mlx-embeddings con soporte Youtu, permite montar un servicio de embeddings local sin infraestructura CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, MTEB u otros) en la informacion disponible. La model card unicamente aporta una verificacion de paridad frente al modelo oficial en PyTorch fp16, medida sobre 840 documentos de noticias (chino e ingles, hasta 1.000 caracteres) y 14 consultas de recuperacion:

| Metrica | fp16 | 8-bit |
|---|---|---|
| Coseno de documentos, minimo / media | 0,99954 / 1,00009 | 0,99900 / 0,99967 |
| Coseno de consultas, minimo | 0,99977 | 0,99898 |
| Solapamiento top-10 | 1,00 | 0,98 |
| Coincidencia top-1 | 1,00 | 0,93 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos en fp16 ocupan aproximadamente 4,8 GB, por lo que se necesita un margen adicional para activaciones y tokenizacion; en la practica, un equipo con 8 GB de memoria unificada o mas deberia poder cargarlo.
- GPU recomendadas: no aplica CUDA; el modelo esta pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores). En GPUs NVIDIA no se puede usar esta conversion tal cual y habria que recurrir al modelo original de Tencent en PyTorch.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: MLX con mlx-embeddings. La model card advierte de que se requiere el soporte de Youtu-Embedding en mlx-embeddings (PR #90) y, hasta su publicacion, instalar desde la rama `add-youtu-embedding` del fork de Hu-Wentao. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| mlx-community/Youtu-Embedding-fp16 | 2.410.289.152 | no disponible (ejemplo con max_length=1024) | zh, en | youtu-embedding (propia) | safetensors MLX |
| tencent/Youtu-Embedding (original) | 2.410.289.152 | no disponible | zh, en | youtu-embedding (propia) | PyTorch / sentence-transformers |
| Alternativas de embeddings multilingues de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables adicionales con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia youtu-embedding: es una licencia propia de Tencent, no una licencia de codigo abierto permisiva; es imprescindible revisar los terminos del enlace de licencia antes de cualquier uso comercial.
- Solo cubre chino e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- La longitud de contexto no se declara de forma explicita; el ejemplo de la model card usa `max_length=1024` para documentos, por lo que textos mas largos pueden truncarse.
- Requiere un fork no publicado de mlx-embeddings (PR #90); hasta su merge, la instalacion depende de una rama de Git, lo que anade riesgo de mantenimiento en produccion.
- La paridad documentada se valida sobre un conjunto reducido (840 documentos y 14 consultas); no es una garantia de equivalencia en todos los dominios.
- La cuantizacion a 8-bit degrada la coincidencia top-1 al 93 por cien frente al 100 por cien del fp16, un factor a considerar si se prioriza el ahorro de memoria.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser un modelo de embeddings, el riesgo de alucinacion se traslada a la recuperacion de pasajes irrelevantes.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Youtu-Embedding-fp16
- Modelo base original: https://huggingface.co/tencent/Youtu-Embedding
- Licencia del modelo base: https://huggingface.co/tencent/Youtu-Embedding/blob/main/LICENSE
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Pull request con soporte Youtu-Embedding: https://github.com/Blaizzy/mlx-embeddings/pull/90
- Fork con la rama de soporte: https://github.com/Hu-Wentao/mlx-embeddings/tree/add-youtu-embedding
