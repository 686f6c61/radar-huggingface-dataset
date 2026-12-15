# BTX24/BTX24-Bilge-Embedding-1B-INT3-G256

## Resumen
BTX24-Bilge-Embedding-1B-INT3-G256 es una versión cuantizada a 3 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y cuantizado por el usuario BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones normalizados en L2, orientados a tareas de recuperación de información y búsqueda semántica. La cuantización INT3 con grupos de 256 pesos (G256) reduce el tamaño de los archivos de pesos a 463,06 MiB, lo que supone un 80,85% menos que la versión BF16 original (2418,64 MiB).

La relevancia de esta versión radica en que permite desplegar un modelo de embeddings de 1000 millones de parámetros en entornos con recursos muy limitados, manteniendo un rendimiento de recuperación competitivo: en el conjunto TQuAD, la nDCG@10 cae solo 1,8463 puntos respecto a BF16, y el primer documento recuperado coincide con el de BF16 en las cuatro consultas de la prueba manual. Es una opción práctica para sistemas de búsqueda en turco en producción con presupuesto de memoria reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings, según tags) |
| Parametros totales | 1000 millones (1B, según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con límite de 512 tokens en TQuAD) |
| Tipos de cuantizacion | INT3 con grupos de 256 pesos (G256), escalas FP16; pesos lineales y tabla de embeddings cuantizados, resto de tensores en precisión original |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (repo de 0,5 GB; pesos de 463,06 MiB) |

## Arquitectura y entrenamiento
El modelo base Bilge-embedding-1B es un transformer de 1000 millones de parámetros orientado a la generación de embeddings de texto en turco, con vectores de salida de 2048 dimensiones normalizados en L2. La cuantización aplicada por BTX24 es una cuantización de pesos a 3 bits por grupo: cada peso se codifica en uno de ocho niveles simétricos (−7, −5, −3, −1, +1, +3, +5, +7) y cada grupo de 256 valores consecutivos de una fila comparte una única escala FP16, determinada mediante cuatro actualizaciones de mínimos cuadrados. En una fila de 2048 columnas hay 8 escalas; un grupo completo ocupa 96 bytes de códigos más 2 bytes de escala.

La cuantización se aplica a las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conserva en la precisión del modelo fuente. En tiempo de inferencia, el runtime de PyTorch dequantiza cada matriz lineal bajo demanda y, en la tabla de embeddings, solo las filas utilizadas. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades
- Generación de embeddings de texto en turco para tareas de recuperación y similitud semántica.
- Codificación diferenciada por rol: tareas `query` y `document` para búsqueda asimétrica.
- Vectores de 2048 dimensiones normalizados en L2, aptos para similitud coseno.
- Búsqueda semántica sobre corpus en turco (evaluado en TQuAD con 892 consultas y 275 documentos).
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco según la model card (idioma declarado: tr).
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso
- Búsqueda semántica en atención al cliente: el modelo codifica consultas de usuarios y documentos de soporte (por ejemplo, preguntas frecuentes) con roles `query` y `document`, permitiendo recuperar la respuesta más relevante por similitud coseno; la prueba manual muestra aciertos en consultas como estado de envíos o restablecimiento de contraseña.
- Motor de recuperación para RAG en turco: al ocupar solo 463 MiB de pesos, puede desplegarse junto a un LLM generativo en la misma máquina para indexar y recuperar fragmentos de documentación antes de la generación.
- Búsqueda interna en bases de conocimiento corporativas: indexación de manuales, políticas o tickets en turco con vectores de 2048 dimensiones y recuperación top-k mediante similitud coseno.
- Deduplicación y agrupación de documentos: comparar embeddings de documentos para detectar duplicados o agrupar contenido similar en pipelines de gestión documental.
- Clasificación y enrutado de tickets: usar la similitud entre el embedding de un ticket entrante y prototipos de categorías para asignar el departamento correspondiente.
- Sistemas de recomendación de contenido: calcular similitud entre descripciones de artículos o publicaciones en turco para sugerir elementos relacionados.
- Despliegue en entornos con memoria limitada: su tamaño reducido permite ejecutar el modelo en CPU o en GPU de gama baja, algo inviable con la versión BF16 de 2,4 GiB.

## Benchmarks y rendimiento

Evaluación en TQuAD (892 consultas, 275 documentos, límite de 512 tokens, Tesla T4; métricas en escala 0-100):

| Modelo | Ajuste (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | 82,5308 | 74,3274 |
| INT4-G128 | 623,67 | 86,2725 | -0,2057 | 97,9821 | 82, | (dato truncado) |
| INT3-G256 | 463,06 | 84,6319 | -1,8463 | No disponible | No disponible | No disponible |

Prueba manual de recuperación con 4 consultas y 5 documentos:

| Versión | Ajuste (MiB) | Primer documento correcto | Mismo primer documento que BF16 | Cosino de consulta | Cosino de documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | — |
| INT3-G32 | 529,20 | 4/4 | 4/4 | 0,888106 | 0,906346 | 1,000000 |
| INT3-G64 | 491,41 | 4/4 | 4/4 | 0,854774 | 0,873022 | — |
| INT3-G128 | 472,51 | 4/4 | 4/4 | 0,823244 | 0,836916 | 1,000000 |
| INT3-G256 | 463,06 | 4/4 | 4/4 | 0,773747 | 0,787376 | 1,000000 |

En el grupo INT3-G256, 635 de las consultas devolvieron el resultado relevante en primer lugar. La nDCG@10 bajó de 86,3459 (G32) a 84,6319 (G256), 1,8463 puntos por debajo del BF16 fuente.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 463,06 MiB en disco; el runtime dequantiza bajo demanda, por lo que el pico de memoria depende del tamaño de lote y de las capas activas. No se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: la evaluación se realizó en Tesla T4 con límite de 512 tokens; no se especifican otras GPU.
- Cabe en GPU de consumo: por tamaño de pesos (menos de 0,5 GB) es apto para GPU de gama baja y media, aunque no se detallan modelos concretos.
- Opciones de despliegue: el modelo requiere código personalizado (`custom_code`), concretamente el módulo `bilge_lowbit.TextEncoder` incluido en el repositorio, con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Ajuste (MiB) | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Bilge-embedding-1B BF16 | 2418,64 | 86,4782 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Bilge-embedding-1B INT8 | 1211,39 | 86,3481 | bilge-community-1.0 | No indicada en la información |
| Bilge-embedding-1B INT4-G128 | 623,67 | 86,2725 | bilge-community-1.0 | No indicada en la información |
| Bilge-embedding-1B INT3-G32 | 529,20 | 86,3459 | bilge-community-1.0 | No indicada en la información |
| BTX24-Bilge-Embedding-1B-INT3-G256 | 463,06 | 84,6319 | bilge-community-1.0 | Hugging Face (BTX24) |

La comparativa se limita a las variantes cuantizadas del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de embeddings en turco comparables.

## Limitaciones y advertencias
- La cuantización INT3-G256 reduce la nDCG@10 en 1,8463 puntos respecto a BF16 y la similitud coseno media con los vectores BF16 baja a 0,7737 (consulta) y 0,7874 (documento), la más baja de las variantes probadas.
- La evaluación se basa en un conjunto pequeño (4 consultas manuales y 892 consultas en TQuAD); el rendimiento en otros dominios o corpus más grandes no está verificado.
- El modelo está orientado exclusivamente al turco; no se garantiza rendimiento en otros idiomas.
- La licencia bilge-community-1.0 impone condiciones de uso y atribución específicas (archivos LICENSE, NOTICE y TRADEMARK.md en el repositorio); es necesario revisarlas antes de un uso comercial.
- Requiere código personalizado (`bilge_lowbit`) y versiones concretas de dependencias (`transformers==4.57.1`, `huggingface_hub<1`), lo que puede complicar la integración en pipelines estándar.
- Al ser un modelo de embeddings, no genera texto ni razona; cualquier uso generativo o de agentes queda fuera de su alcance.
- Riesgo de alucinación no aplica en sentido generativo, pero la recuperación puede devolver documentos incorrectos en consultas ambiguas; se recomienda validar con métricas propias.
- No se dispone de información sobre sesgos del modelo base ni sobre su composición de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G256
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación: ./retrieval_results.json (en el repositorio)
- Licencia del modelo: ./LICENSE (en el repositorio)
- Aviso legal: ./NOTICE (en el repositorio)
- Marcas: ./TRADEMARK.md (en el repositorio)
