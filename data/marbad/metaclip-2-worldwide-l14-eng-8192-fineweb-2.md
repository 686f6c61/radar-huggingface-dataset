# MarBad/metaclip-2-worldwide-l14-eng-8192-fineweb-2

## Resumen

metaclip-2-worldwide-l14-eng-8192-fineweb-2 es un derivado del modelo multimodal de vision-lenguaje MetaCLIP 2 worldwide l14, publicado por el usuario MarBad en Hugging Face. La intervencion consiste en un recorte de vocabulario: se parte del text encoder original de `facebook/metaclip-2-worldwide-l14` y se reduce su vocabulario a 8.192 tokens, seleccionando los que resultan mas frecuentes en el corpus fineweb-2 en ingles. El resto de pesos del modelo se mantiene identico a la base, de modo que los textos cuyos tokens quedan cubiertos por el nuevo vocabulario producen exactamente los mismos embeddings que el modelo original.

El modelo es, por tanto, un CLIP de tipo contrastivo imagen-texto con backbone ViT-L/14 (14x14 patches), pensado para tareas de alineacion vision-lenguaje: clasificacion zero-shot, busqueda multimodal, retrieval imagen-texto y generacion de embeddings. La reduccion de vocabulario persigue un objetivo practico de eficiencia: un vocabulario mas pequeno implica una matriz de embedding de tokens mas ligera y, sobre todo, un menor coste en las etapas de tokenizacion y en la capa de proyeccion textual, algo relevante cuando el modelo se usa como componente de sistemas de retrieval a gran escala.

Se trata de un artefacto de investigacion con escasa trazabilidad: no hay pipeline declarado, no se especifica licencia, no se documentan idiomas soportados ni se publican benchmarks. Su interes es acotado y experimental, y debe evaluarse con cautela antes de cualquier uso en produccion. El numero de parametros reportado por los safetensors es de 395.962.624, coherente con un ViT-L/14 mas un text transformer de dimension moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (ViT-L/14 como vision encoder y text transformer) |
| Parametros totales | 395.962.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el text encoder CLIP opera con secuencias cortas, tipicamente 77 tokens, aunque no se documenta en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible; el recorte de vocabulario se ha realizado sobre fineweb-2 en ingles, lo que sugiere un sesgo hacia ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 worldwide l14: un modelo contrastivo de dos torres en el que un vision transformer ViT-L/14 procesa la imagen y un text transformer procesa la descripcion textual, entrenados con un objetivo de similitud coseno entre embeddings normalizados (InfoNCE). El modelo base fue entrenado por Meta con datos a escala web y un pipeline de curacion de datos orientado a mejorar la cobertura y el equilibrio del vocabulario visual y linguistico, segun la linea de trabajo de MetaCLIP.

La modificacion introducida por MarBad no altera el entrenamiento ni los pesos del vision encoder ni del text transformer: unicamente recorta el vocabulario del tokenizer a 8.192 tokens, seleccionando los tokens mas frecuentes en fineweb-2 en ingles y remapeando la matriz de embedding de tokens en consecuencia. La model card afirma que los textos completamente cubiertos por el nuevo vocabulario generan exactamente los mismos vectores que la base; sin embargo, no se documenta el procedimiento de remapeo, el porcentaje de cobertura del vocabulario original, ni si se realizo algun ajuste fino posterior para recuperar rendimiento en los tokens eliminados. Tampoco se detallan volumen de datos, composicion del corpus de entrenamiento original ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo).

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para retrieval y busqueda multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Similitud imagen-texto para filtrado y deduplicacion de datasets multimodales.
- Extraccion de caracteristicas visuales con ViT-L/14 para tareas downstream (deteccion, segmentacion con cabezas adicionales, etc.).
- Capacidades multilingues: no documentadas; el recorte de vocabulario se ha hecho sobre ingles, por lo que la cobertura de otros idiomas es incierta.
- Soporte de tool calling o function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes o razonamiento multi-step: no disponible.
- Modo thinking, vision o audio: vision si (encoder visual); audio y thinking no disponibles.

## Casos de uso

- Busqueda multimodal en catalogos de imagenes: indexar embeddings de imagen con el vision encoder y consultar con texto mediante el text encoder recortado, aprovechando el menor coste del vocabulario reducido en la fase de codificacion textual.
- Filtrado de datasets de imagenes a gran escala: usar la similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos, con un coste de tokenizacion menor que el del modelo base.
- Clasificacion zero-shot de imagenes en pipelines de moderacion o etiquetado: definir clases mediante prompts en ingles y puntuar imagenes por similitud, adecuado cuando el vocabulario de las etiquetas esta cubierto por los 8.192 tokens.
- Prototipado de sistemas de retrieval imagen-texto en entornos con recursos limitados: el recorte de vocabulario reduce el tamano de la matriz de embedding textual, lo que puede aliviar memoria en despliegues con muchas instancias del text encoder.
- Investigacion sobre compresion de vocabularios en modelos CLIP: sirve como artefacto para medir la perdida de rendimiento al recortar el vocabulario y validar si la equivalencia de embeddings se mantiene en la practica.
- Generacion de features visuales para tareas downstream: extraer embeddings ViT-L/14 para clasificacion lineal, clustering o recuperacion por similitud en dominios donde el vocabulario textual no interviene.
- Evaluacion comparativa de robustez linguistica: analizar como afecta el recorte a textos en ingles frente a otros idiomas, dado el sesgo del corpus fineweb-2 usado para seleccionar tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,6 GB en safetensors, por lo que la inferencia en precision nativa (fp32/fp16) cabe holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia en fp16; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas de VRAM, dado el tamano del checkpoint.
- Opciones de despliegue: PyTorch/Hugging Face Transformers con `open_clip` o el codigo de MetaCLIP 2; exportacion a ONNX para servir el text encoder y el vision encoder por separado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo CLIP).
- Latencia y throughput estimados: no disponibles; dependeran del hardware, del tamano de lote y de si se ejecuta solo el text encoder o ambos torres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metaclip-2-worldwide-l14-eng-8192-fineweb-2 | 395.962.624 | no disponible | no disponible | no disponible | Hugging Face (MarBad) |
| facebook/metaclip-2-worldwide-l14 | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (Meta) |
| OpenAI CLIP ViT-L/14 | ~428 M | 77 tokens (texto) | benchmarks publicos en el paper original | licencia MIT en el release de OpenAI | Hugging Face, open_clip |
| SigLIP ViT-L/14 | ~400 M (segun variante) | no disponible | benchmarks publicos en el paper original | licencia Apache 2.0 en variantes abiertas | Hugging Face |

La comparativa es orientativa: los datos de rendimiento del modelo evaluado no estan publicados, y los de MetaCLIP 2 worldwide l14 no se recogen en la informacion disponible. La diferencia principal frente a CLIP y SigLIP es el vocabulario recortado a 8.192 tokens, que reduce el coste del text encoder a cambio de una cobertura linguistica potencialmente menor.

## Limitaciones y advertencias

- No se especifica licencia: el uso comercial es incierto y requiere contactar con el autor o verificar la licencia del modelo base.
- El recorte de vocabulario puede degradar el rendimiento en textos con tokens eliminados; la model card solo garantiza equivalencia para textos completamente cubiertos por el nuevo vocabulario.
- Sesgo hacia el ingles por la seleccion de tokens sobre fineweb-2 en ingles; el comportamiento en otros idiomas no esta documentado.
- No hay benchmarks ni evaluacion publicada: el rendimiento real frente al modelo base es desconocido.
- Riesgo de alucinacion no aplicable en sentido estricto (no es un modelo generativo), pero si riesgo de falsos positivos en clasificacion zero-shot y retrieval.
- Ausencia de pipeline declarado y de documentacion sobre el procedimiento de remapeo del vocabulario, lo que dificulta la reproducibilidad.
- El modelo base MetaCLIP 2 worldwide l14 puede tener sus propias restricciones de uso; conviene revisar su model card antes de desplegar este derivado.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors, lo que limita opciones de despliegue en entornos no PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
- Repositorio MetaCLIP (Meta): https://github.com/facebookresearch/MetaCLIP
- Paper MetaCLIP 2: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
