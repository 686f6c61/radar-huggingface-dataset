# MarBad/metaclip-2-worldwide-l14-eng-26588-coco-train

## Resumen

MarBad/metaclip-2-worldwide-l14-eng-26588-coco-train es un derivado de facebook/metaclip-2-worldwide-l14, el modelo de vision-lenguaje contrastivo (CLIP) multilingue de Meta. El autor ha aplicado una tecnica de poda de vocabulario (vocabulary trimming) sobre la torre de texto: se conservan 26.588 tokens seleccionados a partir del corpus coco-train (criterio "all"), y se descartan el resto de entradas del vocabulario original. El resto de los pesos del modelo es identico a la base.

La motivacion practica es reducir el coste de la capa de embedding y de la cabeza de proyeccion de texto, que en los CLIP originales concentran una parte desproporcionada de parametros para un uso downstream acotado. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo base, lo que permite sustituir la base por este derivado en pipelines de retrieval o clasificacion zero-shot sin recalcular embeddings ya generados.

El modelo tiene 410.090.752 parametros en formato safetensors (1,6 GB de repositorio) y hereda la arquitectura ViT-L/14 de MetaCLIP 2. Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha, sin licencia declarada y sin pipeline asignado en Hugging Face, lo que limita su uso en produccion sin una verificacion previa de terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision ViT-L/14 + texto), entrenamiento contrastivo tipo CLIP; base MetaCLIP 2 |
| Parametros totales | 410.090.752 (safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible de forma explicita; la base es "worldwide" (multilingue) pero el vocabulario de texto esta podado a 26.588 tokens seleccionados sobre coco-train en ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-l14 |
| Tamano del repositorio | 1,6 GB |
| Vocabulario de texto | 26.588 tokens (podado desde el vocabulario original) |
| Criterio de poda | coco-train, objetivo "all" |

## Arquitectura y entrenamiento

La arquitectura es la de MetaCLIP 2 en configuracion ViT-L/14: un encoder de vision tipo Vision Transformer con parches de 14x14 y un encoder de texto transformer, ambos proyectados a un espacio compartido y entrenados con perdida contrastiva imagen-texto. El modelo no se ha reentrenado: la model card indica explicitamente que "le reste du modele est identique a la base", es decir, los pesos de vision y de texto (salvo la matriz de embedding y la proyeccion asociada al vocabulario podado) son los de facebook/metaclip-2-worldwide-l14.

La unica intervencion es la reduccion del vocabulario de la torre de texto a 26.588 tokens. El criterio de seleccion es la cobertura sobre el split de entrenamiento de COCO (coco-train) con objetivo "all", lo que en la practica prioriza los tokens que aparecen en ese corpus y elimina los que no. La model card afirma que los textos integramente cubiertos por el vocabulario podado generan exactamente los mismos vectores que la base, lo que sugiere que la poda se implemento remapeando indices de embedding sin alterar los valores de los tokens conservados. No se documentan datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings alineados para retrieval, clasificacion zero-shot y similitud coseno entre imagenes y prompts de texto.
- Clasificacion zero-shot de imagenes mediante prompts textuales, heredada de la base MetaCLIP 2.
- Busqueda y recuperacion imagen-texto (text-to-image e image-to-text) sobre indices vectoriales precalculados.
- Filtrado y deduplicacion de datasets multimodales por similitud semantica.
- Generacion de embeddings de texto con vocabulario reducido, valida para textos cuyos tokens esten cubiertos por los 26.588 conservados.
- Compatibilidad de vectores con la base para el subconjunto de tokens cubiertos, segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, thinking mode, vision generativa ni audio: es un modelo contrastivo, no generativo.

## Casos de uso

- Clasificacion zero-shot de imagenes en catalogos: usar el encoder de texto podado para generar los prompts de las clases y el encoder de vision para los embeddings de las imagenes; la poda reduce el coste de la torre de texto sin afectar a la torre de vision.
- Busqueda semantica de productos: indexar imagenes con el encoder de vision e incrustar las consultas de texto con el vocabulario podado, siempre que las consultas usen tokens cubiertos por coco-train.
- Filtrado de datasets de imagen-texto: calcular similitud entre pares imagen-caption para descartar pares ruidosos, aprovechando que los embeddings de texto cubiertos coinciden con los de la base.
- Deduplicacion de imagenes: agrupar por similitud de embeddings de vision, que son identicos a los de facebook/metaclip-2-worldwide-l14.
- Sustitucion en pipelines existentes: reemplazar la base por este derivado cuando los textos de entrada esten en ingles y dentro del vocabulario podado, reduciendo el peso de la capa de embedding de texto.
- Investigacion sobre poda de vocabulario: usar el modelo como referencia para medir la degradacion de rendimiento al recortar el vocabulario de un CLIP multilingue a un subconjunto guiado por corpus.
- Moderacion de contenido visual asistida: puntuar imagenes contra un conjunto fijo de prompts de texto en ingles para senalar contenido sensible, con la salvedad de que los prompts deben estar cubiertos por el vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (ImageNet, COCO, Flickr30k), ni comparaciones cuantitativas con la base, ni evaluacion de la perdida de rendimiento por la poda del vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos, mas activaciones; en fp16/bf16 alrededor de 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16 con batches pequenos; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, incluso con margen para batches moderados.
- Opciones de despliegue: al ser un modelo de dos torres con pesos safetensors, se puede servir con PyTorch/Transformers, ONNX Runtime o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-26588-coco-train | 410 M | no disponible | 26.588 tokens | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-l14 (base) | no disponible en la informacion | no disponible | vocabulario completo | no disponible en la informacion | Hugging Face |
| OpenAI CLIP ViT-L/14 | ~428 M | 77 tokens (texto) | 49.152 tokens | MIT (version open) | Hugging Face, ampliamente desplegado |
| SigLIP (variantes base/large) | segun variante | segun variante | segun variante | Apache 2.0 en variantes abiertas | Hugging Face |

La comparacion cuantitativa de rendimiento con la base y con CLIP o SigLIP no esta disponible: no hay benchmarks publicados en la informacion proporcionada. La diferencia funcional frente a la base es exclusivamente el tamano del vocabulario de texto y, por tanto, el numero de parametros de la capa de embedding asociada.

## Limitaciones y advertencias

- La poda del vocabulario a 26.588 tokens guiados por coco-train puede dejar fuera tokens frecuentes en otros dominios; los textos con tokens no cubiertos no producen la misma representacion que la base y el comportamiento en esos casos no esta documentado.
- El criterio de seleccion esta sesgado hacia el vocabulario de COCO en ingles, lo que reduce la cobertura multilingue efectiva de la torre de texto aunque la base sea "worldwide".
- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos de facebook/metaclip-2-worldwide-l14 y del propio repositorio.
- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia de validacion por terceros ni de mantenimiento.
- No es un modelo generativo: no produce texto ni imagenes, solo embeddings; no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en clasificacion zero-shot por prompts mal cubiertos por el vocabulario.
- No se documentan sesgos especificos del derivado; hereda los sesgos de los datos de entrenamiento de MetaCLIP 2, no detallados en la informacion disponible.
- No hay informacion sobre contexto maximo de texto ni sobre el preprocesado exacto (tokenizador, truncado) del vocabulario podado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
- Repositorio de MetaCLIP 2 (Meta): no disponible en la informacion proporcionada
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
