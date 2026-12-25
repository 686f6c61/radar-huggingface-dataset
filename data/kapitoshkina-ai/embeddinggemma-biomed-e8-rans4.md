# kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4

## Resumen

EmbeddingGemma-Biomed-E8-RANS4 es un modelo de extraccion de caracteristicas (feature-extraction) publicado por kapitoshkina-ai, presentado como un ajuste fino (finetune) del modelo google/embeddinggemma-biomed. El pipeline declarado es feature-extraction, es decir, genera embeddings vectoriales a partir de texto con dominio biomedico. El repositorio ocupa 1,2 GB y se distribuye bajo la licencia "health-ai-developer-foundations" (Google HAI-DEF).

La model card describe el proyecto como un "hub clinico de embeddings" con codificacion entropica rANS sobre la retícula E8 (variante E8-RANS4), libreria propia "bespoke-dsv41-cpp17" con C++17 sin Python, sellado criptografico NIST FIPS 205 (SLH-DSA-SHA2-256s) y una supuesta flota de repositorios GitHub sincronizada 1:1 con los hubs de Hugging Face. Se declara como finetune del modelo base de Google para embeddings biomedicos.

La relevancia practica de esta ficha es limitada: la mayor parte de las afirmaciones de la model card (certificados ISO, verificaciones Lean 4, despliegue sobre AMD Instinct MI50 y Tenstorrent Blackhole, metricas de gates CA-01..CA-21E) no estan acompanadas de datos estandar de evaluacion, dimensiones del modelo, ni de documentacion verificable en el propio repositorio de Hugging Face. Se recomienda precaucion antes de cualquier uso en produccion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-biomed; codificacion E8-RANS anunciada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona 1.048.576 tokens para la gestion de paginas KVBLK, no confirmado como contexto efectivo del modelo) |
| Tipos de cuantizacion | no disponible (se mencionan variantes E8-RANS3, E8-RANS4 y BF16 en PLE) |
| Idiomas soportados | ingles (segun etiqueta language: en) |
| Licencia | other: health-ai-developer-foundations (Google HAI-DEF) |
| Formato de pesos | no disponible (libreria bespoke-dsv41-cpp17; el repo pesa 1,2 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un finetune de google/embeddinggemma-biomed con pipeline de extraccion de caracteristicas. La model card aporta el tag "e8-gosset-lattice" y "rans-entropy-coding", lo que sugiere una codificacion de pesos o de estados basada en la retícula E8 y en codificacion entropica rANS, pero no detalla la arquitectura interna (numero de capas, dimensiones, cabezales de atencion) ni la funcion de perdida empleada en el ajuste fino.

En cuanto a entrenamiento, la informacion disponible no incluye datos sobre el numero de tokens, la composicion del dataset, si se utilizaron tecnicas de RLHF/DPO ni los hiperparametros del ajuste. La model card menciona "49/49 lossless BF16 PLE matrices" y un "Engram-E8-HiFi8" de 103,26 GiB con 396.026.528 filas, asi como una supuesta verificacion formal en Lean 4 con 5 teoremas, pero estos datos corresponden a artefactos de la infraestructura declarada por el autor y no a evidencia estandar de calidad del modelo.

## Capacidades

- Generacion de embeddings para extraccion de caracteristicas (pipeline feature-extraction).
- Orientacion declarada al dominio biomedico/sanitario, heredada del modelo base.
- Procesamiento de texto en ingles.
- Idoneidad para tareas de similitud semantica, recuperacion aumentada (RAG) y clasificacion sobre dominio clinico/biomedico, segun el uso tipico de un modelo de embeddings.
- Capacidad de tool calling: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible (no es un modelo de chat/LLM generativo).
- Vision, audio u otras modalidades: no disponibles.
- Modo de razonamiento ("thinking mode"): no disponible.
- Soporte multilingue: no disponible (solo ingles etiquetado).

## Casos de uso

- Recuperacion semantica en corpus biomedicos: usar el modelo para indexar articulos, guias clinicas y protocolos en ingles y recuperar pasajes relevantes frente a una consulta, aprovechando su especializacion declarada en dominio salud.
- RAG para asistentes clinicos internos: generar embeddings de documentacion medica y alimentar un sistema de preguntas y respuestas con fuentes trazables, util si se requiere baja latencia en una infraestructura local.
- Clasificacion y deduplicacion de registros clinicos: calcular similitud coseno entre informes o resumentes para agrupar casos, detectar duplicados o enrutar tickets en servicios sanitarios.
- Busqueda semantica en historiales o notas medicas: embeddings sobre texto anonimizado de registros en ingles para facilitar la localizacion de antecedentes, siempre bajo politicas de minimizacion de datos.
- Deteccion de similitud entre ensayos clínicos o literatura: agrupar abstracts y protocolos por cercania vectorial para apoyar revisiones sistematicas y deteccion de relacion con ensayos registrados.
- Integracion en pipelines C++ de altas prestaciones: si se confirma la libreria bespoke-dsv41-cpp17, el modelo podria desplegarse como componente embebido en servicios sin dependencias Python, interesante en entornos con restricciones de stack.
- Sistemas de recomendacion de contenido biomedico: recomendar articulos o guias similares a partir de los embeddings de historial del usuario o de temas de interes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo ocupa 1,2 GB, lo que sugiere un modelo pequeno (tipo embeddinggemma) que en BF16 podria caber en una GPU de 8-16 GB, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles; la model card menciona 5x AMD Instinct MI50 (gfx906, 128 GiB HBM2) y 3x Tenstorrent Blackhole P150A para "Track 1", pero sin vínculo verificable con este hub.
- Compatibilidad con GPU de consumo: no disponible; si el modelo hereda el tamano del modelo base de embeddinggemma, es plausible su ejecucion en RTX 3060/4060 o superiores, pero no hay evidencia en el repositorio.
- Opciones de despliegue: no disponibles; la libreria declarada es bespoke-dsv41-cpp17 (C++17), sin soporte anunciado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EmbeddingGemma-Biomed-E8-RANS4 | no disponible | no disponible | HAI-DEF (Google) | Hub HF, 0 descargas, 1 like | Finetune en E8-RANS4, C++17 propio |
| google/embeddinggemma-biomed | no disponible | no disponible | HAI-DEF | Hub HF publico | Modelo base del que parte este finetune |
| google/embeddinggemma | ~300M (modelo pequeno de embeddings) | no disponible | HAI-DEF | Hub HF publico | Referencia generica de Google para embeddings |
| Otras alternativas biomedicas | no disponible | no disponible | variable | no disponible | No se aportan comparativas en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Hereda los posibles sesgos del modelo base de embeddinggemma-biomed.
- Riesgo de alucinacion: bajo en un modelo de embeddings (no genera texto libre), pero puede producir similitudes enganosas si los vectores no estan bien calibrados.
- Limitaciones de idioma: solo ingles etiquetado. No apto para corpus en castellano sin evaluacion previa.
- Restricciones de licencia: HAI-DEF ("Health AI Developer Foundations") impone condiciones especificas de Google para uso en salud; revisar los terminos en develop.google/health-ai-developer-foundations/terms antes de uso comercial o clinico.
- Afirmaciones no verificables: certificados ISO 13485, ISO 27001, ISO 42001 e ISO 5725-2, cumplimiento de California AB 2013 y SB 942, verificaciones Lean 4, sellado NIST FIPS 205 y metricas de gates (CA-01..CA-21E) se declaran en la model card pero no acompanan de resultados reproducibles ni artefactos verificables en el hub.
- Divergencia entre la model card y el pipeline: el pipeline es feature-extraction y la libreria es C++ propia; no hay integracion estandar con herramientas como sentence-transformers o transformers.
- Riesgo de no reproducibilidad: el repositorio tiene 0 descargas y 1 like en la fecha del registro, lo que indica ausencia de validacion comunitaria.
- Riesgo de mal uso en salud: no debe usarse como unico componente en decisiones clinicas; el dominio biomedico exige evaluacion regulatoria adicional.
- Terminologia y provinencia: la model card menciona "sole legal author" y "no affiliation with Google" lo que anade incertidumbre sobre la cadena de custodia y la validez del finetune.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Hub cuantizado hermano: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS3
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Track 1 GitHub: https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans
- Track 2 TPU GitHub: https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans-tpu
- Track 3 CUDA GitHub: https://github.com/bespokeontology/embeddinggemma-biomed-e8-rans-cuda
- Ancla de flota en GitHub: https://github.com/bespokeontology/dsv41-flash-1214-e8-rans
- Sitio del autor: https://bespokeontology.com
