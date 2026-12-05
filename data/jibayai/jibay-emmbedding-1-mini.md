# JibayAi/jibay-emmbedding-1-mini

## Resumen

Jibay Embedding 1 Mini es un modelo de embeddings de texto desarrollado por JibayAI, disenado para convertir frases en vectores densos de 128 dimensiones utilizables en tareas de similitud semantica, recuperacion de informacion y generacion aumentada por recuperacion (RAG). Se trata de un modelo extremadamente compacto: 31.200 parametros totales, una sola capa de transformer, dimension oculta de 32 y una ventana maxima de 64 tokens. Su vocabulario es de 512 tokens con tokenizacion Byte-Level BPE.

El modelo se entreno durante aproximadamente 6 horas sobre unos 56.000 pares de texto ingles-persa procedentes del dataset OPUS-100, con el objetivo Symmetric InfoNCE y el optimizador AdamW, buscando acercar en el espacio de embeddings oraciones semanticamente equivalentes en ambos idiomas. La arquitectura declarada por el autor es `JibayForEmmbeddingLM`, una variante propia de transformer encoder.

Su relevancia es limitada pero ilustrativa: demuestra que es posible entrenar un extractor de caracteristicas funcional con un coste computacional minimo, si bien sus resultados en tareas de recuperacion y similitud son muy bajos y no son comparables a los de modelos de embeddings establecidos. Esta pensado como una base ligera y experimental, no como una alternativa de produccion a modelos como multilingual-e5 o paraphrase-multilingual-MiniLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `JibayForEmmbeddingLM` (transformer encoder compacto) |
| Parametros totales | 31.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB) |

Otras especificaciones declaradas por el autor:

| Parametro | Valor |
|---|---|
| Dimension del embedding | 128 |
| Tamano de vocabulario | 512 |
| Dimension oculta | 32 |
| Capas de transformer | 1 |
| Cabezas de atencion | 2 |
| Tamano de la FFN | 64 |
| Tokenizacion | Byte-Level BPE |
| Objetivo de entrenamiento | Symmetric InfoNCE |
| Optimizador | AdamW |
| Duracion del entrenamiento | ~6 horas |
| Datos de entrenamiento | ~56.000 pares en-fa de OPUS-100 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de una sola capa con atencion multi-cabeza de 2 cabezas, dimension oculta de 32 y una red feed-forward de 64 dimensiones. La salida se proyecta a un espacio de embedding de 128 dimensiones. El tokenizador es Byte-Level BPE con un vocabulario de solo 512 tokens, lo que limita severamente la granularidad de la representacion y explica en parte el bajo rendimiento observado. La longitud maxima de secuencia es de 64 tokens, insuficiente para la mayoria de documentos y parrafos reales.

El entrenamiento se realizo sobre aproximadamente 56.000 pares de frases ingles-persa extraidos de OPUS-100, con el objetivo contrastivo Symmetric InfoNCE y AdamW como optimizador, durante unas 6 horas. No se documenta el uso de RLHF, DPO ni tecnicas adicionales de refinamiento. No se especifican el hardware utilizado, el numero de tokens totales procesados ni la composicion exacta del dataset mas alla de la fuente OPUS-100.

## Capacidades

- Generacion de embeddings de texto de 128 dimensiones para frases cortas.
- Similitud semantica entre oraciones, con soporte declarado para persa e ingles.
- Correspondencia cross-lingual ingles-persa (el entrenamiento busca alinear ambos idiomas).
- Recuperacion de informacion basica y busqueda semantica sobre cadenas muy cortas.
- Clustering de textos y deteccion de duplicados o textos relacionados.
- Uso como componente de recuperacion en pipelines de RAG, con las limitaciones de contexto descritas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado rapido de busqueda semantica en persa e ingles: el modelo cabe en cualquier entorno y permite validar un pipeline de embeddings antes de migrar a un modelo mayor, aunque la calidad de recuperacion sera baja.
- Deteccion de duplicados y textos casi identicos en corpus cortos: con vectores de 128 dimensiones y contexto de 64 tokens, es adecuado para comparar titulares, etiquetas o frases sueltas donde la similitud lexica domina.
- Clustering exploratorio de frases cortas bilingues: util para agrupar consultas, titulares o comentarios breves en un espacio de 128 dimensiones con coste de inferencia practicamente nulo.
- Componente de recuperacion en un RAG experimental: puede indexar fragmentos muy cortos (por debajo de 64 tokens) y servir como prueba de concepto, aunque la recuperacion top-1 medida es del 10 %.
- Filtrado previo de candidatos en un sistema de matching en-fa: como primera etapa de un pipeline de dos fases, puede descartar pares claramente no relacionados antes de aplicar un modelo de embeddings de mayor calidad.
- Docencia y experimentacion con objetivos contrastivos: su tamano (31.200 parametros) y su entrenamiento con InfoNCE lo convierten en un ejemplo didactico para estudiar como se comporta un encoder minimo en tareas de similitud.
- Analisis de similitud en entornos con restricciones extremas de memoria: al ocupar practicamente nada, puede ejecutarse en dispositivos embebidos o en funciones serverless con limites muy estrictos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, no comparables con MTEB estandar):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Similitud semantica en persa (STS) | Farsick (`mteb/Farsick`, test, 199 pares) | Correlacion de Spearman | 24,5 |
| Triplet accuracy en persa | Triplets manuales en persa (15) | Accuracy | 80,0 % (12/15) |
| Recuperacion en persa | Recuperacion manual en persa (10 consultas, 10 documentos) | Top-1 accuracy | 10,0 % (1/10) |
| Recuperacion en persa | Recuperacion manual en persa (10 consultas, 10 documentos) | MRR | 29,3 |
| Triplet accuracy en ingles | Triplets manuales en ingles (15) | Accuracy | 40,0 % (6/15) |
| Recuperacion en ingles | Recuperacion manual en ingles (10 consultas, 10 documentos) | Top-1 accuracy | 10,0 % (1/10) |
| Recuperacion en ingles | Recuperacion manual en ingles (10 consultas, 10 documentos) | MRR | 29,6 |

Puntuaciones agregadas calculadas por el autor como 100 × (0,5 × triplet accuracy + 0,5 × MRR): 54,6/100 en persa y 34,8/100 en ingles. El propio autor advierte que estas evaluaciones son pequenas y no deben compararse con resultados publicados de MTEB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (31.200 parametros), mas el overhead del runtime; en la practica cabe en cualquier dispositivo.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Una RTX 4090, A100 o H100 estarian enormemente sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer, e incluso en microcontroladores o entornos serverless con memoria minima.
- Opciones de despliegue: al ser un modelo de feature-extraction, puede servirse con transformers (AutoModel), sentence-transformers o un wrapper propio; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Dado el tamano, se espera una latencia de microsegundos por frase en CPU, pero no hay cifras publicadas.
- Nota: el repo de Hugging Face figura con un tamano de 0.0 GB y no se especifica el formato de pesos, por lo que la disponibilidad real de los ficheros de modelo debe comprobarse en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Jibay Embedding 1 Mini | 31.200 | 64 tokens | 128 | fa, en | Apache-2.0 | Spearman 24,5 en Farsick; top-1 10 % |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | 384 | 50+ idiomas | Apache-2.0 | Estandar de referencia multilingue en MTEB |
| multilingual-e5-small | ~118 M | 512 tokens | 384 | 100+ idiomas | MIT | Resultados publicados en MTEB multilingue |
| LaBSE | ~471 M | 256 tokens | 768 | 100+ idiomas | Apache-2.0 | Fuerte en matching cross-lingual |

La comparacion es desigual por diseno: Jibay Embedding 1 Mini es entre tres y cuatro ordenes de magnitud mas pequeno que los modelos de referencia y su ventana de contexto es de 64 tokens frente a 128-512 de las alternativas. Su unica ventaja objetiva es el coste computacional practicamente nulo y su licencia permisiva.

## Limitaciones y advertencias

- Rendimiento muy bajo en recuperacion: top-1 del 10 % tanto en persa como en ingles en las pruebas del propio autor, lo que lo hace inadecuado para produccion en busqueda semantica.
- Correlacion de Spearman de solo 24,5 en Farsick, muy por debajo de lo esperable en un modelo de embeddings utilizable.
- Ventana de contexto de 64 tokens: no puede procesar parrafos, documentos ni conversaciones; solo frases muy cortas.
- Vocabulario de 512 tokens: la tokenizacion sera muy fragmentada incluso en textos sencillos, degradando la representacion.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero si de falsos positivos en similitud y recuperacion.
- Sesgos conocidos: no documentados; el entrenamiento con OPUS-100 (corpus de traduccion) puede introducir sesgos de dominio y estilo propios de textos paralelos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte.
- La model card advierte explicitamente que sus evaluaciones no son benchmarks estandar y no deben compararse con MTEB.
- El repositorio figura con 0.0 GB y no se detalla el formato de pesos; verificar la disponibilidad real de los ficheros antes de integrarlo.
- No hay informacion sobre cuantizaciones soportadas ni sobre integracion con frameworks de despliegue habituales.
- El modelo "Large" de JibayAI esta anunciado como "coming soon" y no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/JibayAi/jibay-emmbedding-1-mini
- Dataset de entrenamiento (OPUS-100): https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset de evaluacion Farsick: https://huggingface.co/datasets/mteb/Farsick
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos del modelo.
