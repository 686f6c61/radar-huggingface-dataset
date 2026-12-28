# Ki-Seki/BBox-SigLIP-20k-json

## Resumen

BBox-SigLIP-20k-json es un modelo de recuperación imagen-texto desarrollado por Ki-Seki, consistente en un ajuste fino de google/siglip2-base-patch16-naflex (arquitectura SigLIP2, 375 millones de parámetros, con atención naflex que permite manejo de resoluciones variables). Su objetivo es la búsqueda de regiones concretas dentro de imágenes mediante consultas compuestas de una caja delimitadora (bounding box) y una descripción textual en lenguaje natural.

El modelo resuelve un problema específico de los pipelines de recuperación visual: localizar objetos o regiones descritas por texto y coordenadas, algo habitual en catalogación de producto, moderación de contenido, anotación asistida o búsqueda en galerías de imágenes. Frente a su versión predecesora BBox-SigLIP-20k, que requiere un codificador adicional para la caja, esta variante la integra como texto JSON dentro de la secuencia de entrada, de modo que el modelo sigue siendo un SigLIP2 estándar con la tabla de posiciones de texto ampliada de 64 a 128 posiciones.

Con apenas unos días de vida (creado el 22 de diciembre de 2026), el modelo es relevante porque simplifica el despliegue: un único checkpoint, sin módulos extra, manteniendo un rendimiento cercano a las variantes con codificador de caja (nDCG@10 medio de 0,513 frente a 0,526 y 0,534).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 (vision-language encoder dual), base con patch 16 y naflex; tabla de posiciones de texto ampliada de 64 a 128 |
| Parametros totales | 375.283.202 (~375 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 posiciones de texto (ampliadas desde 64); hasta 1024 parches de imagen en el ejemplo de uso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,5 GB) |

## Arquitectura y entrenamiento

El modelo es un SigLIP2 base con patch de 16 píxeles y atención naflex, que procesa las imágenes en un número variable de parches (el ejemplo de uso pasa `max_num_patches=1024`). Sobre el checkpoint original google/siglip2-base-patch16-naflex se ha sustituido la tabla de posiciones de texto por una de mayor longitud (de 64 a 128), y se ha entrenado durante 20.000 pasos con consultas codificadas como un único texto JSON con los campos `bbox` (coordenadas x1, y1, x2, y2 en milésimas del ancho y alto de la imagen) y `description`.

La innovación técnica principal es prescindir del codificador de caja: la caja y la descripción se serializan juntas como texto y se procesan por la torre textual estándar de SigLIP2, de modo que la compatibilidad con transformers y el pipeline `image-feature-extraction` es directa. No se han publicado en la información disponible los detalles del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF/DPO; el código y el procedimiento se referencian en el repositorio github.com/Ki-Seki/bbox-siglip.

## Capacidades

- Recuperación texto-imagen y consultas compuestas por caja delimitadora más descripción textual.
- Clasificación de imagen zero-shot (etiqueta de pipeline declarada en el Hub) y extracción de características de imagen.
- Codificación conjunta de consultas con coordenadas introducidas como texto JSON (`{"bbox":[x1,y1,x2,y2],"description":"..."}`).
- Extracción de embeddings de imagen y texto compatibles para calcular similitud coseno (`text_embeds @ image_embeds.T`).
- Procesamiento de imágenes con número variable de parches (naflex, hasta 1024 en el ejemplo).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Búsqueda visual en catálogos de producto: generar embeddings de cada imagen y consultar con una caja (zona de la imagen) más una descripción ("camiseta roja en la esquina superior izquierda") para recuperar productos o crops similares en una galería.
- Anotación asistida de datasets: a partir de una caja y una etiqueta textual, ordenar automáticamente candidatos de imágenes o regiones y priorizar las revisiones humanas, reduciendo el coste de etiquetado.
- Moderación de contenido: localizar regiones descritas por texto en imágenes de usuarios y puntuar su similitud con frases de referencia, usando la similitud de embeddings como señal de cribado.
- Recuperación de regiones en imágenes médicas o de inspección industrial: consultar por zona anatómica o defecto descrito y recuperar casos similares; el modelo no diagnostica, pero ordena galerías por relevancia.
- Sistemas de búsqueda en archivos periodísticos o bibliotecas de imagen: indexar imágenes con embeddings y permitir consultas como "persona caminando por una calle en la parte inferior de la foto".
- Filtrado previo en pipelines de visión por computador: usar el modelo como re-ranker de candidatos de detección (cajas propuestas por un detector) frente a descripciones textuales, dada su baja huella de 375 M de parámetros.
- Integración en aplicaciones con transformers: al ser un SigLIP2 estándar, se puede servir con los mismos flujos que el modelo base y sin módulos adicionales para la caja.

## Benchmarks y rendimiento

Métricas publicadas por el autor: nDCG@10 medio sobre tres galerías de prueba, tras 20.000 pasos de entrenamiento.

| Modelo | Codificación de la consulta | nDCG@10 medio |
|---|---|---|
| BBox-SigLIP-20k-json | Caja y descripción como un texto JSON, 128 posiciones | 0,513 |
| BBox-SigLIP-20k-pos128 | Codificador de caja, 128 posiciones | 0,526 |
| BBox-SigLIP-20k | Codificador de caja, 64 posiciones | 0,534 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5 GB en fp32/bf16 para los 375 M de parámetros, más memoria de activaciones según el número de parches (1024 parches en el ejemplo). Con cuantización a 8 bits o 4 bits, la huella de pesos bajaría a ~0,4-0,8 GB, aunque no se documentan tipos de cuantización compatibles.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; para procesar lotes grandes o 1024 parches por imagen son preferibles A100, H100 o L40S por ancho de banda y memoria.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, etc., con carga cómoda.
- Opciones de despliegue: transformers (librería declarada, con AutoModel y AutoProcessor) y endpoints compatibles (`endpoints_compatible` en los tags); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de texto | nDCG@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBox-SigLIP-20k-json | ~375 M | 128 posiciones | 0,513 | Apache-2.0 | Hugging Face |
| BBox-SigLIP-20k-pos128 | ~375 M (basado en SigLIP2 base) | 128 posiciones | 0,526 | Apache-2.0 | Hugging Face |
| BBox-SigLIP-20k | ~375 M (basado en SigLIP2 base) | 64 posiciones | 0,534 | Apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-naflex | ~375 M | 64 posiciones | no disponible | Apache-2.0 | Hugging Face |

Las dos alternativas con codificador de caja obtienen nDCG@10 ligeramente superior (0,526 y 0,534 frente a 0,513), pero requieren módulos adicionales; BBox-SigLIP-20k-json ofrece un despliegue más simple al conservar la arquitectura estándar de SigLIP2.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica como modelo generativo, pero la similitud de embeddings puede devolver resultados irrelevantes con puntuaciones engañosamente altas si la descripción es ambigua.
- Limitación de contexto: la tabla de texto se ha ampliado a 128 posiciones; las descripciones muy largas o las coordenadas con muchos decimales pueden truncarse.
- Sesgos: no se documentan análisis de sesgos; al derivar de SigLIP2 y entrenarse con datos no descritos, hereda los sesgos del modelo base y del dataset de ajuste.
- Idiomas: no se especifican idiomas soportados; el rendimiento multilingüe no está contrastado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; conviene verificar las condiciones del modelo base google/siglip2-base-patch16-naflex (también Apache-2.0 según el autor).
- Producción: con solo 29 descargas y 0 likes en el Hub, la validación comunitaria es mínima; se recomienda evaluar en el dominio propio antes de desplegar y comprobar el formato esperado de las cajas (milésimas del ancho y alto de la imagen).
- El repositorio ocupa 1,5 GB para 375 M de parámetros, por lo que puede incluir archivos adicionales no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-json
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-naflex
- Predecesor: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k
- Variante con codificador de caja: https://huggingface.co/Ki-Seki/BBox-SigLIP-20k-pos128
- Código, entrenamiento y evaluación: https://github.com/Ki-Seki/bbox-siglip
