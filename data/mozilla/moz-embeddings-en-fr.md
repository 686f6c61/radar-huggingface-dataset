# Mozilla/moz-embeddings-en-fr

## Resumen

Mozilla/moz-embeddings-en-fr es un modelo de embeddings de frases (sentence embeddings) bilingüe inglés-francés desarrollado por Mozilla, pensado específicamente para inferencia en el dispositivo (on-device) dentro de aplicaciones como el navegador Firefox. Se construye a partir de intfloat/multilingual-e5-small, al que se le poda el vocabulario a un conjunto conjunto de 24.000 tokens para inglés y francés, y se destila desde Snowflake/snowflake-arctic-embed-m-v2.0, un modelo mucho mayor (311 MB en q8). El resultado es un encoder BERT de 30,7 millones de parámetros que produce vectores de 256 dimensiones en un espacio compartido entre ambos idiomas: una consulta en inglés puede recuperar texto en francés y viceversa.

La relevancia del modelo está en su relación tamaño-rendimiento: con 31,6 MB en ONNX int8 (q8 dinámico por canal) supera en la mayoría de tareas de recuperación bilingüe a multilingual-e5-small (118 MB) y a granite-embedding-97m-multilingual-r2 (98 MB), y queda por debajo del modelo profesor, que es diez veces más grande. Está diseñado para integrarse en transformers.js y onnxruntime, lo que permite ejecutarlo en el navegador o en dispositivos con recursos limitados sin depender de servidores.

El modelo forma parte de una familia de embeddings compactos de Mozilla; su modelo hermano es Mozilla/moz-embeddings-de-en (alemán-inglés). Se distribuye con licencia MIT, lo que facilita su uso comercial, y soporta únicamente inglés y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), con proyección 384→256 y pooling + normalización L2 |
| Parametros totales | 30.707.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico por canal (q8, ONNX), fp32 (ONNX y safetensors) |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (model.onnx fp32 y model_quantized.onnx q8) |
| Dimension de embedding | 256 |
| Tamano del vocabulario | 24.000 tokens (conjunto EN+FR podado) |
| Tamano del repo | 0,3 GB |
| Tamano q8 ONNX | 31,6 MB |
| Modelo base | intfloat/multilingual-e5-small |
| Modelo profesor (destilación) | Snowflake/snowflake-arctic-embed-m-v2.0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 30,7 millones de parámetros derivado de intfloat/multilingual-e5-small. La modificación principal es la poda del vocabulario a un conjunto conjunto de 24.000 tokens para inglés y francés, lo que reduce el tamaño del embedding de tokens y, con ello, el cómputo y la memoria. La salida del encoder de 384 dimensiones se proyecta a 256 dimensiones; en los grafos ONNX esta proyección ya está aplicada por token, de modo que basta con mean pooling seguido de normalización L2 para obtener el vector final. El pipeline de sentence-transformers incluye los módulos 1_Pooling, 2_Dense y 3_Normalize.

El entrenamiento se basa en destilación desde Snowflake/snowflake-arctic-embed-m-v2.0, un modelo de 311 MB en q8 que actúa como profesor. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card menciona que se eliminaron del conjunto de evaluación los ítems que solapaban con el texto de entrenamiento del estudiante. El modelo utiliza el prefijo `query: ` para consultas y embeddings sin prefijo (sin `passage: `) para documentos y memorias; este esquema de prefijos es distinto del de e5-small y debe respetarse para obtener el rendimiento publicado.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Espacio de embeddings compartido entre inglés y francés: consultas en un idioma recuperan documentos en el otro (EN→FR y FR→EN).
- Recuperación de memorias y historial por consulta (memory retrieval), con buen rendimiento en el conjunto Memories de Firefox.
- Agrupamiento (clustering) de pestañas y elementos similares mediante similitud coseno y linkage promedio.
- Clasificación de intenciones mediante linear probe (evaluado en MASSIVE).
- Recuperación de bitexto FR→EN (recall@1 entre enunciados paralelos).
- Inferencia en el dispositivo mediante transformers.js y onnxruntime, sin servidor.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda bilingüe en el navegador: el modelo permite que una consulta en inglés recupere contenido en francés y viceversa, con 31,6 MB en q8, adecuado para ejecutarse en el propio cliente sin enviar datos a un servidor.
- Memorias y resúmenes de Firefox: recuperación por consulta sobre memorias y resúmenes del usuario (500 consultas × 11–21 memorias candidatas), donde obtiene nDCG@5 de 0,832 en inglés y 0,784 en francés.
- Agrupación de pestañas: clustering de ventanas de 10–13 pestañas mediante similitud coseno y linkage promedio, con un ARI de 0,463 en en-US y 0,610 en fr-FR.
- Historial de navegación: recuperación de páginas visitadas a partir de consultas en lenguaje natural (History matched y public), con nDCG@5 de 0,757–0,966 según el conjunto.
- Clasificación de intenciones en asistentes: linear probe sobre los embeddings para clasificar intenciones en inglés y francés (exactitud de 0,829 y 0,824 en MASSIVE).
- Deduplicación y búsqueda de contenido multilingüe: comparación de documentos EN/FR en pipelines de ingesta para detectar duplicados o contenido relacionado, usando similitud coseno sobre vectores de 256 dimensiones.
- Recuperación de bitexto para memorias de traducción: emparejamiento FR→EN de enunciados paralelos con recall@1 de 0,813, útil para alinear corpus bilingües.
- Búsqueda semántica en aplicaciones web con transformers.js: integración directa en el navegador mediante el archivo ONNX q8, sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card (nDCG@5 salvo indicación; q8 ONNX, cada modelo con sus prefijos documentados):

| Modelo | Tamano q8 | Memory EN | Memory FR | EN→FR | FR→EN | WebFAQ en | WebFAQ fr | MIRACL en | MIRACL fr | MASSIVE en / fr | bitext FR→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| moz-embeddings-en-fr | 31,6 MB | 0,832 | 0,784 | 0,800 | 0,808 | 0,886 | 0,815 | 0,396 | 0,386 | 0,829 / 0,824 | 0,813 |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,820 | 0,830 | 0,854 | 0,940 | 0,885 | 0,520 | 0,494 | 0,858 / 0,842 | 0,843 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,612 | 0,615 | 0,654 | 0,882 | 0,750 | 0,422 | 0,404 | 0,803 / 0,769 | 0,774 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,725 | 0,716 | 0,760 | 0,862 | 0,790 | 0,354 | 0,340 | 0,785 / 0,730 | 0,670 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,565 | 0,631 | 0,610 | 0,883 | 0,447 | 0,258 | 0,100 | 0,850 / 0,724 | 0,229 |

Benchmark de funcionalidades de Firefox (nDCG@5; ARI para agrupación de pestañas):

| Modelo | Locale | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|---|
| moz-embeddings-en-fr | en-US | 0,946 | 0,757 | 0,966 | 0,463 (0,5) |
| snowflake-arctic-embed-m-v2.0 | en-US | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | en-US | 0,985 | 0,854 | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | en-US | 0,937 | 0,812 | 0,980 | 0,628 (0,26) |
| all-MiniLM-L6-v2 | en-US | 0,958 | 0,824 | 0,910 | 0,635 (0,775) |
| moz-embeddings-en-fr | fr-FR | 0,957 | 0,723 | 0,941 | 0,610 (0,65) |
| snowflake-arctic-embed-m-v2.0 | fr-FR | 0,965 | 0,888 | 0,980 | 0,724 (0,5) |
| multilingual-e5-small | fr-FR | 0,935 | 0,827 | 0,924 | 0,572 (0,18) |
| granite-embedding-97m-multilingual-r2 | fr-FR | 0,921 | 0,817 | 0,916 | 0,611 (0,25) |
| all-MiniLM-L6-v2 | fr-FR | 0,904 | no disponible | no disponible | no disponible |

Notas de la model card: los conjuntos de evaluación de Firefox son pequeños (12–44 casos), por lo que diferencias inferiores a 0,05 se consideran ruido. MIRACL favorece a e5 y arctic porque fueron ajustados con su split de entrenamiento. Resultados de referencia solo para investigación: SciFact (CC BY-NC) — este modelo 0,540, e5-small 0,765, arctic 0,767; SyntecRetrieval (licencia no declarada) — este modelo 0,798, e5-small 0,713, arctic 0,905 (muestras de 100 consultas). El q8 por canal iguala al fp32 (coseno ≥ 0,999 en textos de prueba).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB incluso en fp32; el archivo q8 ONNX ocupa 31,6 MB y el fp32 123 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes puede beneficiarse de cualquier GPU moderna (RTX 3060 en adelante, A100, H100), aunque el cuello de botella no será la VRAM.
- Cabe en GPU consumer: sí, en todas (GTX 1050, RTX 2060, RTX 4090, etc.), y también en dispositivos móviles y navegadores.
- Opciones de despliegue: transformers.js y onnxruntime (vía ONNX q8 o fp32), sentence-transformers (vía safetensors + módulos de pooling), text-embeddings-inference (el modelo incluye la etiqueta text-embeddings-inference y endpoints_compatible), y llama.cpp/Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Idiomas | Licencia | Tamano q8 | Memory EN / FR |
|---|---|---|---|---|---|---|---|
| moz-embeddings-en-fr | 30,7 M | 256 | no disponible | en, fr | MIT | 31,6 MB | 0,832 / 0,784 |
| multilingual-e5-small | no disponible (base del anterior) | 384 | no disponible | multilingüe | MIT | 118,3 MB | 0,779 / 0,612 |
| granite-embedding-97m-multilingual-r2 | 97 M (aprox. por nombre) | no disponible | no disponible | multilingüe | no disponible | 98,2 MB | 0,778 / 0,725 |
| all-MiniLM-L6-v2 | no disponible | 384 | no disponible | en | Apache 2.0 | 23,0 MB | 0,804 / 0,565 |
| snowflake-arctic-embed-m-v2.0 (profesor) | no disponible | no disponible | no disponible | multilingüe | no disponible | 310,9 MB | 0,868 / 0,820 |

El modelo de Mozilla ofrece el mejor equilibrio tamaño-rendimiento en recuperación bilingüe EN/FR entre los modelos no profesores, con la ventaja adicional de una licencia MIT explícita y un tamaño q8 de 31,6 MB que permite ejecución en navegador.

## Limitaciones y advertencias

- Solo soporta inglés y francés; no es multilingüe pese a derivar de un modelo multilingüe, porque el vocabulario se podó al conjunto EN+FR.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes, visión ni audio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir similitudes engañosas en dominios fuera de distribución (por ejemplo, SciFact, donde obtiene 0,540 frente a 0,765 de e5-small).
- El esquema de prefijos es obligatorio: `query: ` para consultas y sin prefijo para documentos; usar `passage: ` (como en e5) degrada el rendimiento.
- La longitud de contexto no está documentada en la información disponible; conviene limitar la longitud de los textos de entrada al rango habitual de BERT (512 tokens) salvo verificación.
- Los conjuntos de evaluación de Firefox son pequeños (12–44 casos), por lo que las diferencias frente a otros modelos pueden no ser estadísticamente significativas.
- El rendimiento en MIRACL es inferior al de e5-small y arctic, en parte porque estos fueron ajustados con el split de entrenamiento de MIRACL; no debe extrapolarse ese resultado a otros dominios sin evaluar.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar las licencias de los conjuntos de evaluación citados (SciFact CC BY-NC, SyntecRetrieval sin licencia declarada) si se reutilizan.
- El modelo tiene muy pocas descargas (67) y ningún like en el momento de la consulta, lo que indica una adopción aún limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/moz-embeddings-en-fr
- Modelo hermano (DE+EN): https://huggingface.co/Mozilla/moz-embeddings-de-en
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Dataset de evaluación de funcionalidades de Firefox: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQRetrieval: https://huggingface.co/datasets/mteb/WebFAQRetrieval
- Mozilla (organización): https://www.mozilla.org/fr/
- Firefox: https://www.firefox.com/fr/
