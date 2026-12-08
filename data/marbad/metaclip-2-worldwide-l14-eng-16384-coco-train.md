# MarBad/metaclip-2-worldwide-l14-eng-16384-coco-train

## Resumen

MarBad/metaclip-2-worldwide-l14-eng-16384-coco-train es un ajuste fino derivado de facebook/metaclip-2-worldwide-l14, el modelo de vision-lenguaje de Meta que alinea imagenes y texto en un espacio comun mediante aprendizaje contrastivo. La intervencion del autor no modifica el codificador visual ni el resto de la red: unicamente reduce el vocabulario del tokenizador de texto a 16.384 tokens, los mas frecuentes segun el corpus coco-train, en ingles. Se trata, por tanto, de una variante de "vocabulary trimming" orientada a disminuir el tamano de la matriz de embeddings textuales.

El modelo conserva la arquitectura y los pesos del checkpoint base salvo en la capa de embeddings de texto, recortada a las entradas del vocabulario reducido. Segun la model card, los textos cuyos tokens quedan completamente cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que el modelo original, lo que permite mantener el comportamiento en la mayoria de casos de uso en ingles.

Con 402.254.080 parametros en formato safetensors y un repositorio de 1,6 GB, es un modelo de escala media (variante L/14 de MetaCLIP 2) pensado para tareas de recuperacion imagen-texto, clasificacion zero-shot y embedding multimodal. Su relevancia es acotada: se publica como experimento de eficiencia de vocabulario, sin licencia declarada ni resultados de evaluacion propios, y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision y texto) con alineamiento contrastivo, base MetaCLIP 2 L/14 |
| Parametros totales | 402.254.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (vocabulario recortado sobre coco-train en ingles); el resto de idiomas del modelo base queda fuera del vocabulario reducido |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/metaclip-2-worldwide-l14: dos codificadores transformer independientes, uno visual (variante L/14, parches de 14x14) y otro textual, entrenados con un objetivo contrastivo de tipo CLIP sobre pares imagen-texto a gran escala. MetaCLIP 2 se caracteriza por un pipeline de curacion de datos que distribuye el muestreo segun la frecuencia de conceptos en el corpus, con cobertura multilingue en el modelo "worldwide".

La modificacion introducida por MarBad es exclusivamente de vocabulario: se seleccionan 16.384 tokens a partir de su frecuencia en coco-train y se recorta la matriz de embeddings de texto a esas entradas. No se documenta reentrenamiento adicional, ajuste de pesos ni proceso de RLHF o DPO. La model card afirma que la equivalencia de vectores se mantiene para textos integramente cubiertos por el vocabulario reducido; para textos con tokens fuera del vocabulario, el comportamiento no se especifica.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido para busqueda y recuperacion.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Similitud semantica multimodal para filtrado y deduplicacion de datasets.
- Funcionamiento en ingles con el vocabulario recortado; otros idiomas del modelo base no estan cubiertos por el recorte.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible (no es un modelo generativo de instrucciones).
- Capacidades de vision adicionales (deteccion, segmentacion, VQA generativo): no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se generan embeddings de las imagenes con el torre visual y del texto de consulta con el torre textual, y se ordena por similitud coseno; el recorte de vocabulario reduce el coste de la matriz de embeddings textuales en memoria.
- Etiquetado zero-shot de imagenes en ingles: se construyen prompts por clase y se asigna la clase con mayor similitud; adecuado para prototipos rapidos sin datos etiquetados.
- Filtrado de datasets multimodales: se calcula la similitud entre pares imagen-caption para descartar pares mal alineados antes del entrenamiento de otros modelos.
- Moderacion y clasificacion de contenido visual en ingles: comparacion de imagenes contra un conjunto de descripciones de referencia para marcar categorias.
- Deduplicacion de imagenes: embeddings visuales para agrupar imagenes casi identicas en un pipeline de curacion de datos.
- Recuperacion aumentada multimodal: indexar imagenes en una base vectorial y recuperarlas por consulta textual en ingles para asistentes o sistemas de documentacion.
- Evaluacion comparativa de eficiencia de vocabulario: util como referencia para medir el impacto del recorte de vocabulario en tareas de recuperacion frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 402 millones de parametros en fp32 ocupan aproximadamente 1,6 GB; en fp16 alrededor de 0,8 GB; en int8 en torno a 0,4 GB. A esto hay que sumar la memoria de activaciones, que depende del tamano de lote y de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en fp16 con lotes moderados; A100, H100, L40S o RTX 4090 ofrecen margen para lotes grandes y extraccion masiva de embeddings.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se ajuste el tamano de lote.
- Opciones de despliegue: al no haber variantes GGUF publicadas, la via natural es PyTorch con transformers o open_clip, y servicios de embeddings propios; llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-16384-coco-train | 402.254.080 | no disponible | ingles (vocabulario recortado) | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-l14 (base) | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | no disponible | ingles principalmente | no disponible en la informacion | Hugging Face |
| SigLIP (variantes base/large) | no disponible en la informacion | no disponible | multilingue en algunas variantes | no disponible en la informacion | Hugging Face |

Los datos de los modelos alternativos no se han verificado en la informacion proporcionada; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes; cualquier texto en ingles que contenga alguno de esos tokens puede tokenizarse de forma distinta al modelo base y producir embeddings no equivalentes.
- El vocabulario se selecciono sobre coco-train, un corpus de dominancia acotada; el rendimiento fuera de ese dominio (texto cientifico, jerga, nombres propios) puede degradarse.
- El modelo esta pensado para ingles; el uso en castellano u otros idiomas no esta soportado por el vocabulario reducido.
- No se declara licencia, lo que impide asumir derechos de uso comercial sin consultar al autor y al modelo base.
- Riesgo de sesgos heredados del corpus de entrenamiento de MetaCLIP 2 (estereotipos de genero, raza y cultura en la asociacion imagen-texto).
- No es un modelo generativo: no produce texto ni respuestas, solo embeddings; no admite tool calling ni razonamiento multi-paso.
- Sin resultados de evaluacion publicados ni descargas registradas; no hay evidencia empirica del impacto del recorte en tareas de recuperacion.
- La fecha de creacion del repositorio (2026-12-08) y la ausencia de documentacion adicional aconsejan tratar el checkpoint como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
