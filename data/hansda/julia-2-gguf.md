# Hansda/Julia-2-GGUF

## Resumen

Julia-2 GGUF es una compilación en formato GGUF del modelo SupersonicLabs/Julia-2, publicada por el usuario Hansda. Se trata de un modelo de decisión estructurada ("decision-model") que opera sobre texto, JSON, imágenes y audio, con pipeline declarado de zero-shot-classification. El modelo base cuenta con aproximadamente 1.061 millones de parámetros (1,06 B) y la compilación GGUF ocupa 5,4 GB en el repositorio, con builds individuales desde Q2_K hasta Q8_0.

La relevancia de esta ficha radica en que el autor proporciona una evaluación comparativa propia (Jev Decision Index 0.3) sobre cinco benchmarks públicos (MMLU-Pro, GPQA Diamond, CV-Bench, Mind2Web y CharXiv) para cada nivel de cuantización, lo que permite elegir el build con criterio de coste/rendimiento en lugar de a ciegas. El build recomendado es Q6_K (1,22 GB), que se mantiene dentro de 1 punto de Q8_0 en MMLU-Pro y dentro de 2 puntos en los benchmarks de visión.

El modelo está orientado a tareas de selección entre opciones (multiple-choice, next-element en interfaces web, razonamiento sobre gráficos), no a generación libre de texto. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las capacidades reales del modelo base están limitadas por su tamaño y por los resultados de benchmark, que se sitúan en rangos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con soporte de texto, JSON, imágenes y audio; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 1.061.061.359 (≈1,06 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K (alias Q3_K_S), Q4_K (alias Q4_K_S), Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con builds cuantizados); pesos originales del modelo base en formato no especificado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base SupersonicLabs/Julia-2 en la documentación proporcionada. La model card del GGUF únicamente describe el proceso de cuantización: cada build emplea un formato de bloque K-quant sobre los tensores elegibles y conserva la precisión de origen en el resto de tensores. Los alias Q3_K_S y Q4_K_S corresponden a los builds Q3_K y Q4_K respectivamente, con el mismo SHA-256 que el fichero original, lo que indica que son nombres de compatibilidad y no variantes distintas.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. El pipeline declarado es zero-shot-classification, y las etiquetas indican naturaleza multimodal (texto, JSON, imágenes, audio) y orientación a decisiones estructuradas. Cualquier dato adicional sobre el entrenamiento debe consultarse en la model card del modelo base, que no forma parte de la información suministrada.

## Capacidades

- Clasificación zero-shot: selección de la opción correcta entre un conjunto de alternativas para una consulta dada.
- Decisiones estructuradas sobre texto y JSON: el modelo está diseñado para tareas de elección entre opciones, no para generación libre.
- Procesamiento multimodal: soporte declarado de imágenes (benchmarks CV-Bench, CharXiv, Mind2Web) y audio (etiqueta "audio" en el repo).
- Razonamiento sobre gráficos: evaluación en CharXiv con preguntas de razonamiento sobre charts y respuestas textuales y numéricas.
- Comprensión de interfaces web: tarea de predicción del siguiente elemento (next-element) sobre capturas de pantalla anotadas, evaluada en Mind2Web.
- Razonamiento científico y de conocimiento general: evaluado en MMLU-Pro y GPQA Diamond.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas soportados.
- Modo thinking explícito: no disponible.

## Casos de uso

- Clasificación automática de tickets de soporte: dado un mensaje de usuario y un conjunto de categorías predefinidas, el modelo selecciona la categoría más probable. Es adecuado porque su pipeline nativo es zero-shot-classification y el build Q6_K ocupa solo 1,22 GB, lo que permite desplegarlo en servidores modestos.
- Enrutamiento de consultas en asistentes conversacionales: elegir entre intenciones (consulta de estado, cambio de plan, cancelación) con JSON de opciones como entrada. El soporte declarado de JSON encaja con este patrón de decisión estructurada.
- Predicción de siguiente elemento en automatización de interfaz web: sobre capturas anotadas, el modelo elige el elemento a interactuar (botón, enlace, campo). Evaluado en Mind2Web con un 41,42 % en Q6_K, es útil como componente de decisión en pipelines de RPA o agentes de navegación, no como controlador autónomo completo.
- Razonamiento sobre gráficos en informes: responder preguntas de opción múltiple sobre charts con respuestas textuales y numéricas (CharXiv, 55,26 % en Q6_K). Apropiado para extracción asistida de conclusiones en paneles de datos, con revisión humana.
- Filtrado y triaje de contenido científico: clasificar preguntas de dominio (biología, química, derecho) en conjuntos de opciones cerradas, aprovechando los resultados por materia de MMLU-Pro (51,32 % en biología con Q6_K).
- Evaluación comparativa de cuantizaciones en pipelines de CI: usar los builds Q2_K a Q8_0 con los mismos casos de Jev Decision Index para medir el impacto de la cuantización en la precisión antes de fijar un build en producción; el autor documenta hashes y ficheros de casos preparados.
- Clasificación multimodal con audio: si el soporte de audio del modelo base se confirma, podría emplearse para clasificar clips o transcripciones contra un conjunto de etiquetas; la información disponible no detalla el formato de entrada de audio, por lo que este caso requiere verificación previa.

## Benchmarks y rendimiento

Resultados del Jev Decision Index 0.3 (15.771 casos de opción múltiple, precisión absoluta por build):

| Benchmark | Casos | Q8_0 | Q6_K | Q4_K | Q3_K | Q2_K |
|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 27,26 % | 27,07 % | 26,67 % | 23,60 % | 15,53 % |
| GPQA Diamond | 196 | 22,96 % | 23,47 % | 24,49 % | 29,08 % | 22,45 % |
| CV-Bench | 2.038 | 68,79 % | 68,65 % | 68,89 % | 61,43 % | 46,66 % |
| Mind2Web | 973 | 41,83 % | 41,42 % | 35,66 % | 30,94 % | 22,40 % |
| CharXiv | 532 | 55,83 % | 55,26 % | 57,71 % | 46,99 % | 31,95 % |

Desglose parcial de MMLU-Pro por materia (Q8_0 / Q6_K / Q4_K / Q3_K / Q2_K):

| Subconjunto | Casos | Q8_0 | Q6_K | Q4_K | Q3_K | Q2_K |
|---|---|---|---|---|---|---|
| Biology | 717 | 51,88 % | 51,32 % | 50,21 % | 44,91 % | 26,08 % |
| Business | 789 | 24,97 % | 23,95 % | 23,57 % | 20,41 % | 15,08 % |
| Chemistry | 1.132 | 22,26 % | 22,35 % | 21,73 % | 19,52 % | 13,25 % |
| Computer Science | 410 | 26,83 % | 26,59 % | 24,39 % | 21,95 % | 13,90 % |
| Economics | 844 | 32,11 % | 32,58 % | 31,87 % | 30,57 % | 22,75 % |
| Engineering | 969 | 28,59 % | 27,66 % | 26,32 % | 24,05 % | 14,55 % |
| Health | 818 | 28,12 % | 27,38 % | 28,48 % | 23,23 % | 15,28 % |
| History | 381 | 31,23 % | 30,97 % | 30,18 % | 25,20 % | 16,80 % |
| Law | 1.101 | 18,07 % | 17,44 % | 17,62 % | 16,80 % | 12,26 % |
| Math | 1.351 | 19,17 % | 19,76 % | 20,95 % | 16,88 % | no disponible en el extracto |

Nota: el desglose de Math para Q2_K aparece truncado en la información disponible. No se publican comparaciones con otros modelos en la documentación suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K recomendado ocupa 1,22 GB, por lo que la inferencia cabe en aproximadamente 2-3 GB de VRAM contando overhead del runtime y contexto. Q8_0 requeriría un margen algo mayor, y Q2_K sería el más ligero.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) debería poder ejecutar el build Q6_K. Para Q8_0 se recomienda 6-8 GB (RTX 3060, RTX 4060 Ti). No se dispone de datos de latencia o throughput.
- Cabe en GPU consumer: sí, en todos los builds indicados, dado el tamaño del modelo (≈1,06 B parámetros).
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales para GGUF; también es posible usar otros runtimes compatibles con GGUF. No se mencionan vLLM ni TGI, que no soportan GGUF de forma nativa para este caso.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuación se indican únicamente los datos conocidos del propio modelo frente a alternativas de tamaño comparable, marcando como "no disponible" los campos sin datos:

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmark comparable |
|---|---|---|---|---|---|
| Julia-2 GGUF (este) | ≈1,06 B | no disponible | Apache 2.0 | GGUF | MMLU-Pro 27,07 % (Q6_K), Mind2Web 41,42 % (Q6_K) |
| Alternativas de ≈1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Rendimiento moderado: en MMLU-Pro el mejor build alcanza un 27,26 % (Q8_0), muy por debajo de modelos de mayor tamaño; no debe esperarse capacidad de razonamiento general equiparable a modelos de decenas de miles de millones de parámetros.
- Degradación por cuantización: Q3_K y Q2_K pierden entre 3 y 12 puntos en varios benchmarks (Mind2Web cae a 22,40 % en Q2_K; MMLU-Pro a 15,53 %). El autor fija un límite de 2 puntos de caída en Mind2Web para descartar Q4_K como build recomendado.
- Anomalía en GPQA Diamond: Q3_K (29,08 %) supera a Q8_0 (22,96 %), lo que sugiere alta varianza por el reducido tamaño de la muestra (196 casos) y desaconseja extraer conclusiones firmes de ese benchmark.
- Orientación a decisión cerrada: el modelo está diseñado para elegir entre opciones, no para generación libre; usarlo como generador de texto produciría resultados pobres.
- Idiomas no especificados: no se declara cobertura multilingüe; no debe asumirse buen rendimiento en castellano sin evaluación previa.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación; en tareas de clasificación el riesgo se manifiesta como selección de opciones incorrectas, no como invención de contenido.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base SupersonicLabs/Julia-2, ya que la compilación GGUF hereda las obligaciones del original.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide garantizar el manejo de entradas largas en producción.
- Fecha de creación futura en los metadatos (2026-11-25): conviene verificar la procedencia y vigencia del repositorio antes de integrarlo en un pipeline.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hansda/Julia-2-GGUF
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-2
- Revisión concreta del modelo base referenciada: https://huggingface.co/SupersonicLabs/Julia-2/tree/b3e610b47d140cc4fcbd00d7b58b86184a13bcff
- Descarga directa Q3_K: https://huggingface.co/Hansda/Julia-2-GGUF/resolve/main/Julia-2-Q3_K.gguf?download=true
- Descarga directa Q4_K: https://huggingface.co/Hansda/Julia-2-GGUF/resolve/main/Julia-2-Q4_K.gguf?download=true
- Kit de evaluación Jev Decision Index 0.3: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
