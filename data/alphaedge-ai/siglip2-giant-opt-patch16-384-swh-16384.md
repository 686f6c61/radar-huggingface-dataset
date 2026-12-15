# alphaedge-ai/siglip2-giant-opt-patch16-384-swh-16384

## Resumen

`siglip2-giant-opt-patch16-384-swh-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por alphaedge-ai y optimizada para el idioma suajili (swh). El recorte se ha realizado mediante reducción de vocabulario: se pasa de 256.000 tokens a 16.384 tokens, lo que elimina el 93,60 % de las entradas del vocabulario y reduce el número de parámetros un 14,75 %, de 1.871.885.426 a 1.595.847.794. El resultado es un modelo con menor huella de memoria que, según la model card, debería rendir de forma similar al original en suajili.

El modelo mantiene la tarea de clasificación de imágenes zero-shot y la generación de embeddings conjuntos texto-imagen, y se distribuye en formato safetensors con integración en `sentence-transformers`. Es relevante ahora porque el recorte de vocabulario es una técnica de compresión barata que permite desplegar codificadores SigLIP 2 de gran tamaño en entornos con recursos limitados y para mercados lingüísticos concretos, sin necesidad de reentrenar los pesos del backbone visual.

La información disponible procede únicamente de los metadatos del Hub y de la model card; no se han publicado resultados de benchmarks ni detalles de entrenamiento adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, patch size 16, resolución 384) |
| Parámetros totales | 1.595.847.794 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el recorte es de vocabulario, no de precisión) |
| Idiomas soportados | suajili (swh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 6,4 GB |
| Pipeline | zero-shot-image-classification |
| Librería | sentence-transformers |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Relación con el modelo base | quantized (recorte de vocabulario) |
| Dataset de minería | lbourdois/fineweb-2-trimming (200.000 textos) |
| Descargas / likes | 12 / 0 |
| Región declarada | eu |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de imágenes con parches de 16x16 a resolución 384 y un codificador de texto, entrenados de forma conjunta con la función de pérdida sigmoidea característica de SigLIP. La innovación respecto al original no está en la arquitectura sino en el vocabulario: se ha aplicado la técnica de *trimming* descrita en el blog de Hugging Face, que consiste en seleccionar los tokens más relevantes para un idioma o conjunto de idiomas y descartar el resto, recortando las matrices de embedding y de proyección asociadas.

Según la model card, la selección de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica si hubo reentrenamiento posterior de los pesos tras el recorte, ni el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (en un codificador visión-lenguaje estas técnicas no son habituales). Tampoco se detalla la composición del dataset de entrenamiento original de SigLIP 2 en esta ficha.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en suajili a una imagen sin entrenamiento específico.
- Generación de embeddings conjuntos texto-imagen para búsqueda y similitud semántica mediante `sentence-transformers`.
- Recuperación multimodal: cálculo de similitud entre consultas textuales en suajili y un corpus de imágenes.
- Codificación de imágenes a resolución 384 con parches de 16 píxeles.
- Capacidad multilingüe limitada al suajili: la model card advierte explícitamente de que el rendimiento puede degradarse en otros idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa; el modelo es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en suajili: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en suajili para etiquetar catálogos de productos, archivos fotográficos o contenidos de redes sociales sin necesidad de un conjunto de entrenamiento anotado.
- Búsqueda visual por texto en suajili: indexar un corpus de imágenes con embeddings del modelo y permitir consultas en lenguaje natural en suajili, devolviendo las imágenes más similares por similitud coseno.
- Moderación de contenido asistida: clasificar imágenes en categorías definidas por el operador (por ejemplo, contenido sensible, tipo de escena o presencia de objetos) usando etiquetas en suajili, aprovechando la naturaleza zero-shot para añadir o retirar categorías sin reentrenar.
- Organización de archivos fotográficos en instituciones locales: agrupar y etiquetar colecciones de imágenes con descripciones en suajili para proyectos de digitalización en África Oriental.
- Filtrado de datasets multimodales: usar el modelo como filtro para emparejar imágenes con descripciones en suajili durante la curación de datasets de entrenamiento, descartando pares con baja similitud.
- Sistemas de recomendación visual: generar embeddings de imágenes de producto y de descripciones en suajili para recomendar artículos por similitud semántica en comercio electrónico regional.
- Evaluación de calidad de descripciones: medir la coherencia entre una imagen y su texto asociado en suajili para auditar catálogos o contenidos generados automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente indica que el modelo recortado "debería rendir de forma similar al original" en suajili, sin cifras concretas de MMLU, ImageNet, COCO, Retrieval u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,2 GB solo para pesos (1.595.847.794 parámetros x 2 bytes), más overhead de activaciones y del codificador de texto; en la práctica, entre 4 y 6 GB según el tamaño del lote y la resolución de las imágenes.
- En fp32: alrededor de 6,4 GB solo para pesos, más activaciones.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para inferencia en fp16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100, H100). Para lotes grandes o entrenamiento, se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16; en tarjetas de 6 GB puede requerir cuantización o lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y servidores de inferencia compatibles con modelos de embeddings; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-swh-16384 | 1.595.847.794 | 16.384 | suajili | Apache 2.0 | zero-shot image classification / embeddings |
| google/siglip2-giant-opt-patch16-384 (modelo base) | 1.871.885.426 | 256.000 | multilingüe | Apache 2.0 (según modelo base) | zero-shot image classification / embeddings |
| Otros SigLIP 2 recortados por idioma | no disponible | no disponible | varios | Apache 2.0 | zero-shot image classification / embeddings |

El modelo recortado reduce un 14,75 % los parámetros y un 93,60 % el vocabulario respecto al original, a cambio de perder cobertura multilingüe. No se dispone de datos de benchmarks comparativos entre ambas versiones en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al ser un derivado de SigLIP 2 hereda los sesgos del dataset de entrenamiento original, no detallado en esta ficha.
- Riesgo de alucinación: al ser un codificador y no un modelo generativo, no produce texto libre; el riesgo se traslada a la calidad de las etiquetas candidatas y a la calibración de las similitudes.
- Limitación de idioma: el recorte de vocabulario elimina tokens poco frecuentes en suajili; el rendimiento en otros idiomas puede degradarse notablemente, según advierte la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat de producción: el modelo tiene solo 12 descargas y 0 likes en el Hub, sin benchmarks publicados; se recomienda validar su rendimiento en el caso de uso concreto antes de desplegarlo.
- Al ser un modelo "quantized" en el sentido de recorte de vocabulario (no de cuantización numérica), el formato de pesos sigue siendo safetensors en precisión completa o media; no se especifica la precisión exacta de los pesos publicados.
- No se documenta la longitud de contexto del codificador de texto ni el tamaño máximo de secuencia para las etiquetas candidatas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-swh-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
