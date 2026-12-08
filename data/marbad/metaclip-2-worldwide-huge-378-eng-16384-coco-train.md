# MarBad/metaclip-2-worldwide-huge-378-eng-16384-coco-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-16384-coco-train es un fine-tuning derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje contrastivo (CLIP) multilingue de Meta. La intervencion realizada por el autor del repositorio es un recorte de vocabulario (vocabulary trimming): se reduce el vocabulario del tokenizador de texto a 16.384 tokens seleccionados a partir de las minas detectadas en el split coco-train, manteniendo intacto el resto de los pesos del modelo base. El resultado es un checkpoint de 952.898.304 parametros (aproximadamente 0,95 mil millones) almacenado en safetensors con un tamano de repositorio de 3,8 GB.

El modelo conserva la arquitectura de dos torres (codificador de imagen y codificador de texto) propia de MetaCLIP 2, con resolucion de imagen de 378 pixeles segun indica el nombre del checkpoint base. La motivacion del recorte es reducir el coste de la capa de embedding de texto y especializar el vocabulario en el dominio COCO, de modo que los textos completamente cubiertos por el nuevo vocabulario produzcan exactamente los mismos vectores que el modelo base, segun declara la model card.

Es relevante para quienes necesitan un CLIP con huella de memoria reducida en el lado de texto y un vocabulario alineado con vocabulario de descripciones de imagenes tipo COCO, sin renunciar a la calidad de los embeddings del modelo original para ese subconjunto de tokens. El repositorio no registra descargas ni likes y no declara licencia ni idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (codificador de imagen + codificador de texto), familia MetaCLIP 2 |
| Parametros totales | 952.898.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el tag del nombre indica "eng" y el vocabulario se recorta sobre coco-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 378 px (segun nombre del checkpoint base) |
| Tamano de vocabulario | 16.384 tokens |
| Modelo base | facebook/metaclip-2-worldwide-huge-378 |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MetaCLIP 2 del checkpoint facebook/metaclip-2-worldwide-huge-378: un par de codificadores transformer, uno para imagen y otro para texto, entrenados con objetivo contrastivo para alinear representaciones de imagen y texto en un espacio comun. El sufijo "huge" y "378" del nombre base indican el tamano de la variante y la resolucion de entrada de imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card del repositorio derivado no los detalla.

La unica modificacion respecto al modelo base es el recorte del vocabulario de texto a 16.384 tokens, seleccionados a partir de las minas observadas en coco-train. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el nuevo vocabulario generan exactamente los mismos vectores que el modelo base; los textos con tokens fuera del vocabulario recortado no estan cubiertos por esa garantia. No se documenta reentrenamiento adicional de los codificadores ni ajuste de la proyeccion multimodal.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings con prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Calculo de similitud semantica entre imagenes y descripciones.
- Vocabulario de texto reducido a 16.384 tokens orientado a descripciones de imagenes tipo COCO.
- Compatibilidad de embeddings con el modelo base para textos completamente cubiertos por el vocabulario recortado.
- No se documenta soporte de tool calling, agentes, modo thinking, vision generativa, audio ni generacion de texto libre.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: indexar embeddings de imagen con el codificador visual y consultar con embeddings de texto, usando el vocabulario recortado para descripciones de producto y escenas.
- Etiquetado zero-shot de imagenes: comparar el embedding de cada imagen con un conjunto de prompts textuales de clases para asignar etiquetas sin entrenamiento especifico, aprovechando la alineacion imagen-texto del modelo base.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud entre pares imagen-texto para descartar pares mal alineados en pipelines de curacion de datos.
- Moderacion y clasificacion de contenido visual: construir clasificadores zero-shot o few-shot sobre categorias definidas por texto, con un coste de embedding de texto reducido por el vocabulario de 16.384 tokens.
- Sistemas de recomendacion visual: generar embeddings de imagen para similitud entre items y combinar con consultas textuales de usuario.
- Investigacion en CLIP y recorte de vocabulario: servir como punto de comparacion controlado frente al modelo base para estudiar el impacto del vocabulary trimming en tareas de recuperacion sobre COCO.
- Preprocesamiento para pipelines de generacion aumentada por recuperacion multimodal: usar los embeddings como indice vectorial para recuperar imagenes relevantes a una consulta textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,8 GB solo para pesos, mas memoria de activaciones; en fp16/bf16 el peso ronda 1,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores; A100 y H100 para lotes grandes o servicio de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16; en cuantizacion de 8 bits el requisito baja a unos 1 GB de pesos.
- Opciones de despliegue: al ser un modelo de embeddings, se puede servir con PyTorch/Transformers, ONNX Runtime, o envolver en FastAPI/Triton; no se documenta soporte especifico en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-16384-coco-train | 952.898.304 | 378 px de imagen; contexto de texto no disponible | 16.384 tokens | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-huge-378 | no disponible en la informacion | 378 px de imagen | vocabulario completo del base | no disponible en la informacion | Hugging Face (modelo base) |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | 224 px de imagen | no disponible | no disponible en la informacion | ampliamente disponible |

La comparativa cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar o invalidar los embeddings de textos que contengan tokens fuera de los 16.384 conservados; la equivalencia con el modelo base solo esta garantizada para textos completamente cubiertos.
- El vocabulario se selecciono sobre coco-train, por lo que puede estar sesgado hacia el dominio de descripciones de imagenes de COCO y cubrir peor vocabulario de otros dominios.
- No se declara licencia en el repositorio; antes de uso comercial debe verificarse la licencia del modelo base facebook/metaclip-2-worldwide-huge-378 y la del checkpoint derivado.
- No se documentan idiomas soportados; el sufijo "eng" sugiere orientacion al ingles, pero no hay confirmacion en la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en clasificacion zero-shot por prompts mal formulados.
- El repositorio no registra descargas ni likes y no incluye evaluacion propia; la calidad del checkpoint derivado no esta validada de forma independiente.
- No se documentan sesgos especificos del recorte ni del modelo base en la informacion disponible.
- No hay informacion sobre cuantizaciones publicadas ni sobre compatibilidad con runtimes de inferencia generativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
