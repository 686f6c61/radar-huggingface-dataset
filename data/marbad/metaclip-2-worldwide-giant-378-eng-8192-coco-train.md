# MarBad/metaclip-2-worldwide-giant-378-eng-8192-coco-train

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-8192-coco-train es un derivado de facebook/metaclip-2-worldwide-giant-378, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado en la familia MetaCLIP 2. La modificacion consiste en un recorte del vocabulario del tokenizador de texto: se conservan 8.192 tokens seleccionados a partir de las frecuencias observadas en el split coco-train, en lugar del vocabulario completo del modelo base. El resto de los pesos es identico al original, de modo que cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido produce exactamente los mismos embeddings que el modelo de referencia.

El modelo tiene 2.487.597.696 parametros (segun los safetensors del repositorio), un tamano de repositorio de 10 GB y emplea la arquitectura ViT-g/14 con cabezal de texto tipo transformer, habitual en la familia MetaCLIP. La relevancia de esta variante es practica: reduce el coste de memoria del embedding de texto y acelera el tokenizado en pipelines de recuperacion o clasificacion zero-shot donde el vocabulario completo es innecesario, manteniendo la fidelidad numerica del modelo base para el subconjunto de tokens conservado.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin licencia declarada y sin idiomas declarados. No es un modelo generativo: es un encoder dual imagen-texto orientado a tareas de representacion, similitud y recuperacion multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/14 (vision) + transformer de texto, contraste imagen-texto tipo CLIP (MetaCLIP 2) |
| Parametros totales | 2.487.597.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (la variante recorta el vocabulario con datos en ingles, coco-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de facebook/metaclip-2-worldwide-giant-378: un encoder de vision ViT-g/14 (variante "giant" con parche de 14 px y resolucion de entrada de 378 px) emparejado con un encoder de texto transformer, entrenados con objetivo contrastivo sobre pares imagen-texto. El modelo base MetaCLIP 2 se entrena con curado de datos a escala web y una distribucion de conceptos equilibrada, segun la documentacion de Meta.

Esta variante concreta no reentrena el modelo: aplica un recorte de vocabulario (vocabulary trimming). Se seleccionan 8.192 tokens a partir de los tokens mas frecuentes en coco-train y se reconstruye la matriz de embeddings de texto para ese subconjunto. El autor afirma que los textos enteramente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que la base, lo que implica que el recorte es una operacion de indexado y no una alteracion de los pesos retenidos. No se documentan datos de entrenamiento adicionales, ni RLHF, ni DPO, ni innovaciones como decodificacion especulativa (no aplica a un modelo contrastivo).

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings normalizados de imagen y de texto en un espacio comun para similitud coseno.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text-to-image retrieval).
- Ranking y filtrado de pares imagen-texto por relevancia semantica.
- Extraccion de caracteristicas visuales para pipelines downstream (deteccion, segmentacion, clustering).
- Tokenizado de texto con vocabulario reducido a 8.192 tokens (frente al vocabulario completo del base).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan embeddings de imagen con el encoder visual y se consultan con embeddings de texto; el vocabulario reducido abarata el tokenizado en consultas en ingles sobre dominios similares a COCO.
- Etiquetado zero-shot de un dataset de imagenes: se construyen prompts por clase y se asigna la clase de mayor similitud; util para preetiquetar grandes volumenes antes de anotacion humana.
- Filtrado de calidad de pares imagen-texto en un pipeline de datos: se descartan pares con baja similitud coseno antes de alimentar un entrenamiento posterior.
- Moderacion y deduplicacion multimodal: se agrupan imagenes casi duplicadas o se detectan captions incoherentes comparando embeddings.
- Recuperacion aumentada en aplicaciones de busqueda visual: integracion del encoder como servicio de embeddings en un motor vectorial (FAISS, Milvus, Qdrant).
- Investigacion en eficiencia de tokenizadores: el modelo sirve como caso controlado para medir el impacto del recorte de vocabulario en tareas de recuperacion, al mantener los pesos del base.
- Prototipado de sistemas de recomendacion visual: similitud entre imagen de producto y descripcion textual para generar candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de recuperacion (Recall@k), zero-shot ImageNet ni comparaciones numericas frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 5 GB solo para pesos (2.487.597.696 parametros x 2 bytes), mas activaciones; en la practica, entre 6 y 10 GB segun tamano de batch y resolucion de entrada (378 px).
- VRAM estimada en fp32: en torno a 10 GB solo para pesos.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y serving de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en fp16 con batches moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 con batch pequeno; en 4-6 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, TensorRT, y servicios de embeddings propios; vLLM, llama.cpp y Ollama no aplican a un encoder contrastivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-8192-coco-train | 2.487.597.696 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-giant-378 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens de texto | MIT (pesos originales) | Amplia |
| SigLIP (Google) | ~400 M a ~1 B segun variante | no disponible | Apache 2.0 en variantes abiertas | Amplia |

La comparativa con alternativas es orientativa: no se dispone de datos de rendimiento del modelo evaluado ni del base en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos con tokens fuera del subconjunto conservado; el autor solo garantiza equivalencia para textos totalmente cubiertos.
- La seleccion de tokens se hizo sobre coco-train en ingles, lo que sesga el vocabulario hacia dominios y lenguaje de COCO; el comportamiento multilingue no esta documentado.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base facebook/metaclip-2-worldwide-giant-378.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en similitud coseno y de sesgos heredados del dataset de entrenamiento del base.
- Sin model card extendida, sin metricas y con cero descargas: madurez y soporte comunitario nulos.
- No apto para generacion de texto, codigo, matematicas ni tareas de agente.
- El contexto de texto del encoder de CLIP suele estar limitado a secuencias cortas; no se especifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- Repositorio de MetaCLIP (Meta): https://github.com/facebookresearch/MetaCLIP
- Paper MetaCLIP 2: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
