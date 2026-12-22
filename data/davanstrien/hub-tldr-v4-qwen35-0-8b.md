# davanstrien/hub-tldr-v4-qwen35-0.8b

## Resumen

`hub-tldr-v4-qwen35-0.8b` es un modelo de 0,85 mil millones de parametros desarrollado por davanstrien, obtenido por destilacion de `Qwen/Qwen3.5-27B` sobre `Qwen/Qwen3.5-0.8B` mediante el `DistillationTrainer` de TRL 1.20.0. Su tarea es muy concreta: generar un resumen de una sola frase en ingles (maximo 45 palabras) a partir de los metadatos de un repositorio del Hugging Face Hub y de los primeros 3000 caracteres de su model card o dataset card.

El modelo resuelve un problema de recuperacion de informacion: alimentar indices de busqueda semantica y por palabras clave sobre el Hub, concretamente los proyectos `hf find`, `davanstrien/search-v3-embeddings` y `librarian-bots/huggingface-semantic-search`. Ademas, cuando la card es una plantilla vacia o un stub autogenerado sin contenido informativo, devuelve la cadena `NOT ENOUGH INFORMATION` en lugar de inventar una descripcion.

Su relevancia practica radica en que se ejecuto sobre 1.519.010 cards publicas del Hub (650.299 de datasets y 868.711 de modelos) en 4 GPU RTX PRO 6000 con vLLM 0.35.0, generando 905.903 resumenes y rechazando unas 613.000 cards vacias o de plantilla. La arquitectura subyacente, tamano y contexto del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Qwen/Qwen3.5-0.8B`, tipo `qwen3_5`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tamano del repositorio de 5,1 GB, 240 descargas y 0 likes en el momento de la consulta. El checkpoint en `bfloat16` ocupa aproximadamente 1,7 GB.

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `Qwen/Qwen3.5-0.8B`, destilado a partir del modelo profesor `Qwen/Qwen3.5-27B` con el `DistillationTrainer` de TRL 1.20.0. Los datasets de entrenamiento declarados son `librarian-bots/dataset_cards_with_metadata` y `librarian-bots/model_cards_with_metadata`, ambos centrados en cards del Hugging Face Hub con sus metadatos asociados.

El prompt de inferencia (version v4.0) define un protocolo estricto: se elimina el frontmatter YAML, se trunca el cuerpo de la card a 3000 caracteres, se limitan las listas de tags a 1200 caracteres y las de idiomas o tareas a 240, y se desactiva el modo de razonamiento (`enable_thinking=False`). Se pide exactamente una frase en texto plano de 45 palabras como maximo, sin markdown ni saltos de linea, que empiece directamente por la sustancia y preserve literalmente nombres distintivos de repositorios, datasets, modelos y benchmarks. La evaluacion se realizo con decodificacion greedy (`temperature=0.0`, `max_tokens=128`).

## Capacidades

- Generacion de resumenes de una sola frase en ingles a partir de metadatos estructurados y del prefijo de una card.
- Extraccion y preservacion de identificadores distintivos: nombres de repositorio, dataset, modelo, benchmark y coleccion.
- Deteccion de cards de baja calidad: devuelve `NOT ENOUGH INFORMATION` ante plantillas vacias, stubs autogenerados, plantillas con `[More Information Needed]` y espejos de cuantizacion GGUF.
- Salida controlada en formato: una frase, puntuacion terminal, sin markdown, sin saltos de linea, sin trigramas repetidos y sin bloques de etiquetas think filtrados.
- Capacidad de rechazo selectivo con cero falsos rechazos en el conjunto canonico y GLAM evaluado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modo de razonamiento se desactiva explicitamente en produccion.

## Casos de uso

- Indexacion semantica del Hugging Face Hub: el modelo genera el resumen de cada card que despues se embebe y se indexa en `davanstrien/search-v3-embeddings` y `librarian-bots/huggingface-semantic-search`, permitiendo busqueda por similitud sobre mas de 900.000 repositorios.
- Busqueda por palabras clave desde linea de comandos: `hf find` utiliza estos resumenes como texto indexable, de modo que los nombres propios de modelos, datasets y benchmarks quedan recuperables por coincidencia literal.
- Filtrado de ruido en catalogos de modelos: al rechazar cards vacias o de plantilla, el modelo reduce la proporcion de resultados con cero descargas en el conjunto de evaluacion de `hf find` del 30,3 % al 9,0 % sin aplicar ningun prior de popularidad.
- Curacion de colecciones GLAM y de nicho: el modelo mantiene un 95,0 % de retencion de identificadores en el subconjunto de galerias, bibliotecas, archivos y museos, lo que permite describir repositorios pequenos y poco populares que otros modelos resumen de forma generica.
- Generacion masiva de descripciones para pipelines de datos: con vLLM y `saturate` se procesaron 1.519.010 cards en unos 53 minutos con 4 GPU RTX PRO 6000, a 145-173 cards por segundo y GPU, con un coste aproximado de 9,80 dolares y cero filas fallidas.
- Control de calidad de model cards: el modelo puede ejecutarse sobre repositorios propios para detectar cards que no describen su contenido y marcarlas como incompletas antes de publicarlas.
- Enriquecimiento de metadatos para motores de busqueda internos: cualquier organizacion con un catalogo de repositorios puede reutilizar el formato de prompt v4.0 para producir descripciones uniformes de una frase.

## Benchmarks y rendimiento

Evaluacion sobre 178 cards reservadas del Hub (datasets y modelos), sin solapamiento de propietario ni `repo_id` con el conjunto de entrenamiento. El constructor de prompts descarta todo propietario presente en el benchmark antes del muestreo.

| Metrica | `hub-tldr-v3-lfm25-350m` | `Qwen/Qwen3.5-27B` (profesor) | `hub-tldr-v4-qwen35-0.8b` |
|---|---:|---:|---:|
| Formato correcto (Shape OK) | 97,2 % | 98,0 % | 98,1 % |
| Retencion de identificadores, canonico + GLAM (n=80) | 77,5 % | 86,2 % | 91,2 % |
| Retencion de identificadores, solo GLAM de nicho (n=40) | 87,5 % | 85,0 % | 95,0 % |
| Rechazo de stubs, subconjunto de baja calidad (n=50) | 0,0 % | 44,0 % | 40,0 % |
| Falsos rechazos, canonico + GLAM (n=80) | 0,0 % | 0,0 % | 0,0 % |
| Fidelidad, media de `p_faithful` (juez `LiquidAI/d1-2B`) | 0,613 | 0,755 | 0,778 |
| Resumenes infieles (`p_faithful < 0,5`) | 30,7 % | 13,0 % | 12,2 % |

Definiciones y notas de la evaluacion:

- Formato correcto: una frase, 50 palabras o menos, puntuacion terminal, sin markdown, sin saltos de linea, sin trigramas repetidos y sin bloques de etiquetas think filtrados.
- Retencion de identificadores: proporcion de resumenes que conservan un nombre distintivo presente en los metadatos o en la card, sobre 40 repositorios populares canonicos y 40 repositorios de nicho o GLAM con pocas descargas.
- Fidelidad: puntuada por `LiquidAI/d1-2B` frente a la entrada exacta de metadatos y card truncada, sobre todos los resumenes no rechazados (176 para v3 con 2 errores de peticion, 154 para el profesor y 156 para este modelo). Los rechazos no se puntuan. El estudiante supera ligeramente al profesor de 27B porque se mantiene mas cerca del prefijo de 3000 caracteres en lugar de completar hechos desde su memoria parametrica.
- Subconjunto de baja calidad (50 cards): 16 stubs autogenerados, 9 plantillas con `[More Information Needed]`, 6 plantillas vacias, 4 espejos GGUF o de cuantizacion y 15 repositorios de baja confianza adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en `bfloat16` para los pesos; en la practica, entre 2 y 4 GB adicionales para la cache KV y el overhead del runtime, dependiendo de la longitud de contexto y del tamano de lote.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU de consumo moderna. En la ejecucion de produccion documentada se usaron 4 GPU RTX PRO 6000, pero no son necesarias para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070 o superiores). Tambien es viable en CPU con cuantizacion, aunque no se publican pesos GGUF en el repositorio.
- Opciones de despliegue: vLLM 0.35.0 es el runtime empleado en la ejecucion de produccion; tambien es compatible con el pipeline `text-generation` de Transformers. No se documentan conversiones a GGUF, Ollama ni TGI.
- Latencia y throughput: 145-173 cards por segundo y GPU con vLLM y ventana adaptativa en la ejecucion sobre 1.519.010 cards, con 4 GPU en paralelo y un tiempo total de unos 53 minutos. No se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retencion de identificadores (canonico + GLAM) | Rechazo de stubs | Fidelidad media | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| `hub-tldr-v4-qwen35-0.8b` | 852.985.920 | no disponible | 91,2 % | 40,0 % | 0,778 | Apache-2.0 | Hugging Face Hub |
| `hub-tldr-v3-lfm25-350m` | no disponible (aprox. 350M por el nombre) | no disponible | 77,5 % | 0,0 % | 0,613 | no disponible | Hugging Face Hub |
| `Qwen/Qwen3.5-27B` (profesor) | 27B | no disponible | 86,2 % | 44,0 % | 0,755 | no disponible | Hugging Face Hub |

El modelo de 0,85B supera al profesor de 27B en retencion de identificadores (91,2 % frente a 86,2 %, y 95,0 % frente a 85,0 % en el subconjunto GLAM) y en fidelidad media (0,778 frente a 0,755), con un coste de rechazo de stubs ligeramente inferior (40,0 % frente a 44,0 %). Frente a la version anterior de 350M, la mejora es sustancial en todas las metricas, especialmente en el rechazo de stubs, que pasa del 0,0 % al 40,0 %.

## Limitaciones y advertencias

- Idioma: el modelo solo esta entrenado y evaluado en ingles; no hay datos sobre su comportamiento en castellano u otros idiomas.
- Ambito de aplicacion muy restringido: esta especializado en resumir cards del Hugging Face Hub con el formato de prompt v4.0; fuera de ese dominio su calidad no esta caracterizada.
- Tasa de rechazo de stubs del 40,0 %: de las 50 cards de baja calidad del conjunto de evaluacion, el modelo rechaza 20, por lo que 30 cards de baja calidad reciben un resumen. El profesor alcanza el 44,0 %, de modo que el estudiante es ligeramente menos conservador.
- Riesgo de alucinacion: aunque la fidelidad media es de 0,778, un 12,2 % de los resumenes no rechazados obtienen `p_faithful < 0,5` segun el juez `LiquidAI/d1-2B`, lo que indica que una parte de las salidas puede contener afirmaciones no respaldadas por la card.
- Truncado de entrada: solo se utilizan los primeros 3000 caracteres del cuerpo de la card, y las listas de tags, idiomas y tareas se limitan a 1200 y 240 caracteres respectivamente; la informacion situada mas alla de esos limites se pierde.
- El modo de razonamiento debe desactivarse explicitamente (`enable_thinking=False`); en caso contrario pueden aparecer bloques de etiquetas think que rompen el formato de una frase.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3.5-0.8B` y de los datasets de entrenamiento antes de un despliegue en produccion.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, por lo que el despliegue en entornos sin GPU requiere conversion manual.
- El repositorio ocupa 5,1 GB frente a los 1,7 GB de los pesos en `bfloat16`, lo que sugiere la presencia de artefactos adicionales no detallados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/hub-tldr-v4-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de cards de datasets: https://huggingface.co/datasets/librarian-bots/dataset_cards_with_metadata
- Dataset de cards de modelos: https://huggingface.co/datasets/librarian-bots/model_cards_with_metadata
- Indice de embeddings de busqueda: https://huggingface.co/datasets/davanstrien/search-v3-embeddings
- Demo de busqueda semantica: https://huggingface.co/spaces/librarian-bots/huggingface-semantic-search
- Repositorio `hf find`: https://github.com/davanstrien/hf-find
- Repositorio `saturate`: https://github.com/davanstrien/saturate
- Paper referenciado en los tags (arXiv 2211.12979): https://arxiv.org/abs/2211.12979
