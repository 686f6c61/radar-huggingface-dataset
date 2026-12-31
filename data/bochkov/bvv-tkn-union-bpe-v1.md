# Bochkov/BVV-TKN-Union-BPE-v1

## Resumen

BVV-TKN-Union-BPE-v1 es un tokenizador ByteLevel BPE de vocabulario muy grande sintetizado por el autor Bochkov a partir de un inventario recuperado de 585.741 secuencias de bytes candidatas, extraídas de tokenizadores publicados previamente. No es un modelo neuronal: el repositorio contiene únicamente el artefacto de tokenización (`tokenizer.json`) y no incluye pesos preentrenados.

El artefacto final tiene 581.816 entradas ordinarias y 581.560 merges BPE ordenados, con un alfabeto inicial de 256 bytes, normalización identidad y pre-tokenización por regex desactivada. Su construcción es "corpus-free": no se utilizó un corpus de texto adicional para entrenar frecuencias de pares, sino evidencia de rangos normalizados procedente de los tokenizadores de origen.

Es relevante ahora como referencia ejecutable para investigar los costes de vocabularios grandes en modelos de lenguaje: con una dimensión oculta de 8.192, una única matriz de embeddings ordinaria rondaría los 4,766 mil millones de parámetros (unos 8,88 GiB en BF16). Está orientado a investigación, evaluación intrínseca de tokenizadores y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (algoritmo dynamic-rank), sin pesos neuronales |
| Parametros totales | No aplica (artefacto de tokenización; no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Multilingüe; evaluación sobre 40 idiomas (latino, cirílico, árabe, indic, este asiático y otros) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); tamaño del repo 0,0 GB |

Propiedades adicionales del artefacto:

| Propiedad | Valor |
|---|---|
| Versión | 1.0 |
| Vocabulario ordinario | 581.816 |
| Merges BPE binarios | 581.560 |
| Alfabeto inicial de bytes | 256 |
| Tokens especiales registrados | 0 |
| Normalización | Identidad |
| Pre-tokenización por regex | Desactivada |
| Entrenamiento adicional por frecuencias | Ninguno |
| Requiere pesos neuronales | No |
| Requiere GPU | No |

## Arquitectura y entrenamiento

El tokenizador implementa BPE a nivel de byte con un proceso de construcción orientado a eventos. El pipeline de investigación BVV-TKN (Aggregate, Schedule, Merge) comprende extracción canónica de vocabulario de bytes, análisis de soporte cruzado entre tokenizadores, recuperación de prerrequisitos UTF-8 y construcción de vocabulario con presupuesto fijo. Las variantes BPE ejecutables usan además evidencia de rangos de origen normalizada y construcción de merges ordenada y consciente de dependencias.

Del inventario inicial de 585.741 secuencias de bytes estructuralmente admisibles se obtuvieron 581.816 entradas ordinarias y 581.560 merges ordenados; 3.925 candidatos quedaron bloqueados bajo el orden seleccionado, lo que da una ratio de vocabulario ejecutable de aproximadamente el 99,33%. El autor señala que esos candidatos bloqueados no son necesariamente imposibles bajo otro ordenamiento BPE. No se empleó ningún corpus de texto adicional para el entrenamiento directo de frecuencias de pares; las mediciones de validación solo informaron del desarrollo y la selección de configuración.

Verificación del artefacto: alfabeto completo de 256 bytes individuales (256/256), 577.196 entradas UTF-8 válidas de forma independiente y 4.620 entradas UTF-8 incompletas de forma independiente. Se comprobaron 9.919 documentos (1.437 primarios y 8.482 adicionales) con 0 fallos de reconstrucción exacta.

## Capacidades

- Codificación y decodificación byte-level con reconstrucción exacta (0 fallos en 9.919 documentos de prueba).
- Vocabulario de 581.816 entradas ordinarias y 581.560 merges, lo que reduce la longitud de secuencia respecto a un tokenizador byte-only.
- Cobertura multilingüe amplia: evaluación en 40 idiomas con sistemas de escritura latino, cirílico, árabe, índico y de Asia oriental.
- Segmentación configurable: el artefacto descargable implementa BPE ordenado; el autor documenta además resultados con segmentación óptima, voraz (greedy) y reversa mediante un runtime experimental con el mismo vocabulario e IDs.
- Sin tokens especiales registrados (0), pensado para añadirlos según el uso.
- Sin pre-tokenización por regex y con normalización identidad, lo que evita modificaciones implícitas del texto de entrada.
- Ejecución sin PyTorch, sin GPU y sin checkpoint: solo requiere `tokenizers` y `huggingface_hub`.
- Capacidad de análisis intrínseco de eficiencia de tokenización en bytes por token (BPT).

## Casos de uso

- Evaluación intrínseca de tokenizadores multilingües: medir bytes por token sobre corpus Wikipedia en 40 idiomas y comparar el efecto de tamaños de vocabulario muy grandes frente a tokenizadores estándar, usando el `evaluation.json` incluido como referencia.
- Investigación sobre composición de vocabulario: analizar qué secuencias de bytes son admisibles, cuáles quedan bloqueadas por el orden de merges y cómo el soporte cruzado entre tokenizadores de origen determina la cobertura, con el conjunto de 3.925 candidatos bloqueados como caso de estudio.
- Experimentos de segmentación de Unicode y byte-level: comparar BPE ordenado frente a segmentación óptima, voraz y reversa con el mismo vocabulario e IDs para aislar el efecto del algoritmo de segmentación (diferencias documentadas de 1.184.152 a 1.198.401 tokens en el conjunto TRI).
- Entrenamiento controlado de modelos de lenguaje desde cero: usar este vocabulario como configuración fija para estudiar el equilibrio entre longitud de secuencia y tamaño de la matriz de embeddings, inicializando o adaptando explícitamente los embeddings.
- Docencia sobre tokenización y costes de vocabulario: demostrar con un caso real (matriz de embeddings de 4,766 mil millones de parámetros con dimensión oculta 8.192, ~8,88 GiB en BF16) por qué un vocabulario de casi 600.000 entradas no es viable en modelos pequeños.
- Análisis de robustez y reconstrucción exacta en pipelines de texto: validar que la codificación y decodificación no introduce pérdida en corpus multilingües (40 idiomas, 43,2 M de bytes UTF-8 procesados), útil como prueba de regresión en sistemas de preprocesado.
- Estudio de tokens UTF-8 incompletos: las 4.620 entradas que no forman cadenas Unicode completas de forma aislada permiten investigar cómo los modelos gestionan bytes parciales y errores de codificación en entradas reales.
- Benchmark de coste de tokenización en producción multilingüe: usar las métricas de BPT por idioma (ruso 6,615737; inglés 4,818706; chino 4,717007) para dimensionar ventanas de contexto y presupuestos de tokens por documento.

## Benchmarks y rendimiento

Evaluación primaria (conjunto TRI: ruso, inglés y chino; corpus Wikipedia de Wikimedia, snapshot de noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,615737 |
| Inglés | 4,818706 |
| Chino | 4,717007 |
| Macro BPT | 5,256903 |

Métricas del conjunto TRI:

| Metrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.198.401 |
| Fallos de reconstrucción exacta | 0 |

Evaluación multilingüe adicional (XL40):

| Metrica | Valor |
|---|---:|
| Idiomas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 8.377.460 |
| Macro BPT | 5,119115 |
| BPT mediano por idioma | 4,969337 |
| BPT percentil 10 | 3,893433 |
| Fallos de reconstrucción exacta | 0 |

Comparativa de algoritmos de segmentación con el mismo vocabulario (resultados del autor):

| Algoritmo | Tokens TRI | Macro BPT TRI | Tokens XL40 | Macro BPT XL40 |
|---|---:|---:|---:|---:|
| optimal | 1.184.152 | 5,320198 | 8.136.771 | 5,269649 |
| greedy | 1.187.713 | 5,304253 | 8.211.164 | 5,222021 |
| reverse | 1.189.271 | 5,297283 | 8.216.923 | 5,218425 |
| bpe | 1.198.401 | 5,256903 | 8.377.460 | 5,119115 |
| byte-only | 6.299.068 | 1,000000 | 43.201.608 | 1,000000 |

El macro BPT se define como el recíproco de la media aritmética de los cocientes entre recuento de tokens y bytes UTF-8 de entrada por idioma; un BPT mayor indica secuencias más cortas para la misma cantidad de bytes. El autor subraya que estas métricas son de eficiencia intrínseca de representación y no establecen calidad en tareas descendentes ni rendimiento de inferencia.

## Requisitos de hardware

- VRAM para el tokenizador: 0 GB; no requiere GPU ni PyTorch.
- Dependencias: solo `tokenizers` y `huggingface_hub` (Python).
- Almacenamiento: el repositorio ocupa 0,0 GB según el Hub; el `tokenizer.json` y el `evaluation.json` son los artefactos principales.
- CPU: cualquier CPU moderna es suficiente; la construcción es puramente algorítmica sobre bytes y merges.
- Latencia y throughput: no disponibles en la información proporcionada.
- Despliegue: carga directa con `Tokenizer.from_file()`; el autor muestra el uso opcional de la compilación del tokenizador (`tokenizer.compile()`) cuando está disponible para acelerar la codificación.
- Consideración de memoria si se usa para entrenar un modelo neuronal con este vocabulario: una matriz de embeddings ordinaria con dimensión oculta 8.192 equivale a aproximadamente 4,766 mil millones de parámetros y unos 8,88 GiB en BF16, según el autor.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Union-BPE-v1 | ByteLevel BPE, corpus-free | 581.816 ordinarias / 581.560 merges | No aplica | No disponible | Hugging Face (0 descargas, 0 likes en la información disponible) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos o tokenizadores comparables en la información proporcionada; la model card solo indica que las vocabularios de origen proceden de tokenizadores publicados previamente, sin identificarlos ni aportar métricas de estos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no incluye pesos; cualquier expectativa de capacidades de IA generativa no se cumple con este artefacto.
- Vocabulario de tamaño extremo: 581.816 entradas implican costes de embeddings muy altos (≈4,766 mil millones de parámetros y ≈8,88 GiB en BF16 con dimensión oculta 8.192), lo que lo hace inviable en la mayoría de entrenamientos prácticos.
- Licencia no especificada: al no constar licencia, el uso comercial queda sin autorización explícita y requiere consulta con el autor.
- Cero tokens especiales registrados: es necesario añadir tokens de inicio y fin de secuencia, relleno y otros según el caso de uso.
- 3.925 candidatos quedaron bloqueados por el orden de merges elegido; su utilidad depende de un ordenamiento alternativo no implementado en el artefacto descargable.
- 4.620 entradas no forman cadenas UTF-8 completas de forma independiente; el autor indica que esto es esperable a nivel de byte, pero puede complicar su uso en sistemas que exigen tokens decodificables de manera aislada.
- Las métricas de BPT documentadas proceden de corpus congelados de Wikipedia y no garantizan calidad en tareas descendentes ni comportamiento de inferencia.
- Las cifras de segmentación distinta de BPE (optimal, greedy, reverse) provienen de un runtime experimental separado, no del artefacto distribuido.
- Sesgos: no disponibles en la información proporcionada; al construirse sin corpus de entrenamiento de frecuencias, el sesgo de composición del vocabulario depende de los tokenizadores de origen, que no se detallan.
- Riesgo de alucinación: no aplica a un tokenizador, pero sí a los modelos que eventualmente se entrenen con él.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Union-BPE-v1
- Dataset de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
- Artículo referenciado en los tags (arXiv:2612.48750): https://arxiv.org/abs/2612.48750
