# frankmorales2020/gemma-4-e4b-unesco-optimized-router-v2

## Resumen

`frankmorales2020/gemma-4-e4b-unesco-optimized-router-v2` es un checkpoint de router de clasificación de texto publicado por el usuario frankmorales2020 sobre el modelo congelado Gemma-4-E4B en cuantización Q4_K_M (archivo `gemma4_unesco_Q4_K_M.gguf`). No es un modelo de lenguaje nuevo ni un fine-tuning del mismo: es un clasificador de nivel de clase (126 clases repartidas en 13 tareas de texto) que opera sobre los embeddings de la última capa del modelo base, usando la distancia de Mahalanobis agrupada por etapas con precisión de Ledoit-Wolf y una selección de clase por vecino más cercano (`pool_maha`).

El propósito declarado es el aprendizaje continuo sin identificador de tarea (task-free continual learning): el router debe clasificar correctamente la tarea actual sin que se le indique a qué tarea pertenece cada texto, manteniendo un rendimiento alto en la última tarea y un olvido bajo en las anteriores. En la evaluación publicada alcanza ACC 78,55 %, FGT 5,33 % y 86,40 % en la última tarea, cumpliendo la regla TOPO-2026 (última tarea ≥ 85 y FGT ≤ 10). Es relevante porque demuestra que un router ligero sobre un LLM congelado de 4 bits puede ejecutarse en un portátil de 8 GB de RAM.

El repositorio pesa 0,2 GB e incluye el checkpoint del router (`router_v2_gguf.safetensors`), su configuración, un archivo de intervalos bootstrap y un loader de Python (`router_v2_gemma.py`). No se publican parámetros, contexto ni licencia del modelo base en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Router de clasificación (distancia de Mahalanobis agrupada, `pool_maha`) sobre embeddings de la última capa de un LLM congelado (Gemma-4-E4B, GGUF Q4_K_M) |
| Parámetros totales | No disponible (del router); del modelo base no disponible |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El modelo base se distribuye en Q4_K_M (GGUF, 4 bits); el router usa safetensors en float64 para las estadísticas de clase |
| Idiomas soportados | No disponible (las 13 tareas de evaluación son en inglés) |
| Licencia | No disponible |
| Formato de pesos | GGUF (modelo base) y safetensors (checkpoint del router: `router_v2_gguf.safetensors`) |
| Dimensión de features | 5120 (media y estado del último token de la última capa) |
| Clases | 126 clases en 13 tareas |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

El componente publicados es un router de nivel de clase, no un modelo generativo. Toma un texto por llamada, extrae del modelo base congelado la media y el estado del último token de la última capa (vector de 5120 dimensiones) y calcula la distancia de Mahalanobis agrupada por etapas (`pool_maha`) frente a las medias de clase almacenadas, usando una matriz de precisión de Ledoit-Wolf calculada por etapas. La clase predicha es la más cercana. No hay cabezas por tarea ni parámetros del LLM que se entrenen: el modelo base permanece congelado y el "olvido" (FGT) proviene únicamente de las estadísticas de clase congeladas del router.

La evaluación cubre 13 tareas de texto (AG News, SST-2, DBpedia-14, Emotion, Enron spam, IMDB, TREC, BBC, Subjectivity, Yelp, Banking77, Rotten Tomatoes y Amazon) con 126 clases en total, sin identificador de tarea en la inferencia. El router se seleccionó en validación con el criterio FGT ≤ 7 y última tarea ≥ 85. Los resultados corresponden a un único modelo fijo, sin semillas múltiples, y los intervalos bootstrap cubren solo el ruido de muestreo de los textos de test. El checkpoint se validó de extremo a extremo desde texto bruto a través del GGUF, y la precisión en vivo coincide con la guardada en las 13 tareas.

## Capacidades

- Clasificación de texto en 126 clases pertenecientes a 13 tareas distintas (noticias, sentimiento, spam, emoción, intención bancaria, reseñas, etc.).
- Aprendizaje continuo sin identificador de tarea (task-free): el router infiere la clase sin conocer a qué tarea pertenece el texto.
- Predicción con margen entre clases (el ejemplo de uso muestra las clases más cercanas y el margen entre ellas).
- Ejecución sobre el modelo base en cuantización Q4_K_M, lo que permite inferencia en CPU y en equipos con poca memoria.
- No es un modelo generativo: no produce texto libre, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades de visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (las tareas evaluadas son en inglés).

## Casos de uso

- Enrutado de documentos en pipelines de datos: clasificar automáticamente noticias, reseñas o correos entrantes en las 126 clases cubiertas para dirigirlos a colas o modelos especializados, sin necesidad de etiquetar la tarea de origen.
- Filtrado de spam y abuso en correo: la tarea Enron spam del benchmark (97 % de precisión) muestra que el router puede separar spam de correo legítimo en un flujo continuo de mensajes.
- Moderación y análisis de sentimiento en reseñas: las tareas IMDB, SST-2, Yelp, Rotten Tomatoes y Amazon permiten clasificar polaridad y temática de reseñas de producto y cine en producción con un modelo de 4 bits.
- Clasificación de intención en banca y atención al cliente: la tarea Banking77 (79 % de precisión) sirve para enrutar consultas de usuarios a departamentos o respuestas predefinidas.
- Etiquetado de temas en medios y boletines: las tareas AG News, BBC y DBpedia-14 permiten categorizar artículos y entradas enciclopédicas en un flujo editorial continuo.
- Investigación en aprendizaje continuo: el checkpoint sirve como referencia reproducible para comparar métodos de router sin tarea (TOPO-2026) sobre un LLM congelado en cuantización de 4 bits.
- Despliegue en portátil o edge: el autor reporta ejecución en un MacBook Air de 8 GB de memoria (74,2 % en una comprobación de 400 textos) y en una GPU Colab L4 (74,0 %), lo que permite prototipar clasificación local sin servidor.

## Benchmarks y rendimiento

Resultados de test sin identificador de tarea, publicados por el autor:

| Métrica | Valor | Intervalo bootstrap 95 % |
|---|---|---|
| ACC | 78,55 % | 77,9 – 79,2 |
| FGT | 5,33 % | 5,1 – 5,9 |
| Última tarea (M) | 86,40 % | 84,2 – 88,5 |
| P(última tarea ≥ 85) | 0,901 | — |
| TOPO-2026 (última tarea ≥ 85 y FGT ≤ 10) | certificado | — |

Precisión final por tarea (%): A 90 | B 44 | C 97 | D 63 | E 97 | F 82 | G 92 | H 94 | I 58 | J 90 | K 79 | L 49 | M 86.

Comprobaciones en vivo reportadas por el autor: 74,0 % en 400 textos sobre GPU Colab L4 y 74,2 % en CPU sobre un MacBook Air de 8 GB de memoria.

## Requisitos de hardware

- VRAM estimada para el modelo base en Q4_K_M: no disponible de forma explícita; el autor reporta ejecución en un MacBook Air de 8 GB de memoria en CPU, lo que indica que el GGUF de 4 bits cabe en ese presupuesto junto con el router.
- GPU recomendadas: el autor verificó una GPU Colab L4; no se publican requisitos mínimos ni recomendaciones adicionales.
- Cabe en GPU de consumo: sí, según la prueba en CPU con 8 GB de memoria; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: `llama-cpp-python` (requerido por el loader), librería `llama.cpp` declarada en el repo; el router se carga con `RouterV2Gemma.from_hub()` desde `router_v2_gemma.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se publican métricas de routers alternativos ni de otros checkpoints de la misma serie). No disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: solo clasifica textos en las 126 clases de las 13 tareas cubiertas; fuera de ese espacio de clases no ofrece una salida fiable.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el router siempre asigna una de las 126 clases aunque el texto no pertenezca a ninguna, sin mecanismo de rechazo documentado.
- El rendimiento varía mucho por tarea: la tarea B obtiene 44 % y la tarea L 49 %, frente a 97 % en C y E; no debe asumirse precisión uniforme.
- Los resultados provienen de un único modelo fijo, sin semillas múltiples; los intervalos bootstrap solo cubren el ruido de muestreo de los textos de test, no la variabilidad de entrenamiento.
- El modelo base es un GGUF de 4 bits (Q4_K_M): la cuantización introduce pérdida de precisión frente a pesos de mayor precisión, no cuantificada en la información disponible.
- Idiomas: las 13 tareas evaluadas son en inglés; no hay evidencia publicada de rendimiento en castellano u otros idiomas.
- Licencia: no disponible en la información proporcionada; debe verificarse antes de cualquier uso comercial, tanto del router como del modelo base Gemma-4-E4B.
- Dependencia de `llama-cpp-python` y de descargar el GGUF base desde otro repositorio (`frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-04; se trata de un artefacto de investigación reciente y poco validado por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-router-v2
- Modelo base (GGUF): https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF
- Archivos del router: `router_v2_gguf.safetensors`, `router_v2_gguf_config.json`, `bootstrap_ci.json`, `router_v2_gemma.py` (en el repositorio anterior)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
