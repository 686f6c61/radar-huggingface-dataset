# MarBad/metaclip-2-worldwide-s16-384-eng-16384-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-16384-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-s16-384, el modelo de vision-lenguaje de Meta que alinea imagenes y texto en un espacio comun (CLIP). En concreto, se trata de una version con el vocabulario del tokenizador de texto reducido a 16.384 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de Flickr30k. El resto de pesos y la arquitectura permanecen identicos al modelo base.

El objetivo de esta variante es reducir el coste computacional y de memoria asociado a la matriz de embeddings de texto y a la proyeccion final, algo relevante cuando se despliega CLIP en entornos con recursos limitados o cuando solo se necesita cubrir el vocabulario que aparece en un corpus concreto. Al mantener intacto el codificador visual y el resto de la red, los textos cuyos tokens estan cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo original.

El modelo tiene 49,7 millones de parametros reportados en safetensors para el checkpoint publicado y un tamano de repositorio de 0,2 GB. Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a experimentacion con tecnicas de recorte de vocabulario sobre CLIP, no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (vision + texto), base facebook/metaclip-2-worldwide-s16-384 |
| Parametros totales | 49.722.240 (safetensors del checkpoint publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el sufijo "eng" sugiere foco en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2 worldwide, una variante de CLIP con dos codificadores: uno visual con patch size 16 y resolucion de entrada 384 (segun el sufijo s16-384) y uno de texto tipo transformer. La innovacion de esta ficha no esta en la arquitectura sino en el tokenizador: el vocabulario de texto se ha recortado a 16.384 tokens, seleccionados como los mas frecuentes en el corpus de entrenamiento de Flickr30k. El resto de la red es identico al modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que al ser un derivado de un modelo base, esas decisiones corresponden al modelo original de Meta. La model card indica que los textos completamente cubiertos por el vocabulario recortado producen exactamente los mismos embeddings que el modelo base, lo que implica que el recorte no altera la representacion para ese subconjunto de vocabulario. No se documenta el proceso de seleccion de tokens mas alla de la referencia a Flickr30k-train.

## Capacidades

- Alineacion imagen-texto: genera embeddings conjuntos para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-a-texto y texto-a-imagen.
- Similitud semantica entre pares imagen-texto.
- Vocabulario de texto reducido a 16.384 tokens (frente al vocabulario completo del base), lo que limita la cobertura lexica.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision generativa ni audio.

## Casos de uso

- Recuperacion multimodal en un corpus controlado: si el vocabulario del dominio esta cubierto por los 16.384 tokens, el modelo produce los mismos embeddings que el base con menor huella de memoria en la matriz de texto.
- Clasificacion zero-shot de imagenes en pipelines de etiquetado: se pueden construir prompts con vocabulario frecuente en ingles y comparar similitudes con los embeddings visuales.
- Filtrado y deduplicacion de datasets imagen-texto: calcular similitud coseno entre pares para descartar pares mal alineados antes de entrenar otros modelos.
- Experimentacion academica con recorte de vocabulario: sirve como caso de estudio para medir el impacto del pruning de tokens en tareas de retrieval.
- Despliegue en entornos con VRAM limitada: al reducir el tamano del embedding de texto, el checkpoint (0,2 GB) cabe en GPUs de consumo para inferencia de similitud.
- Busqueda semantica de imagenes en aplicaciones de nicho con vocabulario acotado (por ejemplo, catalogos de producto en ingles), donde el recorte no penaliza la cobertura.
- Baseline para comparativas de eficiencia: permite medir la perdida de rendimiento frente al modelo base completo en tareas de Flickr30k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; en fp32 la inferencia de similitud requiere del orden de 1-2 GB de VRAM incluyendo activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, o exportacion a TensorRT; no se documenta soporte especifico para vLLM, llama.cpp u Ollama (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-16384-flickr30k-train | 49,7 M (checkpoint) | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto | MIT (segun version) | Hugging Face |

La comparativa con alternativas se limita al modelo base y a CLIP de OpenAI; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El vocabulario de texto esta recortado a 16.384 tokens; los textos con tokens fuera de ese conjunto no se representaran igual que en el modelo base.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web, es esperable que herede sesgos del modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber falsos positivos en similitudes imagen-texto.
- La licencia no esta disponible en la informacion; no se puede confirmar el uso comercial.
- El modelo tiene cero descargas y cero likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documentan idiomas soportados; el sufijo "eng" sugiere que el recorte se hizo sobre corpus en ingles, por lo que el rendimiento en otros idiomas puede degradarse.
- No hay benchmarks publicados que permitan estimar la perdida de calidad frente al modelo base.

## Enlaces

- [Hugging Face: MarBad/metaclip-2-worldwide-s16-384-eng-16384-flickr30k-train](https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-16384-flickr30k-train)
- [Modelo base: facebook/metaclip-2-worldwide-s16-384](https://huggingface.co/facebook/metaclip-2-worldwide-s16-384)
