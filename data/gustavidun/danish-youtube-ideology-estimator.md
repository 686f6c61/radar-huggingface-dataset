# gustavidun/danish-youtube-ideology-estimator

## Resumen

`danish-youtube-ideology-estimator` es un modelo bi-encoder derivado de `BAAI/bge-m3` que estima la posicion ideologica de videos de YouTube en danes a lo largo de tres ejes continuos: Overall (izquierda/derecha), Economic (redistribucion/mercado libre) y GAL-TAN (verde-alternativo-libertario/tradicional-autoritario-nacionalista). Lo desarrolla el usuario de Hugging Face `gustavidun` y se distribuye bajo licencia MIT con 567.754.752 parametros y un tamano de repositorio de 2,3 GB.

El problema que resuelve es la clasificacion ideologica a gran escala de contenido audiovisual en danes, un idioma con recursos limitados. En lugar de etiquetas discretas, el modelo puntua cada video con valores continuos mediante una cabeza de ranking entrenada con perdida de pares Bradley-Terry (RankNet). Los datos de entrenamiento consisten en 177.264 pares de comparaciones generados por destilacion de `GLM-5.3-Flash` sobre 39.769 videos unicos de YouTube en danes.

Es relevante ahora porque combina tres tendencias activas: destilacion de jueces LLM para crear datos de preferencia, fine-tuning de encoders multilingues (bge-m3) con perdidas de ranking, y analisis computacional de opinion politica en idiomas no ingleses con un coste de inferencia mucho menor que el de un LLM juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (base BAAI/bge-m3, XLM-RoBERTa) con cabeza multi-tarea de ranking |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | danes (`da`) segun metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-m3`, un encoder multilingue tipo XLM-RoBERTa con `max_seq_length = 1024`. Sobre el se anade una cabeza multi-tarea que puntua cada video en tres dimensiones: `overall_ranked_task`, `economic_ranked_task` y `galtan_ranked_task`. La entrada se formatea durante el entrenamiento con los campos `Channel`, `Channel Description`, `Title`, `Description` y `Tags`, y la API `model.estimate(...)` acepta directamente esos metadatos sin formateo manual.

El entrenamiento usa perdida logistica por pares (Bradley-Terry / RankNet) con objetivos suaves de confianza del profesor y regularizacion L2 sobre los scores (`1e-3`), muestreando en round-robin las tres tareas. Los datos provienen de 177.264 pares generados por `GLM-5.3-Flash` sobre 39.769 videos de YouTube en danes, con separacion video-level 90/10 y exclusion de todos los IDs de validacion humana. Hiperparametros: 1 epoca, batch efectivo 128 (64 x 2 de acumulacion de gradientes), `lr = 5e-5` con 5% de warmup, `bf16` y `adamw_torch_fused`. El codigo se publica en el repositorio `gustavidun/youtube-ideology-classifier`.

## Capacidades

- Puntuacion continua de ideologia politica en tres ejes independientes (Overall, Economic, GAL-TAN).
- Clasificacion y ranking por pares de videos de YouTube en danes a partir de metadatos (canal, descripcion del canal, titulo, descripcion y etiquetas).
- Inferencia por lotes mediante `model.estimate(tokenizer, videos=[...])`.
- Modelo bi-encoder: permite precomputar embeddings y comparar video-video o video-perfil ideologico.
- Soporte de `trust_remote_code=True` con `AutoModel`, con logica de estimacion personalizada embebida en el repositorio.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis computacional de opinion politica: puntuar lotes de videos de YouTube daneses en los tres ejes para construir series temporales de polarizacion por canal o tema. El encoder de 567 M de parametros permite procesar decenas de miles de videos a bajo coste frente a usar un LLM juez.
- Moderacion y recomendacion editorial: ordenar contenido por posicion ideologica estimada para politicas de diversidad de puntos de vista o para etiquetar contenido en plataformas y agregadores.
- Investigacion en ciencias sociales: construir datasets etiquetados de forma continua en un idioma con recursos limitados (danes) y usar los scores como variables dependientes en estudios longitudinales.
- Deteccion de derivas ideologicas de canales: al comparar los scores de videos publicados en distintos periodos se detectan cambios en el discurso economico o GAL-TAN de un canal.
- Filtrado y busqueda semantica ideologica: dado un perfil ideologico objetivo, ordenar un corpus por cercania en el espacio de los tres ejes para sistemas de recomendacion o recuperacion de contenido.
- Validacion humana asistida: priorizar pares de videos de frontera (cerca de la decision del profesor) para revision humana y construir conjuntos de gold standard con menos anotaciones.
- Analisis comparativo de marcos economicos y culturales: disociar el eje economico del GAL-TAN permite estudiar combinaciones que un clasificador binario izquierda/derecha no captura.

## Benchmarks y rendimiento

Precision por pares (con intervalos de confianza bootstrap al 95%) sobre videos de YouTube daneses no vistos en entrenamiento:

| Dimension | Validacion humana (542 pares) | Test del profesor (2.244 pares) |
|---|---:|---:|
| GAL-TAN | 79,34% [76,20; 82,47] | 80,97% [79,37; 82,58] |
| Overall | 77,31% [73,99; 81,00] | 86,19% [84,67; 87,61] |
| Economic | 74,35% [70,85; 77,86] | 83,91% [82,35; 85,43] |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: aproximadamente 1,1 GB solo de pesos, mas activaciones y tokenizacion; con longitud de contexto de 1024 tokens, un presupuesto practico de 2-4 GB por lote pequeno.
- Cabe con holgura en GPU de consumo como RTX 3060 (6 GB), RTX 4060 (8 GB) y RTX 4090 (24 GB); tambien en CPU para lotes pequenos, con mayor latencia.
- GPU recomendadas: RTX 4090 o A100/H100 para procesar lotes grandes a alta velocidad; cualquier GPU consumer de 6 GB o mas es suficiente para inferencia.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; al ser un `sentence-transformers`-compatible, puede integrarse en pipelines de embeddings de `sentence-transformers`; no se documenta soporte de GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---:|---:|---|---|
| gustavidun/danish-youtube-ideology-estimator | 567.754.752 | 1024 | Puntuacion ideologica continua en danes | MIT |
| BAAI/bge-m3 (modelo base) | ~568 M | hasta 8192 en su configuracion original | Embeddings multilingues generales | MIT |
| No disponible | - | - | - | - |

El autor no documenta comparativas con otros clasificadores ideologicos o modelos especificos de danes; los unicos los datos comparativos son frente al profesor `GLM-5.3-Flash` en las metricas de precision por pares mostradas arriba.

## Limitaciones y advertencias

- Los scores derivan de etiquetas generadas por `GLM-5.3-Flash`, por lo que heredan sus sesgos y errores: la precision sobre el test del profesor (83-86%) no equivale a precision frente a un gold standard humano (74-79%).
- Riesgo de alucinacion y sobreconfianza: aunque la tarea es de ranking, el modelo puede asignar valores extremos a videos con metadatos pobres o ambiguos.
- Dependencia de los metadatos: si faltan titulo, descripcion, etiquetas o descripcion del canal, la puntuacion puede degradarse.
- Cobertura idiomatica limitada al danes; su uso fuera de ese idioma no esta validado.
- Licencia MIT permisiva para uso comercial, pero sin garantias de idoneidad ni soporte del autor.
- `trust_remote_code=True` implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- Los ejes son definiciones operativas del modelo, no verdades absolutas sobre la ideologia de los autores o personas.
- El modelo no genera texto ni responde preguntas; es unicamente un estimador de scores.

## Enlaces

- Hugging Face: https://huggingface.co/gustavidun/danish-youtube-ideology-estimator
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Repositorio de codigo: https://github.com/gustavidun/youtube-ideology-classifier
