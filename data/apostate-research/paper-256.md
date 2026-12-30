# Apostate-Research/paper-256

## Resumen

Apostate Paper-256 es un adaptador de proyección de dimensiones para búsqueda de texto libre en títulos de papers, desarrollado por Apostate-Research. No es un modelo de lenguaje completo: toma las representaciones de 768 dimensiones que produce el encoder congelado google/embeddinggemma-2 y las proyecta a vectores de 256 coordinadas cuantizadas en int8, de modo que cada documento almacenado ocupa únicamente 256 bytes. El índice completo de 5.336 títulos ocupa 1.366.344 bytes, cabecera incluida.

El proyecto resuelve un problema muy concreto: recuperar títulos relacionados entre miles de entradas con Python estándar, sin GPU y sin dependencias pesadas, una vez descargado el encoder base (1,49 GB de pesos). La matriz aprendida (204.072 bytes) se obtiene entrenando sobre 4.788 pares de palabras clave y títulos de junio a noviembre de 2026, y se selecciona maximizando el MRR en int8 sobre 444 consultas de diciembre. Su relevancia radica en que demuestra que una proyección entrenada de 256 bytes por vector compite con los 768 dimensiones completos (3.072 bytes) en recuperación título-a-título.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto congelado (google/embeddinggemma-2) de 768 dimensiones más matriz de proyección aprendida a 256 dimensiones con cuantización por fila |
| Parametros totales | No disponible (el adaptador es una matriz de proyección de 204.072 bytes; los parámetros del encoder base no se detallan) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens por pasaje, prefijo de tarea incluido |
| Tipos de cuantizacion | int8 con escala por fila de matriz y por vector de salida; también existe variante float de la proyección |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tensor `vectors` de forma [líneas, 256], elementos int8 con signo) |

## Arquitectura y entrenamiento

El pipeline es de dos piezas: un encoder de texto congelado (google/embeddinggemma-2, revisión f9972ac22e696a105c482202646979e33e4b5a1e) que produce embeddings de 768 dimensiones, y una matriz de proyección lineal que reduce cada embedding a 256 dimensiones. La matriz se inicializa con las 256 direcciones principales parcialmente blanqueadas de los embeddings emparejados y se refina con cuatro actualizaciones de gradiente de lote completo optimizando una pérdida contrastiva simétrica. El proceso se ejecutó íntegramente en CPU, evaluando 11 configuraciones candidatas sobre 4.344 pares de palabras clave y títulos (junio a noviembre de 2026) y seleccionando la mejor según MRR en int8 sobre 444 consultas del 1 al 22 de diciembre; luego se reentrenó sobre 4.788 pares.

La cuantización es independiente por fila de la matriz y por vector de salida, almacenando las escalas de los pesos; como el scoring es por coseno, la escala de cada vector se cancela al normalizar. Para la recuperación establecida, se castean ambos lados a coma flotante, se normalizan las filas y se multiplican por producto escalar. El índice empaqueta los vectores int8 con cabecera, y la búsqueda verifica el hash de la fuente, de los pesos y del rol del documento antes de leer el índice.

## Capacidades

- Generación de embeddings de texto para recuperación (feature-extraction) a partir de títulos o pasajes de hasta 512 tokens, incluido el prefijo de tarea.
- Búsqueda por similitud coseno sobre vectores int8 de 256 bytes: recupera los vecinos más cercanos excluyendo el propio documento.
- Consulta por identificador de paper (búsqueda vecino-a-vecino título-a-título) y por frase libre (búsqueda consulta-a-título).
- Indexación de notas personales: carga un fichero UTF-8 con un pasaje por línea y genera un índice safetensors reutilizable.
- Exportación separada de embeddings de consulta (`--query`) y de documento, ambos con tensor de forma [líneas, 256].
- Ejecución completamente offline en CPU tras la descarga del encoder, sin necesidad de GPU.
- Soporte de verificación de integridad mediante `verify.py` y comprobación de hashes y roles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un sistema de recuperación, no un modelo generativo.

## Casos de uso

- Búsqueda de papers por identificador: dado el vector almacenado de un paper, el script `related.py` devuelve sus vecinos por coseno más cercanos excluyendo el propio documento; útil para explorar literatura relacionada en un corpus de 5.336 títulos sin infraestructura de servidor.
- Recuperación de títulos por frase libre: `related.py --find "dense retrieval"` localiza títulos que contienen la frase, y `paper.py search` permite consultas de texto nuevo contra el índice, adecuado como primera etapa de un buscador de bibliografía interna.
- Búsqueda sobre notas personales: indexando un fichero de apuntes con un pasaje por línea se obtiene un índice int8 consultable offline, con la ventaja de que todo el material permanece local y privado.
- Primera etapa en un pipeline de re-ranking: con 95 títulos en el top 5 y 113 en el top 10 sobre 246 preguntas, el índice sirve de filtro rápido que alimenta diez candidatos a un segundo pase más costoso.
- Despliegue en entornos con memoria limitada: cada vector ocupa 256 bytes y el índice completo 1,37 MB, por lo que cabe en sistemas embebidos o en memoria de un contenedor pequeño, con el encoder como único requisito de 1,49 GB.
- Prototipado de sistemas RAG limitados a título: al producir embeddings compatibles con consultas (documento y query por separado), puede integrarse en demos que necesiten recuperación semántica sin servidor de inferencia dedicado.
- Archivado a largo plazo de catálogos: la cuantización int8 con escalas reduce la huella a un factor de 12 respecto a la representación completa de 768 dimensiones (3.072 bytes) con pérdidas acotadas (57 primeros puestos frente a 63 del encoder completo).

## Benchmarks y rendimiento

Resultados sobre las 246 preguntas de autor de LitSearch (búsqueda sobre 57.423 títulos no vacíos, truncados a 192 caracteres). Dos preguntas sin objetivo buscable cuentan como fallos.

| Metodo | Bytes | First | Top 5 | Top 10 | MRR |
|---|---:|---:|---:|---:|---:|
| Full 768 | 3072 | 63 | 113 | 126 | 0.3516 |
| Paper-128 | 512 | 32 | 72 | 87 | 0.2104 |
| First 256 | 256 | 53 | 100 | 115 | 0.3086 |
| Centered 256 | 256 | 51 | 91 | 112 | 0.2850 |
| Paper-256 float | 1024 | 56 | 94 | 113 | 0.3032 |
| Paper-256 int8 | 256 | 57 | 95 | 113 | 0.3052 |

En el subconjunto de 194 preguntas con fuente buscable y sin ninguna frase de tres palabras compartida con los títulos objetivo, Paper-256 colocó 36 en primer lugar, Paper-128 colocó 19 y el encoder completo 37. La cuantización de la matriz y de los vectores ganó un primer puesto y no perdió ninguno en las 246 preguntas. El criterio preregistrado (más primeros puestos que Paper-128 y Centered 256, con al menos tantos top-10 como ambos) se cumplió: 57 primeros puestos, 113 en top 10.

## Requisitos de hardware

- VRAM: el adaptador no requiere GPU; los pesos del encoder base ocupan 1,49 GB en disco y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica para el adaptador; el encoder puede ejecutarse en CPU o en cualquier GPU con capacidad suficiente para 1,49 GB de pesos, dato no especificado.
- Cabe en GPU de consumo: sí, el adaptador es una matriz de 204.072 bytes; el requisito de memoria lo marca el encoder base.
- Opciones de despliegue: scripts Python 3.11+ (verificación) y Python 3.12 (entorno nuevo), con `huggingface_hub` 2.8.0 para descarga; también ZIP autoejecutable desde las releases de GitHub. Se mencionan vLLM, llama.cpp, Ollama o TGI solo como no disponibles en la documentación.
- Latencia y throughput: no disponibles; la model card indica que el proceso de indexación y búsqueda funciona offline en CPU, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Dimensiones / bytes por vector | First | Top 10 | MRR | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Apostate Paper-256 | 256 / 256 B | 57 | 113 | 0.3052 | AGPL-3.0 | Hugging Face y repo GitHub |
| Full 768 (encoder base) | 768 / 3.072 B | 63 | 126 | 0.3516 | Según google/embeddinggemma-2 (no disponible) | Hugging Face |
| Paper-128 | 128 / 512 B | 32 | 87 | 0.2104 | No disponible | Proyecto Apostate |
| First 256 | 256 / 256 B | 53 | 115 | 0.3086 | No disponible | Línea base de truncado |
| Centered 256 | 256 / 256 B | 51 | 112 | 0.2850 | No disponible | Línea base centrada |

Alternativas externas de recuperación de la misma categoría: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: solo produce embeddings; no responde preguntas ni redacta texto, por lo que no puede sustituir a un LLM.
- El corpus indexado es de 5.336 títulos; la calidad de recuperación en otros dominios o con textos largos no está medida.
- La evaluación es título-a-título con títulos truncados a 192 caracteres y no equivale a la evaluación completa de LitSearch sobre documentos completos.
- En el subconjunto de 194 preguntas sin solapamiento léxico, Paper-256 queda un primer puesto por debajo del encoder completo (36 frente a 37) y con dos top-10 menos (113 frente a 115).
- Los pasajes deben cabe en 512 tokens con el prefijo de tarea; los textos más largos requieren partición manual.
- Los idiomas soportados no están documentados.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su distribución en red; debe revisarse antes de uso comercial propietario.
- Riesgo de degradación si se cambia el texto fuente respecto a las hashes indexadas: la búsqueda comprueba fuente, pesos y rol, y exige índice nuevo al cambiar el texto.
- Los ficheros de embeddings exportados contienen int8 con signo sin normalizar; usar directamente el producto escalar sin castizar ni normalizar da puntuaciones incorrectas.
- La privacidad de las embeddings debe gestionarse junto con el texto fuente, ya que pueden filtrar contenido del corpus.
- No se publican sesgos, tasas de alucinación (no aplica a un retriever) ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/paper-256
- Encoder base: https://huggingface.co/google/embeddinggemma-2/tree/f9972ac22e696a105c482202646979e33e4b5a1e
- ZIP autoejecutable: https://github.com/amiriteorg/apostate/releases/download/v0.65.0/paper-256.zip
- Protocolo preregistrado: https://github.com/amiriteorg/apostate/blob/ba21dd1696794a985eeb55b27ff7499c52a6bcd1/research/paper256/PROTOCOL.md
- Inspección de resultados: https://apostate.sh/research/paper256/
- Paper de LitSearch: https://aclanthology.org/2024.emnlp-main.840/
- Conjunto LitSearch: https://huggingface.co/datasets/princeton-nlp/LitSearch/tree/9573fb284a1026c998df47024b888a163f0f0e25
