# BTX24/BTX24-Bilge-Embedding-1B-INT3-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT3-G32 es una cuantización de pesos a 3 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y cuantizado por el usuario BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones, normalizados en L2, y está pensado para tareas de recuperación de información, búsqueda semántica y similitud entre textos en ese idioma.

La innovación principal es la compresión agresiva del modelo: los pesos de las capas lineales y de la tabla de embeddings de tokens se almacenan con códigos de 3 bits (ocho niveles posibles: −7, −5, −3, −1, +1, +3, +5, +7) y una escala FP16 compartida por cada grupo de 32 valores consecutivos (esquema G32). Esto reduce el tamaño de los ficheros de pesos a 529,20 MiB, un 78,12 % menos que el modelo BF16 original de 2418,64 MiB, manteniendo el resto de tensores en su precisión de origen.

El modelo es relevante porque demuestra que una cuantización extrema (3 bits) puede preservar la calidad de recuperación en un modelo de embeddings especializado, con una similitud coseno media frente a BF16 de 0,888 en consultas y 0,906 en documentos, y una tasa de acierto del primer documento del 100 % en una prueba controlada de cuatro consultas. Su licencia es específica de la comunidad Bilge (bilge-community-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings derivado de Bilge-embedding-1B) |
| Parametros totales | 1B (aproximado, según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3 con escala de grupo G32 (3 bits por peso, 1 escala FP16 por cada 32 valores) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (licencia de la comunidad Bilge) |
| Formato de pesos | safetensors con código personalizado (bilge_lowbit, requiere `trust_remote_code` implícito en el flujo de carga) |
| Dimension de embedding | 2048 (vectores L2 normalizados) |
| Tamano de los pesos | 529,20 MiB (frente a 2418,64 MiB en BF16) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (revisión fe3d333f21dca7dc28d62bffc9d9a8660f2efd16) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es una cuantización del Bilge-embedding-1B de TÜBİTAK BİLGEM, un transformer encoder especializado en generar embeddings de texto en turco. La cuantización se aplica únicamente a los pesos de las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conservan en la precisión del modelo fuente. Cada peso cuantizado se representa mediante un código de 3 bits que selecciona uno de ocho niveles simétricos (−7, −5, −3, −1, +1, +3, +5, +7), y cada grupo de 32 valores consecutivos dentro de una fila de matriz comparte una única escala FP16. El convertidor determina la escala de grupo mediante cuatro iteraciones de mínimos cuadrados. En una fila de 2048 columnas se generan 64 escalas; un grupo completo ocupa 12 bytes de códigos más 2 bytes de escala.

En tiempo de inferencia, el runtime de PyTorch (implementado en el módulo `bilge_lowbit`) descomprime cada matriz lineal a punto flotante cuando se necesita y, en la tabla de embeddings, solo expande las filas efectivamente utilizadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; la model card no detalla el proceso de entrenamiento del modelo original.

## Capacidades

- Generación de embeddings de texto en turco: convierte frases y documentos en vectores de 2048 dimensiones, normalizados en L2, aptos para similitud coseno.
- Codificación diferenciada por tarea: el método `encode` acepta el parámetro `task` con valores `query` y `document`, lo que permite optimizar la representación según el rol del texto en un sistema de recuperación.
- Búsqueda semántica y recuperación de información: diseñado para ranking de documentos frente a consultas, con resultados correctos en las pruebas controladas incluidas en la model card.
- Similitud entre textos: útil para deduplicación, clustering y detección de paráfrasis en corpus turcos.
- No soporta tool calling ni function calling: es un modelo de extracción de características, no un modelo generativo conversacional.
- No soporta agentes ni razonamiento multi-paso: su salida es un vector, no texto.
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente para turco (`tr`); no se declara soporte para otros idiomas.
- Sin modo de razonamiento ni etiquetas think: no aplica a un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en atención al cliente: el modelo puede indexar una base de conocimiento de FAQ y artículos de ayuda en turco, y recuperar el documento más relevante para consultas como "Kargom nerede?" o "Hesabıma giremiyorum". La prueba de la model card muestra que acierta el primer documento en las cuatro consultas de ejemplo, con puntuaciones coseno entre 0,46 y 0,61.
- Motor de recuperación para RAG (generación aumentada por recuperación): al ser un modelo de embeddings compacto (529 MiB), puede desplegarse junto a un LLM generativo en turco para recuperar pasajes relevantes antes de la generación, reduciendo el coste de almacenamiento y memoria frente al modelo BF16.
- Deduplicación y clustering de documentos turcos: los vectores normalizados permiten agrupar noticias, tickets de soporte o registros de CRM por similitud semántica, con un coste de almacenamiento un 78 % menor que la versión BF16.
- Clasificación de textos por similitud: comparar la representación de un texto con prototipos de cada categoría para asignar etiquetas en pipelines de moderación o enrutamiento de tickets.
- Búsqueda en bases de datos vectoriales con recursos limitados: el tamaño reducido permite alojar el modelo en entornos con poca VRAM o incluso en CPU, manteniendo la calidad de recuperación medida en la prueba controlada.
- Evaluación de similitud entre pares de frases: útil para sistemas de detección de paráfrasis, control de calidad de traducciones o verificación de respuestas en turco.

## Benchmarks y rendimiento

La model card incluye una prueba controlada de recuperación en turco con cuatro consultas y cinco documentos, codificados con las tareas `query` y `document`. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ni mediciones completas en TQuAD o SciFact-TR.

| Version | Pesos (MiB) | Primer documento correcto | Mismo primer documento que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT3-G32 | 529,20 | 4/4 | 4/4 | 0,888106 | 0,906346 | 1,000000 |
| INT3-G64 | 491,41 | 4/4 | 4/4 | 0,854774 | 0,873022 | no disponible |
| INT3-G128 | 472,51 | 4/4 | 4/4 | 0,823244 | 0,836916 | 1,000000 |
| INT3-G256 | 463,06 | 4/4 | 4/4 | 0,773747 | 0,787376 | 1,000000 |

La columna "coseno" mide la similitud media entre los vectores de la versión cuantizada y los de BF16 para el mismo texto. G32 es la variante con mayor fidelidad vectorial entre las probadas, a costa de un tamaño ligeramente superior al de G64, G128 y G256.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1B parámetros con pesos de 3 bits (529 MiB en disco), la inferencia requiere aproximadamente 1-2 GB de VRAM en función de la expansión temporal de matrices a punto flotante y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo es lo suficientemente pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo con 4 GB o más de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el modelo requiere el runtime personalizado `bilge_lowbit` incluido en el repositorio, junto con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de cuantización es propietario y no está integrado en esas herramientas.
- Latencia y throughput: no disponible. La model card no proporciona mediciones de latencia ni de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Tamano de pesos |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT3-G32 | 1B (aprox.) | no disponible | turco | bilge-community-1.0 | safetensors + runtime personalizado | 529,20 MiB |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B (aprox.) | no disponible | turco | bilge-community-1.0 | safetensors | 2418,64 MiB |
| BTX24-Bilge-Embedding-1B-INT3-G64 | 1B (aprox.) | no disponible | turco | bilge-community-1.0 | safetensors + runtime personalizado | 491,41 MiB |
| BTX24-Bilge-Embedding-1B-INT3-G256 | 1B (aprox.) | no disponible | turco | bilge-community-1.0 | safetensors + runtime personalizado | 463,06 MiB |

No se dispone de información sobre otros modelos de embeddings en turco comparables (por ejemplo, variantes de E5, BGE o multilingual-e5) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un modelo entrenado principalmente con corpus turcos, puede reflejar sesgos presentes en esos datos.
- Riesgo de alucinación: no aplica directamente, ya que el modelo no genera texto, pero la recuperación puede devolver documentos semánticamente cercanos que no respondan a la consulta, especialmente con cuantizaciones más agresivas (G128, G256).
- Limitaciones de contexto: no se especifica la longitud máxima de contexto; el modelo está diseñado para codificar textos individuales, no para conversaciones multi-turno.
- Limitaciones de idioma: el modelo está etiquetado únicamente para turco; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Restricciones de licencia: la licencia bilge-community-1.0 es específica de la comunidad Bilge y puede imponer condiciones para uso comercial. Es necesario revisar el archivo LICENSE, NOTICE y TRADEMARK.md del repositorio antes de utilizarlo en producción.
- Dependencia de código personalizado: el modelo requiere el módulo `bilge_lowbit` y versiones concretas de dependencias (`transformers==4.57.1`, `huggingface_hub<1`), lo que puede complicar su integración en pipelines existentes.
- Validación limitada: la evaluación publicada se basa en solo cuatro consultas y cinco documentos; no hay mediciones completas en TQuAD ni SciFact-TR, por lo que la calidad en producción debe validarse con un conjunto de datos propio.
- Fecha de creación futura: el repositorio figura creado el 2026-12-11, lo que puede indicar metadatos inconsistentes o un artefacto de publicación; conviene verificar la integridad del repositorio antes de confiar en él.
- Sin soporte de herramientas estándar: al no integrarse en vLLM, llama.cpp u Ollama, el despliegue requiere el runtime propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación (JSON): https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32/blob/main/retrieval_results.json
- Licencia del repositorio: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32/blob/main/LICENSE
- Aviso legal: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32/blob/main/NOTICE
- Marcas registradas: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT3-G32/blob/main/TRADEMARK.md
