# MajdiA/SANAD-Qmine

## Resumen

SANAD-Qmine es un modelo de recuperación densa (dense retriever) en inglés, publicado por el usuario MajdiA en Hugging Face y construido mediante fine-tuning de BAAI/bge-large-en-v1.5 sobre el split de entrenamiento del dataset SciFact (mteb/scifact). Su propósito es la similitud semántica entre consultas y pasajes, orientado a tareas de recuperación de evidencia científica: dada una afirmación o pregunta, el modelo produce embeddings que permiten recuperar los pasajes más relevantes mediante similitud coseno.

El modelo emplea una arquitectura BERT con 335.141.888 parámetros totales, una longitud máxima de entrada de 512 tokens y pesos en formato safetensors, con integración nativa en la librería sentence-transformers y compatibilidad con text-embeddings-inference y endpoints. Es relevante para desarrolladores que necesitan un retriever especializado en dominios científicos con una ventana de contexto manejable y una evaluación in-domain reportada por el autor.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card disponible; no hay información publicada sobre composición del dataset de entrenamiento, hiperparámetros más allá del nombre del run (`scifact-strict-dns`) ni resultados de benchmarks fuera de la evaluación local en SciFact.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder denso, base model BAAI/bge-large-en-v1.5) |
| Parametros totales | 335.141.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 0.7 GB |
| Descargas / likes | 71 descargas, 0 likes |
| Fecha de creacion | 2026-12-02 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-large-en-v1.5, un encoder BERT denso de 335 millones de parametros, y se ha ajustado mediante fine-tuning de tipo bi-encoder para similitud de frases, segun indican los tags `sentence-transformers`, `bert` y `sentence-similarity`. La recuperacion se realiza con similitud coseno: las consultas deben ir precedidas del prefijo `Represent this sentence for searching relevant passages: ` y los documentos se codifican sin prefijo.

El entrenamiento se denomina `scifact-strict-dns` y utiliza el split de entrenamiento de `mteb/scifact`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el regimen de datos negativos, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos alternativos de atencion. La unica metrica de evaluacion reportada por el autor es una evaluacion local in-domain sobre SciFact test con MTEB 2.27.22, con nDCG@10 = 0.87284.

## Capacidades

- Generacion de embeddings densos de frases y pasajes en ingles para similitud semantica.
- Recuperacion de pasajes relevantes dada una consulta, mediante similitud coseno.
- Uso con prefijo de consulta obligatorio (`Represent this sentence for searching relevant passages: `) para un rendimiento correcto.
- Compatibilidad con la libreria sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles de Hugging Face.
- Soporte multilingue: limitado al ingles (language: en).
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Recuperacion de evidencia cientifica: dado un enunciado biomedico, codificar la consulta con prefijo y recuperar pasajes de literatura con mayor similitud coseno; el fine-tuning sobre SciFact lo orienta a este escenario.
- Construccion de bases vectoriales para articulos y documentos cientificos: codificar corpus de documentos sin prefijo e indexar los embeddings en un motor vectorial como FAISS o similar.
- Sistemas de preguntas y respuestas con RAG en ingles: este retriever puede alimentar un pipeline de generacion aumentada que seleccione pasajes candidatos antes de que un LLM redacte la respuesta.
- Verificacion de afirmaciones (fact-checking): emparejar afirmaciones con fragmentos de evidencia recuperados por similitud semantica.
- Busqueda semantica en bibliotecas academicas internas: ingesta de abstracts y codificacion en lote con embeddings de 1024 dimensiones (segun la base model; no verificado en la informacion disponible).
- Evaluacion y benchmarking de retrieval: util como baseline en pipelines de MTEB o evaluaciones propias sobre dominios cientificos, dada la metrica reportada en SciFact test (nDCG@10 = 0.87284).
- Deduplicacion y agrupacion de documentos por proximidad semantica: usar los embeddings para calcular clusters o detectar duplicados.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Contexto |
|---|---|---|---|
| SciFact test | nDCG@10 | 0.87284 | Evaluacion local in-domain con MTEB 2.27.22, reportada por el autor |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. No se dispone de comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0.7 GB en pesos safetensors; un modelo BERT de 335 millones de parametros en fp32 requiriria aproximadamente 1,3 GB solo de pesos, mas activaciones y overhead.
- GPU recomendadas: no disponibles en la informacion del modelo. Para un encoder de este tamano, GPUs consumer como RTX 3080, RTX 4090 o superiores, o GPUs de datacenter como A100 o H100, son opciones plausibles, pero no hay recomendaciones publicadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0.7 GB), aunque no hay datos de prueba publicados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MajdiA/SANAD-Qmine | 335.141.888 | 512 tokens | en | no disponible | Hugging Face (71 descargas) |
| BAAI/bge-large-en-v1.5 (base model) | no disponible en esta ficha | no disponible en esta ficha | en | no disponible en esta ficha | Hugging Face |
| Otros retrievers comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa fiable en la informacion disponible es con su modelo base, BAAI/bge-large-en-v1.5; no se aportan datos de rendimiento ni licencia de ese base model en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de integrarlo en produccion.
- Solo ingles: no soporta otros idiomas.
- Longitud maxima de 512 tokens: no apto para documentos largos sin fragmentacion previa.
- Requiere prefijo de consulta (`Represent this sentence for searching relevant passages: `) para obtener el rendimiento esperado; su omision puede degradar la recuperacion.
- Evaluacion reportada por el autor en un unico dataset (SciFact test) y de forma local; no hay validacion externa ni resultados en MTEB completo en la informacion disponible.
- Puede presentar sesgos derivados del dataset de entrenamiento (SciFact) y de su modelo base, no documentados.
- Riesgo de alucinacion no aplica directamente (es un encoder, no genera texto), pero la calidad de la recuperacion condiciona la fiabilidad de los sistemas posteriores.
- Sin datos sobre cuantizacion oficial; el despliegue en entornos con VRAM limitada requerira probar conversiones no oficiales.
- 0 likes y 71 descargas: proyecto con muy poca adopcion publica, sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/MajdiA/SANAD-Qmine
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
