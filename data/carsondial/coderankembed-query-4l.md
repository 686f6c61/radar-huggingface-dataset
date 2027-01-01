# carsondial/CodeRankEmbed-query-4l

## Resumen

CodeRankEmbed-query-4l es un codificador de consultas (query encoder) asimétrico para búsqueda de código, desarrollado por el usuario carsondial a partir del modelo base nomic-ai/CodeRankEmbed. Se trata de un fine-tuning que conserva únicamente las 4 primeras capas del transformer del modelo original (12 capas) y que se ha entrenado para producir vectores de consulta compatibles con los vectores de documento generados por CodeRankEmbed completo. Con 61,2 millones de parámetros totales, permite sustituir el lado de la consulta de un índice ya construido sin necesidad de reindexar.

El modelo resuelve un cuello de botella concreto en pipelines de recuperación de código: la latencia del codificador de consultas en producción. Según los datos del autor, responde una consulta en aproximadamente un tercio del tiempo de CPU de CodeRankEmbed (14,5 ms frente a 47,4 ms con un hilo, y 5,9 ms frente a 18,3 ms con el otro ajuste medido), con una pérdida de calidad de 0,59 puntos de nDCG@10 en CoIR y 1,99 puntos en las 6 tareas públicas de RTEB(Code).

Es relevante porque demuestra un patrón de despliegue asimétrico poco habitual: un modelo grande y lento para indexar documentos offline y un modelo reducido y rápido para atender consultas online, manteniendo el mismo espacio vectorial. La licencia es MIT, igual que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nomic_bert (transformer encoder), 4 capas |
| Parámetros totales | 61.209.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens para documentos; consultas entrenadas hasta 256 tokens y truncadas a 512 |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | inglés y código |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity (feature-extraction) |
| Modelo base | nomic-ai/CodeRankEmbed |
| Relación con el modelo base | finetune |

## Arquitectura y entrenamiento

El modelo es un recorte de las 4 primeras capas de CodeRankEmbed (un encoder tipo BERT, nomic_bert), con los embeddings incluidos, lo que suma 61 millones de parámetros. No se ha diseñado como modelo autónomo de recuperación: se entrena específicamente contra vectores de documento fijos producidos por CodeRankEmbed completo, de modo que sus salidas son comparables por similitud coseno con los vectores del índice existente. Los vectores no están normalizados y la comparación debe hacerse con similitud coseno.

El entrenamiento usa unos 4,5 millones de pares consulta-código procedentes de los conjuntos minishlab/coir-train-hard-negatives y minishlab/cornstack-hard-negatives, con los negativos de CoIR re-minados por el autor usando CodeRankEmbed. La función de pérdida combina InfoNCE sobre el batch con un negativo duro por consulta (temperatura 0,05) más un término de 5 × (1 − coseno) frente al vector de consulta original de CodeRankEmbed, que ancla la salida al espacio del modelo base. El entrenamiento duró 4 épocas con batch de 4096, AdamW a 2e-4 y decaimiento coseno. Los ficheros incluyen el código del modelo de CodeRankEmbed con dos correcciones de compatibilidad para versiones recientes de transformers.

## Capacidades

- Recuperación asimétrica de código: genera vectores de consulta para buscar fragmentos de código indexados con CodeRankEmbed.
- Búsqueda en lenguaje natural sobre código: el prompt "Represent this query for searching relevant code: " se aplica automáticamente en `encode`, sin que el usuario deba añadirlo.
- Compatibilidad directa con índices CodeRankEmbed existentes, sin reindexación.
- Similitud semántica consulta-código mediante similitud coseno entre vectores no normalizados.
- Integración con sentence-transformers (probado con la versión 6.3 sobre transformers 5.3 y 5.27) y con text-embeddings-inference.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad de tool calling: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés y código.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Búsqueda de código en IDE o asistente de desarrollo: el modelo convierte la pregunta del desarrollador en un vector de consulta en 5,9-14,5 ms de CPU, lo que permite recuperar la función o el fichero relevante antes de que el usuario termine de escribir, usando un índice de CodeRankEmbed ya construido.
- Recuperación aumentada (RAG) sobre repositorios propios: en un pipeline donde los documentos se indexan una sola vez con CodeRankEmbed y las consultas llegan en tiempo real, el coste por consulta baja a un tercio del original manteniendo un 66,5 % de acierto en primera posición en el test de código real del autor.
- Atención al usuario en plataformas de soporte técnico: permite mapear descripciones en lenguaje natural de errores o fragmentos de documentación a funciones concretas del código fuente, con latencia compatible con respuestas interactivas.
- Enrutamiento de incidencias y tickets hacia el módulo de código responsable: al comparar la descripción del ticket con los vectores de documento de cada componente, se puede asignar automáticamente el equipo o fichero correspondiente.
- Búsqueda en documentación técnica y ejemplos de API: las consultas en inglés sobre "cómo leer un fichero JSON" recuperan fragmentos de código equivalentes, como muestra el ejemplo de la model card.
- Sistemas de autocompletado y sugerencia de fragmentos en editores: al ser un encoder de 61M de parámetros y 0,2 GB de repo, puede desplegarse en el mismo host que el índice o en CPU junto al editor, sin GPU dedicada.
- Evaluación y filtrado de datasets de código: para puntuar pares consulta-función a gran escala, el coste de codificar millones de consultas se reduce drásticamente respecto al modelo de 12 capas.

## Benchmarks y rendimiento

nDCG@10 medido con mteb 2.28.20, similitud coseno, documentos generados por CodeRankEmbed con 512 tokens:

| Codificador de consulta | Capas | CoIR | RTEB(Code), 6 tareas públicas | CodeEditSearch |
|---|---|---|---|---|
| Este modelo | 4 | 57,65 | 58,14 | 58,41 |
| CodeRankEmbed | 12 | 58,24 | 60,13 | 60,00 |

Comparación con modelos de embeddings generales (cada modelo embebe sus propios documentos; columnas con la mitad reservada de las consultas):

| Modelo | RTEB(Code) | CodeEditSearch | Código real: función correcta en primera posición | ms de CPU por consulta |
|---|---|---|---|---|
| Este modelo + documentos de CodeRankEmbed | 58,3 | 58,1 | 66,5 % | 14,5 / 5,9 |
| CodeRankEmbed | 59,8 | 59,5 | 68,4 % | 47,4 / 18,3 |
| bge-small-en-v1.5 | 44,4 | 50,4 | 54,5 % | 14,1 / 5,2 |
| all-MiniLM-L6-v2 | 45,1 | 50,8 | 41,6 % | 5,9 / 2,3 |

Notas del autor sobre la medición: la prueba de código real usa 1.232 consultas sobre cuatro paquetes Python (`datasets`, `sentence_transformers`, `model2vec`, `mteb.abstasks`), con la primera frase del docstring como consulta y los docstrings eliminados del código. Los tiempos de CPU corresponden a una consulta corta con tokenización incluida, 4 hilos sobre CPU Arm de un Nvidia DGX Spark (núcleos Cortex-A725 / Cortex-X925). Una segunda semilla de entrenamiento puntuó dentro de 0,1 en las tres métricas; los pesos publicados son la semilla 42.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 61,2 millones de parámetros y un repo de 0,2 GB, la inferencia en fp32 ocupa del orden de 0,25 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: no se especifican; el autor reporta mediciones en CPU Arm, lo que indica que el modelo está pensado para ejecutarse sin GPU.
- Cabe en GPU de consumo: sí, por tamaño; no hay datos de VRAM medidos.
- Opciones de despliegue: sentence-transformers (probado con 6.3), text-embeddings-inference y endpoints compatibles del Hub. No hay datos publicados sobre vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no es GGUF.
- Latencia y throughput: 14,5 ms y 5,9 ms de CPU por consulta corta (con tokenización, 4 hilos, CPU Arm) según los dos ajustes medidos en la tabla comparativa. No hay datos de throughput en GPU.
- Requisito de memoria del índice: los documentos deben embeberse con CodeRankEmbed completo, por lo que el lado de indexación necesita capacidad para el modelo de 12 capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | CoIR nDCG@10 | RTEB(Code) | Licencia | Papel en la recuperación |
|---|---|---|---|---|---|---|---|
| CodeRankEmbed-query-4l | 61,2 M | 4 | 512 (docs), 256 entrenamiento de consultas | 57,65 | 58,14 | MIT | Solo consultas |
| CodeRankEmbed | no disponible en la información | 12 | 512 | 58,24 | 60,13 | MIT | Consultas y documentos |
| bge-small-en-v1.5 | no disponible en la información | no disponible | no disponible | no disponible | 44,4 | no disponible en la información | Consultas y documentos |
| all-MiniLM-L6-v2 | no disponible en la información | no disponible | no disponible | no disponible | 45,1 | no disponible en la información | Consultas y documentos |

La diferencia clave frente a los modelos generales es el espacio vectorial: CodeRankEmbed-query-4l solo es válido contra documentos de CodeRankEmbed, mientras que los demás codifican ambos lados. Frente a CodeRankEmbed completo, sacrifica entre 0,6 y 2 puntos de nDCG@10 a cambio de reducir el coste de CPU por consulta a aproximadamente un tercio.

## Limitaciones y advertencias

- Solo sirve para consultas: los documentos deben embeberse obligatoriamente con CodeRankEmbed completo; usarlo en ambos lados invalida los resultados.
- La indexación no se acelera: cada documento sigue pasando por el modelo de 12 capas.
- Los resultados de CoIR no son zero-shot: el modelo se entrenó con las particiones de entrenamiento de CoIR.
- Contaminación en HumanEval: al menos 109 de sus 158 soluciones aparecen completas en los datos de entrenamiento de CodeRankEmbed, por lo que esa tarea (incluida en RTEB(Code)) favorece artificialmente a ambos modelos. El solapamiento es menor en MBPP (11 de 974 completas) y no se detectó en DS1000 a partir de media coincidencia; son cotas inferiores de un escaneo parcial.
- Los paquetes de código real usados en la evaluación son proyectos open source populares y podrían haber aparecido en el entrenamiento.
- La prueba de código real cubre solo Python, y las consultas se entrenaron hasta 256 tokens, truncándose a 512.
- Vectores no normalizados: hay que usar similitud coseno y no producto escalar.
- No añadir manualmente el prompt "Represent this query for searching relevant code: ", ya que `encode` lo aplica por defecto.
- Compatibilidad de versiones: con transformers 5.27, CodeRankEmbed no cargó a través de sentence-transformers; la combinación probada es transformers 5.3.
- Licencias de datos: los pesos son MIT y el conjunto derivado de CornStack es Apache-2.0, pero el derivado de CoIR combina tareas con licencias propias que deben revisarse en el repositorio de CoIR antes de uso comercial.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo está limitado a inglés y código.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de recuperar fragmentos incorrectos cuando la consulta es ambigua o el código está fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/carsondial/CodeRankEmbed-query-4l
- Modelo base: https://huggingface.co/nomic-ai/CodeRankEmbed
- Paper de CodeRankEmbed y CoRNStack: https://arxiv.org/abs/2412.01007
- Paper de los conjuntos de entrenamiento (Blink's Awakening): https://arxiv.org/abs/2612.40504
- Paper sobre codificadores de consulta pequeños (LEAF): https://arxiv.org/abs/2509.12539
- Repositorio de CoIR y sus licencias: https://github.com/CoIR-team/coir
- Dataset CoIR con negativos duros: https://huggingface.co/datasets/minishlab/coir-train-hard-negatives
- Dataset CornStack con negativos duros: https://huggingface.co/datasets/minishlab/cornstack-hard-negatives
