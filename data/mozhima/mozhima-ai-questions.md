# mozhima/mozhima-ai-questions

## Resumen

mozhima-ai-questions es una distribucion cuantizada en 8 bits, en formato GGUF para llama.cpp, del modelo de embeddings intfloat/multilingual-e5-small. La publica el usuario mozhima como artefacto auxiliar de la aplicacion Mozhima, que la descarga en el dispositivo cuando el usuario activa la funcion "Mozhima AI" para identificar que pregunta ha formulado una persona a partir de su representacion vectorial.

El modelo no genera texto ni responde preguntas: convierte una frase en un vector de 384 dimensiones que se usa para similitud semantica (pipeline sentence-similarity y feature-extraction). Su relevancia practica es acotada: sirve como pieza de infraestructura para clasificacion o recuperacion semantica local, con 117.505.920 parametros y unos 0,1 GB de tamano en el repositorio.

La ficha se elabora a partir de los metadatos publicados en el Hub y de la model card; no se dispone de informacion sobre entrenamiento propio, benchmarks ni evaluaciones independientes de esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder del linaje multilingual-e5-small (familia E5); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 117.505.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8 (8 bits) en GGUF; el archivo entregado es `mozhima-e5-small-q8.gguf` |
| Idiomas soportados | Ingles (en), hindi (hi), kannada (kn) |
| Licencia | MIT |
| Formato de pesos | GGUF (132.441.600 bytes, MD5 `a9f0b1d49d11fdf1a22488b0e3032ae8`) |

## Arquitectura y entrenamiento

La model card indica que se trata de intfloat/multilingual-e5-small (licencia MIT) en 8 bits y en formato GGUF para llama.cpp. No se indica que los pesos se hayan entrenado de nuevo: la unica modificacion declarada es la correccion del divisor de palabras ("word splitter") dentro del archivo, para que llama.cpp tokenice igual que el modelo original.

De la model card del modelo base no se ha incluido informacion detallada sobre composicion del dataset, numero de tokens, tecnicas de entrenamiento contrastivo, RLHF o DPO. Tampoco se documenta ningun tipo de decodificacion especulativa ni atencion lineal. La salida es un vector de 384 dimensiones por frase; el modelo no produce texto.

## Capacidades

- Generacion de embeddings de frases: transforma una oracion en un vector de 384 numeros para tareas de similitud semantica y feature-extraction.
- Clasificacion por similitud: permite asignar una consulta a una categoria comparando su vector con vectores de referencia.
- Recuperacion semantica: utilizable como componente de busqueda por significado en conjuntos de frases o preguntas predefinidas.
- Multilingue limitado a ingles, hindi y kannada.
- Modo local: la model card senala que la inferencia se ejecuta en el dispositivo de la familia, sin enviar datos al exterior.
- Integracion via llama.cpp y GGUF, con tag endpoints_compatible en el Hub.
- No dispone de: generacion de texto, tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Identificacion de preguntas en la aplicacion Mozhima: tal como declara la card, el modelo sirve para que la app entienda a que pregunta se refiere el usuario; se compara el embedding de la consulta con los de las preguntas disponibles y se selecciona la de mayor similitud.
- Clasificador de consultas sanitarias o de cuidados familiares: agrupar preguntas entrantes en categorias cerradas (sintomas, medicacion, vacunas, guarderia) mediante embeddings y un umbral de similitud coseno, sin generar texto libre.
- Busqueda semantica sobre un FAQ cerrado: indexar las respuestas de un FAQ en un indice de 384 dimensiones y recuperar la mas cercana a la consulta, evitando que el sistema invente contenido nuevo.
- Deduplicacion de consultas: detectar preguntas repetidas o casi identicas en una base de datos registrada, reduciendo manualmente las entradas repetidas.
- Enrutado local en aplicaciones sin conexion: dado su tamano reducido en Q8 (132 millones de bytes), es viable integrarlo en apps moviles o de escritorio que necesiten clasificar intenciones sin llamar a una API externa.
- Filtro previo en un pipeline de RAG: calcular embeddings de fragmentos y preguntas para seleccionar los candidatos relevantes antes de pasar los textos a un LLM generativo, siempre que el idioma este entre en, en hindi o en kannada.
- Soporte multilingue en mercados especificos: comparar preguntas en hindi o kannada con respuestas de referencia, algo relevante si la base de conocimiento contiene ese conjunto de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones sobre MTEB, retrieval, STS ni ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en pesos Q8, mas memoria intermedia para el encoder; con un margen razonable, menos de 0,5 GB en la mayoria de configuraciones.
- GPU recomendadas: al ser un modelo inferior a 150 M de parametros, funciona en cualquier GPU moderna; tambien en CPU sin problema. No se requiere A100, H100 ni GPU de gama alta.
- Cabe en GPU de consumo: si, incluidas tarjetas muy economicas, y en portatiles con CPU integrada.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF; el Hub marca el modelo como endpoints_compatible. Se desconoce si esta disponible en Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. La documentacion no aporta mediciones de velocidad ni de tokens por segundo (tarea no aplicable al no generar texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mozhima/mozhima-ai-questions | 117.505.920 | No disponible | Embedding 384 dims (GGUF Q8) | MIT | Hugging Face; 0 descargas, 0 likes |
| intfloat/multilingual-e5-small | No disponible en la informacion | No disponible | Embedding (formato original del Hub) | MIT | Hugging Face, modelo base |
| Otras alternativas del linaje E5 | No disponibles | No disponibles | Embedding | No disponible | No disponible en la informacion proporcionada |

La unica comparativa solida es con el modelo base, del que esta variante se distingue por la cuantizacion Q8 y por la correccion declarada del tokenizador dentro del archivo GGUF. No se aportan datos de rendimiento que permitan otra comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo no genera texto ni da consejo medico; la propia card advierte de que no produce recomendaciones sanitarias.
- Puede malinterpretar una pregunta; la card indica que en la aplicacion el usuario ve que pregunta se ha entendido, por lo que no debe usarse como unico mecanismo de decision.
- Idiomas limitados a ingles, hindi y kannada: no hay evidencia publicada en la informacion proporcionada de soporte en castellano ni en otras lenguas.
- Sesgos: no disponibles en la informacion proporcionada; al ser solo un vectorizador, hereda los sesgos del corpus de entrenamiento del modelo base, que no se documenta.
- Riesgo de alucinacion: no aplica de forma directa porque no genera texto, pero si puede producir falsos positivos de similitud si se fija un umbral inadecuado.
- Restriccion de licencia: MIT, permite uso comercial con atribucion y manteniendo el aviso de licencia.
- Integridad del archivo: la card exige verificar los 132.441.600 bytes y el MD5 `a9f0b1d49d11fdf1a22488b0e3032ae8`, y advierte de que nunca debe reemplazarse el archivo, solo anadir uno nuevo con otro nombre; cualquier alteracion afecta a las apps instaladas.
- Repositorio sin traccion publica: 0 descargas y 0 likes en el Hub, y actualizaciones apenas tres minutos posteriores a la creacion, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documenta la longitud de contexto, el esquema de atencion ni la ventana maxima admitida por esta variante GGUF; conviene validarla antes de usarla con frases largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mozhima/mozhima-ai-questions
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Licencia MIT: https://opensource.org/license/mit
