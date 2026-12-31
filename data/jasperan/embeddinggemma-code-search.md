# jasperan/embeddinggemma-code-search

## Resumen

`jasperan/embeddinggemma-code-search` es un fine-tune de `google/embeddinggemma-300m` orientado a busqueda semantica de codigo fuente. Lo publica el usuario jasperan en Hugging Face y esta disenado para que un agente de programacion encuentre el fragmento de codigo relevante a partir de una pregunta en lenguaje natural sobre intencion ("donde reintentamos las llamadas fallidas a herramientas"), no a partir de una consulta sintactica.

El modelo parte de la arquitectura `gemma3_text` de Google con 302.863.104 parametros y embeddings truncables mediante Matryoshka, lo que permite reducir la dimension del vector (768, 256 o 128) renormalizando, con el consiguiente ahorro de almacenamiento y latencia en el indice. El ajuste se realizo sobre un corpus pequeno (240 chunks de un unico repositorio Python) y 800 trazas de recuperacion con grados de relevancia de 0 a 3, usando una perdida de divergencia KL listwise.

Su relevancia practica esta en el rendimiento a dimensiones truncadas: segun la model card, con 128 dimensiones alcanza un recall@5 de 0.722 frente a 0.568 del modelo base, igualando aproximadamente la calidad del base a 256 dimensiones (0.643). Es, por tanto, una pieza util para indices de busqueda de codigo de bajo coste, aunque su validacion se limita a un unico codebase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer `gemma3_text` (modelo de embeddings, base `google/embeddinggemma-300m`) |
| Parametros totales | 302.863.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo distribuye pesos en precision completa, `model.safetensors`, 1.2 GB) |
| Idiomas soportados | no disponible en metadatos; las consultas de entrenamiento son preguntas en ingles |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de ajuste completo (full-parameter) de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 (`gemma3_text`) que produce embeddings de frases con soporte Matryoshka: los vectores pueden truncarse a dimensiones menores (768, 256, 128) y renormalizarse sin reentrenar. El pipeline declarado es `sentence-similarity` y la libreria `sentence-transformers`.

El entrenamiento no uso pares pregunta-codigo hechos a mano, sino "trazas graduadas": para cada pregunta sobre un codebase, 40 chunks candidatos reciben una nota de 0 a 3 segun lo que el agente necesitaba. El corpus son 240 chunks extraidos de un arbol de codigo fuente Python real (un agent-harness), con firmas, docstrings, resumenes de cuerpo AST y contexto de imports, llamadas y co-edicion. En total, 800 trazas (573 de entrenamiento y 227 reservadas), con consultas en lenguaje natural de intencion indirecta. La perdida es una divergencia KL listwise entre el softmax de las similitudes y la distribucion normalizada de notas. El calendario de entrenamiento fue deliberadamente suave: 1 epoca, learning rate 5e-6, ajuste completo; la model card advierte que calendarios agresivos sobrescriben el espacio preentrenado y degradan el recall en el conjunto reservado.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (`feature-extraction`, `sentence-similarity`).
- Busqueda semantica de codigo a partir de preguntas en lenguaje natural sobre intencion, no sobre sintaxis.
- Embeddings truncables Matryoshka a 768, 256 y 128 dimensiones, con renormalizacion posterior.
- Compatibilidad con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; las consultas de entrenamiento son en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda de codigo en agentes de programacion: el agente formula una pregunta de intencion ("donde se reintentan las llamadas a herramientas") y el modelo devuelve los chunks mas proximos del indice, que se inyectan como contexto en el prompt del LLM generador.
- Indices de bajo coste con dimensiones reducidas: truncando los embeddings a 128 dimensiones y renormalizando se reduce el almacenamiento y la latencia de busqueda manteniendo, segun la model card, un recall@5 de 0.722, comparable al modelo base a 256 dimensiones.
- RAG sobre documentacion y codigo de un repositorio interno: indexar firmas, docstrings y resumenes AST de cada modulo para responder preguntas de onboarding o localizacion de funcionalidad.
- Deduplicacion y agrupacion de fragmentos de codigo: usar la similitud coseno entre embeddings para detectar funciones o bloques casi identicos en refactorizaciones o migraciones.
- Enrutado de consultas a modulos: clasificar una pregunta del usuario hacia el paquete o directorio mas probable antes de lanzar una busqueda mas costosa.
- Construccion de un indice hibrido: combinar la recuperacion semantica de este modelo con busqueda lexica (BM25) o con un reranker posterior, como el `tool-output-reranker` del mismo autor.
- Evaluacion de cambios en el codebase: comparar embeddings de chunks antes y despues de un commit para detectar areas afectadas por una modificacion.

## Benchmarks y rendimiento

La model card reporta recall@5 (proporcion de chunks necesarios entre los cinco primeros) sobre 227 consultas reservadas:

| Dimension del embedding (MRL) | Base | Fine-tuned |
|---|---|---|
| 768 | 0.753 | 0.793 |
| 256 | 0.643 | 0.753 |
| 128 | 0.568 | 0.722 |

No se han publicado resultados de benchmarks estandar (MTEB, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 302,9 M de parametros; en precision completa (fp32) ocupa aproximadamente 1,2 GB de pesos, y en fp16/bf16 alrededor de 0,6 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU consumer de gama media (RTX 3060, RTX 4060) lo ejecuta con holgura.
- Cabe en GPU consumer y tambien en CPU para cargas por lotes pequenas, dado el tamano reducido.
- Opciones de despliegue: `sentence-transformers` (libreria declarada), Text Embeddings Inference (TGI, etiqueta `text-embeddings-inference` y `endpoints_compatible`), y despliegue en Hugging Face Inference Endpoints. No se menciona soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (recall@5, 768 d) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jasperan/embeddinggemma-code-search` | 302,9 M | no disponible | 0.793 (en 227 consultas de un codebase Python) | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` (base) | 302,9 M | no disponible | 0.753 (mismas 227 consultas) | Gemma Terms of Use | Hugging Face |
| Otras alternativas de embeddings de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su propio modelo base. No se dispone de datos comparativos frente a otros modelos de embeddings de codigo (por ejemplo, variantes de CodeBERT o modelos de embeddings generales) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre un unico codebase Python de 240 chunks; el propio autor recomienda medirlo en el codigo propio antes de adoptarlo.
- Las consultas de entrenamiento son preguntas en ingles sobre intencion, no consultas en lenguaje natural de otros idiomas ni consultas sintacticas de codigo.
- El conjunto de evaluacion es muy pequeno (227 consultas), por lo que las cifras de recall tienen alta incertidumbre estadistica.
- Riesgo de sobreajuste al estilo de chunks (firmas, docstrings, resumenes AST) del repositorio de entrenamiento; puede degradarse en otros lenguajes o formatos de codigo.
- Licencia Gemma Terms of Use: impone obligaciones especificas para uso comercial y redistribucion; es necesario revisar los terminos antes de integrarlo en produccion.
- No es un modelo generativo: no debe usarse para responder preguntas directamente, solo para recuperar fragmentos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver chunks irrelevantes si la consulta es ambigua o el codebase difiere del dominio de entrenamiento.
- No hay informacion sobre sesgos, idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/embeddinggemma-code-search
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Perfil del autor: https://huggingface.co/jasperan
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelo relacionado (reranker de salidas de herramientas): https://huggingface.co/jasperan/tool-output-reranker
- Modelo relacionado (enrutador de agentes): https://huggingface.co/jasperan/agent-router
- Dataset del reranker: https://huggingface.co/datasets/jasperan/tool-output-reranker-data
- Dataset de decisiones del enrutador: https://huggingface.co/datasets/jasperan/agent-router-decisions
- Demo del reranker: https://huggingface.co/spaces/jasperan/tool-output-reranker-demo
