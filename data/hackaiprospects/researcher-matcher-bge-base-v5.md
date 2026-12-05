# hackaiprospects/researcher-matcher-bge-base-v5

## Resumen

Researcher matcher (base-v5llm-synsup-e5) es un modelo de embeddings de frases (bi-encoder) desarrollado por el usuario hackaiprospects para una tarea muy concreta: emparejar el perfil y objetivo de un usuario (buscar colaboracion, supervisor o empleo) con perfiles de investigadores almacenados en una base de datos. El modelo proyecta ambos tipos de texto a un mismo espacio vectorial, de modo que los mejores candidatos se obtienen por similitud de vecinos mas cercanos. Se construye como un fine-tuning del conocido `BAAI/bge-base-en-v1.5`, un transformer BERT de 109 millones de parametros, lo que lo situa en la gama "base" y lo hace ligero para despliegue en CPU o GPU modestas.

La relevancia del modelo es acotada pero clara: no es un modelo generativo de proposito general, sino un componente de recuperacion (retrieval) dentro de un sistema de recomendacion de investigadores. Resuelve el problema de la busqueda semantica entre un texto de consulta libre y fichas estructuradas de investigadores, algo que un modelo generico de embeddings hace peor porque no captura la intencion especifica de "busco supervisor" frente a "busco colaborador". El autor reporta metricas de recall sobre un conjunto de test congelado de 380 eventos reales y 4.823 investigadores.

El modelo se publica con muy poca documentacion adicional: sin licencia declarada, sin lista de idiomas y sin resultados de benchmarks estandar. Su interes practico depende de que el usuario reproduzca exactamente el pipeline de renderizado de textos del proyecto original, ya que el modelo fue entrenado con un formato de entrada especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (bi-encoder), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base bge-base-en-v1.5 admite 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers/transformers) |
| Idiomas soportados | No disponibles (el modelo base es principalmente ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | No disponible (el modelo base bge-base-en-v1.5 produce 768 dimensiones; el autor no lo confirma) |
| Funcion de similitud | Producto escalar sobre embeddings normalizados (similitud coseno) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT: codifica por separado el texto del usuario y el texto del investigador, y la puntuacion de afinidad es el producto escalar de sus embeddings normalizados. Esta arquitectura permite precalcular los embeddings de todos los investigadores y hacer busquedas por vecino mas cercano en tiempo de consulta, lo que es eficiente para catalogos de miles de perfiles (el test usa 4.823 investigadores).

El entrenamiento se realizo sobre 5.846 filas del fichero `train_v5_llm_synsup.jsonl`, durante 5.0 epocas con learning rate 2e-05, usando `CachedMNRL` (Multiple Negatives Ranking Loss con cache) y negativos duros. El nombre del modelo sugiere el uso de supervision sintetica generada por LLM ("llm_synsup") y de la variante de entrenamiento "e5". No se detalla la composicion exacta del dataset ni si hubo etapas adicionales de alineacion.

Una innovacion practica relevante es que el modelo no opera sobre texto libre sin procesar: espera que las entradas se rendericen con funciones especificas del proyecto (`embedding/stored_profiles.py::render_stored` para investigadores y `embedding/views.py::render_query` para usuarios). Esto significa que el formato de entrada forma parte del contrato del modelo y debe replicarse para obtener el rendimiento reportado.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (feature-extraction).
- Emparejamiento usuario-investigador condicionado al objetivo: colaboracion, supervision o empleo.
- Busqueda por vecino mas cercano sobre catalogos de perfiles precalculados.
- Discriminacion entre intenciones de busqueda distintas (el modelo distingue el tipo de goal en el texto de consulta).
- Integracion con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de recuperacion.
- Capacidades multilingues: no declaradas; el modelo base esta orientado a ingles.

## Casos de uso

- Busqueda de supervisor academico: un estudiante describe su area de interes y su objetivo de doctorado; el sistema codifica la consulta y recupera los investigadores mas afines por similitud coseno sobre embeddings precalculados.
- Recomendacion de colaboradores cientificos: una plataforma de investigacion sugiere coautores potenciales comparando el perfil del usuario con el catalogo de investigadores, usando la metrica recall@15 reportada (0.48 en colaboracion).
- Matching de ofertas de empleo cientifico: portales de empleo academico o industrial usan el modelo para ordenar candidatos investigadores frente a una descripcion de puesto, con recall@100 de 0.62 en el caso de job.
- Motor de descubrimiento dentro de un repositorio institucional: indexar fichas de investigadores y permitir busquedas en lenguaje natural sobre ellas, aprovechando la eficiencia del bi-encoder para catalogos de miles de entradas.
- Filtrado previo en pipelines de recomendacion: usar el modelo como etapa de recuperacion barata (top-100) antes de un re-ranker mas costoso o de una revision humana.
- Deduplicacion y agrupacion de perfiles: los embeddings permiten detectar investigadores con perfiles muy similares o solapados dentro de una base de datos.
- Despliegue como endpoint de embeddings: gracias a la compatibilidad con Text Embeddings Inference, puede servirse como microservicio de inferencia para otras aplicaciones internas.

## Benchmarks y rendimiento

El autor publica un test congelado con 380 eventos reales y 4.823 investigadores, midiendo recall@15 y recall@100 por tipo de objetivo:

| Objetivo (n) | recall@15 | recall@100 |
|---|---|---|
| Colaboracion (310) | 0.48 | 0.80 |
| Supervision (36) | 0.61 | 0.83 |
| Empleo (34) | 0.44 | 0.62 |

El propio autor advierte que los valores de rol e indice h almacenados son los actuales, por lo que las puntuaciones historicas del test son algo optimistas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, MTEB u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109 M de parametros); en fp16 alrededor de 0,22 GB. Con activaciones y overhead de runtime, un entorno de 1-2 GB de VRAM es suficiente.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes moderados.
- GPU profesionales (A100, H100) no son necesarias; el cuello de botella en produccion sera la busqueda por vecino mas cercano sobre el catalogo, no el encoder.
- Opciones de despliegue: `sentence-transformers` (referencia del autor), Text Embeddings Inference (tag `text-embeddings-inference`), y servidores de embeddings compatibles con endpoints. No se menciona soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para catalogos de pocos miles de investigadores, el precalculo de embeddings permite respuestas en milisegundos con un indice vectorial adecuado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| researcher-matcher-bge-base-v5 | 109 M | no disponible | Matching usuario-investigador | no disponible | Hugging Face (0 descargas) |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | Embeddings generales en ingles | MIT (segun el modelo base original) | Hugging Face, ampliamente usado |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | Embeddings generales en ingles | MIT (segun el modelo base original) | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | 256 tokens | Embeddings generales rapidos | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa de rendimiento frente a estos modelos no esta disponible: el autor solo reporta recall sobre su propio test congelado, sin comparacion con el modelo base ni con alternativas. La ventaja esperada del fine-tune es la especializacion en la tarea de matching con objetivos, a costa de perder generalidad.

## Limitaciones y advertencias

- El modelo solo funciona correctamente si las entradas se renderizan con las funciones del proyecto original (`render_stored` y `render_query`); usar texto libre puede degradar mucho el rendimiento.
- Las metricas del test son algo optimistas segun el propio autor, porque el rol y el indice h almacenados son valores actuales y no historicos.
- El conjunto de test es pequeno para dos de los objetivos (36 eventos de supervision y 34 de empleo), por lo que esas cifras tienen alta varianza.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no declarados; el modelo base esta orientado a ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de sesgo: al entrenar sobre perfiles de investigadores reales y supervision sintetica, puede reproducir sesgos de genero, institucion o disciplina presentes en los datos.
- No es un modelo generativo: no debe usarse para responder preguntas ni para tareas fuera de la recuperacion semantica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- La fecha de creacion del repositorio (2026-12-05) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia del artefacto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hackaiprospects/researcher-matcher-bge-base-v5
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Libreria sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
