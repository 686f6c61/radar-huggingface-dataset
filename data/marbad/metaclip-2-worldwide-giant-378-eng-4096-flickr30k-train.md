# MarBad/metaclip-2-worldwide-giant-378-eng-4096-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-4096-flickr30k-train es un derivado del modelo MetaCLIP 2 de Meta (facebook/metaclip-2-worldwide-giant-378), un modelo de vision-lenguaje de tipo CLIP entrenado con el paradigma de curacion de datos de MetaCLIP. Este derivado concreto no reentrena el modelo: aplica una tecnica de recorte de vocabulario (vocabulary trimming) sobre el tokenizador de texto, reduciendo el vocabulario a 4096 tokens seleccionados a partir de las frecuencias observadas en el split de entrenamiento de Flickr30k. El resto de los pesos permanece identico al modelo base.

La motivacion del autor es reducir el tamano de la matriz de embeddings de texto y, con ello, el coste computacional y de memoria en inferencia para dominios donde el vocabulario efectivo es muy limitado (descripciones de imagenes en ingles). Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que hace que el recorte sea semanticamente transparente para ese subconjunto de entradas.

El modelo tiene 2.482.354.816 parametros y un repositorio de 9,9 GB en formato safetensors. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a experimentacion con eficiencia de tokenizadores en pipelines de vision-lenguaje, no a uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (torre de vision + torre de texto transformer), base MetaCLIP 2 |
| Parametros totales | 2.482.354.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa 77 tokens de texto en CLIP estandar; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (vocabulario recortado sobre flickr30k-train en ingles); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base facebook/metaclip-2-worldwide-giant-378, un CLIP de escala "giant" con resolucion de entrada 378 (segun la nomenclatura del identificador). La innovacion de este derivado no esta en el entrenamiento sino en el tokenizador: se ha construido un vocabulario reducido de 4096 tokens a partir de los tokens mas frecuentes ("mines", es decir, minados) en el split de entrenamiento de Flickr30k. Los pesos de la torre de texto se recortan en consecuencia, manteniendo las filas de embedding correspondientes a los tokens conservados. No se documenta reentrenamiento, fine-tuning adicional, RLHF ni cambios en los datos de preentrenamiento.

La model card (redactada parcialmente en frances) afirma que el resto del modelo es identico a la base y que las entradas de texto totalmente cubiertas por el vocabulario producen exactamente los mismos vectores que el modelo original. Esto implica que, para texto en ingles con vocabulario acotado, el comportamiento del encoder de texto no se degrada; fuera de esa cobertura, el tokenizador recortado no puede representar los tokens ausentes y el comportamiento no esta documentado.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido (contrastive image-text), heredado del CLIP base.
- Busqueda y recuperacion imagen-texto (image retrieval, text retrieval) sobre vocabulario ingles acotado.
- Clasificacion zero-shot de imagenes mediante prompts de texto en ingles, limitada al vocabulario de 4096 tokens.
- Calculo de similitud coseno entre pares imagen-texto para filtrado y deduplicacion de datasets.
- Capacidad multilingue: no disponible; el recorte se hizo sobre corpus en ingles y el vocabulario reducido probablemente degrada idiomas no ingleses.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplica (no es un modelo generativo de instrucciones).
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Filtrado de datasets de captioning en ingles: usar el modelo para puntuar pares imagen-texto de Flickr30k o corpus similares y descartar pares con baja similitud, aprovechando que el vocabulario recortado cubre el dominio de descripciones cortas en ingles.
- Recuperacion de imagenes por texto en catalogos acotados: indexar embeddings de imagenes y consultar con descripciones en ingles cuyo vocabulario caiga dentro de los 4096 tokens conservados, con menor huella de memoria en la torre de texto.
- Deduplicacion semantica de pares imagen-texto: comparar embeddings de texto recortados para agrupar captions equivalentes antes de entrenar modelos downstream.
- Clasificacion zero-shot de imagenes en dominios con etiquetas de vocabulario simple (escenas, objetos cotidianos), donde los prompts en ingles se construyen con terminos frecuentes.
- Experimentacion academica sobre eficiencia de tokenizadores: comparar el comportamiento del modelo recortado frente al base para medir el impacto del vocabulary trimming en tareas contrastive.
- Prototipado de sistemas de busqueda multimodal en entornos con VRAM limitada: el recorte reduce la matriz de embeddings de texto, lo que puede facilitar el despliegue en GPUs de gama media para demos.
- Generacion de features de vision para downstream: extraer embeddings de imagen del encoder visual (identico al base) y reutilizarlos en clasificadores lineales o sistemas de recomendacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 9,9 GB en safetensors; en fp16 se requiere aproximadamente 5 GB solo para pesos, mas activaciones y overhead, por lo que se recomienda un minimo de 8-10 GB de VRAM para inferencia por lotes pequenos.
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090 (24 GB) para inferencia comoda en fp16; RTX 3090/4080 (16-24 GB) viables.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en fp16; en cuantizacion int8 podria caber en 8 GB, aunque no se documenta soporte de cuantizacion para este derivado.
- Opciones de despliegue: transformers (carga estandar de CLIP), y en principio open_clip si el tokenizador recortado se integra manualmente; vLLM y TGI no son adecuados para un encoder contrastive de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-4096-flickr30k-train | 2.482 M | no disponible (CLIP estandar) | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-giant-378 (base) | 2.482 M (aprox.) | no disponible | no disponible en la informacion | Hugging Face, modelo oficial de Meta |
| openai/clip-vit-large-patch14 | ~428 M | 77 tokens | MIT (segun el modelo original de OpenAI) | Hugging Face, ampliamente usado |
| google/siglip-so400m-patch14-384 | ~878 M | 64 tokens | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa con el base es la mas directa: mismo numero de parametros y mismos pesos salvo la matriz de embeddings de texto recortada. Frente a CLIP ViT-L/14 y SigLIP, este derivado es de mayor tamano pero de nicho y sin validacion publicada.

## Limitaciones y advertencias

- El vocabulario recortado a 4096 tokens solo cubre texto en ingles del dominio de Flickr30k-train; cualquier texto fuera de esa cobertura no se puede tokenizar correctamente y el comportamiento no esta documentado.
- No hay resultados de benchmarks ni evaluacion publicada que validen la equivalencia con el base mas alla de la afirmacion de la model card.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia del modelo base de Meta y la del derivado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos/negativos en similitud imagen-texto fuera del dominio de entrenamiento.
- Sesgos: heredados del dataset de preentrenamiento de MetaCLIP 2; no documentados en este derivado.
- Cero descargas y cero likes: sin validacion comunitaria; tratar como experimento, no como modelo listo para produccion.
- La model card esta parcialmente en frances y no documenta hiperparametros, semilla ni criterio exacto de seleccion de los 4096 tokens.
- No se documenta soporte de cuantizacion ni integracion con frameworks como open_clip, lo que puede requerir trabajo manual de integracion del tokenizador recortado.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales asociados a este derivado.
