# BTX24/BTX24-Bilge-Embedding-1B-INT3-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G32 es una versión cuantizada a 3 bits de Bilge-embedding-1B, un modelo de embeddings en turco desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por el usuario BTX24. Su función es transformar texto en turco en vectores densos de 2048 dimensiones, normalizados L2, para tareas de recuperación de información, búsqueda semántica y similitud entre documentos. La cuantización reduce el tamaño de los pesos de 2418,64 MiB (BF16) a 529,20 MiB, un 78,12 % menos, manteniendo una calidad de recuperación prácticamente idéntica en las pruebas publicadas.

El modelo emplea cuantización de pesos a 3 bits con escalas compartidas por grupos de 32 valores (G32), un esquema que asigna a cada peso uno de ocho niveles simétricos (−7, −5, −3, −1, +1, +3, +5, +7) y una escala FP16 por cada grupo de 32 elementos. La conversión se aplica a las capas lineales y a la tabla de embeddings de tokens, mientras que el resto de tensores se mantienen en su precisión original.

Es relevante porque demuestra que modelos de embeddings en lenguas de recursos medios como el turco pueden desplegarse en entornos con memoria muy limitada sin pérdida apreciable de calidad: en el benchmark TQuAD, la diferencia de nDCG@10 frente al modelo BF16 es de solo 0,1323 puntos, y el Recall@10 es el más alto entre las versiones cuantizadas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (feature-extraction, encoder de embeddings) |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (evaluado con límite de 512 tokens en TQuAD) |
| Tipos de cuantizacion | INT3 con escalas grupales G32 (32 valores por escala FP16); niveles −7, −5, −3, −1, +1, +3, +5, +7 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | Safetensors con código personalizado (bilge_lowbit.TextEncoder) |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer denso de aproximadamente 1000 millones de parámetros orientado a la generación de embeddings para turco, con vectores de salida de 2048 dimensiones normalizados L2. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta versión es el esquema de cuantización INT3-G32: cada matriz de pesos se divide en grupos de 32 valores consecutivos que comparten una única escala FP16, determinada mediante cuatro actualizaciones de mínimos cuadrados. En una fila de 2048 columnas hay 64 escalas; un grupo completo ocupa 12 bytes de códigos más 2 bytes de escala. Durante la inferencia, el runtime de PyTorch descomprime cada matriz lineal a punto flotante cuando es necesaria y, en la tabla de embeddings, solo descomprime las filas utilizadas. La cuantización se aplica a las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conserva en la precisión del modelo fuente (revisión fe3d333f21dca7dc28d62bffc9d9a8660f2efd16).

## Capacidades

- Generación de embeddings de texto en turco: convierte consultas y documentos en vectores de 2048 dimensiones normalizados L2.
- Recuperación de información y búsqueda semántica: soporta codificación diferenciada por tarea (`task="query"` y `task="document"`), lo que mejora la alineación entre consultas y documentos.
- Ranking de documentos por similitud coseno: apto para motores de búsqueda y sistemas de recomendación basados en similitud.
- Soporte multilingüe: únicamente turco.
- No es un modelo generativo: no produce texto, no tiene modo de razonamiento ni soporte de tool calling o agentes.
- Inferencia con descompresión bajo demanda: el runtime `bilge_lowbit.TextEncoder` descomprime las matrices lineales y las filas de embeddings necesarias en cada llamada.

## Casos de uso

- Búsqueda semántica en turco en entornos con poca memoria: el modelo ocupa 529,20 MiB en disco frente a 2418,64 MiB del BF16, lo que permite indexar y consultar corpus turcos en servidores modestos o instancias con GPU de gama baja sin renunciar a calidad (nDCG@10 de 86,35 frente a 86,48 del BF16 en TQuAD).
- Sistemas de preguntas frecuentes y atención al cliente: con codificación `query`/`document`, el modelo recupera respuestas relevantes en turco; en las pruebas publicadas, las cuatro consultas de ejemplo devolvieron el documento correcto en primera posición con MRR@5 de 1,000000.
- RAG (generación aumentada por recuperación) para asistentes en turco: actúa como recuperador denso para alimentar a un LLM generativo, reduciendo el coste de almacenamiento del índice vectorial gracias a la cuantización a 3 bits.
- Deduplicación y agrupación de documentos turcos: los embeddings normalizados permiten calcular similitud coseno entre textos para detectar duplicados o agrupar por temática en pipelines de procesamiento de datos.
- Moderación y clasificación de contenido en turco: los vectores de 2048 dimensiones pueden alimentar clasificadores ligeros (regresión logística, kNN) sobre categorías predefinidas.
- Recomendación de contenido editorial en turco: ordenar artículos, noticias o productos por similitud semántica respecto al historial o la consulta del usuario, con un coste de memoria reducido en el servicio de inferencia.

## Benchmarks y rendimiento

Evaluación en TQuAD (892 consultas, 275 documentos, límite de 512 tokens, Tesla T4). Métricas en escala 0–100:

| Modelo | Ağırlık (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | −0,1301 | 97,7578 | 82,6620 | 74,6637 |
| **INT3-G32** | **529,20** | **86,3459** | **−0,1323** | **98,2063** | No disponible | No disponible |

Prueba de recuperación con cuatro consultas y cinco documentos:

| Versión | Ağırlık (MiB) | Documento correcto en primera posición | Mismo primer documento que BF16 | Similitud coseno de consultas | Similitud coseno de documentos | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | No disponible |
| **INT3-G32** | **529,20** | **4/4** | **4/4** | **0,888106** | **0,906346** | **1,000000** |
| INT3-G64 | 491,41 | 4/4 | 4/4 | 0,854774 | 0,873022 | No disponible |
| INT3-G128 | 472,51 | 4/4 | 4/4 | 0,823244 | 0,836916 | 1,000000 |
| INT3-G256 | 463,06 | 4/4 | 4/4 | 0,773747 | 0,787376 | 1,000000 |

INT3-G32 obtiene el mayor Recall@10 entre las versiones cuantizadas evaluadas (98,2063) y un nDCG@10 de 86,3459, a 0,1323 puntos del BF16 y prácticamente idéntico al INT8 (86,3481).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 529,20 MiB en disco; en ejecución, el runtime descomprime las matrices lineales y las filas de embeddings usadas, por lo que el pico de memoria es superior pero no se ha publicado una cifra exacta.
- GPU recomendadas: el autor midió el benchmark en una Tesla T4; por el tamaño reducido del modelo, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no se han publicado mediciones específicas.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de los pesos (529,20 MiB).
- Opciones de despliegue: el modelo requiere código personalizado (`bilge_lowbit.TextEncoder` incluido en el repositorio) y `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT3-G32 | 1B | No disponible (evaluado a 512 tokens) | 86,3459 | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B (BF16) | 1B | No disponible | 86,4782 | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B INT8 | 1B | No disponible | 86,3481 | bilge-community-1.0 | Hugging Face (versión cuantizada) |

Las tres variantes pertenecen a la misma familia; no se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo (el modelo no produce texto), pero la recuperación puede fallar en consultas ambiguas o fuera del dominio turco.
- Limitaciones de idioma: solo soporta turco; su uso en otros idiomas no está validado.
- Limitaciones de contexto: la evaluación se realizó con un límite de 512 tokens; no se especifica la longitud máxima real del modelo.
- Restricciones de licencia: licencia bilge-community-1.0, con condiciones de uso y atribución detalladas en LICENSE, NOTICE y TRADEMARK.md del repositorio; es necesario revisarlas antes de un uso comercial.
- Caveats para producción: requiere código personalizado (`bilge_lowbit.TextEncoder`) y una versión concreta de `transformers` (4.57.1); la descompresión bajo demanda de matrices lineales puede introducir sobrecoste de latencia no cuantificado; las pruebas publicadas son de pequeño tamaño (4 consultas en la prueba de recuperación y 892 consultas en TQuAD), por lo que la generalización a otros corpus no está garantizada.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
