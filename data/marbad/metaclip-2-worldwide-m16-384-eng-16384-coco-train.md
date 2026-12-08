# MarBad/metaclip-2-worldwide-m16-384-eng-16384-coco-train

## Resumen

MetaCLIP 2 Worldwide (m16-384) es un modelo de vision-lenguaje desarrollado por Meta AI que aprende representaciones conjuntas de imagen y texto mediante un objetivo de contraste tipo CLIP, pero extendido a un vocabulario mundial y multilingue. La variante aqui descrita es un ajuste fino derivado de `facebook/metaclip-2-worldwide-m16-384`, publicado por el usuario MarBad, en el que se ha aplicado una tecnica de poda de vocabulario (*vocabulary trimming*) reduciendo el vocabulario del tokenizador de texto a 16.384 tokens seleccionados a partir del conjunto de datos COCO-train en ingles.

El modelo mantiene intacta la practica totalidad de los pesos del modelo base (85.301.760 parametros segun los safetensors publicados) y solo modifica la capa de embedding de texto y la cabeza de proyeccion asociada al vocabulario reducido. La motivacion es reducir el tamano del vocabulario para acelerar la tokenizacion y reducir el consumo de memoria en la capa de embeddings, manteniendo la calidad de las representaciones para los textos cubiertos por el vocabulario podado.

Es relevante porque demuestra una estrategia de compresion ligera sobre un modelo CLIP de referencia, util para despliegues donde el vocabulario completo es innecesario (por ejemplo, dominios acotados en ingles como COCO). No obstante, al tratarse de un ajuste derivado sin model card detallada, la informacion disponible sobre entrenamiento, licencia y evaluacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (imagen + texto) con objetivo contrastivo tipo CLIP, base MetaCLIP 2 |
| Parametros totales | 85.301.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario podado se selecciono sobre COCO-train en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a `facebook/metaclip-2-worldwide-m16-384`, un modelo de dos torres (una torre de vision y una torre de texto) entrenado con un objetivo contrastivo para alinear representaciones de imagen y texto. El sufijo "m16-384" hace referencia a la variante de parche de 16 y resolucion de 384 pixeles, y "worldwide" al enfoque de MetaCLIP 2 para cubrir un vocabulario y una distribucion de datos de alcance mundial. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La modificacion introducida por este ajuste consiste en una poda del vocabulario del tokenizador de texto: se conservan 16.384 tokens seleccionados a partir de COCO-train en ingles, y se eliminan del vocabulario los tokens no utilizados. Segun la model card, el resto del modelo es identico al base y los textos completamente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo original. No se detalla si se reentreno la capa de embeddings tras la poda ni como se tratan los tokens fuera del vocabulario reducido.

## Capacidades

- Generacion de embeddings de imagen y texto alineados en un espacio comun (representaciones contrastivas).
- Busqueda y recuperacion imagen-texto (zero-shot retrieval).
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Similitud semantica entre imagenes y descripciones textuales.
- Capacidad multilingue heredada del modelo base, aunque el vocabulario podado se selecciono sobre texto en ingles de COCO-train.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de instrucciones).
- No se documenta modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: indexar un corpus de imagenes con el codificador visual y consultar mediante texto en ingles, aprovechando el vocabulario podado para reducir el coste de tokenizacion de las consultas.
- Clasificacion zero-shot de imagenes en dominios acotados: definir categorias mediante prompts de texto en ingles y asignar etiquetas sin reentrenamiento, adecuado cuando el vocabulario de las etiquetas esta cubierto por los 16.384 tokens retenidos.
- Filtrado y moderacion de contenido visual: calcular similitud entre imagenes y descripciones textuales de politicas para priorizar casos a revision humana.
- Deduplicacion y agrupacion de imagenes: usar los embeddings visuales para agrupar imagenes similares en pipelines de curacion de datasets.
- Anotacion asistida de datasets: alinear captions en ingles con imagenes para validar o generar etiquetas preliminares en flujos de anotacion.
- Despliegue con restricciones de memoria: al reducir el vocabulario, el modelo es atractivo en entornos donde el tamano de la capa de embeddings de texto y la latencia de tokenizacion son criticos, siempre que el dominio sea en ingles y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 85,3 millones de parametros en precision fp32 el modelo ocupa aproximadamente 0,34 GB en pesos, y en fp16 alrededor de 0,17 GB, mas el coste de activaciones y del codificador visual segun la resolucion de entrada (384 px).
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer de gama media, aunque no se documenta el rendimiento real.
- Cabe en GPU consumer: previsiblemente si, dado el reducido numero de parametros, aunque no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser safetensors, requeriria un runtime compatible con la arquitectura MetaCLIP 2 (por ejemplo, carga via transformers si existe soporte para el modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-16384-coco-train | 85.301.760 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Otros modelos CLIP comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la unica comparacion directa posible es con el modelo base, del que este ajuste hereda la arquitectura y difiere unicamente en el vocabulario podado.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede confirmar el uso comercial sin consultar la licencia del modelo base `facebook/metaclip-2-worldwide-m16-384`.
- El vocabulario podado se selecciono sobre COCO-train en ingles, por lo que textos fuera de ese dominio o en otros idiomas pueden tokenizarse de forma deficiente o quedar fuera de vocabulario.
- No hay informacion sobre sesgos; al heredar el modelo base, podria arrastrar sesgos de los datos de entrenamiento de MetaCLIP 2, no documentados aqui.
- No es un modelo generativo de texto: no debe usarse para generacion, razonamiento o agentes.
- No se documenta el tratamiento de tokens fuera del vocabulario reducido ni si la capa de embeddings fue reentrenada, lo que introduce incertidumbre sobre el comportamiento en textos no cubiertos.
- Ausencia total de benchmarks publicados en la informacion disponible; no se puede verificar la perdida de calidad respecto al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
