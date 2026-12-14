# alphaedge-ai/multilingual-e5-large-instruct-cat-32768

## Resumen

`multilingual-e5-large-instruct-cat-32768` es un modelo de embeddings de frases (sentence-similarity) publicado por `alphaedge-ai`. Se trata de una version podada por vocabulario (trimming) del conocido `intfloat/multilingual-e5-large-instruct` de Microsoft, especializada para catalan. La poda reduce el vocabulario original de 250.037 tokens a 32.768, lo que elimina el 86,89% de las entradas del vocabulario y recorta el numero de parametros de 559.890.432 a 337.442.816, un 39,73% menos.

El modelo conserva la arquitectura del original (XLM-RoBERTa) y la funcionalidad de embeddings asimetricos query/documento del e5-instruct. Su proposito es ofrecer busqueda semantica y recuperacion de informacion (RAG) en catalan con una huella de memoria notablemente menor, manteniendo un rendimiento esperado similar al original en ese idioma.

Es relevante para despliegues en produccion de RAG en catalan donde el coste de memoria y el tamano del modelo importan: 0,7 GB de repositorio y 337 millones de parametros permiten ejecutarlo en infraestructura modesta o incluso en CPU, algo inviable con el original de 560 millones de parametros y vocabulario multilingue completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base del e5-large-instruct) |
| Parametros totales | 337.442.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el original e5-large-instruct admite 512 tokens; el sufijo 32768 hace referencia al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | catalan (ca); degradado para otros idiomas por la poda de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa heredado de `intfloat/multilingual-e5-large-instruct`, que a su vez se entrena con objetivos de embeddings de texto multilingues descritos en el informe tecnico Multilingual E5 (arXiv:2402.05672). La innovacion de esta version no esta en el entrenamiento sino en la poda: se seleccionan los 32.768 tokens del vocabulario mas relevantes para catalan mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se eliminan el resto de entradas junto con las filas correspondientes de la matriz de embeddings. El resultado es un modelo mas pequeno que conserva los pesos del original para los tokens retenidos.

El modelo mantiene la interfaz asimetrica del e5-instruct (`encode_query` / `encode_document`), pensada para recuperacion: las queries y los documentos se codifican con prefijos distintos para mejorar el ranking de similitud. No se documenta un reentrenamiento posterior a la poda ni ajuste fino adicional en la informacion disponible.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y ranking.
- Recuperacion asimetrica query/documento mediante `encode_query` y `encode_document`.
- Busqueda semantica y recuperacion aumentada por generacion (RAG) en catalan.
- Clustering y deduplicacion de textos en catalan.
- Clasificacion zero-shot por similitud con etiquetas.
- Soporte nativo en `sentence-transformers` y en Text Embeddings Inference (tag `text-embeddings-inference`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- RAG en catalan con presupuesto de memoria ajustado: indexar corpus catalanes y recuperar fragmentos relevantes para un LLM generativo; los 337 millones de parametros reducen el coste de indexacion frente al original.
- Busqueda semantica en portales publicos catalanes: consultas en lenguaje natural sobre documentacion administrativa, con embeddings de 0,7 GB desplegables en una sola GPU pequena o en CPU.
- Atencion al cliente en catalan: recuperar articulos de ayuda y FAQ relevantes para cada consulta antes de pasarlos a un modelo generativo.
- Deduplicacion de corpus: detectar documentos o fragmentos casi identicos en catalan mediante similitud coseno de embeddings.
- Clasificacion y etiquetado de textos: asignar categorias a documentos catalanes comparando embeddings con descripciones de categoria (zero-shot).
- Moderacion y filtrado: agrupar mensajes por tematica o detectar contenido duplicado en foros y comentarios en catalan.
- Sistemas de recomendacion de contenido: calcular similitud entre articulos o productos descritos en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia rendir de forma similar al original" en catalan, sin cifras de MMLU, MTEB ni recuperacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7-1,4 GB en fp16 (337 millones de parametros), alrededor de 1,4 GB en fp32.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), integracion en pipelines de RAG con FAISS, Qdrant o Milvus.
- Latencia y throughput: no disponibles; al ser un encoder de 337 millones de parametros, la inferencia por lote es rapida y el cuello de botella suele ser la indexacion del corpus.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-large-instruct-cat-32768 | 337.442.816 | 32.768 | catalan | MIT |
| intfloat/multilingual-e5-large-instruct (original) | 559.890.432 | 250.037 | multilingue | MIT |
| intfloat/multilingual-e5-large | 559.890.432 | 250.037 | multilingue | MIT |
| intfloat/multilingual-e5-base | 278.044.416 | 250.037 | multilingue | MIT |

Frente al original, esta version reduce un 39,73% los parametros y un 86,89% el vocabulario a cambio de perder cobertura en idiomas distintos del catalan. Frente al e5-base, ofrece el mismo orden de magnitud de parametros pero con vocabulario especializado en catalan en lugar de multilingue completo. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- La poda de vocabulario degrada el rendimiento en idiomas distintos del catalan; no debe usarse como modelo multilingue general.
- No es un modelo generativo: no responde preguntas ni produce texto, solo embeddings.
- Riesgo de sesgos heredados de los datos de entrenamiento del e5 original y del corpus de mineria (fineweb-2).
- El sufijo 32768 del nombre hace referencia al vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de 32.768 tokens.
- No se han publicado evaluaciones especificas de rendimiento para esta version podada; conviene validar la calidad de recuperacion en el dominio propio antes de produccion.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- Al ser un modelo con pocas descargas (21) y sin likes, carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-large-instruct-cat-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Informe tecnico Multilingual E5: https://arxiv.org/abs/2402.05672
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
