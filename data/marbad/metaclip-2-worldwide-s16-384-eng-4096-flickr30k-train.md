# MarBad/metaclip-2-worldwide-s16-384-eng-4096-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-4096-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-s16-384 en el que se ha aplicado una poda de vocabulario del codificador de texto. Concretamente, el vocabulario se ha reducido a los 4.096 tokens considerados mas relevantes segun las estadisticas del conjunto flickr30k-train, manteniendo intacto el resto de pesos del modelo base. El autor del ajuste es el usuario MarBad y el modelo se publica en formato safetensors con un total de 45.003.648 parametros y un tamano de repositorio de 0,2 GB.

El modelo base, MetaCLIP 2 Worldwide (variante s16-384), es un modelo de vision-lenguaje de tipo CLIP desarrollado por Meta, que produce embeddings alineados de imagen y texto en un espacio comun. Este derivado no introduce ningun entrenamiento adicional ni cambios arquitectonicos: solo recorta la matriz de embeddings de texto y la cabeza de proyeccion asociada para quedarse con un subconjunto de tokens. Su relevancia practica esta en la reduccion de memoria y del coste de las operaciones de embedding de texto en tareas de recuperacion o clasificacion zero-shot donde el vocabulario efectivo es limitado.

La model card (redactada en frances) advierte que los textos cuyos tokens quedan enteramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, mientras que cualquier texto con tokens fuera del vocabulario recortado puede sufrir degradacion. Al tratarse de un ajuste de nicho, sin descargas ni likes publicos en el momento de la consulta, conviene tratarlo como un experimento reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (vision transformer + text transformer), derivado de MetaCLIP 2 Worldwide s16-384 |
| Parametros totales | 45.003.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (la variante base es "worldwide"; el ajuste se ha guiado por flickr30k-train, mayoritariamente en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de un CLIP de dos torres: un codificador de imagen basado en Vision Transformer con parches de 16x16 y resolucion de entrada de 384x384 (de ahi "s16-384"), y un codificador de texto tipo transformer. El modelo base, MetaCLIP 2 Worldwide, se entrena con pares imagen-texto a gran escala siguiendo la receta de MetaCLIP, que selecciona y equilibra los datos de entrenamiento para mejorar la cobertura conceptual y multilingue. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset del modelo base en la informacion proporcionada.

Este derivado no ha sido reentrenado. La unica modificacion es la poda del vocabulario del codificador de texto: se conservan 4.096 tokens seleccionados a partir de las frecuencias observadas en flickr30k-train, y se recortan las filas correspondientes de la matriz de embeddings de tokens y de la proyeccion final del texto. El resto de pesos (torre de vision, capas del transformer de texto, proyecciones) permanece identico al modelo base. Segun la model card, para textos cuyos tokens estan todos dentro del vocabulario reducido, los vectores resultantes son exactamente iguales a los del modelo original.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio vectorial comun, heredados del modelo base MetaCLIP 2.
- Busqueda y recuperacion imagen-texto (text-to-image e image-to-text) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Filtrado y deduplicacion de datasets multimodales por similitud de embeddings.
- Calculo de metricas de alineacion imagen-texto (por ejemplo, Recall@K en tareas de recuperacion).
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso: es un modelo de representacion, no un modelo generativo de instrucciones.
- Capacidad multilingue limitada por el vocabulario recortado: los textos con tokens fuera de los 4.096 conservados no se representan de forma fiel.

## Casos de uso

- Recuperacion imagen-texto a escala en ingles: indexar un corpus de imagenes con la torre de vision y consultar con textos en ingles cuyos tokens esten cubiertos por el vocabulario reducido, obteniendo los mismos vectores que el modelo base con menor huella de memoria en la torre de texto.
- Clasificacion zero-shot de imagenes: construir clasificadores con prompts cortos en ingles (por ejemplo, nombres de clases y plantillas simples) que usen solo tokens frecuentes, aprovechando la equivalencia con el modelo base.
- Filtrado de datasets multimodales: puntuar pares imagen-texto por similitud para descartar ejemplos mal alineados antes de un entrenamiento posterior, con un coste de embedding de texto reducido.
- Evaluacion de recuperacion sobre flickr30k: el vocabulario se selecciono precisamente con las estadisticas de flickr30k-train, por lo que es el escenario donde la cobertura de tokens es maxima y la degradacion esperada, minima.
- Prototipado de buscadores visuales en entornos con recursos limitados: al recortar la matriz de embeddings de texto, el modelo ocupa menos memoria y puede desplegarse en GPUs de gama media para demos y pruebas de concepto.
- Investigacion sobre poda de vocabularios: sirve como referencia reproducible para estudiar cuanto se puede recortar un vocabulario de texto sin degradar la calidad de los embeddings en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB en safetensors, por lo que la inferencia en precision completa requiere del orden de 1 GB o menos de VRAM, incluyendo activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite procesar lotes mayores y acelerar la indexacion.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: carga directa con transformers (clase de modelo CLIP correspondiente), exportacion a ONNX Runtime u OpenVINO para inferencia en CPU, y despliegue como servicio de embeddings con FastAPI o similares. No se dispone de informacion sobre compatibilidad especifica con vLLM, llama.cpp o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-4096-flickr30k-train | 45.003.648 | no disponible | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Otros derivados con poda de vocabulario del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- La poda del vocabulario degrada la representacion de cualquier texto que contenga tokens fuera de los 4.096 conservados; la equivalencia con el modelo base solo esta garantizada para textos totalmente cubiertos.
- El vocabulario se selecciono con flickr30k-train, un corpus mayoritariamente en ingles y centrado en descripciones de imagenes; su uso en otros dominios o idiomas puede producir una cobertura de tokens muy inferior.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo, tool calling ni tareas de instrucciones.
- Riesgo de sesgos heredados del modelo base MetaCLIP 2, que no han sido auditados en este derivado.
- La licencia no esta declarada en la informacion disponible; antes de un uso comercial debe verificarse la licencia del modelo base facebook/metaclip-2-worldwide-s16-384.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad ni de resultados reproducidos de forma independiente.
- El repositorio no incluye informacion sobre la tokenizacion exacta empleada para el recorte, lo que puede complicar la reproducibilidad del proceso de poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-4096-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
