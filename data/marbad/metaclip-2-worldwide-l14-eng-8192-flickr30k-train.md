# MarBad/metaclip-2-worldwide-l14-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-l14-eng-8192-flickr30k-train es un derivado del modelo multimodal de vision-lenguaje facebook/metaclip-2-worldwide-l14, publicado por el usuario MarBad. Se trata de un experimento de "vocabulary trimming": se ha recortado la torre de texto del modelo original para conservar unicamente los 8.192 tokens considerados mas relevantes segun su frecuencia en el split de entrenamiento del dataset flickr30k (flickr30k-train). El resto de los pesos permanece identico a la base.

El modelo conserva la arquitectura y los parametros del MetaCLIP 2 Worldwide L/14 original, un encoder dual imagen-texto de tipo CLIP con backbone ViT-L/14, pero con un tokenizador y una capa de embedding de texto reducidos. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite mantener la compatibilidad semantica en ese subconjunto de entradas.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni pipeline definido en Hugging Face. Resulta util para quien estudie tecnicas de compresion de vocabulario en modelos CLIP o quiera reproducir el experimento, pero no como sustituto general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual encoder (ViT-L/14 para imagen, transformer de texto), base MetaCLIP 2 Worldwide L/14 |
| Parametros totales | 395.962.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (la variante base es "worldwide"; el recorte de vocabulario se hizo sobre flickr30k-train, mayoritariamente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/metaclip-2-worldwide-l14, un CLIP de dos torres con vision transformer ViT-L/14 y un encoder de texto transformer. La modificacion introducida por MarBad afecta solo a la torre de texto: se ha realizado un recorte de vocabulario (vocabulary trimming) seleccionando los 8.192 tokens mas frecuentes o relevantes en flickr30k-train, y se ha reconstruido la matriz de embeddings de texto para que solo contenga esas entradas. El resto de pesos, incluida la torre de vision completa, se mantiene igual que en la base.

No se especifica en la informacion disponible el criterio exacto de seleccion de tokens mas alla de la referencia a flickr30k-train, ni si hubo reentrenamiento posterior, destilacion o ajuste fino adicional. La model card afirma que los textos totalmente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que el modelo base, lo que sugiere que la operacion es puramente de poda del embedding y no un reentrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento original, la composicion del dataset de MetaCLIP 2 ni si hubo RLHF o DPO (no aplica habitualmente en CLIP).

## Capacidades

- Representacion conjunta imagen-texto: genera embeddings alineados para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings con prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Similitud semantica entre pares imagen-texto, util para filtrado de datasets.
- Funciona correctamente solo con textos cuyos tokens esten dentro de los 8.192 conservados; fuera de ese vocabulario el comportamiento no esta garantizado.
- Soporte de tool calling, agentes, razonamiento multi-paso, thinking mode, vision generativa, audio: no disponible (no son capacidades de un CLIP).
- Capacidades multilingues: no disponible; el recorte se hizo sobre un corpus predominantemente en ingles.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan embeddings de imagen con la torre de vision (intacta) y se consultan con textos en ingles cuyos tokens esten cubiertos por el vocabulario recortado.
- Filtrado y deduplicacion de datasets de imagenes: comparar embeddings imagen-texto para descartar pares mal alineados en pipelines de curacion, aprovechando que la torre de vision no se ha modificado.
- Clasificacion zero-shot en dominios con vocabulario acotado: por ejemplo, etiquetado de escenas o atributos descritos con terminos frecuentes en flickr30k.
- Experimentos de investigacion sobre compresion de vocabulario: comparar la degradacion de rendimiento frente al modelo base para medir el impacto del recorte a 8.192 tokens.
- Prototipado de sistemas de recuperacion multimodal con requisitos de memoria reducidos en la torre de texto, aunque el ahorro total es limitado al mantenerse la torre de vision.
- Reproduccion de experimentos academicos sobre MetaCLIP 2: usar este checkpoint como variante controlada con vocabulario reducido frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (396 M de parametros), mas activaciones; en la practica 2-4 GB para lotes pequenos.
- VRAM estimada en fp32: alrededor de 1,6 GB solo para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; A100/H100 solo necesarias para lotes grandes o indexacion masiva.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas.
- Opciones de despliegue: transformers (carga directa de safetensors), open_clip si se adapta el tokenizador recortado; vLLM, llama.cpp, Ollama y TGI no aplican a un modelo CLIP.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-8192-flickr30k-train | 395.962.624 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-l14 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face / repositorios OpenAI |
| SigLIP (variantes) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a la relacion de dependencia con el modelo base.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens implica que cualquier texto con tokens fuera de ese conjunto puede producir embeddings distintos o degenerados respecto al modelo base.
- No hay licencia declarada en la model card ni en los metadatos de Hugging Face: el uso comercial queda en un limbo legal hasta que el autor o el titular de la licencia base lo aclaren.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad ni de que el recorte preserve el rendimiento en tareas distintas de flickr30k.
- El sesgo del modelo base (MetaCLIP 2 Worldwide) se hereda sin cambios; el recorte de vocabulario puede amplificar sesgos al eliminar terminos menos frecuentes asociados a grupos o conceptos minoritarios.
- No es un modelo generativo: no produce texto ni imagenes, solo embeddings; no debe evaluarse con benchmarks de generacion como MMLU o HumanEval.
- El identificador del modelo incluye "eng", pero la model card no documenta formalmente el alcance linguistico; asumir multilingue es arriesgado.
- La fecha de creacion indicada (2026-12-08) es posterior a la fecha habitual de publicacion de MetaCLIP 2; conviene verificar la procedencia y autenticidad del checkpoint antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
