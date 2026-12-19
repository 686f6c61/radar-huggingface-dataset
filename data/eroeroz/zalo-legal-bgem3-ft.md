# EroEroz/zalo-legal-bgem3-ft

## Resumen

`zalo-legal-bgem3-ft` es un modelo de embeddings de frases (sentence-transformers) obtenido por ajuste fino de `BAAI/bge-m3` sobre el conjunto de entrenamiento de la tarea Zalo AI 2021 Legal Text Retrieval, orientado a recuperación de información legal en vietnamita. Lo publica el usuario EroEroz como modelo de control (RQ2) de un proyecto capstone (FA26AI48), compartiendo backbone con `AITeamVN/Vietnamese_Embedding`.

El modelo conserva la arquitectura de `bge-m3` (~568 millones de parámetros, embeddings densos de 1024 dimensiones) y se distribuye en tres carpetas, una por semilla (`s42/`, `s43/`, `s44/`), con pesos en FP16. Su relevancia es acotada: es un artefacto de investigación reproducible que documenta un protocolo de ajuste fino con negativos duros y evalúa nDCG@10 frente al modelo base, aunque sus resultados quedan por debajo de `AITeamVN/Vietnamese_Embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone de `BAAI/bge-m3`), cabeza densa de embeddings |
| Parametros totales | ~568 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima configurada en el ajuste fino) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), estructura de sentence-transformers |
| Dimension de embedding | 1024 |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 3,4 GB |
| Modelo base | BAAI/bge-m3 (revision 5617a9f61b028005a4858fdac845db406aefb181) |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-m3` y utiliza únicamente la cabeza densa (dense head only), descartando las salidas multi-vector y sparse del modelo original. El ajuste fino se realizó sobre la partición de entrenamiento del dataset Zalo Legal (copia de GreenNode, revisión 12d76d4d), con un corpus de 61.425 artículos y 2.153 preguntas de entrenamiento, 240 de desarrollo y 788 de test, con separación por artículos (article-disjoint).

La función de pérdida es `CachedMultipleNegativesRankingLoss` sobre tuplas (pregunta, artículo correcto, 4 negativos duros). Los negativos duros se generaron combinando BM25 y el top-50 del modelo base, con un margen de 0,95 veces el coseno del artículo correcto y excluyendo copias de texto idéntico al artículo correcto. Se usó learning rate 2e-5 (rejilla {1e-5, 2e-5}), batch global de 64, warmup del 10 %, longitud máxima de 512 tokens, precisión FP16 y parada temprana sobre nDCG@10 de desarrollo (paciencia 1, máximo 5 épocas). La época elegida fue la 1 para s42 y la 2 para s43 y s44. No se menciona uso de RLHF, DPO ni datos adicionales fuera de este conjunto.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para similitud semántica entre frases.
- Recuperación de artículos legales vietnamitas a partir de preguntas en lenguaje natural (retrieval denso).
- Búsqueda semántica sobre corpus legales de hasta 61.425 artículos.
- Similitud de frases (pipeline `sentence-similarity`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingüe limitada al vietnamita según la model card, aunque el backbone `bge-m3` es multilingüe por origen.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Búsqueda semántica en portales legales vietnamitas: indexar los 61.425 artículos del corpus y recuperar los más relevantes ante una consulta de un ciudadano o abogado, usando la similitud coseno de los embeddings de 1024 dimensiones.
- Asistencia a la recuperación aumentada (RAG) sobre normativa: generar embeddings de fragmentos legales para que un LLM posterior responda con citas verificables, aprovechando que el modelo fue ajustado específicamente con pares pregunta-artículo.
- Sistemas de preguntas frecuentes legales: emparejar preguntas de usuarios con respuestas o artículos preexistentes mediante similitud semántica, sin necesidad de un modelo generativo.
- Detección de duplicados y clustering de documentos legales: agrupar artículos o consultas con contenido semánticamente equivalente para depurar bases documentales.
- Evaluación comparativa de modelos de embeddings: servir como modelo de control reproducible (tres semillas) en experimentos de retrieval legal, dado que el protocolo y los resultados están documentados.
- Filtrado previo en pipelines de compliance: reducir el conjunto de artículos candidatos antes de un análisis más costoso, usando el modelo como primera etapa de recuperación.
- Prototipado académico: base para trabajos que necesiten un embedding legal vietnamita con licencia MIT y trazabilidad completa del ajuste fino.

## Benchmarks y rendimiento

Resultados de nDCG@10 en recuperación densa, según la model card:

| Modelo | dev (240) | test (788) |
|---|---|---|
| zalo-legal-bgem3-ft s42 | 0,7387 | 0,7686 |
| zalo-legal-bgem3-ft s43 | 0,7379 | 0,7491 |
| zalo-legal-bgem3-ft s44 | 0,7401 | 0,7741 |
| BAAI/bge-m3 (base) | 0,6569 | 0,7122 |
| AITeamVN/Vietnamese_Embedding (base) | 0,7828 | 0,8320 |

El ajuste fino mejora al modelo base `bge-m3` entre 0,03 y 0,06 puntos de nDCG@10, pero queda por debajo de `AITeamVN/Vietnamese_Embedding` en ambas particiones, pese a compartir backbone.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1-1,2 GB para los pesos (~568 M de parámetros), más el overhead de activaciones y del tokenizador; en la práctica, entre 2 y 4 GB según el tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes, aunque el modelo no aprovecha GPUs de gran capacidad.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: `sentence-transformers` (librería nativa), `huggingface_hub` con `snapshot_download` filtrando por carpeta (`s42/*`), y servidores de embeddings compatibles con endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zalo-legal-bgem3-ft | ~568 M | 512 | 0,7686 (s42) / 0,7741 (s44) | MIT | Hugging Face |
| BAAI/bge-m3 | ~568 M | 8192 (según modelo original) | 0,7122 | MIT | Hugging Face |
| AITeamVN/Vietnamese_Embedding | no disponible | no disponible | 0,8320 | no disponible | Hugging Face |

El modelo ajustado supera al base `bge-m3` en la tarea legal vietnamita, pero `AITeamVN/Vietnamese_Embedding` obtiene mejores resultados con el mismo backbone.

## Limitaciones y advertencias

- Rendimiento inferior a `AITeamVN/Vietnamese_Embedding` en dev y test, por lo que no es la mejor opción para producción si ese modelo está disponible.
- Longitud de contexto limitada a 512 tokens, insuficiente para artículos legales extensos si no se fragmentan.
- Entrenado exclusivamente con datos legales vietnamitas de Zalo AI 2021; el rendimiento fuera de ese dominio o idioma no está documentado.
- Riesgo de alucinación no aplica directamente (no es generativo), pero sí de recuperar artículos incorrectos o desactualizados si el corpus cambia.
- El modelo se publica como artefacto de investigación (modelo de control RQ2 de un capstone); no hay evidencia de validación en producción.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset Zalo Legal subyacente.
- El repositorio pesa 3,4 GB por incluir tres carpetas de semillas; conviene descargar solo una (`s42/*`, `s43/*` o `s44/*`).
- No se especifican prefijos de consulta; la model card indica explícitamente "no prefixes".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EroEroz/zalo-legal-bgem3-ft
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Modelo comparable: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Código y protocolo: rama `huy/zalo-rq2-embedding`, carpeta `artifacts/zalo-legal/rq2/` en el repositorio del equipo (no se proporciona URL directa).
