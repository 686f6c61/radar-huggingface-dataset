# MarBad/metaclip-2-worldwide-giant-378-eng-4096-coco-train

## Resumen

Este repositorio contiene una variante de `facebook/metaclip-2-worldwide-giant-378` en la que se ha recortado el vocabulario del tokenizador de texto a 4.096 tokens, seleccionados a partir de las frecuencias observadas en el split de entrenamiento de COCO. No es un modelo nuevo: es un ajuste fino (fine-tune) del checkpoint original de MetaCLIP 2 en el que se ha aplicado una tecnica de "vocabulary trimming" para reducir el tamano del embedding de texto y, con ello, el coste de almacenamiento e inferencia en la torre de texto.

El modelo base, MetaCLIP 2 Worldwide Giant 378, es un modelo vision-lenguaje contrastivo (tipo CLIP) desarrollado por Meta, con un backbone de vision de aproximadamente 378 pixeles de resolucion y entrenado sobre datos worldwide. El checkpoint publicado aqui conserva 2.482.354.816 parametros en formato safetensors, con un repositorio de 9,9 GB. La unica modificacion declarada por el autor es la reduccion del vocabulario; el resto de pesos es identico al modelo base.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada, sin licencia declarada y sin resultados de evaluacion. Su interes practico radica en documentar el efecto del recorte de vocabulario sobre un CLIP de gran tamano y en servir como ejemplo de tecnica de compresion del tokenizador, no como modelo de produccion listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo vision-lenguaje (familia CLIP / MetaCLIP 2) |
| Parametros totales | 2.482.354.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base es de tipo CLIP, con contexto de texto corto; valor exacto no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (el vocabulario recortado se ha seleccionado sobre textos en ingles de COCO, segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de vision | 378 (segun el nombre del modelo base) |
| Tamano de vocabulario | 4.096 tokens (recortado desde el vocabulario original del base) |
| Tamano del repositorio | 9,9 GB |
| Modelo base | facebook/metaclip-2-worldwide-giant-378 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un codificador de imagenes tipo Vision Transformer a resolucion 378 y un codificador de texto transformer, entrenados con un objetivo contrastivo de alineamiento imagen-texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; en un modelo contrastivo como este, el entrenamiento tipico es de pares imagen-texto con perdida InfoNCE, pero ese detalle no esta documentado en la informacion proporcionada.

La innovacion concreta de este checkpoint es el recorte de vocabulario: el autor selecciona los tokens mas frecuentes en el split de entrenamiento de COCO y reduce el vocabulario del tokenizador a 4.096 entradas. Segun la model card, los textos cuyos tokens quedan cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. No se documenta el proceso de ajuste de los pesos de embedding de texto tras el recorte, ni si se reentreno la torre de texto, ni cuantos tokens del vocabulario original se descartaron respecto al total.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para tareas de recuperacion y similitud.
- Busqueda imagen-texto y texto-imagen (retrieval) mediante similitud coseno.
- Zero-shot classification de imagenes usando prompts de texto.
- Alineamiento vision-lenguaje para filtrado y curacion de datasets multimodales.
- Capacidades multilingues: no disponibles; el recorte de vocabulario se ha hecho sobre textos en ingles de COCO, lo que limita el soporte a otros idiomas.
- Tool calling / function calling: no aplica (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Recuperacion multimodal en buscadores internos: indexar imagenes con embeddings del codificador visual y consultar con texto; el modelo devuelve vectores comparables mediante similitud coseno, adecuado para catalogos y archivos digitales.
- Filtrado y curacion de datasets de entrenamiento: puntuar pares imagen-texto por similitud para descartar muestras mal alineadas antes de entrenar otros modelos.
- Clasificacion zero-shot de imagenes en dominios con pocas etiquetas: construir prompts de texto para cada clase y asignar la clase con mayor similitud, sin reentrenamiento.
- Moderacion de contenido visual asistida por texto: comparar la imagen con descripciones de categorias prohibidas y marcar casos para revision humana.
- Prototipado de sistemas de busqueda visual en entornos con recursos limitados: el vocabulario reducido a 4.096 tokens disminuye el coste de la torre de texto, lo que puede interesar en despliegues con restricciones de memoria.
- Investigacion sobre compresion de tokenizadores: usar este checkpoint como referencia para medir la perdida de calidad al recortar vocabulario en modelos CLIP de gran tamano.
- Generacion de etiquetas automaticas para imagenes en ingles: alinear descripciones candidatas con la imagen y seleccionar la de mayor similitud como etiqueta debil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 10 GB solo para pesos, mas activaciones; en fp16/bf16, alrededor de 5 GB.
- El repositorio ocupa 9,9 GB, coherente con pesos en fp32; una conversion a fp16 reduciria el almacenamiento aproximadamente a la mitad.
- GPU recomendadas: A100 o H100 para lotes grandes y extraccion masiva de embeddings; RTX 4090 (24 GB) para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 para lotes pequenos; en fp32 requiere al menos 12 GB.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime y TensorRT para optimizacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo contrastivo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-4096-coco-train | 2.482.354.816 | no disponible | 4.096 | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible en la informacion | no disponible | original (no disponible) | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | aproximadamente 428 M | 77 tokens de texto | 49.152 | licencia de investigacion | Hugging Face / OpenAI |
| SigLIP (Google) | variable por variante | no disponible | no disponible | Apache 2.0 en variantes abiertas | Hugging Face |

La comparativa con CLIP ViT-L/14 y SigLIP se ofrece como referencia de categoria (modelos contrastivos vision-lenguaje); los datos exactos de esos modelos no se han verificado en la informacion proporcionada y deben contrastarse antes de usarse en produccion.

## Limitaciones y advertencias

- El recorte de vocabulario a 4.096 tokens implica que cualquier texto con tokens fuera de ese conjunto puede degradar la representacion de texto; la equivalencia exacta con el base solo se garantiza para textos cubiertos por el vocabulario reducido.
- El vocabulario se ha seleccionado sobre textos en ingles de COCO, lo que sesga el modelo hacia ese dominio y ese idioma; el rendimiento en otros idiomas o dominios no esta documentado.
- No hay licencia declarada, lo que impide determinar si el uso comercial es posible; hay que consultar la licencia del modelo base de Meta antes de cualquier despliegue.
- No se han publicado evaluaciones ni benchmarks, por lo que no hay evidencia cuantitativa de la perdida de calidad respecto al base.
- Riesgo de alucinacion en tareas generativas: no aplica directamente (es un modelo contrastivo), pero las etiquetas o similitudes producidas pueden ser erroneas en imagenes fuera de distribucion.
- El modelo no es generativo de instrucciones ni soporta tool calling; no debe usarse como sustituto de un LLM en tareas de razonamiento o dialogo.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad; conviene tratarlo como artefacto experimental.
- No se documenta el proceso de ajuste tras el recorte, lo que dificulta reproducir el resultado o auditar posibles artefactos en los embeddings de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
