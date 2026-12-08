# MarBad/metaclip-2-worldwide-m16-384-eng-4096-coco-train

## Resumen

metaclip-2-worldwide-m16-384-eng-4096-coco-train es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje contrastivo (CLIP) multimodal de Meta. Lo publica el usuario MarBad en Hugging Face y su unica modificacion respecto al modelo base es el truncado del vocabulario del tokenizador de texto: se reduce a 4096 tokens seleccionados a partir de las frecuencias observadas en el split de entrenamiento de COCO (coco-train). El resto de los pesos y la arquitectura permanecen identicos a la base.

La relevancia de esta variante es de eficiencia: al recortar el vocabulario del codificador de texto se reduce el tamano de la matriz de embeddings y, con ello, el numero de parametros y la memoria necesaria para el modulo de texto, manteniendo (segun el autor) los mismos vectores de salida para cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido. Es un modelo de nicho pensado para pipelines de recuperacion o clasificacion imagen-texto en ingles sobre dominios cercanos a COCO.

El modelo es pequeno: 79.010.304 parametros en formato safetensors, con un repositorio de 0,3 GB. La informacion disponible no incluye resultados de evaluacion ni detalles sobre el proceso de seleccion de tokens mas alla de la mencion al corpus coco-train y al objetivo de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (torre de vision + torre de texto transformer), variante MetaCLIP 2 worldwide m16 384 |
| Parametros totales | 79.010.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada) |
| Idiomas soportados | ingles (vocabulario reducido a tokens de coco-train; la base es multilingue worldwide) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/metaclip-2-worldwide-m16-384: un codificador de imagen con parches de 16 px y resolucion de entrada de 384 px, y un codificador de texto transformer, entrenados con objetivo contrastivo imagen-texto al estilo CLIP. La variante "worldwide" de MetaCLIP 2 esta disenada para cubrir un espectro amplio de idiomas y conceptos, aunque en este derivado el vocabulario de texto se ha restringido al ingles.

La unica intervencion respecto a la base es el truncado del vocabulario: se conservan 4096 tokens seleccionados por frecuencia en el split de entrenamiento de COCO y se descartan el resto. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se documenta si hubo reentrenamiento, destilacion o ajuste fino adicional; la afirmacion del autor sugiere que no, que se trata de un recorte puro de la matriz de embeddings y del tokenizador. No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre el uso de RLHF o DPO (no aplicable en un modelo contrastivo).

## Capacidades

- Representacion conjunta imagen-texto para tareas de recuperacion (image retrieval y text retrieval) y similitud coseno entre pares.
- Zero-shot classification de imagenes mediante prompts de texto.
- Generacion de embeddings de imagen y de texto reutilizables en indices vectoriales.
- Capacidad multilingue limitada: el vocabulario reducido cubre principalmente tokens en ingles procedentes de COCO, por lo que el rendimiento fuera de ese dominio no esta garantizado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa, audio ni capacidades de agente.

## Casos de uso

- Busqueda de imagenes por texto en catalogos en ingles: se indexan embeddings de imagen y se consultan con embeddings de texto; el vocabulario reducido abarata la torre de texto y es suficiente para consultas cotidianas en ingles.
- Etiquetado zero-shot de imagenes en dominios cercanos a COCO (escenas cotidianas, objetos comunes): se construyen prompts por clase y se compara la similitud con el embedding de imagen.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes contra un conjunto fijo de categorias definidas en texto.
- Deduplicacion y clustering de imagenes: agrupacion por similitud de embeddings para limpiar datasets o detectar near-duplicates.
- Recuperacion multimodal en aplicaciones de comercio electronico en ingles: busqueda de productos por descripcion textual con un coste de inferencia bajo en la rama de texto.
- Prototipado e investigacion: su tamano (79 M de parametros, 0,3 GB) permite experimentar en una sola GPU consumer y comparar el efecto del truncado de vocabulario frente a la base.
- Evaluacion de sesgo y robustez en modelos CLIP con vocabulario restringido, como caso de estudio academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa unos 0,3 GB en safetensors (fp32 o fp16 segun el checkpoint); en la practica cabe en cualquier GPU con 2 GB o mas, incluidas integradas de gama alta.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo; una GPU consumer de gama baja es suficiente.
- Cabe en GPU consumer: si, practicamente en todas las NVIDIA con soporte CUDA de los ultimos anos, y tambien en CPU para cargas por lotes pequenas.
- Opciones de despliegue: transformers (AutoModel/AutoProcessor), ONNX Runtime, y exportacion a TensorRT o a un servidor de embeddings tipo Infinity o Text Embeddings Inference. No se ha verificado soporte en llama.cpp ni en Ollama (no aplica a modelos CLIP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| metaclip-2-worldwide-m16-384-eng-4096-coco-train | 79.010.304 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto | MIT (pesos originales) | Hugging Face, OpenAI |
| SigLIP base (Google) | ~203 M | 64 tokens de texto | Apache 2.0 | Hugging Face |

La comparativa con CLIP ViT-B/32 y SigLIP se ofrece como referencia de categoria (modelos contrastivos imagen-texto de tamano pequeno); los datos de licencia y contexto de la base MetaCLIP 2 no figuran en la informacion disponible y no se han verificado.

## Limitaciones y advertencias

- El vocabulario truncado a 4096 tokens puede provocar perdida de informacion en textos con tokens fuera de cobertura (palabras poco frecuentes, dominios especializados, otros idiomas). La afirmacion de equivalencia con la base solo aplica a textos totalmente cubiertos.
- El modelo esta orientado al ingles y a dominios cercanos a COCO; su rendimiento fuera de ese ambito no esta documentado.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar la licencia del modelo base facebook/metaclip-2-worldwide-m16-384.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.
- Al ser un modelo contrastivo, no genera texto y no debe usarse para tareas generativas; el riesgo de alucinacion se manifiesta como falsos positivos en recuperacion o clasificacion.
- Los sesgos del modelo base (demograficos, culturales, de representacion) se heredan sin mitigacion documentada.
- No hay datos publicados de benchmarks ni de latencia que permitan estimar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
