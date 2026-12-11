# BTX24/BTX24-Bilge-Embedding-1B-INT3-G64

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G64 es una versión cuantizada a 3 bits del modelo de embeddings Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y orientado al idioma turco. La cuantización la firma BTX24, que ha generado esta variante directamente desde los pesos BF16 originales, sin pasar por pasos intermedios. El resultado es un modelo de extracción de características (feature-extraction) que produce vectores de 2048 dimensiones normalizados en L2, pensados para búsqueda semántica y recuperación de documentos en turco.

El interés de esta versión radica en su tamaño: el archivo de pesos ocupa 491,41 MiB, un 79,68 % menos que el BF16 original (2.418,6 MiB) y un 23,53 % menos que la variante INT4-G64. Según la model card, en una prueba con cuatro consultas en turco el modelo INT3-G64 situó el documento esperado en primera posición en 4 de 4 casos, igual que BF16, aunque con una similitud media de vectores de consulta frente a BF16 de 0,854774, notablemente inferior a la del INT4 (0,976686). El autor etiqueta la versión como experimental.

La arquitectura subyacente es un transformer tipo Llama adaptado a embeddings, con licencia comunitaria bilge-community-1.0 y soporte exclusivo del turco. Esta ficha describe la variante INT3-G64; los datos de benchmarks amplios, latencia y memoria no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo de embeddings, base BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | no disponible (modelo base de 1B según nombre; cifra exacta no confirmada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el cargador aplica un límite de entrada por defecto de 384 tokens, ajustable con `max_length` |
| Tipos de cuantizacion | INT3 con grupos de 64 pesos (G64), escala FP16 por grupo; lineal y matriz de embeddings |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors con código personalizado (`custom_code`, módulo `bilge_int3_g64`) |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer tipo Llama reconvertido a modelo de embeddings, que genera representaciones de 2048 dimensiones normalizadas en L2. Esta variante no reentrena el modelo: aplica una cuantización de pesos de 3 bits sobre las capas lineales y la matriz de embeddings del modelo original en BF16. Cada grupo de 64 pesos consecutivos en una fila de matriz comparte una única escala FP16; un grupo completo ocupa 24 bytes de códigos más 2 bytes de escala (26 bytes). Los ocho niveles de cuantización son múltiplos del escalar de grupo: −7, −5, −3, −1, +1, +3, +5 y +7.

En inferencia, las capas lineales se descomprimen a coma flotante cuando es necesario para el cálculo, y en la tabla de embeddings solo se expanden las filas utilizadas en la entrada. El modelo soporta distintas instrucciones de tarea (`query`, `document`, `sts`, `classification`, `clustering`) que se pasan al codificador. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones, normalizados en L2, para búsqueda semántica y recuperación.
- Codificación diferenciada por rol mediante instrucciones de tarea: `query` para consultas y `document` para pasajes.
- Soporte de tareas adicionales vía instrucción: similitud semántica textual (`sts`), clasificación (`classification`) y agrupamiento (`clustering`).
- Búsqueda semántica en turco sobre corpus de documentos, con ranking por similitud coseno.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni function calling.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al turco según la model card.

## Casos de uso

- Búsqueda semántica en bases de conocimiento turcas: indexar documentos con la instrucción `document` y consultar con `query`; el modelo devuelve vectores de 2048 dimensiones comparables por coseno, adecuado para motores de recuperación sobre archivos moderados.
- Sistemas de preguntas frecuentes y atención al cliente: la prueba de la model card con consultas como "Kargom hâlâ gelmedi, nerede?" (¿dónde está mi pedido?) demuestra que el modelo distingue entre documentos de seguimiento de pedidos, facturación, contraseña y devoluciones, lo que permite enrutar tickets automáticamente.
- Deduplicación y agrupamiento de documentos: usando la instrucción `clustering`, se pueden agrupar pasajes similares de un corpus turco para consolidar contenidos o detectar duplicados.
- Clasificación de textos por similitud: con la instrucción `classification`, se asignan etiquetas comparando el embedding del texto con embeddings de referencia de cada categoría.
- Recuperación aumentada (RAG) en aplicaciones en turco: el modelo sirve como recuperador en pipelines RAG donde el generador sea otro modelo; su tamaño reducido (491,41 MiB) permite desplegarlo junto al generador en el mismo nodo.
- Despliegue en entornos con memoria limitada: al ocupar menos de 0,5 GB en disco y requerir descompresión bajo demanda, es viable en CPU o en GPU de gama baja para indexación por lotes, aunque con la pérdida de precisión que implica el INT3.

## Benchmarks y rendimiento

La model card presenta una prueba de recuperación con cuatro consultas y cinco documentos en turco, codificados con instrucciones `query` y `document`. La tabla compara versiones del mismo modelo; no incluye benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

| Version | Archivo de pesos (MiB) | Documento esperado en primera posicion | Similitud media de consulta vs. BF16 | Similitud media de documento vs. BF16 |
|---|---:|---:|---:|---:|
| BF16 (origen) | 2.418,6 | 4/4 | Referencia | Referencia |
| INT8 | 1.211,4 | 4/4 | 0,999782 | 0,999809 |
| INT4-G64 | 642,6 | 4/4 | 0,976686 | 0,979425 |
| INT3-G64 | 491,41 | 4/4 | 0,854774 | 0,873022 |
| INT2-G64 | 340,26 | 2/4 | 0,307231 | 0,435654 |

El autor advierte que el resultado 4/4 se limita a este conjunto de prueba pequeño y que no se midieron latencia, memoria pico ni una comparativa más amplia en turco. En la consulta de seguimiento de pedidos, la diferencia entre el primer y el segundo documento fue de 0,1221 en BF16 y de 0,0733 en INT3, lo que indica un margen de separación menor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo de pesos ocupa 491,41 MiB, por lo que el peso en memoria es inferior a 0,5 GB antes de la descompresión de capas lineales a coma flotante.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre debería poder alojar los pesos, aunque no se han publicado mediciones.
- GPU de consumo: previsiblemente compatible con tarjetas de gama baja y media (por ejemplo, GTX 1650 o superiores), pero sin datos de rendimiento publicados.
- Opciones de despliegue: el modelo requiere código personalizado (`bilge_int3_g64.TextEncoder`) y `transformers==4.57.1` con `accelerate` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que estas mediciones quedan fuera del alcance de la prueba realizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT3-G64 | 1B (base) | no disponible (límite por defecto 384 tokens) | 2048 | turco | bilge-community-1.0 | safetensors INT3-G64 |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | 2048 | turco | bilge-community-1.0 | safetensors BF16 |
| BTX24 Bilge-Embedding-1B INT4-G64 | 1B (base) | no disponible | 2048 | turco | bilge-community-1.0 | safetensors INT4-G64 |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card, ya que no se proporcionan datos de modelos de embeddings alternativos. No hay datos de rendimiento frente a otros modelos de embeddings en turco.

## Limitaciones y advertencias

- Versión experimental: el propio autor la etiqueta como tal; no se recomienda para producción sin una evaluación propia sobre el corpus objetivo.
- Pérdida de fidelidad frente a BF16: la similitud media de vectores de consulta cae a 0,854774 (frente a 0,976686 en INT4), lo que puede degradar el ranking en corpus grandes con candidatos próximos.
- Margen de separación reducido: en la consulta de seguimiento de pedidos, la diferencia entre el primer y el segundo documento baja de 0,1221 (BF16) a 0,0733 (INT3).
- Evaluación muy limitada: la prueba 4/4 se basa en cuatro consultas y cinco documentos; no hay evidencia sobre recuperación a mayor escala.
- Idioma único: solo turco; el uso en otros idiomas no está respaldado por la model card.
- Límite de entrada por defecto de 384 tokens, ajustable con `max_length`, pero sin contexto máximo documentado.
- Riesgo de alucinación no aplica como modelo generativo, pero sí existe riesgo de recuperaciones incorrectas o rankings erróneos por la cuantización agresiva.
- Licencia bilge-community-1.0: es una licencia comunitaria con condiciones propias; deben revisarse los archivos LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Requiere código personalizado y una versión concreta de transformers (4.57.1); la compatibilidad con otros frameworks o versiones no está garantizada.
- No se han publicado mediciones de latencia, memoria pico ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base y conversión: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64/blob/main/retrieval_results.json
- Licencia del repositorio: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64/blob/main/LICENSE
- Avisos legales: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64/blob/main/NOTICE
- Condiciones de marca: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G64/blob/main/TRADEMARK.md
