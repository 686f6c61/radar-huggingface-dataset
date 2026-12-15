# BTX24/BTX24-Bilge-Embedding-1B-INT2-G128

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G128 es una version cuantizada a 2 bits de pesos del modelo de embeddings en turco BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. La cuantizacion, producida por BTX24, reduce los pesos a codigos de 2 bits con escalas compartidas por grupos de 128 valores (G128), pasando de 2418,64 MiB en BF16 a 321,36 MiB, una reduccion del 86,71 %. El modelo transforma texto en turco en vectores de 2048 dimensiones normalizados en L2, orientados a tareas de recuperacion de informacion y similitud semantica.

El modelo se distribuye como un repositorio de codigo personalizado (`custom_code`) con un modulo `bilge_lowbit` que descomprime las matrices lineales a punto flotante en tiempo de ejecucion y solo materializa las filas de la tabla de embeddings que se usan. El autor lo etiqueta explicitamente como version experimental: en una prueba de recuperacion con cuatro consultas, el documento correcto quedo primero en 2 de 4 casos, frente a 4 de 4 del modelo BF16 original. La licencia es `bilge-community-1.0`, especifica de la comunidad Bilge, con condiciones de atribucion y uso detalladas en el repositorio.

Su relevancia radica en el compromiso extremo entre huella de memoria y calidad: permite desplegar un encoder de 1B parametros en entornos con menos de 1 GB de pesos en disco, a costa de una degradacion medible en nDCG@10 (27,71 puntos por debajo del BF16 en TQuAD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (encoder de embeddings, base BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | 1B (aproximado, segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (evaluado con limite de 512 tokens en TQuAD) |
| Tipos de cuantizacion | INT2 con escalas FP16 por grupo de 128 (G128); existen variantes G32, G64 y G256 del mismo autor |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | Safetensors con codigo personalizado (`custom_code`, modulo `bilge_lowbit`); 321,36 MiB en disco |
| Dimension del embedding | 2048, normalizado en L2 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es Bilge-embedding-1B, un encoder de la familia Llama entrenado por TUBITAK BILGEM para generar representaciones densas de texto en turco. La cuantizacion de BTX24 aplica codigos de 2 bits a las matrices de las capas lineales y a la tabla de embeddings de tokens: cada peso elige uno de cuatro niveles (-3, -1, +1, +3) y la escala de grupo se determina mediante cuatro actualizaciones de minimos cuadrados. Con G128, cada grupo de 128 valores consecutivos de una fila comparte una unica escala FP16; una fila de 2048 columnas contiene 16 escalas. En un grupo completo, los codigos ocupan 32 bytes y la escala 2 bytes.

Los tensores restantes (no lineales ni embeddings) se conservan en la precision original. En inferencia, el runtime de PyTorch descomprime cada matriz lineal a punto flotante bajo demanda y, en la tabla de embeddings, solo abre las filas consultadas, lo que explica que el consumo de memoria en ejecucion sea mayor que el tamano en disco. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto en turco: vectores de 2048 dimensiones normalizados en L2, con roles diferenciados de consulta (`query`) y documento (`document`).
- Recuperacion de informacion y busqueda semantica: ranking de documentos por similitud coseno.
- Similitud semantica entre textos y agrupacion (clustering) de documentos turcos.
- Soporte de tareas de pregunta-respuesta extractiva y recuperacion sobre corpus (evaluado en TQuAD).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Busqueda semantica en corpus turcos de baja huella: indexar documentos en un servidor con poca memoria usando los 321,36 MiB de pesos y calcular similitud coseno entre la consulta y los documentos. Adecuado cuando el presupuesto de almacenamiento o VRAM es critico y se tolera cierta perdida de precision en el ranking.
- Sistemas de preguntas frecuentes para atencion al cliente en turco: codificar las consultas de los usuarios con el rol `query` y las respuestas candidatas con el rol `document`, seleccionando la respuesta mas similar. La prueba del autor con consultas de logistica y soporte muestra el comportamiento esperado, aunque con errores documentados en 2 de 4 casos.
- Clasificacion y deduplicacion de documentos turcos: agrupar noticias, tickets o registros por similitud de embeddings para reducir costes de procesamiento posterior.
- Recuperacion aumentada (RAG) en entornos con recursos limitados: usar el modelo como retriever en un pipeline RAG en turco cuando el despliegue debe caber en una GPU consumer o incluso en CPU, aceptando la caida de nDCG@10 frente al BF16.
- Filtrado previo en pipelines de datos: puntuar pares de textos turcos por similitud para descartar duplicados o detectar contenido relacionado antes de un modelo de mayor tamano.
- Prototipado e investigacion sobre cuantizacion extrema: el repositorio incluye resultados comparativos de G32, G64, G128 y G256, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion a 2 bits en encoders de embeddings.
- Evaluacion comparativa de motores de recuperacion: servir como baseline ligero en pruebas de ranking sobre TQuAD u otros conjuntos turcos.

## Benchmarks y rendimiento

Evaluacion en TQuAD: 892 consultas sobre 275 documentos, limite de 512 tokens, medido en Tesla T4. Metricas en escala 0-100.

| Modelo | Pesos (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (fuente) | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | no disponible | no disponible |
| INT2-G128 (este modelo) | 321,36 | no disponible en la tabla | -27,7094 | 80,7175 | no disponible | no disponible |

Prueba de recuperacion con cuatro consultas y cinco documentos:

| Version | Pesos (MiB) | Documento correcto en primer lugar | Mismo primer documento que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

Datos adicionales de la model card: el documento relevante quedo en primera posicion en 344 consultas; Recall@10 fue 85,2018 en G64 frente a 80,7175 en G128; la puntuacion nDCG@10 en TQuAD queda 27,7094 puntos por debajo del BF16.

## Requisitos de hardware

- Peso en disco: 321,36 MiB en safetensors.
- VRAM en inferencia: no disponible de forma explicita; al descomprimir matrices lineales a punto flotante bajo demanda, el consumo en ejecucion supera el tamano en disco y puede acercarse al de un modelo de 1B en FP16 segun el lote y la secuencia. Conviene presupuestar varios GB.
- GPU recomendadas: el autor evaluo en Tesla T4; cualquier GPU con suficiente VRAM para el modelo descomprimido (por ejemplo T4, RTX 3090, RTX 4090, A100) es apta en principio.
- GPU consumer: previsiblemente cabe en GPU consumer con 8-16 GB de VRAM, aunque no hay mediciones publicadas.
- Opciones de despliegue: el codigo de ejemplo usa `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1` con el modulo `bilge_lowbit.TextEncoder`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TQuAD nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | 86,4782 | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B INT8 | 1B | no disponible | 86,3481 | bilge-community-1.0 | variante del mismo autor |
| Bilge-embedding-1B INT3-G32 | 1B | no disponible | 86,3459 | bilge-community-1.0 | variante del mismo autor |
| BTX24-Bilge-Embedding-1B-INT2-G128 | 1B | no disponible | 27,7094 puntos por debajo del BF16 | bilge-community-1.0 | Hugging Face (35 descargas) |

Frente a las alternativas de cuantizacion del mismo modelo base, INT8 e INT3-G32 conservan practicamente todo el rendimiento del BF16 (perdidas de 0,13 puntos de nDCG@10) con 1211,39 y 529,20 MiB respectivamente, mientras que INT2-G128 reduce el tamano a 321,36 MiB a cambio de una perdida de 27,71 puntos. No se dispone de comparacion con encoders turcos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental segun el propio autor: en la prueba de cuatro consultas, el documento correcto no quedo primero en 2 de 4 casos.
- Degradacion notable de calidad: nDCG@10 en TQuAD 27,7094 puntos por debajo del BF16 y Recall@10 de 80,7175 frente a 97,7578 del BF16.
- Sesgo de ranking observado: en las consultas de ejemplo, un documento sobre envios aparece como primer resultado incluso para consultas sobre contrasenas o devoluciones, lo que sugiere colapso parcial de la representacion con cuantizacion a 2 bits.
- Solo turco: no hay soporte declarado para otros idiomas.
- Requiere codigo personalizado (`custom_code` y el modulo `bilge_lowbit`), lo que complica la integracion con frameworks de inferencia estandar y con herramientas que no ejecuten codigo remoto.
- Consumo de memoria en ejecucion superior al tamano en disco por la descompresion bajo demanda a punto flotante.
- Licencia `bilge-community-1.0`: condiciones especificas de atribucion y uso recogidas en LICENSE, NOTICE y TRADEMARK.md; revisar antes de uso comercial.
- No es un modelo generativo: no sirve para chatbots, generacion de codigo ni razonamiento; solo para embeddings.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base usada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion (retrieval_results.json): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/retrieval_results.json
- Licencia del repositorio (LICENSE): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/NOTICE
- Marcas (TRADEMARK.md): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G128/blob/main/TRADEMARK.md
