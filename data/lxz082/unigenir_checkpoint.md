# lxz082/UniGenIR_checkpoint

## Resumen

UniGenIR_checkpoint es un adaptador LoRA publicado por el usuario lxz082 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, orientado a la tarea de recuperacion imagen-texto (image-text-retrieval) dentro del marco UniGenIR/CoIR. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion (rank 32, alpha 64, dropout 0.05) que requieren cargar el modelo base Qwen3-VL-2B-Instruct junto con la implementacion compatible de CoIR, incluyendo sus modulos personalizados `learnable_tokens`, `embed_proj` y `embed_LLM`.

El repositorio incluye ademas una cache de caracteristicas precalculadas para un pool de evaluacion de 50.000 imagenes (`image_pool_features_50k.pt`, aproximadamente 1,85 GB), con embeddings globales de forma (50000, 2048) en float16 y ocho features a nivel de token por imagen de forma (50000, 8, 2048). Esto permite reutilizar representaciones de imagen sin reencodificar el pool durante la evaluacion.

El modelo es relevante en el contexto de investigacion en recuperacion multimodal generativa: combina un VLM compacto de 2B parametros con un esquema de recuperacion que genera representaciones de imagen y texto en un espacio compartido. La informacion publica disponible es escasa (25 descargas, sin likes, sin licencia declarada, sin idiomas declarados), por lo que esta ficha se limita a lo verificable en la model card y los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-2B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las de Qwen3-VL) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); cache auxiliar en PyTorch `.pt` |
| Rango LoRA | 32 |
| Alpha LoRA | 64 |
| Dropout LoRA | 0.05 |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Libreria | peft |
| Tamano del repo | 2.0 GB (incluye cache de features de 1,85 GB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de la familia Qwen3-VL. El checkpoint es un LoRA de rango 32 con alpha 64 y dropout 0.05, configurado para referenciar el repositorio publico del modelo base y facilitar la portabilidad. La model card indica explicitamente que la carga requiere la implementacion compatible de CoIR, que incluye modulos propios (`learnable_tokens`, `embed_proj`, `embed_LLM`) no presentes en un transformer estandar; sin ellos el adaptador no es funcional.

El objetivo de entrenamiento es la recuperacion imagen-texto dentro del marco UniGenIR, un esquema de recuperacion generativa. La cache `image_pool_features_50k.pt` contiene embeddings globales de 2048 dimensiones y ocho features token-level por imagen, lo que sugiere que el modelo produce representaciones a nivel de token que se agregan o seleccionan como candidatas en la etapa de generacion de preguntas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO.

## Capacidades

- Recuperacion imagen-texto: generacion de representaciones compartidas para emparejar consultas textuales con imagenes de un pool.
- Generacion de preguntas sobre imagenes: la cache incluye `token_features` de ocho tokens por imagen usados como candidatos en la etapa de question-generation.
- Procesamiento vision-lenguaje: hereda del modelo base Qwen3-VL-2B-Instruct las capacidades multimodales de comprension de imagen y texto.
- Representaciones normalizables: los embeddings se normalizan con `torch.nn.functional.normalize` para el calculo de similitud, lo que permite busqueda por producto interno o coseno.
- Evaluacion reproducible: la cache de 50.000 imagenes permite evaluar sin reencodificar el pool, manteniendo alineacion por `image_names`.
- Tool calling, agentes, thinking mode, audio y otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de recuperacion imagen-texto a escala: cargar el adaptador junto con el modelo base y la implementacion CoIR para calcular similitudes contra el pool de 50.000 imagenes usando la cache precalculada, evitando el coste de reencodificar cada imagen.
- Busqueda multimodal en catalogos: indexar un catalogo de productos con los embeddings globales de 2048 dimensiones y recuperar imagenes relevantes a partir de consultas en lenguaje natural.
- Generacion de preguntas sobre imagenes: usar los `token_features` de ocho tokens por imagen como candidatos en pipelines de question generation, por ejemplo para anotacion semantica o aumentacion de datasets.
- Investigacion en recuperacion generativa: servir como checkpoint de referencia para reproducir resultados de UniGenIR/CoIR y comparar variantes de adaptadores LoRA sobre el mismo base.
- Prototipado de sistemas de recomendacion visual: combinar embeddings normalizados con un indice vectorial para sugerir imagenes similares a una consulta o a una imagen semilla.
- Filtrado y deduplicacion de datasets visuales: comparar representaciones normalizadas para detectar imagenes cercanas o duplicadas dentro de un corpus.
- Benchmark interno de VLM compactos: usar el par base + adaptador como linea base de 2B parametros frente a modelos mayores en tareas de retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 2B parametros; en fp16 requiere aproximadamente 4-5 GB solo para pesos, mas overhead de activaciones y del pool de features. La cache `image_pool_features_50k.pt` ocupa 1,85 GB en disco y puede cargarse en CPU con `mmap=True`.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, una GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia ser suficiente para inferencia del modelo; para evaluacion a gran escala con el pool completo se recomienda A100 o H100 por memoria y throughput.
- Cabe en GPU consumer: si, segun el tamano del modelo base (2B), aunque la evaluacion completa contra 50.000 imagenes puede requerir gestion cuidadosa de memoria.
- Opciones de despliegue: la carga requiere la implementacion CoIR con modulos personalizados; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. La carga estandar via `peft` es posible solo con el codigo de CoIR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniGenIR_checkpoint (este) | LoRA sobre base 2B | no disponible | Recuperacion imagen-texto | no disponible | Hugging Face, 25 descargas |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | VLM general | no disponible en esta ficha | Hugging Face, modelo publico |
| Otros adaptadores CoIR/UniGenIR | no disponible | no disponible | Recuperacion imagen-texto | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base Qwen3-VL-2B-Instruct y la implementacion CoIR con `learnable_tokens`, `embed_proj` y `embed_LLM`; sin ellos no funciona.
- Licencia no declarada: no se especifican terminos de uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue mas alla de la del modelo base.
- La cache de features esta alineada por indice con `image_names`; cualquier filtrado o reordenacion debe preservar esa correspondencia para no corromper la evaluacion.
- La cache no incluye los pixeles originales de las imagenes, solo representaciones; no sirve para tareas que requieran la imagen en bruto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del modelo base.
- Comunidad muy reducida (25 descargas, 0 likes) y sin pipeline declarado, lo que limita la validacion externa.
- No se documentan resultados de benchmarks ni latencias, lo que impide estimar rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxz082/UniGenIR_checkpoint
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Cache de features: https://huggingface.co/lxz082/UniGenIR_checkpoint/blob/main/image_pool_features_50k.pt
- Paper o blog de UniGenIR/CoIR: no disponible en la informacion proporcionada
- Repositorio de codigo de CoIR: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
