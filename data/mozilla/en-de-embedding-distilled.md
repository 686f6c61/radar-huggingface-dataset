# Mozilla/en-de-embedding-distilled

## Resumen

Mozilla/en-de-embedding-distilled es un modelo de embeddings de frases (sentence embeddings) compacto y bilingüe inglés-alemán desarrollado por Mozilla para su uso en el navegador Firefox. Se trata de un destilado de `Snowflake/snowflake-arctic-embed-m-v2.0` (311 MB en q8) construido sobre `intfloat/multilingual-e5-small`, al que se le ha recortado el vocabulario a un conjunto conjunto de 24k tokens EN+DE y se le ha reducido la dimensionalidad de salida a 256 dimensiones. El resultado es un modelo de 30,7 millones de parámetros que ocupa solo 31,6 MB como ONNX int8, pensado para inferencia en dispositivo (on-device).

El modelo resuelve el problema de la recuperación semántica multilingüe ligera: mantiene un espacio compartido entre inglés y alemán, de modo que una consulta en inglés puede recuperar texto en alemán y viceversa. Es relevante ahora porque permite funcionalidades de búsqueda semántica, agrupación de pestañas y recuperación de memorias dentro del propio navegador, sin enviar datos a servidores externos, con un coste de memoria y almacenamiento muy reducido.

Arquitectura transformer tipo BERT (hereda la base de e5-small), con proyección 384→256 aplicada por token en los grafos ONNX, de modo que basta con mean pooling y normalización L2 estándar para obtener el embedding final. Soporta sentence-transformers, ONNX Runtime, transformers.js y text-embeddings-inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small) con proyección 384→256 |
| Parámetros totales | 30.707.712 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámico per-channel (q8 ONNX), fp32 (ONNX y PyTorch) |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch/sentence-transformers), ONNX (fp32 y q8) |
| Dimensión de salida | 256 |
| Tamaño en disco | 31,6 MB (q8 ONNX); repo de 0,3 GB |
| Prefijos | `query: ` para consultas; documentos sin prefijo |
| Modelo base | intfloat/multilingual-e5-small |
| Profesor (destilación) | Snowflake/snowflake-arctic-embed-m-v2.0 |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un transformer encoder de tipo BERT. Sobre esa base se aplican dos modificaciones principales: la poda del vocabulario a un conjunto conjunto de 24k tokens para inglés y alemán, y la reducción de la dimensionalidad de salida de 384 a 256 mediante una capa densa de proyección. En los grafos ONNX la proyección 384→256 ya está aplicada por token, por lo que el pipeline estándar de mean pooling seguido de normalización L2 produce directamente el embedding final.

El entrenamiento se basa en destilación a partir de `Snowflake/snowflake-arctic-embed-m-v2.0` (311 MB en q8), un modelo profesor considerablemente mayor. La model card indica que se eliminaron del conjunto de evaluación los ítems que solapaban con el texto de entrenamiento del estudiante antes de puntuar. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a modelos de embeddings). El modelo mantiene un espacio cross-lingual compartido entre inglés y alemán.

## Capacidades

- Generación de embeddings de frases y documentos con salida de 256 dimensiones.
- Recuperación semántica cross-lingual: consultas en inglés recuperan texto en alemán y viceversa.
- Búsqueda semántica de memorias y recuperación por consulta (memory retrieval).
- Recuperación pregunta→pasaje sobre pasajes cortos y medios.
- Agrupación (clustering) de elementos por similitud coseno, usada para agrupación de pestañas.
- Detección de pares de texto paralelos (bitext mining) entre alemán e inglés.
- Clasificación de intenciones mediante linear probe (evaluado sobre MASSIVE).
- Soporte de tool calling / function calling: no aplica (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades especiales: cuantización int8 dinámica con degradación mínima (coseno ≥ 0,999 frente a fp32 en textos de prueba), despliegue en navegador vía transformers.js.

## Casos de uso

- Búsqueda semántica en el historial del navegador: el modelo indexa páginas visitadas y permite recuperarlas por significado en lugar de por coincidencia exacta de palabras, con 31,6 MB de huella y ejecución local en el dispositivo.
- Recuperación de memorias del asistente: con 500 consultas y 11-21 memorias candidatas por consulta, el modelo obtiene 0,821 nDCG@5 en inglés y 0,741 en alemán, lo que lo hace adecuado para seleccionar la memoria relevante en un asistente integrado en el navegador.
- Agrupación automática de pestañas: agrupa ventanas de 10-13 pestañas mediante clustering de enlace promedio sobre similitud coseno (ARI de 0,533 en en-US), útil para organizar sesiones de navegación.
- Recuperación cross-lingual en soporte técnico: un usuario formula la consulta en inglés y el sistema recupera documentación en alemán (0,785 nDCG@5 en EN→DE) sin necesidad de traducción intermedia.
- Búsqueda en bases de conocimiento de servicios públicos alemanes: obtiene 0,849 nDCG@5 en GermanGovService, adecuado para asistentes de trámites administrativos bilingües.
- Deduplicación y minería de textos paralelos: con 0,769 de recall@1 en bitext DE→EN, sirve para alinear corpus bilingües y construir memorias de traducción.
- Clasificación de intenciones en asistentes de voz o chat: mediante linear probe sobre los embeddings (0,826 en inglés y 0,802 en alemán en MASSIVE).
- Filtrado y ranking de FAQ web: con 0,889 nDCG@5 en WebFAQ en inglés y 0,832 en alemán, permite responder preguntas frecuentes recuperando la respuesta correcta entre miles de candidatas.

## Benchmarks y rendimiento

Resultados en nDCG@5 (salvo indicación), todos con ONNX q8 y los prefijos documentados de cada modelo. En negrita, el mejor entre los modelos distintos del profesor (arctic), que es la referencia.

| Modelo | Tamaño q8 | Memory EN | Memory DE | EN→DE | DE→EN | WebFAQ en | WebFAQ de | MIRACL en | MIRACL de | GermanQuAD | GovService | MLQA EN→DE | MLQA DE→EN | MASSIVE en/de | bitext DE→EN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Este modelo** | 31,6 MB | **0,821** | **0,741** | **0,785** | **0,784** | **0,889** | **0,832** | 0,407 | **0,440** | 0,899 | **0,849** | 0,496 | 0,573 | 0,826 / **0,802** | **0,769** |
| snowflake-arctic-embed-m-v2.0 (profesor) | 310,9 MB | 0,868 | 0,783 | 0,815 | 0,845 | 0,940 | 0,899 | 0,520 | 0,517 | 0,932 | 0,881 | 0,645 | 0,706 | 0,858 / 0,830 | 0,822 |
| multilingual-e5-small | 118,3 MB | 0,779 | 0,660 | 0,631 | 0,745 | 0,882 | 0,828 | **0,422** | 0,436 | **0,927** | 0,816 | **0,589** | **0,647** | 0,803 / 0,740 | 0,743 |
| granite-embedding-97m-multilingual-r2 | 98,2 MB | 0,778 | 0,714 | 0,712 | 0,758 | 0,862 | 0,779 | 0,354 | 0,366 | 0,850 | 0,757 | 0,445 | 0,487 | 0,786 / 0,712 | 0,581 |
| all-MiniLM-L6-v2 | 23,0 MB | 0,804 | 0,489 | 0,577 | 0,550 | 0,883 | 0,427 | 0,258 | 0,076 | 0,642 | 0,583 | 0,316 | 0,252 | **0,850** / 0,699 | 0,191 |

Benchmark de funcionalidades de Firefox (locale en-US, nDCG@5 para recuperación; ARI para agrupación de pestañas):

| Modelo | Memories | History (matched) | History (public) | Tab grouping ARI (umbral) |
|---|---|---|---|---|
| **Este modelo** | 0,973 | 0,793 | 0,972 | 0,533 (0,525) |
| snowflake-arctic-embed-m-v2.0 (profesor) | 0,978 | 0,881 | 0,980 | 0,695 (0,4) |
| multilingual-e5-small | **0,985** | **0,854** | 0,944 | 0,634 (0,17) |
| granite-embedding-97m-multilingual-r2 | 0,937 | 0,812 | **0,980** | 0,628 (0,26) |
| all-MiniLM-L6-v2 | 0,958 | 0,824 | 0,910 | no disponible en el extracto |

Referencia adicional de investigación (datos CC BY-NC): SciFact nDCG@5 de 0,692 para este modelo, frente a 0,765 de e5-small y 0,767 de arctic.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuración; el modelo q8 ONNX ocupa 31,6 MB en disco y una fracción mínima en memoria durante la ejecución.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU dentro del navegador. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo sobradamente, pero es innecesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y en el propio navegador mediante transformers.js.
- Opciones de despliegue: transformers.js y ONNX Runtime (recomendado para navegador), sentence-transformers (PyTorch), text-embeddings-inference (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido y la cuantización int8 sugieren latencias de milisegundos en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Tamaño q8 | Idiomas | Licencia | Memory EN / DE | EN→DE / DE→EN |
|---|---|---|---|---|---|---|---|
| **Mozilla/en-de-embedding-distilled** | 30,7 M | 256 | 31,6 MB | en, de | MIT | 0,821 / 0,741 | 0,785 / 0,784 |
| multilingual-e5-small | no disponible | 384 | 118,3 MB | multilingüe | MIT | 0,779 / 0,660 | 0,631 / 0,745 |
| granite-embedding-97m-multilingual-r2 | 97 M (aprox.) | no disponible | 98,2 MB | multilingüe | no disponible | 0,778 / 0,714 | 0,712 / 0,758 |
| all-MiniLM-L6-v2 | no disponible | 384 | 23,0 MB | en | Apache 2.0 (habitual) | 0,804 / 0,489 | 0,577 / 0,550 |

Frente a e5-small, este modelo mejora claramente en recuperación de memorias (0,821 frente a 0,779 en inglés; 0,741 frente a 0,660 en alemán) y en recuperación cross-lingual EN→DE (0,785 frente a 0,631), con un tercio del tamaño. Frente a all-MiniLM-L6-v2, es muy superior en alemán (0,741 frente a 0,489 en Memory DE) manteniendo un tamaño similar. Su punto débil relativo es la recuperación pregunta→pasaje sobre pasajes largos (MIRACL, MLQA, GermanQuAD), donde empata o queda por debajo de e5-small.

## Limitaciones y advertencias

- Solo cubre inglés y alemán; no es un modelo multilingüe general pese a derivar de e5-small multilingüe.
- Su punto más débil es la recuperación pregunta→pasaje sobre pasajes largos: en MIRACL, MLQA y GermanQuAD empata o queda por debajo de e5-small, que además fue afinado sobre el split de entrenamiento de MIRACL (lo que favorece a e5 y arctic).
- Las evaluaciones de memorias en alemán usan resúmenes traducidos automáticamente con correcciones; la revisión por hablantes nativos está pendiente, por lo que las cifras en alemán deben tomarse con cautela.
- Los conjuntos del benchmark de funcionalidades de Firefox son pequeños (12-44 casos), de modo que diferencias inferiores a ~0,05 son ruido estadístico.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los sistemas de recuperación que lo usen pueden devolver documentos irrelevantes si la consulta cae fuera de su dominio (inglés/alemán, pasajes cortos).
- Sesgos conocidos: no se documentan en la información disponible; al derivar de e5-small y entrenarse con datos web y FAQ, puede heredar sesgos de esas fuentes.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución de copyright; no se documentan restricciones adicionales.
- El modelo requiere el prefijo `query: ` en las consultas y embeddings de documentos sin prefijo; ignorar esta convención degrada el rendimiento.
- Para producción en navegador, conviene usar la variante ONNX q8; la variante fp32 y la q8 presentan una similitud coseno ≥ 0,999 en textos de prueba, por lo que la pérdida por cuantización es despreciable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mozilla/en-de-embedding-distilled
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de destilación: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- Modelo hermano EN+FR: https://huggingface.co/Mozilla/moz-embeddings-en-fr
- Dataset de evaluación de funcionalidades de Firefox: https://huggingface.co/datasets/Mozilla/multilingual-embedding-evals
- Dataset WebFAQRetrieval: https://huggingface.co/datasets/mteb/WebFAQRetrieval
- Firefox: https://www.firefox.com/
- Descargas de Firefox: https://www.mozilla.org/firefox/all/
- Mozilla: https://www.mozilla.org/
