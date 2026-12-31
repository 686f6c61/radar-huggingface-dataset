# E6E831728/BVV-TKN-Union-BPE-v1

## Resumen
BVV-TKN-Union-BPE-v1 es un tokenizador BPE byte-level multilingüe de vocabulario muy grande, publicado por el usuario E6E831728 en Hugging Face. Se distribuye como artefacto de tokenizador (`tokenizer.json`) sin pesos de modelo neural asociados: no es un modelo de lenguaje, sino una herramienta de segmentación ejecutable que puede integrarse en pipelines de entrenamiento e inferencia.

El artefacto se sintetiza a partir de un inventario recuperado de 585.741 secuencias de bytes candidatas procedentes de vocabularios de tokenizadores ya publicados, sin corpus de texto adicional para el entrenamiento de frecuencias de pares. El resultado son 581.816 entradas ordinarias y 581.560 merges BPE ordenados, con una ratio de vocabulario ejecutable del 99,33 %. Su interés actual reside en explorar el coste y el rendimiento de vocabularios de gran tamaño, así como servir de referencia reproductible en investigación sobre composición de vocabularios y segmentación a nivel de byte.

La evaluación publicada mide eficiencia intrínseca de representación (bytes por token) sobre Wikipedia en 40 idiomas y un conjunto primario de ruso, inglés y chino, con cero fallos de reconstrucción exacta en 9.919 documentos. No se publican resultados de benchmarks de modelos de lenguaje descendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE de rango dinámico (sin modelo neural) |
| Parametros totales | No aplica (artefacto de tokenizador; 0 pesos neuronales) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica (solo fichero `tokenizer.json`) |
| Idiomas soportados | Evaluado en 40 idiomas (alfabetos latino, cirílico, árabe, índicos, de Asia oriental, entre otros); soporte efectivo a nivel de bytes UTF-8 para cualquier texto |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento
El tokenizador emplea ByteLevel BPE con ranking dinámico y una construcción orientada a dependencias y ordenada de los merges. El alfabeto inicial cubre los 256 bytes individuales, la normalización es identidad y la pre-tokenización por regex está deshabilitada. No incluye tokens especiales registrados. El vocabulario resultante combina 581.816 entradas ordinarias con 581.560 merges BPE binarios ordenados.

El inventario de partida contiene 585.741 secuencias de bytes canónicas estructuralmente admisibles, extraídas de tokenizadores previamente entrenados y publicados. La construcción ejecutable descarta 3.925 candidatos bloqueados por el orden de merges seleccionado, lo que arroja una ratio de vocabulario ejecutable aproximada del 99,33 %. No se utilizó ningún corpus de texto adicional para el entrenamiento directo de frecuencias de pares; las mediciones de validación se emplearon para el desarrollo y la selección de configuración. El pipeline investigador incluye extracción canónica de vocabulario de bytes, análisis de soporte entre tokenizadores, recuperación de prerrequisitos UTF-8 y construcción de vocabulario con presupuesto fijo.

## Capacidades
- Codificación y decodificación lossless a nivel de bytes UTF-8, con reconstrucción exacta verificada en 9.919 documentos de prueba.
- Segmentación BPE ejecutable con ranking ordenado (el artefacto descargable implementa BPE; las variantes de segmentación óptima, greedy y reverse provienen de un runtime experimental separado con los mismos IDs de token).
- Cobertura multilingüe amplia: evaluación oficial en 40 idiomas y, por diseño byte-level, capacidad de representar cualquier cadena UTF-8.
- Funcionamiento sin GPU, sin PyTorch y sin pesos externos; solo requiere las librerías `tokenizers` y `huggingface_hub`.
- No incluye tokens especiales registrados, modo thinking ni capacidades de generación de texto, tool calling o agentes: no es un modelo generativo.
- Utilidad para investigación sobre composición de vocabulario, experimentos de Unicode y demostraciones educativas.

## Casos de uso
- Evaluación intrínseca de tokenizadores multilingües: usar las métricas de bytes por token publicadas (BPT macro de 5,256903 en el conjunto ruso-inglés-chino y 5,119115 en el conjunto de 40 idiomas) como referencia comparativa frente a otros tokenizadores en experimentos reproducibles.
- Investigación sobre vocabularios de gran tamaño: analizar el compromiso entre eficiencia de segmentación y coste de parámetros; el propio autor señala que con dimensión oculta de 8.192 una matriz de embeddings ordinaria ocupa aproximadamente 4,766 mil millones de parámetros y 8,88 GiB en BF16.
- Entrenamiento controlado de modelos de lenguaje: emplear el tokenizador para modelos con embeddings inicializados desde cero o adaptados explícitamente, con control sobre la composición del vocabulario.
- Experimentos de segmentación alternativos: comparar los algoritmos BPE, greedy, optimal y reverse registrados en la tabla de medidas de segmentación manteniendo fijos vocabulario e IDs de token.
- Normalización y verificación de pipelines de texto: comprobar round-trip exacto (encode/decode) en corpus propios antes de desplegar tokenizadores en producción.
- Educación y demostraciones: ilustrar cómo se construye un BPE ejecutable desde un inventario de bytes y por qué ciertos candidatos quedan bloqueados según el orden de merges.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las mediciones publicadas son de eficiencia intrínseca de tokenización:

Evaluación primaria (ruso, inglés y chino, Wikipedia noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,615737 |
| Inglés | 4,818706 |
| Chino | 4,717007 |
| Macro BPT | 5,256903 |

Métricas primarias: 1.437 documentos, 6.299.068 bytes UTF-8 de entrada, 1.198.401 tokens, 0 fallos de reconstrucción exacta.

Evaluación multilingüe adicional (40 idiomas):

| Métrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 8.377.460 |
| Macro BPT | 5,119115 |
| BPT mediano por idioma | 4,969337 |
| Percentil 10 de BPT | 3,893433 |
| Fallos de reconstrucción exacta | 0 |

Medidas de segmentación (TRI = conjunto primario; XL40 = conjunto de 40 idiomas):

| Algoritmo | Tokens TRI | Macro BPT TRI | Tokens XL40 | Macro BPT XL40 |
|---|---:|---:|---:|---:|
| Optimal | 1.184.152 | 5,320198 | 8.136.771 | 5,269649 |
| Greedy | 1.187.713 | 5,304253 | 8.211.164 | 5,222021 |
| Reverse | 1.189.271 | 5,297283 | 8.216.923 | 5,218425 |
| BPE | 1.198.401 | 5,256903 | 8.377.460 | 5,119115 |
| Solo bytes | 6.299.068 | 1,000000 | 43.201.608 | 1,000000 |

Verificación: alfabeto completo de 256/256 bytes individuales, 577.196 entradas UTF-8 autónomas válidas, 4.620 entradas UTF-8 autónomas incompletas y 9.919 documentos comprobados sin fallos de reconstrucción.

## Requisitos de hardware
- VRAM para inferencia del propio tokenizador: 0; no requiere GPU ni PyTorch, solo CPU y las dependencias `tokenizers` y `huggingface_hub`.
- GPU recomendadas: no aplica al artefacto; cualquier despliegue de un modelo que lo use depende exclusivamente de ese modelo.
- Cabe en cualquier máquina, incluidos equipos de consumo, porque el repositorio ocupa 0,0 GB según Hugging Face y solo contiene el fichero `tokenizer.json`.
- Opciones de despliegue: carga directa con `huggingface_hub.hf_hub_download` y `Tokenizer.from_file`, con `tokenizer.compile()` opcional si está disponible en el runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparaciones directas publicadas frente a otros tokenizadores con cifras verificadas en la información proporcionada. Los datos internos disponibles para contrastar son los propios algoritmos de segmentación del mismo vocabulario (tabla anterior) y el baseline de segmentación byte a byte (BPT 1,000000). Cualquier comparación con tokenizadores de producción como los de modelos abiertos ampliamente usados requeriría mediciones propias con el mismo corpus, algo que el autor facilita mediante los ficheros de evaluación incluidos.

## Limitaciones y advertencias
- Licencia no disponible: a efectos prácticos debe tratarse como uso comercial no autorizado hasta que el autor publique términos explícitos.
- No es un modelo: no genera texto, no entiende instrucciones y no incluye pesos neuronales; cualquier espera de capacidades generativas es un error de uso.
- El vocabulario es extremadamente grande (581.816 entradas): encarece cualquier matriz de embeddings asociada; con dimensión oculta de 8.192 supone unos 4,766 mil millones de parámetros y 8,88 GiB en BF16, según el propio autor.
- 3.925 candidatos quedaron bloqueados por el orden de merges elegido; otros órdenes alternativos podrían hacerlos eficientes.
- La evaluación publicada mide eficiencia intrínseca de representación y no establece calidad de modelo de lenguaje descendiente ni rendimiento de inferencia.
- Cinco entradas por byte individual y 4.620 entradas UTF-8 incompletas aisladas forman parte del vocabulario; los tokens de bytes individuales no son cadenas Unicode completas por diseño.
- Repositorio sin descargas ni likes en el momento de la consulta y sin pipeline declarada: el soporte de la comunidad es inexistente, por lo que no debe asumirse mantenimiento.
- No hay tokenizador normalizado: la normalización es identidad y la pre-tokenización por regex está deshabilitada, lo que traslada al consumidor cualquier decisión de limpieza de texto.

## Enlaces
- Hugging Face: https://huggingface.co/E6E831728/BVV-TKN-Union-BPE-v1
- Dataset de evaluación citado, Wikimedia Wikipedia (snapshot noviembre de 2023): https://huggingface.co/datasets/wikimedia/wikipedia
- Ficheros de evaluación referenciados en la model card: `evaluation.json` dentro del repositorio de Hugging Face.
