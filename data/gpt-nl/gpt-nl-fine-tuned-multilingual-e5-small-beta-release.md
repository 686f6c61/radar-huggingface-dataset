# GPT-NL/GPT-NL-fine-tuned-multilingual-e5-small-beta-release

## Resumen

GPT-NL fine-tuned multilingual-E5-small (beta release) es un modelo de embeddings bilingue neerlandes-ingles desarrollado por GPT-NL, una iniciativa colaborativa entre TNO y el Instituut voor de Nederlandse Taal (INT). Se construye mediante fine-tuning de `intfloat/multilingual-e5-small`, un transformer tipo BERT de 117,6 millones de parametros, y su objetivo es proporcionar recuperacion semantica (retrieval) y otras tareas de representacion vectorial sobre datos institucionales neerlandeses e ingleses con garantias de trazabilidad, copyright y privacidad.

El modelo es relevante porque aborda una carencia estructural en el ecosistema NLP neerlandes: la mayoria de los modelos de embeddings de alta calidad estan entrenados sobre corpus web opacos, mientras que GPT-NL construye un dataset de mas de 25 millones de ejemplos a partir de fuentes documentadas (documentos parlamentarios, textos legales, material educativo, noticias, contenido enciclopedico y academico). Esta version beta emplea solo un subconjunto pequeno de ese corpus, por lo que debe considerarse un prototipo de evaluacion y no un modelo de produccion.

Se distribuye como un repositorio con tres checkpoints correspondientes a distintas semillas de entrenamiento (seed-42 en la raiz, seed-43 y seed-44 en subcarpetas), lo que permite evaluar la estabilidad del fine-tuning. La licencia es MIT y el acceso es mediante autenticacion en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder bidireccional), base multilingual-E5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | neerlandes (nl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la informacion proporcionada |
| Tamano del repositorio | 1,4 GB (incluye tres checkpoints por semilla) |
| Modelo base | intfloat/multilingual-e5-small |
| Uso previsto | sentence-transformers, embeddings para retrieval y similitud semantica |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer bidireccional de la familia BERT con 117,6 millones de parametros, disenado originalmente para generar embeddings de frases multilingues. Sobre esta base se aplica un fine-tuning supervisado orientado a tareas de representacion: retrieval, clasificacion, clustering, similitud semantica, inferencia de lenguaje natural (NLI) y alineamiento bilingue neerlandes-ingles. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento por preferencias, algo coherente con un modelo de embeddings y no generativo.

El dataset de entrenamiento combina mas de 25 millones de ejemplos de fuentes GPT-NL y recursos externos seleccionados (incluido el INT). Aproximadamente tres cuartas partes de los ejemplos se extraen directamente de contenido existente y el resto son ejemplos sinteticos generados a partir de documentos fuente seleccionados, utilizados para cubrir huecos de tareas (por ejemplo, generacion de consultas de busqueda para documentos reales). La recuperacion (retrieval) domina la composicion del dataset. Los dominios cubiertos incluyen contenido academico y de investigacion, fuentes enciclopedicas, documentos gubernamentales y parlamentarios, material educativo, noticias, textos legales, libros y discusiones en linea. Cabe destacar que, pese al tamano total de la coleccion, esta beta se entreno solo con un subconjunto pequeno de los datos, y se publican tres semillas (42, 43, 44) para evaluar la variabilidad del entrenamiento.

## Capacidades

- Generacion de embeddings de frases y documentos para recuperacion semantica (dense retrieval) en neerlandes e ingles.
- Similitud semantica entre pares de textos (STS).
- Clustering y clasificacion de textos a partir de representaciones vectoriales.
- Inferencia de lenguaje natural (NLI) bilingue.
- Alineamiento bilingue neerlandes-ingles, util para busqueda cross-lingual.
- Integracion con la libreria `sentence-transformers` mediante `SentenceTransformer`.
- Soporte de multiples checkpoints (seed-42, seed-43, seed-44) para analisis de robustez.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso ni agentes.

## Casos de uso

- Recuperacion documental en administraciones publicas neerlandesas: indexar corpus parlamentarios, legales y gubernamentales y permitir busqueda semantica sobre ellos, aprovechando que el modelo fue entrenado sobre dominios institucionales documentados.
- Busqueda cross-lingual neerlandes-ingles: un usuario formula una consulta en neerlandes y recupera documentos en ingles (o viceversa) gracias al alineamiento bilingue del fine-tuning.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como recuperador en pipelines que alimentan a un LLM generativo, aportando contexto relevante extraido de bases documentales internas.
- Clasificacion y enrutado de tickets o documentos: generar embeddings de textos entrantes y entrenar un clasificador ligero encima para categorizar solicitudes, correos o expedientes.
- Deduplicacion y clustering de corpus: agrupar documentos similares en grandes colecciones (noticias, actas, material educativo) para tareas de curaduria y analisis.
- Evaluacion de similitud semantica en investigacion NLP neerlandesa: benchmark de pares de frases para estudiar el comportamiento de embeddings sobre datos de dominio institucional.
- Prototipado en entornos con requisitos de privacidad y copyright: al estar entrenado sobre fuentes documentadas y con licencia MIT, es adecuado para pilotos en instituciones que exigen trazabilidad del dato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras "alentadoras" en benchmarks estandar de neerlandes e ingles, pero no incluye cifras concretas en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (117,6 M de parametros, ~470 MB de pesos); en fp16 aproximadamente 235 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer e incluso en entornos embebidos o de bajos recursos.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `vLLM` (soporte de embeddings), `TEI` (Text Embeddings Inference) de Hugging Face, `FastEmbed` u otros servidores de embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-NL fine-tuned multilingual-E5-small (beta) | 117,6 M | nl, en | no disponible | MIT | Fine-tuning bilingue sobre corpus institucional documentado |
| intfloat/multilingual-e5-small (base) | 117,6 M | multilingue (incl. nl, en) | no disponible | MIT | Modelo base sin fine-tuning especifico neerlandes |
| GPT-NL fine-tuned RobBERT-2026 (beta) | no disponible | nl (principalmente) | no disponible | no disponible | Alternativa del mismo proyecto basada en RobBERT, solo neerlandes |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Version beta: los propios autores indican que es un prototipo temprano para evaluacion y experimentacion, no un modelo de produccion.
- Entrenado con un subconjunto pequeno del corpus total; el dataset completo sigue en desarrollo, por lo que el rendimiento puede cambiar en versiones futuras.
- Cobertura limitada a neerlandes e ingles; no se garantiza un buen comportamiento en otros idiomas aunque el modelo base sea multilingue.
- Riesgo de sesgos derivados de las fuentes documentales (documentos parlamentarios, legales, noticias), que pueden sobrerrepresentar registros formales y sesgos institucionales.
- Al ser un modelo de embeddings, no genera texto; no debe usarse como modelo generativo ni para tareas de razonamiento.
- No se documentan resultados de benchmarks ni metricas de robustez en la informacion disponible, lo que dificulta una evaluacion objetiva previa al despliegue.
- El acceso requiere autenticacion en Hugging Face, aunque la licencia sea MIT.
- La ausencia de datos sobre longitud de contexto y dimension de embedding limita la planificacion de pipelines sin consultar la model card completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GPT-NL/GPT-NL-fine-tuned-multilingual-e5-small-beta-release
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo hermano (RobBERT-2026): https://huggingface.co/GPT-NL/GPT-NL-fine-tuned-RobBERT-2026-beta-release
- Papers referenciados en los tags: arXiv:2001.06286, arXiv:2211.08192, arXiv:2407.15831, arXiv:1904.08375, arXiv:2402.05672, arXiv:2603.19223
- Instituut voor de Nederlandse Taal: https://ivdnt.org
- TNO: https://www.tno.nl
