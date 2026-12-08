# MarBad/siglip2-giant-opt-patch16-384-eng-8192-fineweb-2

## Resumen

Se trata de una variante con vocabulario reducido del modelo multimodal SigLIP 2 de Google, en su configuracion giant con patch de 16x16 y resolucion de entrada de 384 pixeles. El autor (MarBad) parte del checkpoint oficial `google/siglip2-giant-opt-patch16-384` y recorta el vocabulario del tokenizer de texto a 8.192 tokens, seleccionados como los mas frecuentes en el corpus fineweb-2 para el idioma ingles. El resto de los pesos, incluido el codificador de vision, permanece identico al modelo base.

La motivacion declarada es la poda de vocabulario: reducir el tamano de la matriz de embeddings de texto y acelerar ligeramente la tokenizacion, manteniendo la fidelidad de las representaciones para los textos que quedan completamente cubiertos por el vocabulario recortado. Segun la model card, en ese caso los vectores de salida coinciden exactamente con los del modelo base.

Es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni licencia especificada, y con un unico commit publicado el 7 de diciembre de 2026. Su interes practico es limitado fuera de experimentos de compresion de vocabulario sobre modelos de vision-lenguaje contrastivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de codificadores transformer vision + texto, objetivo sigmoide) |
| Parametros totales | 1.586.410.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del tokenizer recortado; el base usa 64 tokens de texto por defecto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (vocabulario derivado de fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base: un codificador de vision tipo ViT con patches de 16x16 sobre entradas de 384x384 y un codificador de texto transformer, entrenados con una funcion de perdida sigmoide por pares en lugar del softmax contrastivo clasico de CLIP. La variante giant del modelo base incorpora las mejoras de SigLIP 2, que incluyen entrenamiento con objetivos de localizacion y destilacion de caracteristicas, aunque la model card de este repositorio no detalla el proceso de entrenamiento original.

La unica modificacion respecto al base es la poda del vocabulario del tokenizer de texto a 8.192 tokens, elegidos por frecuencia en fineweb-2 para ingles. El tokenizer aplica minusculas al texto, coherente con el preprocesamiento de SigLIP 2. No se indica en la informacion disponible si se realizo un reentrenamiento o ajuste fino posterior al recorte de la matriz de embeddings, ni cuantos tokens del vocabulario original se descartaron. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, que en un modelo contrastivo de este tipo no aplicarian del mismo modo.

## Capacidades

- Representaciones conjuntas de imagen y texto para tareas de recuperacion y clasificacion zero-shot.
- Similitud imagen-texto mediante producto escalar de embeddings normalizados.
- Clasificacion de imagenes zero-shot usando prompts textuales como etiquetas.
- Recuperacion de imagenes por descripcion textual y viceversa.
- Procesamiento de texto en ingles con tokenizer en minusculas y vocabulario de 8.192 tokens.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas: es un modelo de embedding contrastivo, no un modelo generativo.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con los embeddings del codificador de vision y recuperarlas mediante consultas en texto en ingles. El recorte de vocabulario no afecta al codificador visual, por lo que la calidad de los embeddings de imagen se mantiene.
- Etiquetado zero-shot de imagenes: construir prompts con las categorias deseadas en ingles y clasificar imagenes por similitud. Adecuado cuando no hay datos etiquetados y el vocabulario de las etiquetas esta cubierto por los 8.192 tokens.
- Filtrado de contenido en pipelines de datos: puntuar pares imagen-texto por similitud para descartar pares mal alineados en la construccion de datasets multimodales.
- Deduplicacion multimodal: comparar embeddings de imagen para agrupar imagenes casi identicas o detectar pares imagen-texto duplicados en un corpus.
- Moderacion asistida: puntuar la coherencia entre una imagen y su descripcion textual en plataformas de contenido, como senal adicional en un sistema de revision.
- Experimentos de compresion de vocabulario: servir como referencia para estudiar el impacto del recorte de vocabulario en modelos contrastivos, comparando sus embeddings con los del modelo base en textos cubiertos por el vocabulario reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,3 GB solo para pesos, mas activaciones; en fp16 o bf16 se reduce a unos 3,2 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en fp16, y en 6 GB si se cuantiza a 8 bits con herramientas compatibles.
- Opciones de despliegue: transformers con el par de procesadores de SigLIP 2; vLLM y TGI no estan pensados para este tipo de modelo contrastivo; llama.cpp y Ollama no soportan la arquitectura SigLIP 2 para embeddings de imagen de forma estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-8192-fineweb-2 | 1.586 M | no disponible (vocabulario de 8.192 tokens) | ingles | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face, modelo base oficial |
| google/siglip-so400m-patch14-384 | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face, generacion anterior |

La comparacion con alternativas de la misma categoria (CLIP, OpenCLIP, SigLIP 1) no puede completarse con datos verificados en la informacion disponible; los parametros y licencias de esos modelos no se han consultado en esta busqueda.

## Limitaciones y advertencias

- El vocabulario recortado a 8.192 tokens implica que cualquier texto con tokens fuera del vocabulario se mapea a tokens desconocidos o se fragmenta de forma distinta, degradando la calidad de los embeddings de texto.
- Solo se garantiza equivalencia exacta con el modelo base para textos completamente cubiertos por el vocabulario reducido; el resto puede divergir.
- El modelo esta orientado al ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La licencia no esta especificada, lo que impide confirmar si el uso comercial es posible; debe consultarse la licencia del modelo base de Google antes de cualquier despliegue en produccion.
- Riesgo de sesgos inheridos del corpus fineweb-2 y del entrenamiento original de SigLIP 2, no evaluados en esta variante.
- Al ser un modelo contrastivo, no genera texto y no debe usarse para tareas generativas; el riesgo de alucinacion se limita a falsos positivos en similitud imagen-texto.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia publica de que la poda se haya evaluado en tareas downstream.
- No se documenta el pipeline ni la configuracion de inferencia, lo que anade friccion para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Corpus fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
