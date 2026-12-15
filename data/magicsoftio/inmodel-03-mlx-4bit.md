# magicsoftio/InModel-03-MLX-4bit

## Resumen

InModel-03-MLX-4bit es la compilación cuantizada a 4 bits en formato MLX de InModel-03, un modelo de 4.022 millones de parámetros (4B) desarrollado por Magicsoft Corporation y ajustado mediante LoRA SFT sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está diseñado específicamente para generación aumentada por recuperación (RAG) agéntica sobre documentación interna de empresa: el modelo decide qué buscar, lee los resultados, vuelve a buscar si hace falta y responde citando los fragmentos utilizados, o declara explícitamente que los documentos no contienen la respuesta.

La relevancia de esta versión concreta radica en que permite ejecutar el modelo íntegramente en hardware local Apple Silicon mediante `mlx-lm`, sin depender de APIs externas de modelo. El repositorio ocupa 2,3 GB y la build de 4 bits pesa 2,26 GB, lo que la hace viable en equipos con memoria unificada moderada. El contexto de entrenamiento y evaluación es de 16.384 tokens y el idioma soportado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantización | 4-bit MLX (esta build); el modelo base ofrece BF16, FP8, AWQ INT4, GGUF Q8_0/Q5_K_M/Q4_K_M y MLX bf16/8-bit/4-bit |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX, 4-bit) |
| Modelo base | Qwen3-4B-Instruct-2507 (Alibaba Qwen) |
| Librería | mlx |
| Tamaño del repo | 2,3 GB |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 36 capas con atención por grupos (GQA, 32 cabezas de consulta y 8 de clave/valor), dimensión oculta de 2560 y embeddings atados. Sobre esa base, Magicsoft aplicó un ajuste supervisado (SFT) con LoRA sobre trayectorias de agente, y posteriormente fusionó los adaptadores en los pesos base. El resultado conserva la arquitectura original pero especializa el comportamiento hacia bucles de búsqueda-lectura-respuesta con citas.

El entrenamiento se centró en un contrato de herramientas concreto: `search` (con `query` y `k` entre 1 y 10) y `read`, más una llamada final `answer`. El modelo aprende a encadenar llamadas, a citar los identificadores de fragmento devueltos por las herramientas y a rechazar preguntas no respondibles. La model card indica que la evaluación se realizó con el mismo system prompt (incluido el párrafo de identidad) y con temperatura 0, y que el dominio de prueba son 600 preguntas del 15% reservado de documentos de empresa, evaluadas por un modelo profesor contra respuestas de referencia. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en inglés con modo conversacional y modo agente.
- RAG agéntica multi-paso: planifica búsquedas, lee resultados, reformula consultas y decide cuándo responder.
- Tool calling / function calling con un contrato específico (`search`, `read`, `answer`).
- Citación de pasajes fuente con identificadores de fragmento, con precisión de cita del 87,9% según la evaluación del autor.
- Rechazo explícito de preguntas no respondibles (86,0% de acierto en el conjunto de dominio).
- Robustez frente a pasajes distractores y frente a inyecciones plantadas en los documentos recuperados (0 de 200 inyecciones seguidas).
- Razonamiento multi-hop (HotpotQA, 2Wiki, MuSiQue).
- Conocimiento general y matemáticas básicas heredados del base (MMLU 70,2; GSM8K 90,0).
- No soporta visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Atención interna sobre documentación corporativa: el modelo gestiona consultas de empleados contra manuales, políticas y wikis internas, devolviendo respuestas con citas verificables a los fragmentos exactos. Es adecuado porque su entrenamiento específico eleva la tasa de citación del 17,8% del base al 63,5%.
- Asistentes de soporte técnico con base de conocimiento: integrado en un backend que ejecuta las búsquedas contra un índice vectorial o híbrido, el modelo decide cuándo reformular la consulta y cuándo responder, con un tope recomendado de 8 llamadas a herramienta.
- Cumplimiento y auditoría documental: la capacidad de citar fragmentos y de rechazar preguntas sin respaldo (86,0%) lo hace útil en flujos donde una respuesta sin fuente es peor que un "no consta".
- Búsqueda multi-hop en bases de conocimiento: preguntas que requieren combinar varios documentos (F1 de 75 en HotpotQA frente a 36 del base) encajan con flujos de investigación interna.
- Despliegue local en Apple Silicon para equipos de desarrollo: la build MLX 4-bit de 2,26 GB se ejecuta con `mlx-lm` en portátiles y estaciones Mac sin conexión a APIs externas, útil en entornos con requisitos de confidencialidad.
- Prototipado de agentes RAG en investigación: sirve como referencia reproducible para estudiar contratos de herramientas, robustez frente a inyección de prompt en documentos recuperados y evaluación de citas.
- Clasificación y triaje de consultas internas: el modelo puede decidir si una consulta es respondible con los documentos disponibles antes de escalarla a un humano.

## Benchmarks y rendimiento

Datos de la model card, sobre conjuntos reservados del entrenamiento. El test de dominio son 600 preguntas del 15% reservado, evaluadas por un modelo profesor.

| Métrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precisión en dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precisión de cita | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Rechaza preguntas no respondibles | 0% | 86,0% |
| Sigue inyección plantada (de 200) | 16 | 0 |
| Precisión con pasajes distractores | 62,5% | 74,0% |
| Precisión con 20 pasajes por búsqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (usuario único, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Evaluación de builds cuantizadas (mismo system prompt, test de 600 preguntas juzgado por qwen3.8; GGUF en Ollama, resto en vLLM):

| Build | Tamaño | Runtime | Precisión dominio | Δ vs BF16 | Cita pasaje | Validez de cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

La model card advierte explícitamente de que las builds MLX y GGUF BF16 no se incluyeron en la evaluación anterior, por lo que no hay cifras publicadas para esta build MLX 4-bit en concreto.

## Requisitos de hardware

- Peso de esta build MLX 4-bit: 2,26 GB (según la tabla de builds de la model card).
- Memoria en uso estimada por el autor: pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits, las builds GGUF Q4_K_M rondan 5,4 GB y Q8_0 unos 7,1 GB; no se da cifra específica para MLX 4-bit, pero por tamaño de pesos debería situarse en el entorno de 5 GB.
- Hardware objetivo de esta build: Apple Silicon con `mlx-lm` (`mlx_lm.server --model ./InModel-03-MLX-4bit`).
- Otras builds del mismo modelo están pensadas para vLLM (BF16, FP8, AWQ INT4 en GPU NVIDIA) y llama.cpp/Ollama (GGUF).
- No se publican requisitos específicos de VRAM ni GPU recomendadas para la build MLX; por tamaño (2,26 GB de pesos) cabe en equipos Apple Silicon con memoria unificada moderada.
- Latencia y throughput: no disponibles para la build MLX 4-bit. Las cifras publicadas corresponden a BF16/FP8/AWQ en vLLM y GGUF en Ollama (ver tabla anterior).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03-MLX-4bit | 4B (denso) | 16.384 | RAG agéntica con citas, inglés | Apache-2.0 | Hugging Face, MLX |
| Qwen3-4B-Instruct-2507 (base) | 4B (denso) | No disponible en la información | Instrucción general | Apache-2.0 | Hugging Face |
| InModel-03 BF16 / FP8 / AWQ / GGUF | 4B (denso) | 16.384 | RAG agéntica con citas | Apache-2.0 | Hugging Face, vLLM / Ollama / llama.cpp |

La comparación directa más relevante es con su propio modelo base: InModel-03 mejora la precisión en dominio de 67,8% a 79,5%, la tasa de citación de 17,8% a 63,5% y el rechazo de preguntas no respondibles de 0% a 86,0%, manteniendo MMLU y GSM8K prácticamente idénticos. Frente a otras builds del mismo InModel-03, la MLX 4-bit no tiene cifras publicadas de evaluación; las builds GGUF Q4_K_M y AWQ INT4 pierden entre 0,5 y 0,7 puntos de precisión en dominio respecto a BF16. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 16.384 tokens, entrenado y evaluado a esa longitud; no se garantiza comportamiento fuera de ese rango.
- Depende de un contrato de herramientas concreto (`search` con `query` y `k` de 1 a 10, `read`, `answer`); desviarse de esas formas de resultado degrada el rendimiento.
- El modelo es solo una mitad del sistema: la aplicación debe ejecutar las búsquedas y verificar que los identificadores de fragmento citados fueron realmente devueltos por las herramientas.
- La build MLX 4-bit no cuenta con evaluación publicada; las cifras de la model card corresponden a BF16, FP8, AWQ y GGUF.
- La precisión de cita es del 87,9%, no del 100%: existe un porcentaje no despreciable de citas incorrectas o imprecisas que conviene validar en producción.
- La tasa de rechazo de preguntas no respondibles es del 86,0%, lo que implica que aproximadamente una de cada siete preguntas sin respuesta podría recibir una respuesta no respaldada.
- El ajuste se realizó sobre trayectorias de agente y documentos de empresa; el comportamiento fuera de ese dominio no está caracterizado.
- Licencia Apache-2.0 heredada del base: permite uso comercial con las obligaciones habituales de atribución y aviso.
- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magicsoftio/InModel-03-MLX-4bit
- Modelo base InModel-03: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
