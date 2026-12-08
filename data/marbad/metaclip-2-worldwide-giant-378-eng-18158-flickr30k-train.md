# MarBad/metaclip-2-worldwide-giant-378-eng-18158-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-18158-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-giant-378, el modelo de vision-lenguaje contrastivo de Meta AI (MetaCLIP 2) entrenado sobre pares imagen-texto a escala mundial. La modificacion introducida por el autor (MarBad) consiste en un recorte del vocabulario del tokenizador de texto: se conservan 18.158 tokens considerados relevantes para el conjunto de datos flickr30k-train, descartando el resto. El resto de los pesos del modelo es identico a la base.

La relevancia de esta variante es acotada: no se trata de un modelo nuevo ni de un fine-tuning sobre tareas, sino de una compresion del vocabulario de texto con el objetivo de reducir el tamano del embedding de tokens y, potencialmente, acelerar la inferencia de texto. El modelo conserva la arquitectura y los 2.500 millones de parametros del original (segun el recuento de safetensors), por lo que mantiene las capacidades de alineacion imagen-texto de MetaCLIP 2, pero con un tokenizador empobrecido.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face y en la model card del autor. No hay informacion publicada sobre licencia, idiomas, pipeline ni resultados de evaluacion para esta variante concreta, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision y texto) con objetivo contrastivo, derivado de MetaCLIP 2 |
| Parametros totales | 2.500.354.176 (2,5 mil millones, segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (la variante recorta el vocabulario a 18.158 tokens orientados a flickr30k-train, de ahi el sufijo "eng") |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-giant-378 |
| Tamano del repositorio | 10,0 GB |
| Modificacion respecto a la base | Recorte de vocabulario del tokenizador de texto a 18.158 tokens |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2, un modelo de alineacion imagen-texto de tipo CLIP con dos codificadores independientes (uno visual y otro textual) entrenados con una perdida contrastiva sobre pares imagen-texto. La variante "giant-378" hace referencia al tamano del codificador y a la resolucion de entrada de 378 pixeles, aunque la model card no detalla la configuracion exacta de capas ni dimensiones ocultas. El recuento de parametros de 2,5 mil millones corresponde al conjunto de ambos torres segun los ficheros safetensors del repositorio.

El autor no documenta el proceso de entrenamiento original ni el procedimiento exacto de recorte de vocabulario mas alla de indicar que se conservan 18.158 tokens "minados" sobre flickr30k-train con objetivo "all". Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo). La unica garantia tecnica declarada es que los textos enteramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base; los textos que contienen tokens eliminados no pueden representarse fielmente y quedan fuera del dominio del tokenizador.

## Capacidades

- Recuperacion imagen-texto (image retrieval) y texto-imagen (text-to-image retrieval) mediante similitud en el espacio contrastivo.
- Clasificacion zero-shot de imagenes usando prompts de texto como prototipos.
- Generacion de embeddings multimodales para indexacion y busqueda semantica.
- Alineacion imagen-texto heredada de MetaCLIP 2, con cobertura multilingue original limitada por el recorte de vocabulario a 18.158 tokens.
- No soporta tool calling ni function calling (no es un modelo generativo de instrucciones).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades generativas.
- Capacidad multilingue: reducida de facto por el recorte de vocabulario; el sufijo "eng" sugiere un enfoque en ingles.

## Casos de uso

- Busqueda semantica de imagenes en un corpus acotado: se generan embeddings de las imagenes con el codificador visual y de las consultas con el codificador de texto, y se recuperan las mas cercanas por similitud coseno. Adecuado si el vocabulario de las consultas esta cubierto por los 18.158 tokens retenidos.
- Clasificacion zero-shot de imagenes en dominios con vocabulario controlado (por ejemplo, etiquetas fijas de un catalogo de productos), donde los prompts de clase estan dentro del vocabulario recortado.
- Filtrado y deduplicacion de datasets de imagenes: usar los embeddings para detectar pares imagen-texto redundantes o mal alineados antes de entrenar otros modelos.
- Moderacion de contenido visual asistida: comparar embeddings de imagenes con prompts de categorias prohibidas, siempre que los prompts usen tokens presentes en el vocabulario.
- Prototipado rapido de sistemas de recomendacion visual: indexar un catalogo con embeddings y recuperar items similares a una imagen de referencia.
- Investigacion sobre compresion de vocabularios: la variante sirve como caso de estudio para medir el impacto del recorte de vocabulario en tareas de recuperacion, comparando contra el modelo base.
- Integracion en pipelines de anotacion automatica: generar etiquetas candidatas para imagenes mediante similitud con un banco de descripciones predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (R@1, R@5, R@10), clasificacion zero-shot (ImageNet) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 10 GB solo para pesos, mas activaciones; en fp16/bf16, alrededor de 5 GB para pesos.
- GPU recomendadas para fp16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) para inferencia comoda; una RTX 3090 (24 GB) tambien es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en fp16, dependiendo del tamano de lote y de la resolucion de entrada (378 px).
- Opciones de despliegue: al ser un modelo de dos torres con pesos safetensors, puede servirse con PyTorch/Hugging Face Transformers, ONNX Runtime o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a modelos generativos).
- Latencia y throughput: no disponibles; dependen del hardware, del tamano de lote y de si se usa el codificador visual, el textual o ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-18158-flickr30k-train | 2,5 mil millones | no disponible | no disponible | Hugging Face | Variante con vocabulario recortado a 18.158 tokens |
| facebook/metaclip-2-worldwide-giant-378 | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base sin recorte de vocabulario |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | no disponible | no disponible | Hugging Face / OpenAI | Referencia clasica de vision-lenguaje contrastivo |
| SigLIP (Google) | no disponible en la informacion | no disponible | no disponible | Hugging Face | Alternativa contrastiva con perdida sigmoide |

La comparacion cuantitativa con estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 18.158 tokens implica que cualquier texto con tokens fuera de ese conjunto no puede representarse fielmente; la model card solo garantiza equivalencia con la base para textos completamente cubiertos.
- El sesgo y las limitaciones del modelo base MetaCLIP 2 se heredan sin cambios; no se documentan analisis de sesgo especificos para esta variante.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en recuperacion y clasificacion cuando los prompts usan tokens ausentes del vocabulario.
- La licencia no esta declarada en la informacion disponible; antes de un uso comercial debe verificarse la licencia del modelo base facebook/metaclip-2-worldwide-giant-378.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- No se documentan idiomas soportados; el sufijo "eng" y el recorte orientado a flickr30k-train sugieren un sesgo hacia el ingles.
- No es un modelo generativo: no debe usarse para producir texto, codigo ni respuestas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
