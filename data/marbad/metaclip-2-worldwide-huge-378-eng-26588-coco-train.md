# MarBad/metaclip-2-worldwide-huge-378-eng-26588-coco-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-26588-coco-train es un derivado del modelo de vision-lenguaje MetaCLIP 2 de Meta, en su variante worldwide-huge-378. El autor, MarBad, ha aplicado una poda de vocabulario (vocabulary trimming) al tokenizador de texto: conserva unicamente los 26.588 tokens mas frecuentes en el split coco-train, reduciendo el vocabulario original del modelo base. El resto de pesos permanece identico al modelo de partida, de modo que cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido produce exactamente los mismos embeddings que el modelo original.

El modelo base MetaCLIP 2 es un sistema de alineacion imagen-texto (tipo CLIP) entrenado a gran escala con datos multilingues, orientado a tareas de recuperacion imagen-texto, zero-shot classification y generacion de embeddings multimodales. Esta variante concreta no modifica la arquitectura ni el entrenamiento, sino solo el espacio de tokens de entrada del codificador de texto, lo que reduce el tamano del embedding de tokens y puede simplificar el despliegue en entornos con vocabulario controlado.

Por su naturaleza de derivado con poda de vocabulario, el interes practico es limitado: resulta util para pipelines donde el texto de entrada se restringe a un dominio acotado (como descripciones de COCO) y donde interesa un tokenizador mas pequeno. No obstante, al no haber model card detallada, licencia declarada ni resultados de evaluacion, debe tratarse como un experimento de poda mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) tipo CLIP, basado en MetaCLIP 2 |
| Parametros totales | 963.347.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada) |
| Idiomas soportados | no disponible (el vocabulario podado se limita a tokens de coco-train en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base facebook/metaclip-2-worldwide-huge-378, un sistema de alineacion imagen-texto con dos codificadores (vision y texto) entrenados con objetivo contrastivo, en la linea de CLIP y MetaCLIP. La variante "huge-378" hace referencia a un tamano grande de modelo con resolucion de entrada de 378 pixeles, segun la convencion de nombres de la familia MetaCLIP. El modelo base fue entrenado por Meta con datos multilingues a gran escala, aunque los detalles exactos de composicion del dataset, numero de tokens vistos y uso de RLHF no estan disponibles en la informacion proporcionada.

La unica modificacion respecto al modelo base es la poda del vocabulario del tokenizador de texto a 26.588 tokens, seleccionados por frecuencia en el split coco-train. Segun la model card, los textos cuyos tokens quedan cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo original; los textos con tokens fuera del vocabulario reducido no pueden representarse fielmente. No se indica si se reentreno el embedding de tokens ni como se tratan los tokens eliminados. No hay informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings multimodales imagen-texto (representaciones conjuntas en un espacio comun).
- Recuperacion imagen-texto y texto-imagen (retrieval) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Procesamiento de texto en ingles limitado al vocabulario podado de coco-train.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el vocabulario reducido se basa en texto ingles de COCO.
- Capacidades especiales (modo thinking, vision, audio): vision si (codificador de imagen); modo thinking y audio no disponibles.

## Casos de uso

- Recuperacion de imagenes por descripcion textual en dominios acotados: util para buscar imagenes a partir de descripciones similares a las de COCO, ya que el vocabulario podado cubre el lexico tipico de esas anotaciones y los embeddings coinciden con los del modelo base para textos cubiertos.
- Clasificacion zero-shot de imagenes en catalogos controlados: permite etiquetar imagenes con un conjunto fijo de categorias descritas con vocabulario comun, aprovechando el codificador de vision intacto.
- Filtrado y deduplicacion de datasets imagen-texto: el modelo puede generar embeddings para agrupar pares imagen-texto y detectar duplicados o near-duplicates en pipelines de curacion de datos.
- Moderacion de contenido visual asistida por texto: comparar embeddings de imagenes con descripciones de politicas para senalar posibles coincidencias, siempre con supervision humana.
- Busqueda semantica en bibliotecas de imagenes internas: indexar un archivo fotografico con embeddings y ofrecer busqueda por lenguaje natural restringida al lexico cubierto.
- Prototipado de sistemas multimodal en entornos con recursos limitados: el tokenizador reducido y el tamano de repo de 3,9 GB facilitan experimentos en maquinas con menos memoria que el modelo base completo.
- Investigacion sobre poda de vocabulario: sirve como caso de estudio para medir el impacto de reducir el vocabulario de un CLIP en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos (963 millones de parametros), mas activaciones y buffers; en fp16/bf16 se reduce a unos 2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para fp32 se recomienda 12 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16; en cuantizacion de 8 bits podria caber en 6 GB, aunque no se ha verificado.
- Opciones de despliegue: transformers (carga directa desde safetensors), y potencialmente ONNX o TensorRT tras conversion; no se ha verificado compatibilidad con vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-26588-coco-train | 963 M | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens de texto | MIT (segun publicacion original) | Hugging Face, ampliamente usado |
| SigLIP (Google) | variable (base a-so400m) | no disponible | Apache 2.0 en variantes abiertas | Hugging Face |

La comparativa con CLIP ViT-L/14 y SigLIP se ofrece como referencia de categoria; los datos de licencia y contexto de esos modelos no proceden de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La poda de vocabulario restringe el texto de entrada al lexico de coco-train; textos con terminos fuera de ese vocabulario no pueden representarse fielmente y degradan la calidad del embedding.
- No hay licencia declarada en la model card, lo que impide confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base facebook/metaclip-2-worldwide-huge-378 antes de cualquier uso en produccion.
- No se han publicado evaluaciones del impacto de la poda en tareas downstream (retrieval, zero-shot), por lo que se desconoce la perdida de rendimiento fuera del dominio COCO.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento de MetaCLIP 2, no documentados en esta variante.
- Riesgo de alucinacion en el sentido de falsos positivos en recuperacion o clasificacion cuando el texto consultado queda parcialmente fuera del vocabulario cubierto.
- El modelo no es generativo de instrucciones ni soporta tool calling ni razonamiento multi-paso; no debe usarse como sustituto de un LLM.
- El repo tiene 0 descargas y 0 likes, sin mantenimiento documentado; se recomienda tratar los pesos como un experimento y validar su comportamiento antes de integrarlos.
- La fecha de creacion indicada (2026-12-08) es posterior a la fecha actual y debe tomarse con cautela como metadato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Paper de MetaCLIP 2 (referencia de la familia, no verificado en la busqueda): no disponible
- Blog o repositorio del autor: no disponible
- Demo: no disponible
