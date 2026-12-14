# iamdeniz/guzellikodak-berturk

## Resumen

GüzellikOdak-berturk es un modelo de clasificación de texto multietiqueta especializado en el análisis de aspectos (aspect-based classification) de reseñas de productos de cosmética y cuidado personal escritas en turco. Lo desarrolla el usuario iamdeniz como proyecto de curso (CIF425) y se construye mediante fine-tuning completo del modelo base dbmdz/bert-base-turkish-cased, un BERT en variante cased entrenado específicamente para turco.

El modelo resuelve un problema concreto de procesamiento de lenguaje natural aplicado al comercio electrónico: extraer de forma estructurada qué aspectos menciona una reseña (color, duración, olor, textura, efecto sobre piel o cabello, autenticidad, relación calidad-precio, envío y embalaje, u opinión general). A diferencia de un clasificador de sentimiento binario, devuelve un vector de nueve probabilidades independientes mediante nueve salidas sigmoideas, de modo que una misma reseña puede recibir varias etiquetas simultáneamente.

Con 110,6 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto y ligero, adecuado para inferencia en CPU o GPU de consumo. Su relevancia radica en la especialización vertical: un modelo multilingüe genérico no captura matices léxicos del turco coloquial en reseñas de belleza, mientras que este fine-tuning alcanza un Micro F1 de 0,885 en su conjunto de test. La licencia es CC BY-NC 4.0, por lo que su uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-turkish-cased) |
| Parametros totales | 110.624.265 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multietiqueta (9 etiquetas) |
| Etiquetas | color_shade, longevity, scent, texture, skin_hair_effect, authenticity, price_value, delivery_packaging, general |
| Funcion de perdida | BCE con pos_weight (9 salidas sigmoideas) |
| Umbrales | thresholds.json, uno por etiqueta, ajustados en validacion |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT en su variante base, con 12 capas, atención multi-cabeza estándar y tokenizador WordPiece con distinción de mayúsculas (cased), heredado de dbmdz/bert-base-turkish-cased. Sobre la cabeza del encoder se añade una capa de clasificación con nueve salidas lineales independientes, activadas mediante sigmoide en inferencia. El entrenamiento usa entropía cruzada binaria (BCE) con ponderación positiva (pos_weight) para compensar el desequilibrio entre etiquetas, ya que aspectos como authenticity o delivery_packaging aparecen con mucha menor frecuencia que general o skin_hair_effect.

El conjunto de datos son 1.795 reseñas de cosmética etiquetadas manualmente a partir del dataset Trendyol Turkish Product Reviews (CC BY-NC 4.0), divididas por producto para evitar fuga de información: 1.290 para entrenamiento, 313 para validación y 192 para test. La división por producto es una decisión metodológica relevante, porque garantiza que el test contenga productos no vistos durante el entrenamiento. Los hiperparámetros son learning rate 3e-5, batch de 16, longitud máxima de 96 tokens, early stopping y semilla 42; el entrenamiento completo tarda 3,9 minutos en una Colab T4. No se documenta uso de RLHF, DPO ni decodificación especulativa, al tratarse de una tarea discriminativa y no generativa.

## Capacidades

- Clasificación multietiqueta de reseñas de cosmética y cuidado personal en turco, con nueve aspectos independientes.
- Detección simultánea de varios aspectos en una misma reseña (por ejemplo, olor y duración a la vez).
- Etiqueta general excluyente: general solo se activa cuando no hay ningún aspecto específico, y nunca se combina con otra etiqueta.
- Umbrales de decisión por etiqueta, ajustados en validación, lo que permite calibrar la sensibilidad de cada aspecto de forma individual.
- Manejo de reseñas cortas (hasta ~35 palabras, límite impuesto por la web de origen de los datos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- No tiene capacidades multimodales (visión, audio) ni modo thinking.
- Multilingüismo limitado al turco; no se ha evaluado en otros idiomas.

## Casos de uso

- Análisis de opiniones en marketplaces de cosmética: procesar en lote las reseñas de una plataforma de comercio electrónico turca y agregar por aspecto (por ejemplo, porcentaje de reseñas que mencionan longevity negativamente) para alimentar dashboards de producto.
- Monitorización de la experiencia logística: usar la etiqueta delivery_packaging para detectar automáticamente quejas sobre envíos rotos, productos equivocados o embalaje deficiente y enrutarlas a operaciones.
- Detección de falsificaciones: la etiqueta authenticity permite aislar reseñas que discuten si el producto es original o falso, un caso de uso crítico en categorías de alta gama donde la reventa es frecuente.
- Priorización de atención al cliente: clasificar tickets o mensajes de usuarios según el aspecto afectado (color, textura, precio) para asignarlos al equipo adecuado sin lectura manual.
- Investigación de mercado y estudios de producto: extraer distribuciones de aspectos por marca o categoría y comparar qué dimensiones generan más fricción (por ejemplo, scent en perfumería frente a texture en maquillaje).
- Enriquecimiento de datasets para entrenamiento: usar las predicciones como etiquetas débiles para preanotar grandes volúmenes de reseñas y reducir el coste de anotación manual en futuros fine-tunings.
- Filtrado de reseñas para moderación: identificar reseñas que solo contienen una opinión general (etiqueta general) y separarlas de las que aportan información específica de aspecto, útil para destacar reseñas informativas.

## Benchmarks y rendimiento

| Conjunto de test | Micro F1 | Macro F1 | Exact match |
|---|---|---|---|
| Trendyol test (productos no vistos) | 0,885 | 0,838 | 0,812 |
| Gratis (externo, otra tienda, 249 reseñas) | 0,851 | 0,844 | 0,651 |

El autor no publica comparaciones con otros modelos en la información disponible. El descenso de exact match en el conjunto externo Gratis (0,651 frente a 0,812) indica una caída notable de la coincidencia exacta del conjunto completo de etiquetas al cambiar de tienda, aunque el Micro F1 y el Macro F1 se mantienen razonablemente estables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M de parámetros × 4 bytes), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Cabe en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, así como en CPU para inferencia en lote con throughput moderado.
- GPU recomendadas para producción de alto volumen: T4, L4, A10G o A100 si se procesan millones de reseñas; para volúmenes pequeños, CPU es suficiente.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el tag text-embeddings-inference está presente en el repo), endpoints compatibles de Hugging Face, y exportación a ONNX para servir con ONNX Runtime.
- Latencia y throughput: no disponibles de forma oficial; el autor solo reporta 3,9 minutos de entrenamiento en una Colab T4, no cifras de inferencia.
- Longitud máxima de entrada de 96 tokens: el truncamiento debe aplicarse en el pipeline de preprocesado para evitar errores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iamdeniz/guzellikodak-berturk | 110,6 M | 96 tokens | Clasificacion multietiqueta de aspectos en turco | CC BY-NC 4.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | ~110 M | 512 tokens | Modelo base turco (sin fine-tuning de tarea) | MIT | Hugging Face |
| Modelos de sentimiento turco genericos (p. ej. fine-tunings de BERTurk para polaridad) | ~110 M | 512 tokens | Clasificacion binaria o multiclase de sentimiento | variable | Hugging Face |

La comparación directa con alternativas de clasificación de aspectos en turco no está disponible en la información proporcionada. Frente al modelo base, la diferencia clave es la especialización: el base no resuelve la tarea sin fine-tuning, y este modelo añade etiquetas de aspecto específicas del dominio cosmética. Frente a clasificadores de sentimiento genéricos, la ventaja es la granularidad (nueve aspectos frente a una única polaridad), a costa de un contexto mucho menor (96 frente a 512 tokens) y de una licencia no comercial.

## Limitaciones y advertencias

- Etiquetado realizado por una sola persona: no hay medida de acuerdo interanotador, por lo que la calidad de las etiquetas de referencia no está validada de forma independiente.
- Rendimiento más débil en texture dentro de reseñas de maquillaje, y en la detección de tamaño o cantidad como price_value.
- Las reseñas de entrenamiento fueron truncadas a ~35 palabras por la web de origen, lo que limita la cobertura de reseñas largas.
- La etiqueta authenticity no aparece en el conjunto de test externo (Gratis), por lo que su generalización fuera de Trendyol no está evaluada.
- Contexto máximo de 96 tokens: reseñas más largas se truncan y pueden perder aspectos mencionados al final.
- Solo turco; no hay evidencia de funcionamiento en otros idiomas.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines comerciales requiere autorización expresa del autor.
- Es un proyecto de curso (CIF425) sin afiliación con Trendyol ni con Gratis; no hay garantía de mantenimiento ni soporte.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, especialmente en etiquetas poco frecuentes.
- El modelo puede heredar sesgos presentes en las reseñas de Trendyol, que no representan necesariamente a toda la población turca.
- Solo 24 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamdeniz/guzellikodak-berturk
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de origen (Trendyol Turkish Product Reviews): no disponible enlace directo en la información proporcionada
- Repositorio de código o paper: no disponible
