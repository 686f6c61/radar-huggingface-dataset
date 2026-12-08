# MarBad/metaclip-2-worldwide-giant-378-eng-8192-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-8192-fineweb-2 es una variante del modelo MetaCLIP 2 worldwide giant-378 de Meta, publicada por el usuario MarBad en Hugging Face. Se trata de un proceso de poda de vocabulario (vocabulary trimming) aplicado sobre el checkpoint original: el tokenizador de texto se reduce a 8.192 tokens seleccionados a partir de estadísticas de frecuencia sobre el corpus fineweb-2, manteniendo intactos el resto de pesos y la arquitectura del modelo base.

El modelo base, MetaCLIP 2 worldwide giant-378, es un modelo de visión-lenguaje de tipo CLIP (contrastivo imagen-texto) desarrollado por Meta, con un codificador visual de resolución 378 píxeles y unos 2.490 millones de parámetros totales según los pesos en safetensors. La variante publicada hereda esas capacidades de alineación imagen-texto y solo modifica el espacio de tokens de texto.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de compresión de vocabulario que puede reducir el tamaño del embedding de texto y acelerar el procesamiento lingüístico; por otro lado, advierte de que se trata de un checkpoint de investigación sin licencia declarada, sin benchmarks publicados y sin pipeline definido, por lo que su uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo imagen-texto (familia CLIP, MetaCLIP 2) |
| Parametros totales | 2.487.597.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario se ha podado con estadísticas de fineweb-2, de composición multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una finetune (o derivado estructural) de facebook/metaclip-2-worldwide-giant-378, que pertenece a la familia MetaCLIP 2: modelos contrastivos que alinean representaciones de imagen y texto mediante un objetivo tipo InfoNCE. El codificador visual trabaja a resolución 378 y el modelo completo ronda los 2.490 millones de parámetros. La model card del derivado no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo base y no se reproducen aquí.

La innovación concreta de este checkpoint es la poda de vocabulario: se conservan 8.192 tokens del tokenizador original, seleccionados por su frecuencia en fineweb-2. Según la model card, los textos íntegramente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo base. El resto de pesos no se modifica. No se documentan técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Representación conjunta imagen-texto: permite calcular similitud entre imágenes y descripciones textuales, base para búsqueda y clasificación zero-shot.
- Clasificación zero-shot de imágenes mediante prompts textuales.
- Búsqueda multimodal (texto a imagen y imagen a texto) sobre índices de embeddings.
- Extracción de embeddings visuales y textuales para pipelines de recuperación.
- Procesamiento de texto con un vocabulario reducido de 8.192 tokens, lo que puede acelerar la tokenización y reducir el tamaño del embedding de texto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de instrucciones).
- Capacidades multilingües: no documentadas; el vocabulario podado se deriva de fineweb-2, cuya composición lingüística no se especifica en la información disponible.
- Modo thinking, visión generativa, audio: no disponible.

## Casos de uso

- Búsqueda visual en catálogos de producto: generar embeddings de imágenes y de descripciones textuales para recuperar artículos por similitud semántica; el codificador visual a 378 píxeles es adecuado para imágenes de detalle medio.
- Moderación y etiquetado zero-shot de imágenes: clasificar contenido en categorías definidas por prompts de texto sin reentrenar el modelo, útil cuando no hay datos etiquetados.
- Organización automática de fototecas y archivos multimedia: indexar imágenes por similitud con consultas textuales para facilitar la búsqueda en grandes volúmenes.
- Filtrado y deduplicación de datasets multimodales: usar los embeddings para detectar pares imagen-texto redundantes o mal alineados antes de entrenar otros modelos.
- Investigación en compresión de vocabulario: comparar el comportamiento del checkpoint podado frente al base en tareas de recuperación para medir el impacto de reducir el vocabulario a 8.192 tokens.
- Prototipos de accesibilidad: describir o clasificar imágenes mediante prompts textuales en aplicaciones de asistencia visual, siempre con validación humana.
- Evaluación de robustez multilingüe: probar si la poda de vocabulario afecta al rendimiento en textos no ingleses, dado el origen fineweb-2 del vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 5 GB solo para pesos (2.490 millones de parámetros), más memoria para activaciones y el codificador visual; en la práctica se recomienda reservar 8-12 GB.
- Cuantización: no se documentan formatos GGUF ni cuantizaciones oficiales; la reducción a 8 bits o 4 bits requeriría conversión propia y validación.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16 con lotes moderados.
- GPU de consumo: cabe en GPUs consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) en fp16, con margen limitado para lotes grandes.
- Opciones de despliegue: no hay pipeline declarado en Hugging Face; el formato safetensors permite cargarlo con transformers si se dispone de la clase del modelo base, y para serving se podría usar un servidor de embeddings propio o TGI si se adapta la configuración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-8192-fineweb-2 | 2.487.597.696 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-giant-378 | no disponible en la información | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP ViT-L/14 (OpenAI) | ~428 millones | 77 tokens de texto | MIT (según versión) | Hugging Face / OpenAI |
| SigLIP 2 (Google) | variable por tamaño | variable | variable según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo para esta variante; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base; el checkpoint original de Meta puede tener condiciones propias.
- Sin benchmarks publicados: no hay evidencia de que la poda de vocabulario preserve el rendimiento del modelo base en tareas de recuperación o clasificación.
- Vocabulario reducido a 8.192 tokens: los textos con tokens fuera del vocabulario podado pueden tokenizarse de forma distinta y producir embeddings diferentes a los del modelo base.
- Riesgo de sesgos heredados: al derivar de MetaCLIP 2, puede reproducir sesgos de representación presentes en los datos de entrenamiento originales, no documentados en esta ficha.
- Alucinación: al ser un modelo contrastivo y no generativo, el riesgo se manifiesta como falsos positivos en similitud o clasificación, no como texto inventado.
- Idiomas no documentados: la cobertura multilingüe del vocabulario podado es incierta; conviene validar en el idioma de destino.
- Sin pipeline ni clase de modelo declarada: la integración requiere trabajo manual y conocimiento del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-08) en los metadatos: conviene verificar la integridad y procedencia del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- Paper de MetaCLIP 2: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
