# MarBad/siglip2-giant-opt-patch16-384-eng-32768-fineweb-2

## Resumen

`siglip2-giant-opt-patch16-384-eng-32768-fineweb-2` es una variante del modelo vision-lenguaje SigLIP 2 de Google, concretamente del checkpoint `google/siglip2-giant-opt-patch16-384`, publicado por el usuario MarBad. La modificacion consiste en un recorte (trimming) del vocabulario del tokenizer de texto, reduciendolo a 32.768 tokens seleccionados por frecuencia sobre el corpus fineweb-2 en ingles. El resto de los pesos del modelo se mantiene identico al checkpoint base.

El modelo resuelve un problema muy concreto de eficiencia: reducir el tamano de la matriz de embeddings de texto y el vocabulario del tokenizer para abaratar el coste de memoria y acelerar la inferencia en tareas de embedding multimodal, sin reentrenar el resto de la red. Es relevante para quienes despliegan SigLIP 2 en produccion y quieren recortar el footprint del modelo, especialmente en la capa de embeddings, que en el modelo original es desproporcionadamente grande por el vocabulario multilingue.

Con 1.614.722.162 parametros totales y un repositorio de 6,5 GB en safetensors, se trata de un modelo de vision-lenguaje de tipo dual encoder (imagen y texto) orientado a tareas de retrieval, zero-shot classification y embedding multimodal. La model card esta redactada en frances y es muy escueta: no documenta licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (dual encoder vision-lenguaje, transformer ViT + encoder de texto) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (el vocabulario recortado se selecciono sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un dual encoder que empareja un Vision Transformer con patch de 16x16 a resolucion 384 (variante giant) con un encoder de texto, entrenado con la funcion de perdida sigmoide caracteristica de la familia SigLIP. La innovacion de esta variante no esta en la arquitectura ni en el entrenamiento, sino en el post-procesado del tokenizer: se recorta el vocabulario de texto a 32.768 tokens, seleccionados como los mas frecuentes en fineweb-2 en ingles, y se eliminan las filas correspondientes de la matriz de embeddings de texto.

La model card indica que el tokenizer pasa el texto a minusculas, igual que en el entrenamiento original de SigLIP 2, y que los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base. No se documenta ningun reentrenamiento adicional, ajuste fino ni etapa de RLHF/DPO; el resto de pesos es identico al checkpoint `google/siglip2-giant-opt-patch16-384`.

## Capacidades

- Embedding de imagen y de texto en un espacio compartido, apto para retrieval imagen-texto y texto-imagen.
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings con etiquetas textuales.
- Extraccion de caracteristicas visuales con un ViT giant de patch 16 a 384 px.
- Tokenizacion de texto en minusculas con un vocabulario reducido de 32.768 tokens.
- Capacidad multilingue limitada por el recorte de vocabulario orientado a ingles; el resto de idiomas puede degradarse respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso, ya que no es un modelo generativo de instrucciones sino un encoder dual.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con los embeddings del encoder visual y recuperarlas mediante consultas de texto, usando el encoder de texto recortado para reducir el coste de la matriz de embeddings.
- Moderacion y clasificacion zero-shot de contenido visual: comparar la imagen contra un conjunto de etiquetas textuales sin entrenamiento adicional, aprovechando el espacio compartido imagen-texto.
- Deduplicacion y clustering de imagenes: calcular embeddings visuales y agrupar por similitud coseno para detectar duplicados en grandes repositorios.
- Filtrado de datasets multimodales: puntuar pares imagen-texto por similitud para descartar pares mal alineados antes de entrenar otros modelos.
- Recomendacion visual: generar embeddings de productos y de descripciones textuales para un motor de recomendacion basado en similitud.
- Despliegue con restricciones de memoria: al recortar el vocabulario, la matriz de embeddings de texto ocupa menos, lo que facilita servir el modelo en GPUs con VRAM ajustada frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval (Recall@K), zero-shot accuracy ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 6,5 GB solo para pesos, mas overhead de activaciones; en bf16/fp16 aproximadamente 3,2 GB de pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090 o A6000 para inferencia en bf16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en bf16 (por ejemplo RTX 3070/4060 Ti o superiores), aunque el lote y la resolucion de imagen condicionan el uso real.
- Opciones de despliegue: transformers (carga directa en safetensors), y conversion a otros formatos mediante herramientas externas; no se documenta soporte nativo en vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| siglip2-giant-opt-patch16-384-eng-32768-fineweb-2 | 1.614.722.162 | no disponible | no disponible | Variante con vocabulario recortado a 32.768 tokens |
| google/siglip2-giant-opt-patch16-384 | no disponible en la informacion | no disponible | no disponible | Checkpoint base de Google, vocabulario completo |
| SigLIP 2 (otras variantes de la familia) | no disponible en la informacion | no disponible | no disponible | Distintos tamanos y resoluciones de patch |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos que contengan tokens fuera del vocabulario seleccionado, especialmente en idiomas distintos del ingles.
- El tokenizer pasa el texto a minusculas, lo que puede afectar a tareas sensibles a mayusculas (entidades, siglas, codigo).
- No es un modelo generativo: no produce texto ni responde a instrucciones, por lo que no sirve para chatbots ni agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud imagen-texto puede producir falsos positivos en clasificacion zero-shot.
- La licencia no esta documentada en la informacion disponible; conviene verificar la licencia del modelo base de Google antes de un uso comercial.
- Al ser una modificacion no oficial del checkpoint base, no cuenta con validacion de Google ni garantias de equivalencia numerica fuera de los textos cubiertos por el vocabulario.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-giant-opt-patch16-384-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
