# infly/inf-retriever-v1-1.5b-pro

## Resumen

inf-retriever-v1-1.5b-pro es un modelo de recuperación densa (dense retrieval) de 1.543 millones de parámetros desarrollado por infly, construido mediante fine-tuning de Qwen2.5-1.5B-Instruct. Su función es convertir consultas de usuario y documentos en embeddings de 1536 dimensiones optimizados para búsqueda semántica, sirviendo como recuperador dentro de sistemas RAG (retrieval-augmented generation). El modelo está diseñado para destilar la intención de recuperación de consultas complejas, verbosas o con razonamiento intensivo.

A diferencia de los retrievers convencionales centrados en QA web, su mezcla de entrenamiento enfatiza tres escenarios adicionales: recuperación de código (búsqueda, autocompletado y QA sobre código en múltiples lenguajes), recuperación cross-lingual chino-inglés (consulta y documento en idiomas distintos) y recuperación sobre datos estructurados (tablas, esquemas de bases de datos, informes financieros). Con una ventana máxima de 32.768 tokens y un coste de despliegue muy inferior al de los retrievers de escala 7B, apunta a escenarios RAG en producción sensibles a latencia y recursos.

La ficha se basa en los metadatos del Hub y la model card disponibles; no hay resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) adaptado a embeddings; pooling del último token |
| Parametros totales | 1.543.268.864 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens máximos de entrada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés y chino (el autor indica eficacia en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |
| Dimension de embedding | 1536 |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Requisitos | transformers==4.51.0, trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros, y se reentrena como encoder de recuperación densa. La extracción del embedding se realiza mediante *last-token pooling* sobre el último estado oculto (con gestión de padding izquierdo/derecho), seguido de normalización L2, y se proyecta a una dimensión de 1536. Las consultas se formatean con una instrucción de tarea (`Instruct: <task>\nQuery: <query>`) seguida de la consulta; los documentos se codifican sin instrucción. La model card indica que se empleó un prompt canónico único para todos los datasets de evaluación: `task = 'Given a web search query, retrieve relevant passages that answer the query'`.

El entrenamiento se realizó sobre "una mezcla de datos a gran escala distinta" a la de retrievers convencionales, con énfasis en recuperación de código, recuperación cross-lingual chino-inglés y recuperación sobre datos estructurados (tablas y esquemas de bases de datos). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO o pérdidas contrastivas concretas. El modelo expone código personalizado (`custom_code`), por lo que requiere `trust_remote_code=True` al cargarlo.

## Capacidades

- Generación de embeddings de texto de 1536 dimensiones para búsqueda semántica y similitud de frases (pipeline `sentence-similarity`).
- Recuperación densa bilingüe (inglés y chino) para QA web.
- Recuperación cross-lingual chino-inglés: consulta y documento en idiomas distintos.
- Recuperación de código: búsqueda de código, autocompletado y QA sobre código en múltiples lenguajes.
- Recuperación sobre datos estructurados: tablas, informes financieros, esquemas y columnas de bases de datos.
- Recuperación con razonamiento intensivo (orientada al benchmark BRIGHT).
- Recuperación por dominio: finanzas, salud, derecho, noticias y wiki.
- Soporte de instrucciones de tarea específicas por consulta (formato `Instruct: ... Query: ...`).
- Ventana de contexto de hasta 32.768 tokens para documentos largos.
- No dispone de capacidades generativas de chat, tool calling ni agentes: es un modelo de embeddings.

## Casos de uso

- **RAG en producción con presupuesto de latencia ajustado**: el modelo sirve como retriever en pipelines RAG online; con 1,5B parámetros y embeddings de 1536 dimensiones ofrece un coste de despliegue muy inferior a retrievers de 7B, adecuado para entornos donde la latencia y el coste por consulta son críticos.
- **Búsqueda semántica bilingüe chino-inglés**: en bases de conocimiento con documentación en ambos idiomas, permite que una consulta en chino recupere documentos en inglés (y viceversa) gracias a su entrenamiento cross-lingual explícito.
- **Búsqueda de código en repositorios internos**: indexación de código en múltiples lenguajes para búsqueda semántica, autocompletado contextual y QA sobre fragmentos de código, usando la ventana de 32.768 tokens para ficheros o contextos largos.
- **Recuperación sobre informes financieros y tablas**: consultas sobre contenido tabular y esquemas de bases de datos, útil en asistentes de análisis financiero o herramientas de exploración de datos donde el documento objetivo no es texto plano.
- **Atención al cliente y soporte técnico con base documental**: recuperación de pasajes relevantes en dominios regulados (salud, derecho, noticias) para alimentar a un LLM generador en un sistema RAG multi-turno.
- **Recuperación con razonamiento intensivo (BRIGHT)**: escenarios donde la consulta requiere razonamiento previo para formular la intención de búsqueda; el modelo está entrenado para destilar esa intención en el embedding.
- **Indexación de documentación técnica larga**: con hasta 32.768 tokens de entrada, permite codificar documentos extensos sin troceado agresivo, reduciendo la pérdida de contexto en la recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el benchmark BRIGHT (recuperación con razonamiento intensivo) como referencia de evaluación, pero no incluye cifras numéricas en los datos proporcionados.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~3,1 GB en FP16/BF16 (pesos de 1,54B parámetros); ~1,6 GB en cuantización de 8 bits y ~0,9 GB en 4 bits (estimación teórica; no hay cuantizaciones oficiales publicadas).
- **GPU recomendadas**: cualquier GPU consumer con ≥4 GB de VRAM en FP16 (RTX 3060, RTX 4060, RTX 4090); para serving de alto throughput, A100 o H100.
- **Cabe en GPU consumer**: sí, en RTX 3060/4060/4090 y GPUs integradas con suficiente memoria en cuantización de 4-8 bits.
- **Opciones de despliegue**: `sentence-transformers` (con `trust_remote_code=True`), `transformers` (con `trust_remote_code=True`), y servidores de embeddings compatibles con modelos Hugging Face (por ejemplo, TEI de Hugging Face). No hay conversiones GGUF/Ollama publicadas por el autor.
- **Latencia y throughput**: no disponibles en la información proporcionada. El autor señala que el tamaño de 1,5B reduce el coste de despliegue frente a retrievers de 7B.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la información proporcionada. Como referencia estructural, el modelo compite en la categoría de retrievers densos de escala 1,5B-7B (por ejemplo, retrievers basados en Qwen2.5 o en modelos de embeddings tipo BGE/E5), pero no hay cifras de rendimiento publicadas en esta ficha para establecer una comparación cuantitativa. Los datos disponibles solo permiten comparar parámetros, contexto y licencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| inf-retriever-v1-1.5b-pro | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face (infly) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Riesgo de alucinación**: como modelo de embeddings no genera texto, pero una recuperación errónea puede propagar información irrelevante al LLM generador del sistema RAG.
- **Sesgos**: no se documentan sesgos específicos; al estar entrenado sobre datos web bilingües (inglés/chino), puede heredar sesgos de esas fuentes.
- **Idiomas**: el soporte oficial es inglés y chino; el autor indica eficacia en otros idiomas, pero sin evaluación publicada.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- **Código personalizado**: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor al cargar el modelo; conviene auditar el código antes de desplegarlo en producción.
- **Dependencia de versión**: la model card fija `transformers==4.51.0`; versiones distintas pueden requerir ajustes.
- **Formato de consulta**: el rendimiento depende de aplicar correctamente el formato `Instruct: ... Query: ...` en consultas y no en documentos; un formateo incorrecto degrada la recuperación.
- **Sin benchmarks publicados**: no hay cifras verificables de rendimiento en la información disponible, por lo que la evaluación en el dominio objetivo es responsabilidad del usuario.
- **Pooling específico**: el uso con `transformers` exige implementar correctamente el *last-token pooling* con gestión de padding; un pooling incorrecto (por ejemplo, mean pooling) altera los embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/infly/inf-retriever-v1-1.5b-pro
- Benchmark BRIGHT: https://brightbenchmark.github.io/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
