# aipoc-lab/fiszka

## Resumen

Fiszka 0.3 es una red neuronal de clasificación multi-etiqueta de temas de inteligencia artificial, desarrollada por aipoc-lab (Creative AI Driven PM), un laboratorio unipersonal. El modelo recibe el título y el abstract de un artículo de arXiv o una noticia sobre IA y devuelve entre cero y tres temas principales de un total de 17 categorías (modelos de lenguaje, agentes, seguridad, robótica, negocio, política y regulación, entre otros). No es un modelo generativo: es una cabeza de clasificación que opera sobre los embeddings de 768 dimensiones producidos por EmbeddingGemma 2 (270M).

Su relevancia radica en su tamaño extremo y su eficiencia: la red tiene solo 252.194 pesos y requiere únicamente numpy y la biblioteca estándar de Python para inferir, con un coste de microsegundos por texto en CPU una vez calculado el embedding. El modelo se publica con licencia Apache 2.0, con el dataset de entrenamiento completo disponible y con un script que reproduce los pesos de forma exacta. Desde el 7 de noviembre de 2026 etiqueta todos los textos nuevos del pipeline del laboratorio.

La arquitectura es un perceptrón multicapa (768 → 256 → 128 → 64 → 17) con activaciones ReLU y una ruta lineal directa de 768 → 17, con salida sigmoide por tema. Está entrenado sobre 9.968 textos recogidos entre agosto y octubre de 2026, con etiquetas generadas por dos modelos docentes de pesos abiertos y consenso estricto entre ambos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sobre embeddings (768 → 256 → 128 → 64 → 17, ReLU) con ruta lineal directa 768 → 17 y salida sigmoide |
| Parametros totales | 252.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana del modelo; el texto de entrada se trunca a los primeros 4.000 caracteres tras el título |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; la inferencia de referencia es en numpy) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (disposicion `out_features × in_features`, compatible con `torch.nn.Linear`); script de inferencia en Python puro |

## Arquitectura y entrenamiento

Fiszka 0.3 no es un transformer: es una red feed-forward pequeña que consume vectores de 768 dimensiones generados por EmbeddingGemma 2 (etiqueta `embeddinggemma-2:270m` en Ollama). La red tiene cuatro capas ocultas con ReLU (768 → 256 → 128 → 64 → 17) más una conexión lineal directa de 768 a 17 que actúa como regresión logística interna, corregida por las capas ocultas. La salida aplica una sigmoide independiente por cada uno de los 17 temas, lo que permite clasificación multi-etiqueta. La decisión final selecciona los temas con probabilidad ≥ 0,5, con un máximo de los tres más confiables. El preprocesado elimina la cabecera de anuncio de arXiv y el HTML, y construye la entrada como `title: {title} | text: {primeros 4.000 caracteres}`; los textos de menos de 200 caracteres no reciben temas.

El entrenamiento usa 9.968 textos (8.241 abstracts de arXiv cs.AI y 1.727 posts de blogs de empresas de IA y noticias) recogidos entre agosto y octubre de 2026. Las etiquetas provienen de dos modelos docentes de pesos abiertos, DeepSeek V4.1 Flash 1017 (MIT) y NVIDIA Nemotron 3.5 Lightning (OpenMDW 1.1), y un tema solo se considera etiqueta cuando ambos lo asignan; no se usaron etiquetas de modelos cerrados. Se aplicaron pesos de clase para temas raros, y la parada temprana y el umbral se eligieron sobre el 20 % de datos más recientes (1.994 textos). El dataset completo es público y el script `train.py` (numpy + PyTorch, CPU) reproduce los pesos de forma exacta. Una variante 0.4 con lectura directa de 5.000 palabras (337.211 pesos) no superó a la 0.3 de forma consistente y fue descartada.

## Capacidades

- Clasificación multi-etiqueta de temas de IA en 17 categorías: modelos de lenguaje, machine learning, evaluación, agentes, multimodal, seguridad, aprendizaje por refuerzo, RAG y recuperación, robótica, hardware, tooling, sanidad, negocio, automatización, política y regulación, código abierto y educación.
- Asignación de hasta tres temas por texto, solo cuando son el asunto principal y no una herramienta secundaria (un artículo que usa ChatGPT para corregir ensayos se etiqueta como `education`, no como `llm`).
- Salida de probabilidad por cada uno de los 17 temas, además de la selección final, lo que permite umbrales personalizados.
- Procesamiento por lotes mediante líneas JSON en stdin (`{"title": ..., "text": ...}`).
- Aceptación de vectores precalculados de 768 dimensiones (`--vectors file.npy`), eliminando la dependencia de Ollama.
- Inferencia en CPU con solo numpy y la biblioteca estándar de Python para la red; el coste dominante es el cálculo del embedding.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Etiquetado automático de feeds de arXiv: el modelo clasifica abstracts de cs.AI en las 17 categorías para construir un lector personalizado o un sistema de alertas; la recall de 0,803 frente a las categorías oficiales de arXiv lo hace adecuado para filtrado por tema.
- Curación de boletines y resúmenes de noticias de IA: dado un conjunto de titulares y artículos de blogs de empresas, Fiszka asigna temas para agrupar y priorizar el contenido antes de la revisión humana.
- Enrutamiento en pipelines de datos: como clasificador de microsegundos en CPU, puede insertarse en un pipeline que ya calcula embeddings de EmbeddingGemma 2 para separar textos de política, negocio o robótica hacia colas o revisores distintos.
- Construcción de datasets etiquetados: al ser reproducible y de pesos abiertos, sirve como etiquetador base para generar conjuntos de entrenamiento o para comparar con etiquetados de modelos docentes.
- Demo interactiva en navegador: el modelo se recalcula en el cliente sobre textos seleccionados, lo que permite integrarlo en herramientas educativas o de exploración de corpus sin backend de inferencia.
- Investigación sobre clasificación con embeddings: al publicarse el dataset, los vectores y el script de entrenamiento, es una referencia reproducible para estudiar cabezas de clasificación sobre embeddings con etiquetas generadas por LLM.
- Filtrado de seguridad y política en flujos de monitorización: la categoría `policy` y `security` permiten separar textos regulatorios o de seguridad para su revisión específica.

## Benchmarks y rendimiento

Evaluación contra temas asignados manualmente por el autor del laboratorio, sobre textos no vistos durante el entrenamiento.

| Conjunto de prueba | Textos | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Conjunto etiquetado a mano 1 | 75 | 0,458 | 0,575 | 0,510 |
| Conjunto etiquetado a mano 2 (textos más recientes) | 83 | 0,538 | 0,571 | 0,554 |
| Artículos de arXiv frente a sus categorías oficiales | 2.522 | no disponible | 0,803 | no disponible |

Para contextualizar, en el conjunto 2 las etiquetas de los propios docentes obtuvieron F1 0,508 (ambos docentes) y 0,559 (solo DeepSeek). La comparación con Gemini 3.5 Flash Lite en el conjunto 1 arrojó F1 0,342 (precision 0,295, recall 0,407) frente a 0,510 de Fiszka, aunque el autor advierte que las etiquetas de Gemini provienen de un prompt propio y de una lista anterior de 13 temas sin `business` ni `policy`, por lo que parte de la diferencia se debe a temas que Gemini nunca recibió. La versión 0.4 obtuvo 0,486 en el conjunto 1 y 0,580 en el conjunto 2, un empate global.

## Requisitos de hardware

- La red de 252.194 pesos ocupa aproximadamente 1 MB en float32, por lo que la inferencia de la cabeza no requiere GPU.
- El coste computacional dominante es el embedding de EmbeddingGemma 2 (270M), que puede ejecutarse en CPU mediante Ollama o en GPU para mayor throughput.
- No se especifican GPU recomendadas; el modelo está diseñado para CPU y para entornos sin acelerador.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, siempre que se disponga del modelo de embeddings.
- Opciones de despliegue: script `fiszka.py` con numpy y la biblioteca estándar, Ollama para el embedding (`embeddinggemma-2:270m`), o vectores precalculados en `.npy` para evitar el modelo de embeddings.
- Latencia: microsegundos por texto en la red; el embedding es la parte lenta. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiszka 0.3 | 252.194 (cabeza) + EmbeddingGemma 2 270M | texto truncado a 4.000 caracteres | Clasificación multi-etiqueta de temas de IA | Apache 2.0 | Hugging Face, demo web |
| Gemini 3.5 Flash Lite (referencia del autor) | no disponible | no disponible | LLM generativo usado para etiquetado | propietaria | API de Google |
| DeepSeek V4.1 Flash 1017 (docente) | no disponible | no disponible | LLM generativo usado como docente | MIT | pesos abiertos |
| NVIDIA Nemotron 3.5 Lightning (docente) | no disponible | no disponible | LLM generativo usado como docente | OpenMDW 1.1 | pesos abiertos |

No se dispone de datos de benchmarks comparables de otros clasificadores de temas de IA de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Un solo annotador etiquetó los conjuntos de prueba, con baja consistencia propia en los temas `llm`, `evaluation`, `agents` y `open-source`.
- Los conjuntos de prueba son pequeños (75 y 83 textos), por lo que las diferencias inferiores a aproximadamente 0,05 en F1 no son significativas.
- El modelo solo soporta inglés; los textos en otros idiomas no están cubiertos.
- La calidad está limitada por la de las etiquetas docentes: el autor indica que el techo es la calidad de las etiquetas, no el tamaño de la red.
- Los textos de menos de 200 caracteres no reciben ningún tema, y la entrada se trunca a 4.000 caracteres, por lo que se pierde información en documentos largos.
- Riesgo de alucinación de temas: al ser un clasificador, puede asignar temas con probabilidad ≥ 0,5 que no sean el asunto principal; la precision medida (0,458–0,538) refleja falsos positivos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo de embeddings subyacente (EmbeddingGemma 2) tiene sus propias condiciones que deben verificarse por separado.
- La fecha de creación del repositorio (2026) y las referencias a modelos como DeepSeek V4.1 Flash o Nemotron 3.5 deben tratarse con cautela; no se dispone de verificación independiente de estos datos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aipoc-lab/fiszka
- Dataset de entrenamiento: https://huggingface.co/datasets/aipoc-lab/fiszka-dataset
- Demo en vivo: https://aipoclab.creativeaidrivenpm.com/en/fiszka
- Página del proyecto: https://ch3sh1r3xx11.github.io/fiszka/
- Laboratorio: https://aipoclab.creativeaidrivenpm.com/
- Web del autor: https://creativeaidrivenpm.com/
