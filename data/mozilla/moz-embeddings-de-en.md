# Mozilla/moz-embeddings-de-en

## Resumen

Mozilla/moz-embeddings-de-en es un modelo de embeddings de frases compacto y bilingüe (inglés y alemán) desarrollado por Mozilla para su uso en dispositivos y en el navegador. Parte de `intfloat/multilingual-e5-small`, al que se le ha podado el vocabulario hasta un conjunto conjunto de 24.000 tokens EN+DE, y se ha destilado a partir de `Snowflake/snowflake-arctic-embed-m-v2.0` (311 MB en q8). El resultado es un modelo de 30,7 millones de parámetros que produce embeddings de 256 dimensiones en un espacio compartido entre idiomas: una consulta en inglés recupera texto en alemán y viceversa.

Su relevancia radica en el tamano: 31,6 MB como ONNX int8, lo que lo hace viable para ejecución local en el navegador mediante transformers.js o onnxruntime, sin depender de infraestructura de servidor. Es el modelo hermano de `Mozilla/moz-embeddings-en-fr`, y forma parte de la estrategia de Mozilla de llevar funciones de recuperación semántica (memorias, historial, agrupación de pestanas) a Firefox.

La arquitectura es un transformer BERT pequeno con una proyección de 384 a 256 dimensiones aplicada por token en los grafos ONNX, de modo que la media de pooling y la normalización L2 estándar producen el embedding final. La licencia es MIT, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small), con proyección 384→256 |
| Parametros totales | 30.707.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica por canal (q8), fp32 |
| Idiomas soportados | en, de |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y q8) |
| Dimension del embedding | 256 |
| Tamano del vocabulario | 24.000 tokens (conjunto EN+DE podado) |
| Tamano del repo | 0,3 GB |
| Tamano q8 ONNX | 31,6 MB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 30,7 millones de parámetros, derivado de `intfloat/multilingual-e5-small`. La modificación principal es la poda del vocabulario multilingüe original a un conjunto conjunto de 24.000 tokens para inglés y alemán, lo que reduce el tamano del modelo y lo especializa en los dos idiomas objetivo. Sobre esta base se aplica una destilación desde `Snowflake/snowflake-arctic-embed-m-v2.0`, un modelo mucho mayor (311 MB en q8) que actúa como profesor.

La salida del encoder se proyecta de 384 a 256 dimensiones mediante una capa densa (`2_Dense`), seguida de normalización (`3_Normalize`). En los grafos ONNX la proyección ya está aplicada por token, de forma que el pipeline estándar de mean pooling más normalización L2 reproduce el embedding. El modelo usa el prefijo `query: ` para consultas y embeddings sin prefijo para documentos y memorias (sin `passage: `, a diferencia de e5-small). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Recuperación cross-lingual: consultas en inglés sobre documentos en alemán y viceversa, en un espacio vectorial compartido.
- Recuperación de memorias y resúmenes (memory retrieval) con consultas y candidatos en el mismo idioma o en idiomas distintos.
- Búsqueda sobre preguntas web naturales (WebFAQ) en inglés y alemán.
- Recuperación sobre servicios públicos alemanes (GermanGovService) y sobre corpus de preguntas nativas (GermanQuAD).
- Clasificación de intenciones mediante sonda lineal (MASSIVE) y alineación bitexto DE→EN.
- Agrupación de pestanas (tab grouping) mediante clustering de embeddings.
- Ejecución en navegador y en dispositivo mediante ONNX int8 y transformers.js.
- No soporta tool calling, agentes ni generación de texto: es un modelo de extracción de características, no un modelo generativo.

## Casos de uso

- Búsqueda semántica local en el navegador: el modelo se ejecuta como ONNX int8 de 31,6 MB mediante transformers.js, permitiendo recuperar contenido del historial o de páginas visitadas sin enviar datos a un servidor.
- Memorias de asistentes y funciones de Firefox: recuperación de resúmenes de memorias del usuario a partir de una consulta, con soporte para consultas en inglés y memorias en alemán (y viceversa) gracias al espacio cross-lingual.
- Agrupación automática de pestanas: clustering por similitud coseno de los embeddings de títulos de pestanas, con un ARI de 0,533 en el benchmark de Mozilla, adecuado para agrupar ventanas de 10 a 13 pestanas.
- Atención al cliente bilingüe: recuperación de respuestas o artículos de ayuda en alemán a partir de consultas en inglés, o al contrario, usando el prefijo `query: ` en la consulta y embeddings sin prefijo en los documentos.
- Búsqueda en documentación técnica y FAQ: indexación de preguntas frecuentes nativas en inglés y alemán (nDCG@5 de 0,889 y 0,832 en WebFAQ) para un motor de búsqueda semántica ligero.
- Deduplicación y alineación de contenidos bilingües: detección de pares de frases equivalentes EN-DE mediante similitud de embeddings (recall@1 de 0,769 en bitexto DE→EN), útil en pipelines de traducción o gestión de contenidos.
- Clasificación de intenciones en asistentes de voz o chat: sonda lineal sobre los embeddings para enrutar consultas en inglés o alemán (exactitud de 0,826 y 0,802 en MASSIVE).

## Benchmarks y rendimiento

Resultados de la model card (nDCG@5 salvo indicación; q8 ONNX; negrita = mejor entre los modelos distintos del profesor arctic):

| Modelo | Tamano q8 | Memory EN | Memory DE | EN→DE | DE→EN | WebFAQ en | WebFAQ de | MIRACL en | MIRACL de | GermanQuAD | GovService | MLQA EN→DE | MLQA DE→EN | MASSIVE en / de | bitext DE→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **este modelo** | 31,6 MB | **0,821** | **0,741** | **0,785** | **0,784** | **0,889** | **0,832** | 0,407 | **0,440** | 0,899 | **0,849** | 0,496 | 0,573 | 0,826 / **0,802** | **0,769** |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,783 | 0,815 | 0,845 | 0,940 | 0,899 | 0,520 | 0,517 | 0,932 | 0,881 | 0,645 | 0,706 | 0,858 / 0,830 | 0,822 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,660 | 0,631 | 0,745 | 0,882 | 0,828 | **0,422** | 0,436 | **0,927** | 0,816 | **0,589** | **0,647** | 0,803 / 0,740 | 0,743 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,714 | 0,712 | 0,758 | 0,862 | 0,779 | 0,354 | 0,366 | 0,850 | 0,757 | 0,445 | 0,487 | 0,786 / 0,712 | 0,581 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,489 | 0,577 | 0,550 | 0,883 | 0,427 | 0,258 | 0,076 | 0,642 | 0,583 | 0,316 | 0,252 | **0,850** / 0,699 | 0,191 |

Benchmark de funciones de Firefox (nDCG@5; ARI para agrupación de pestanas; locale en-US):

| Modelo | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|
| **este modelo** | 0,973 | 0,793 | 0,972 | 0,533 (0,525) |
| snowflake-arctic-embed-m-v2.0 (profesor) | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | **0,985** | **0,854** | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | 0,937 | 0,812 | **0,980** | 0,628 (0,26) |
| all-MiniLM-L6-v2 | 0,958 | 0,824 | 0,910 | no disponible |

Resultado adicional: SciFact nDCG@5 (referencia solo de investigación, datos CC BY-NC): este modelo 0,692, e5-small 0,765, arctic 0,767. La model card indica que fp32 (PyTorch) y q8 coinciden estrechamente (coseno ≥ 0,999 en textos de prueba). El punto más débil del modelo frente a su base es la recuperación pregunta→pasaje sobre pasajes largos (MLQA, MIRACL, GermanQuAD), donde empata o queda por detrás de e5-small.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en q8 (31,6 MB de pesos más activaciones y overhead de runtime); en fp32, el modelo completo ronda los 120 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer moderna (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y en el navegador.
- Opciones de despliegue: transformers.js y onnxruntime (q8 y fp32), sentence-transformers (PyTorch), text-embeddings-inference (compatible con endpoints), llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada. El tamano reducido y la cuantización int8 sugieren latencias de milisegundos en CPU para consultas individuales, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano q8 | Rendimiento relativo |
|---|---|---|---|---|---|---|
| Mozilla/moz-embeddings-de-en | 30,7 M | no disponible | en, de | MIT | 31,6 MB | Mejor que e5-small en memoria, WebFAQ, GovService y bitexto; peor en MLQA y MIRACL |
| intfloat/multilingual-e5-small | no disponible | no disponible | multilingüe | MIT | 118,3 MB | Mejor en MLQA, GermanQuAD y MIRACL; peor en recuperación de memorias y cross-lingual EN-DE |
| Snowflake/snowflake-arctic-embed-m-v2.0 | no disponible | no disponible | multilingüe | no disponible | 310,9 MB | Profesor; mejor en casi todas las métricas, pero 10 veces más grande |
| granite-embedding-97m-multilingual-r2 | 97 M | no disponible | multilingüe | no disponible | 98,2 MB | Peor en la mayoría de métricas; mejor en History (public) |
| all-MiniLM-L6-v2 | no disponible | no disponible | en | no disponible | 23,0 MB | Peor en alemán y cross-lingual; competitivo en inglés |

## Limitaciones y advertencias

- Solo soporta inglés y alemán; no es un modelo multilingüe general pese a derivar de e5-small.
- Rendimiento inferior a su base e5-small en recuperación pregunta→pasaje sobre pasajes largos (MLQA, MIRACL, GermanQuAD), por lo que no es adecuado para ese tipo de tarea si se necesita máxima precisión.
- Los resúmenes de memorias en alemán del benchmark están traducidos automáticamente con correcciones y pendientes de revisión por hablantes nativos, lo que introduce incertidumbre en las métricas alemanas.
- Los conjuntos de evaluación de funciones de Firefox son pequenos (12 a 44 casos), por lo que diferencias inferiores a 0,05 son ruido estadístico.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación puede devolver documentos semánticamente próximos pero incorrectos; conviene validar en el dominio de producción.
- No se dispone de información sobre sesgos demográficos o lingüísticos del modelo.
- La licencia MIT permite uso comercial sin restricciones, pero el benchmark SciFact se basa en datos CC BY-NC y solo debe usarse como referencia de investigación.
- Requiere respetar el prefijo `query: ` en las consultas y embeddings sin prefijo en documentos; usar `passage: ` (como en e5-small) degrada los resultados.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/moz-embeddings-de-en
- Modelo hermano EN-FR: https://huggingface.co/Mozilla/moz-embeddings-en-fr
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor (destilación): https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Dataset de evaluación de funciones de Firefox: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQRetrieval: https://huggingface.co/datasets/mteb/WebFAQRetrieval
