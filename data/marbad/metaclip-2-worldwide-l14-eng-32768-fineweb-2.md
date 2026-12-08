# MarBad/metaclip-2-worldwide-l14-eng-32768-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-l14-eng-32768-fineweb-2 es un derivado de facebook/metaclip-2-worldwide-l14 en el que se ha recortado el vocabulario del tokenizador y de la torre de texto a 32.768 tokens, seleccionados por frecuencia sobre el corpus fineweb-2 en ingles. El resto de los pesos (torre de vision, proyecciones y el resto de la arquitectura CLIP) permanece identico al modelo base. Lo publica el usuario MarBad como experimento de "vocabulary trimming" orientado a reducir el coste del embedding de texto y a especializar el tokenizador en un unico idioma.

El modelo base, MetaCLIP 2 worldwide de Meta (facebook), es un modelo vision-lenguaje tipo CLIP entrenado con pares imagen-texto a escala web y multilingue, pensado para tareas de representacion conjunta: clasificacion zero-shot, retrieval imagen-texto, generacion de embeddings para busqueda semantica y como encoder visual en pipelines multimodales. La variante L/14 indica arquitectura ViT-Large con parches de 14x14.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada mas alla de una nota breve, y sin licencia declarada en el repositorio. No es un modelo generativo de texto ni un LLM conversacional: es un encoder contrastivo imagen-texto. Cualquier evaluacion de produccion debe hacerse contra el modelo base de Meta, ya que este derivado solo cambia el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto, ViT-L/14 (torre de vision) + transformer de texto |
| Parametros totales | 414.836.992 (segun safetensors del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base usa ventanas de texto cortas, tipicamente 77 tokens, pero no confirmado aqui) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, sin GGUF publicado |
| Idiomas soportados | ingles (vocabulario recortado sobre fineweb-2 en ingles); el base es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Modelo base | facebook/metaclip-2-worldwide-l14 |
| Vocabulario | 32.768 tokens (recortado desde el del base) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base MetaCLIP 2 worldwide L/14: un encoder de vision tipo ViT-Large con parches de 14x14 y un encoder de texto transformer, alineados mediante un objetivo contrastivo de similitud imagen-texto. El entrenamiento original de MetaCLIP 2 se basa en pares imagen-texto a escala web con curado de datos y, segun la documentacion publica de Meta, incorpora datos multilingues para la variante "worldwide". Esta ficha no dispone de los detalles exactos de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La unica modificacion de este checkpoint es el recorte del vocabulario: se conservan 32.768 tokens seleccionados por frecuencia sobre fineweb-2 en ingles y se eliminan el resto, ajustando en consecuencia la matriz de embeddings de la torre de texto. El autor afirma que los textos integramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base; es decir, no hay reentrenamiento de las torres, solo una poda del espacio de tokens y la reindexacion de embeddings asociada. No se documenta en la informacion disponible si se realizo algun ajuste fino posterior ni como se tratan los tokens fuera de vocabulario.

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para similitud coseno y retrieval.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Busqueda semantica imagen-a-texto y texto-a-imagen sobre indices vectoriales.
- Representacion visual para pipelines multimodales (por ejemplo, como encoder de vision en sistemas VLM).
- Capacidades multilingues: limitadas en este derivado al vocabulario ingles recortado; el base es multilingue.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje generativo.
- No dispone de modo thinking, vision generativa, audio ni salida de texto libre mas alla de los embeddings.

## Casos de uso

- Busqueda de imagenes por descripcion textual en un catalogo interno: se indexan embeddings de imagen con la torre de vision y se consultan con embeddings de texto; el recorte de vocabulario reduce el coste de la torre de texto en el servicio de consulta.
- Clasificacion zero-shot de imagenes en un pipeline de moderacion o etiquetado: se comparan embeddings de imagen contra prompts de clase, sin necesidad de entrenar un clasificador especifico.
- Deduplicacion y clustering de imagenes: se agrupan embeddings visuales para detectar near-duplicates en un almacen de assets.
- Filtrado de datasets de imagen-texto: se puntua la coherencia entre pares con similitud contrastiva antes de entrenar otros modelos.
- Prototipado de recomendacion visual: se construye un espacio comun usuario-item a partir de descripciones e imagenes para un motor de recomendacion inicial.
- Baseline de investigacion en eficiencia de tokenizadores: sirve para medir el impacto del recorte de vocabulario en tareas de retrieval frente al modelo base de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de retrieval, zero-shot ni comparaciones con el modelo base; la unica afirmacion es la equivalencia de vectores para textos cubiertos por el vocabulario recortado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,7 GB de pesos mas activaciones; en fp16/bf16 aproximadamente 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas.
- Opciones de despliegue: transformers con safetensors; no hay GGUF ni soporte documentado en llama.cpp u Ollama (no aplica a un encoder CLIP). Para servir embeddings a escala, usar un framework de inferencia tipo TorchServe o un servicio propio con batching.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-32768-fineweb-2 | 414,8 M | no disponible | ingles (vocab recortado) | no disponible | Derivado de investigacion, 0 descargas |
| facebook/metaclip-2-worldwide-l14 | no disponible en esta ficha | no disponible | multilingue | no disponible | Modelo base oficial de Meta |
| openai/clip-vit-large-patch14 | ~428 M | 77 tokens (tipico) | ingles | MIT (segun publicacion de OpenAI) | Referencia clasica de CLIP ViT-L/14 |
| laion/CLIP-ViT-L-14-laion2B-s32B-b82K | ~428 M | 77 tokens (tipico) | ingles | no disponible | Alternativa open de CLIP entrenada en LAION-2B |

La comparacion con el base de Meta es la mas directa: este checkpoint solo cambia el vocabulario, por lo que en tareas con textos fuera del vocabulario recortado el comportamiento puede degradarse respecto al base.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin verificar la licencia del modelo base de Meta.
- Vocabulario limitado al ingles y recortado por frecuencia sobre fineweb-2: textos con tokens poco frecuentes, jerga tecnica, nombres propios o idiomas distintos del ingles pueden quedar fuera de vocabulario y degradar los embeddings de texto.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; cualquier uso como LLM es un error de categoria.
- Riesgo de sesgos heredados: al no reentrenarse, conserva los sesgos del dataset de entrenamiento del base (pares imagen-texto web), incluidos sesgos de genero, raza y geografia.
- Riesgo de alucinacion en el sentido de falsos positivos en retrieval: similitudes altas entre pares no relacionados son posibles, especialmente con prompts ambiguos.
- Cero descargas y cero likes: sin validacion de la comunidad; no hay evidencia de calidad mas alla de la afirmacion del autor.
- Sin benchmarks publicados ni comparacion cuantitativa con el base; no se recomienda para produccion sin evaluacion propia.
- El autor no documenta el tratamiento de tokens fuera de vocabulario ni el impacto en la matriz de embeddings de la torre de texto.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
- Repositorio de MetaCLIP (Meta): https://github.com/facebookresearch/MetaCLIP
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
