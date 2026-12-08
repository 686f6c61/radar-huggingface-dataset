# MarBad/siglip2-giant-opt-patch16-384-eng-16384-fineweb-2

## Resumen

`MarBad/siglip2-giant-opt-patch16-384-eng-16384-fineweb-2` es una variante del modelo vision-lenguaje SigLIP 2 de Google en su configuracion giant con patch de 16x16 y resolucion de entrada de 384x384. El autor, MarBad, ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming) sobre el tokenizador de texto original, reduciendo el vocabulario a 16.384 tokens seleccionados a partir de frecuencias de aparicion en el corpus fineweb-2 en ingles. El resto de los pesos del modelo (torre de vision, proyecciones y capas del codificador de texto) se mantiene identico al modelo base.

La motivacion de este tipo de recorte es reducir el coste computacional y de memoria asociado a la capa de embedding del tokenizador y a la matriz de salida del codificador de texto, algo especialmente relevante en modelos de vision-lenguaje donde el vocabulario puede representar una fraccion significativa de los parametros. Segun la model card, los textos cuyos tokens quedan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que preserva la fidelidad de las representaciones para ese subconjunto de entradas.

El modelo cuenta con aproximadamente 1.595 millones de parametros totales y un repositorio de 6,4 GB en formato safetensors. Se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni licencia especificada en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + codificador de texto tipo transformer), configuracion giant, patch 16, resolucion 384 |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (vocabulario recortado sobre fineweb-2 en ingles); el modelo base soporta multilingue, pero el recorte limita la cobertura |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 en su variante giant con patch de 16x16 y entrada de 384x384 pixeles. SigLIP 2 es una familia de modelos vision-lenguaje que combina una torre de vision (vision transformer) con un codificador de texto, entrenados con una funcion de perdida sigmoidea en lugar del contraste softmax clasico de CLIP. La variante `opt` del nombre hace referencia a la configuracion optimizada del modelo base de Google.

La modificacion introducida por MarBad consiste exclusivamente en el recorte del vocabulario del tokenizador de texto a 16.384 tokens, seleccionados por frecuencia en el corpus fineweb-2 en ingles. No se especifica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o calibracion tras el recorte; la model card indica que "el resto del modelo es identico a la base" y que los textos completamente cubiertos por el vocabulario producen exactamente los mismos vectores que el modelo original. El tokenizador aplica minusculas al texto, coherente con el preprocesamiento original de SigLIP 2. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Representacion conjunta de imagen y texto: el modelo genera embeddings alineados para pares imagen-texto, utilizable en tareas de retrieval y similitud multimodal.
- Clasificacion zero-shot de imagenes mediante prompts textuales, heredada de la arquitectura SigLIP 2.
- Generacion de embeddings de imagen para busqueda visual y sistemas de recomendacion.
- Generacion de embeddings de texto en ingles con vocabulario reducido, limitada a los 16.384 tokens retenidos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de instrucciones).
- Capacidades multilingues: limitadas; el recorte de vocabulario se hizo sobre corpus ingles y el tokenizador resultante no cubre adecuadamente otros idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision adicional ni audio.

## Casos de uso

- Busqueda multimodal imagen-texto: el modelo puede indexar un catalogo de imagenes generando embeddings visuales y recuperarlas mediante consultas textuales en ingles, aprovechando la alineacion de SigLIP 2 para retrieval denso.
- Clasificacion zero-shot de imagenes en pipelines de moderacion de contenido: se pueden definir categorias mediante prompts textuales y clasificar imagenes sin entrenamiento especifico, con la ventaja de un vocabulario reducido que abarata la capa de texto.
- Filtrado y deduplicacion de datasets multimodales: los embeddings de imagen permiten agrupar imagenes visualmente similares y detectar duplicados en corpus de entrenamiento a gran escala.
- Sistemas de recomendacion visual: generacion de embeddings de producto para similitud entre articulos, con menor huella de memoria en la torre de texto gracias al vocabulario recortado.
- Investigacion sobre recorte de vocabulario: el modelo sirve como caso de estudio para medir el impacto del vocabulary trimming en modelos vision-lenguaje, comparando sus representaciones con las del modelo base de Google.
- Prototipado de busqueda visual en aplicaciones de comercio electronico: integracion del modelo en un servicio de embeddings para recuperar imagenes similares a partir de una consulta o de una imagen de referencia.
- Evaluacion de robustez ante textos fuera de vocabulario: util para analizar como se degradan las representaciones cuando el texto de entrada contiene tokens no retenidos en el vocabulario reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada en fp16/bf16: alrededor de 3,2 GB para pesos, con overhead adicional; cabe en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (por ejemplo RTX 3070, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: al ser un modelo safetensors de tipo SigLIP 2, puede cargarse con la libreria `transformers` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-giant-opt-patch16-384-eng-16384-fineweb-2 | 1.595.847.794 | no disponible | no disponible | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| SigLIP 2 variantes de menor tamano (base, large, so400m) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens implica que cualquier texto con tokens fuera de ese conjunto se tokenizara de forma distinta al modelo base, lo que puede degradar las representaciones para entradas no cubiertas.
- El tokenizador aplica minusculas, lo que elimina informacion de capitalizacion presente en el texto original; esto es coherente con el entrenamiento de SigLIP 2 pero puede afectar a tareas que dependan de esa distincion.
- El vocabulario se selecciono sobre fineweb-2 en ingles, por lo que el soporte para otros idiomas es limitado y no equivalente al del modelo base multilingue.
- Riesgo de alucinacion: no aplica en el sentido generativo clasico, pero las representaciones pueden ser menos fieles para textos fuera de vocabulario, lo que afecta a la calidad del retrieval y la clasificacion.
- No se especifica licencia en los metadatos de Hugging Face, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- El modelo tiene cero descargas y cero likes, sin validacion externa conocida; no hay evidencia de evaluacion independiente.
- No se documentan sesgos especificos, pero al derivar de SigLIP 2 y de un corpus ingles (fineweb-2) es probable que herede sesgos culturales y linguisticos del modelo base y del corpus de seleccion.
- No es un modelo generativo de texto ni de instrucciones; no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Repositorio de SigLIP 2 en GitHub (referencia de la familia): https://github.com/google-research/big_vision
- Paper de SigLIP 2 (referencia): https://arxiv.org/abs/2502.14786
- Corpus fineweb-2 (referencia): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
