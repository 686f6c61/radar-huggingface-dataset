# lcxrocks/RGE-Qwen2-VL-2B

## Resumen

RGE-Qwen2-VL-2B es un modelo de embeddings multimodales desarrollado por lcxrocks (con el codigo de referencia alojado en el repositorio MCG-NJU/RGE) que parte del backbone Qwen2-VL-2B-Instruct. Implementa la tecnica Reasoning Guided Embeddings (RGE) descrita en el paper arXiv:2511.16150, cuyo objetivo es mejorar la recuperacion multimodal (texto-imagen e imagen-texto) aprovechando el razonamiento explicito del modelo antes de generar el embedding final. La idea central es condicionar el embedding de la consulta en una racionalizacion generada solo a partir de la propia consulta, evitando asi la fuga de informacion objetivo durante el entrenamiento contrastivo.

El modelo se ha afinado sobre el conjunto de entrenamiento MMEB-V2, un benchmark de referencia para evaluacion de embeddings multimodales. Con 2.441.508.352 parametros (aproximadamente 2,44 mil millones), se posiciona en la gama de modelos pequenos, lo que facilita su despliegue en una unica GPU. La salida no es texto generativo sino un vector de embedding extraido del token especial `<emb>`, por lo que su uso principal es la recuperacion semantica y el ranking de candidatos.

Es relevante ahora porque propone un enfoque novedoso para embeddings multimodales: en lugar de entrenar un encoder puro, reutiliza las capacidades de razonamiento de un MLLM para enriquecer la representacion de la consulta. Esto puede traducirse en mejoras de recuperacion en escenarios donde la consulta requiere interpretacion visual compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), vision-language model con extraccion de embeddings |
| Parametros totales | 2.441.508.352 (aprox. 2,44 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2-VL-2B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta. La innovacion de RGE consiste en que, para cada consulta, el modelo genera primero una racionalizacion (rationale) a partir unicamente de la consulta y, a continuacion, produce el embedding final condicionado por esa racionalizacion. El embedding se extrae de la ultima posicion oculta correspondiente al token especial `<emb>`, que se anade al final del prompt. Este diseno evita que el modelo "vea" la respuesta objetivo durante el entrenamiento contrastivo, mitigando el target leakage.

El entrenamiento se realizo sobre el conjunto de entrenamiento de MMEB-V2, siguiendo el paradigma de aprendizaje contrastivo tipico de los modelos de recuperacion. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El paper de referencia (arXiv:2511.16150) contiene los detalles metodologicos completos.

## Capacidades

- Generacion de embeddings multimodales para recuperacion texto-imagen e imagen-texto.
- Razonamiento explicito previo a la generacion del embedding (generacion de una racionalizacion a partir de la consulta).
- Procesamiento de imagenes y texto de forma conjunta mediante el backbone Qwen2-VL.
- Extraccion de embeddings normalizados para calculo de similitud coseno y ranking de candidatos.
- Capacidad de generar texto (heredada del modelo base Qwen2-VL-2B-Instruct), aunque el uso previsto es la extraccion de embeddings.
- Soporte de plantillas de chat y tokens especiales (`<emb>`, `<|im_end|>`) para control del flujo de inferencia.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Recuperacion multimodal en buscadores de imagenes: el modelo genera embeddings de consultas en lenguaje natural y de imagenes candidatas para ordenar resultados por similitud semantica, aprovechando la racionalizacion para consultas visuales complejas.
- Sistemas de pregunta-respuesta sobre imagenes (visual QA con recuperacion): dado un par imagen-pregunta, se generan embeddings de respuestas candidatas y se selecciona la mas probable mediante similitud coseno.
- Moderacion de contenido asistida: comparar imagenes o descripciones con un conjunto de referencias etiquetadas para detectar contenido similar a casos conocidos.
- Recomendacion de productos visuales: indexar catalogos de imagenes de producto y recuperar los mas relevantes para una consulta textual del usuario.
- Busqueda en archivos multimedia: indexar imagenes de una organizacion y permitir consultas en lenguaje natural con recuperacion por embedding.
- Evaluacion de sistemas de recuperacion: servir como modelo de referencia para medir la calidad de pipelines de retrieval multimodal en benchmarks tipo MMEB-V2.
- Clasificacion zero-shot por similitud: comparar la representacion de una imagen con descripciones textuales de clases para asignar etiquetas sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de referencia (arXiv:2511.16150) y el repositorio MCG-NJU/RGE pueden contener las metricas de evaluacion sobre MMEB-V2, pero no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5 GB solo para los pesos (2,44 B parametros x 2 bytes), mas memoria para activaciones, imagenes y cache; en la practica se recomienda al menos 8-10 GB.
- GPU recomendadas: A100, H100 o similares para produccion; RTX 4090, RTX 3090 o GPUs con 12 GB o mas para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM o superiores (por ejemplo RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (version 4.57.6 segun el ejemplo), con `attn_implementation="sdpa"`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RGE-Qwen2-VL-2B | 2,44 B | no disponible | Embeddings multimodales con razonamiento | no disponible | Hugging Face |
| Qwen2-VL-2B-Instruct (base) | ~2,2 B | no disponible | VLM generativo | Apache 2.0 (segun modelo base) | Hugging Face |
| CLIP ViT-L/14 | ~0,43 B | 77 tokens | Embeddings imagen-texto | MIT (segun variante) | Hugging Face / OpenAI |

La comparativa con CLIP es orientativa: RGE parte de un MLLM de mayor tamano y anade razonamiento explicito, mientras que CLIP es un encoder dual mas ligero y sin generacion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor o al repositorio.
- El modelo esta disenado para extraccion de embeddings, no como generador de texto de proposito general; usarlo como chatbot no es su objetivo.
- Riesgo de alucinacion en la fase de generacion de la racionalizacion, que puede degradar la calidad del embedding si la consulta es ambigua.
- La longitud de contexto no esta documentada; consultas o imagenes muy largas pueden truncarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.
- Depende de una version concreta de transformers (4.57.6) y de tokens especiales (`<emb>`) cuyo manejo incorrecto rompe la extraccion del embedding.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que la calidad real frente a alternativas no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/lcxrocks/RGE-Qwen2-VL-2B
- Paper: https://arxiv.org/abs/2511.16150
- Codigo: https://github.com/MCG-NJU/RGE
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
