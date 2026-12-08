# MarBad/metaclip-2-worldwide-s16-384-eng-16384-coco-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-16384-coco-train es un derivado de facebook/metaclip-2-worldwide-s16-384, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado bajo la familia MetaCLIP 2. El autor, MarBad, ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming) sobre el tokenizador de texto: conserva unicamente los 16.384 tokens considerados mas relevantes segun su frecuencia en el split de entrenamiento de COCO (coco-train), descartando el resto del vocabulario original. El resto de pesos del modelo permanece identico a la base.

La relevancia de esta variante es operativa: al reducir el vocabulario del tokenizador, disminuye el tamano de la matriz de embeddings de texto y, con ello, el numero de parametros y la huella de memoria del modelo, manteniendo teoricamente la calidad en los textos cuyos tokens estan cubiertos por el vocabulario recortado. Segun la model card, los textos completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

El modelo tiene 49.722.240 parametros segun el archivo safetensors del repositorio (0,2 GB), lo que corresponde a la variante S16 con resolucion de imagen 384 de MetaCLIP 2. Es un derivado de investigacion con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un experimento de recorte de vocabulario mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje contrastivo (CLIP), variante MetaCLIP 2 worldwide S16 |
| Parametros totales | 49.722.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (la base MetaCLIP 2 worldwide es multilingue; el recorte se hizo con datos en ingles de COCO) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 384 (segun el nombre del modelo base) |
| Tamano de vocabulario | 16.384 tokens (recortado desde el vocabulario original) |
| Modelo base | facebook/metaclip-2-worldwide-s16-384 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2, un modelo de alineamiento imagen-texto de tipo dual-encoder: un codificador de vision (ViT con patch size 16, de ahi la etiqueta "s16") y un codificador de texto transformer, entrenados con un objetivo contrastivo tipo InfoNCE para alinear embeddings de imagenes y de texto en un espacio comun. La variante "worldwide" de MetaCLIP 2 esta disenada para datos multilingues a escala global.

El autor no ha reentrenado la red: ha modificado exclusivamente el tokenizador y la matriz de embeddings de texto, conservando solo 16.384 tokens seleccionados por su mineria en el split de entrenamiento de COCO. El resto de pesos es identico al modelo base. No se documentan en la informacion disponible ni el numero de tokens de entrenamiento original, ni la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo). La innovacion destacable es precisamente el recorte de vocabulario como estrategia de compresion de la cabeza de texto.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio vectorial compartido (zero-shot image classification, image-text retrieval).
- Busqueda y recuperacion multimodal: dado un texto, recuperar imagenes relevantes y viceversa.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Calculo de similitud semantica imagen-texto para filtrado y deduplicacion de datasets.
- Capacidades multilingues heredadas del modelo base worldwide (no verificadas tras el recorte de vocabulario).
- No soporta tool calling, function calling, agentes ni generacion autoregresiva de texto: es un modelo contrastivo, no un LLM.
- Capacidad especial: los textos integramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, segun la model card.

## Casos de uso

- Recuperacion imagen-texto en produccion con restricciones de memoria: al reducir el vocabulario, la matriz de embeddings de texto ocupa menos, lo que facilita el despliegue en entornos con VRAM limitada manteniendo la calidad en textos cubiertos por el vocabulario.
- Clasificacion zero-shot de imagenes en catalogos: se pueden definir clases mediante prompts textuales en ingles (el vocabulario se mino sobre COCO) y clasificar imagenes sin reentrenamiento.
- Filtrado y curaduria de datasets multimodales: usar los embeddings para detectar pares imagen-texto mal alineados o duplicados antes de entrenar otros modelos.
- Busqueda semantica en aplicaciones de e-commerce: indexar imagenes de producto y permitir consultas en lenguaje natural, aprovechando la reduccion de parametros para servir el indice en hardware modesto.
- Moderacion de contenido asistida: comparar embeddings de imagenes con descripciones textuales de politicas para senalar posibles coincidencias.
- Experimentacion academica sobre compresion de vocabularios: sirve como caso de estudio reproducible de vocabulary trimming sobre un CLIP, comparando la degradacion en textos fuera del vocabulario cubierto.
- Prototipado rapido de sistemas de captioning asistido: usar los embeddings como componente de similitud en pipelines de generacion de descripciones, aunque el modelo no genera texto por si mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB en safetensors, por lo que la inferencia en fp32 requiere del orden de 0,3-0,5 GB de VRAM incluyendo activaciones; en fp16 o bf16, menos de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja o en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga directa desde el repositorio), ONNX Runtime si se exporta, y servidores de embeddings tipo TEI o FastAPI con batch de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de ~50M de parametros, se espera un throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-16384-coco-train | 49.722.240 | 384 px | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-s16-384 | no disponible en la informacion | 384 px | no disponible | Hugging Face (modelo base) |
| CLIP ViT-B/32 de OpenAI | ~151M | 224 px | MIT (pesos originales) | Hugging Face / OpenAI |
| SigLIP base | ~200M | 224-384 px | Apache 2.0 (variantes) | Hugging Face |

La comparativa se limita a la categoria de modelos contrastivos imagen-texto; los datos de parametros y licencias de los alternativos son aproximados y deben verificarse en sus respectivas model cards. No se dispone de resultados de benchmarks para este derivado, por lo que no es posible comparar rendimiento numerico.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar la calidad en textos que contengan tokens fuera de los 16.384 conservados; la equivalencia con el modelo base solo esta garantizada para textos completamente cubiertos.
- El vocabulario se mino sobre coco-train, un corpus en ingles: el rendimiento en otros idiomas puede verse afectado aunque el modelo base sea multilingue.
- Es un modelo contrastivo, no generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- Riesgo de sesgos heredados del dataset de entrenamiento original de MetaCLIP 2 (no documentado en esta ficha) y del sesgo de seleccion de tokens de COCO.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base antes de cualquier despliegue en produccion.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad; tratarlo como experimento.
- No se documentan limitaciones de contexto ni de resolucion mas alla de la resolucion 384 indicada en el nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
