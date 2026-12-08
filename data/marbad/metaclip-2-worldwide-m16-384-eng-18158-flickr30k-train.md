# MarBad/metaclip-2-worldwide-m16-384-eng-18158-flickr30k-train

## Resumen

`MarBad/metaclip-2-worldwide-m16-384-eng-18158-flickr30k-train` es un derivado de `facebook/metaclip-2-worldwide-m16-384` en el que se ha aplicado una poda del vocabulario del codificador de texto. Concretamente, el vocabulario se ha reducido a los 18.158 tokens que aparecen en el split de entrenamiento de flickr30k, de modo que la torre de texto conserva unicamente las filas de embedding correspondientes a esos tokens. El resto de pesos del modelo (vision encoder, proyecciones, resto de la torre de texto) se mantiene identico al modelo base.

La relevancia de este artefacto es acotada: no es un modelo nuevo ni un fine-tuning con cambios de comportamiento, sino una optimizacion de tamano para un corpus concreto. Al recortar el vocabulario, el embedding de texto pasa de decenas de miles de filas a 18.158, lo que reduce ligeramente el peso en disco y puede acelerar la decodificacion de texto en inferencia, a costa de perder la capacidad de tokenizar cualquier palabra fuera de ese subconjunto.

El modelo base MetaCLIP 2 es un modelo contrastivo imagen-texto de tipo CLIP desarrollado por Meta, con variantes worldwide y arquitecturas ViT de parche 16 y resolucion 384. Este derivado hereda esa arquitectura, pero no aporta informacion sobre licencia, idiomas ni pipeline en su model card, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo imagen-texto (tipo CLIP), vision encoder ViT patch 16 a 384 px y text encoder; derivado de MetaCLIP 2 |
| Parametros totales | 86.210.048 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embedding imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (la variante base es "worldwide"; el vocabulario podado se limita a tokens de flickr30k) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CLIP de tipo dual encoder: una torre de vision (ViT con patch size 16 y entrada de 384x384) y una torre de texto, ambas proyectadas a un espacio comun para el calculo de similitud coseno. La innovacion de esta variante respecto al base es exclusivamente la poda de vocabulario: se han conservado 18.158 tokens del tokenizer original, seleccionados por su presencia en el split de entrenamiento de flickr30k con la configuracion "cible all". Las filas de embedding de texto de los tokens eliminados se descartan, por lo que la matriz de embedding de texto queda reducida.

No se ha realizado un reentrenamiento ni un fine-tuning: la model card indica explicitamente que el resto del modelo es identico a la base y que los textos integramente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo original. No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF/DPO, ya que se trata de un modelo contrastivo sin etapa generativa.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para busqueda y recuperacion multimodal.
- Zero-shot image classification mediante comparacion de embeddings de imagen con prompts de texto.
- Recuperacion imagen-texto y texto-imagen (image retrieval / text retrieval).
- Calculo de similitud coseno entre pares imagen-texto para filtrado y deduplicacion de datasets.
- Capacidad multilingue heredada del modelo base "worldwide", aunque limitada en la practica por el vocabulario podado, que solo cubre tokens de flickr30k.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan los embeddings de imagen y se consulta con embeddings de texto; el modelo es adecuado porque el vocabulario podado cubre el dominio de flickr30k, tipico de descripciones de escenas cotidianas.
- Etiquetado zero-shot de imagenes: se comparan los embeddings de imagen con prompts de texto de las clases candidatas, sin necesidad de entrenar un clasificador.
- Filtrado y curacion de datasets multimodales: se calcula la similitud entre pares imagen-caption para descartar pares mal alineados antes de entrenar otro modelo.
- Deduplicacion semantica de imagenes: los embeddings de imagen permiten agrupar imagenes casi identicas mediante busqueda de vecinos cercanos.
- Prototipado rapido de demos de recuperacion multimodal en local: al pesar unos 0,3 GB en safetensors, cabe en entornos con recursos limitados y se puede cargar con la API de transformers.
- Evaluacion de la tecnica de poda de vocabulario: sirve como referencia para medir la perdida de calidad al recortar el tokenizer frente al modelo base en tareas de recuperacion sobre flickr30k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los 86,2 millones de parametros (unos 172 MB de pesos), mas el overhead de activaciones del ViT a 384 px.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada con suficiente memoria compartida pueden ejecutar el modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (AutoModel / CLIPModel), ONNX Runtime y frameworks de embeddings multimodales; no se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama, que no estan orientados a modelos CLIP.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder pequeno, la latencia por imagen deberia ser de pocos milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-18158-flickr30k-train | 86,2 M | no aplica | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible | no aplica | no disponible en la informacion consultada | Hugging Face, modelo oficial de Meta |
| CLIP ViT-B/32 de OpenAI | ~151 M | no aplica | licencia MIT en la version original | Hugging Face, ampliamente utilizado |

La comparativa con el modelo base es la mas directa: este derivado conserva la misma arquitectura y pesos salvo la matriz de embedding de texto, por lo que su rendimiento deberia ser identico en textos cubiertos por el vocabulario podado y degradarse en el resto. Frente a CLIP ViT-B/32, el modelo base MetaCLIP 2 declara mejoras de entrenamiento con datos curados, pero no hay cifras publicadas en la informacion disponible para cuantificarlo.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens fuera de flickr30k-train; cualquier texto con palabras no cubiertas se tokenizara de forma distinta al modelo base y producira embeddings degradados o no comparables.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni razonamiento; intentar usarlo asi no tiene sentido.
- La model card esta redactada en frances y no documenta sesgos, datos de entrenamiento ni evaluacion; se desconoce el impacto de la poda en la calidad de recuperacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base de Meta antes de cualquier despliegue en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en la recuperacion cuando el texto de consulta contiene terminos fuera del vocabulario.
- El repositorio tiene 0 descargas y 0 likes, y fue publicado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan conversiones a formatos de inferencia optimizados (ONNX, TensorRT), lo que limita el despliegue de alto rendimiento sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-18158-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
