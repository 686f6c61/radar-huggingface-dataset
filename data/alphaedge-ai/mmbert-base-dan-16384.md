# alphaedge-ai/mmBERT-base-dan-16384

## Resumen

mmBERT-base-dan-16384 es una version podada (*trimmed*) del encoder multilingue jhu-clsp/mmBERT-base, especializada para danes mediante la reduccion del vocabulario de 256.000 a 16.384 tokens (un 93,60% menos). El resultado es un modelo un 59,96% mas pequeno en parametros (122,9 millones frente a 306,9 millones) y con una huella de memoria mucho menor, manteniendo una arquitectura ModernBERT de tipo encoder para tareas de extraccion de caracteristicas y *fill-mask*. Lo publica el usuario alphaedge-ai con licencia MIT.

La relevancia de este modelo radica en que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados cuando solo se necesita procesar danes, eliminando los tokens de idiomas no utilizados del vocabulario. El metodo de *trimming* se aplica sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming y se documenta en un blog de Hugging Face.

El modelo base, mmBERT, se presenta en el articulo arXiv:2509.06888 como un encoder multilingue moderno con aprendizaje linguistico con *annealing*. Esta ficha se limita a los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer multilingue. La intervencion principal es el *trimming* del vocabulario: se reduce de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el numero de parametros un 59,96% (de 306.939.648 a 122.914.560). El proceso de minado de vocabulario se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales del modelo base mas alla de lo referenciado en el articulo arXiv:2509.06888. La model card advierte que el modelo podado deberia rendir de forma similar al original con solo 16.384 tokens y una huella de memoria mucho menor, pero puede no funcionar bien en otros idiomas distintos del danes.

## Capacidades

- Extraccion de caracteristicas (*feature-extraction*): genera representaciones vectoriales para texto en danes.
- Relleno de mascaras (*fill-mask*): predice tokens enmascarados en una secuencia.
- Procesamiento de texto en danes exclusivamente; los tokens de otros idiomas fueron eliminados del vocabulario.
- No se documenta soporte de *tool calling* ni de agentes.
- No se documenta modo de razonamiento (*thinking*) ni capacidades de vision o audio.
- No se documenta capacidad multilingue mas alla del danes.

## Casos de uso

- Clasificacion de texto en danes: usar las representaciones del encoder como entrada para un clasificador de sentimiento, spam o categoria, aprovechando que el modelo esta especializado en este idioma y reduce el coste computacional frente al modelo original.
- Busqueda semantica en corpus daneses: generar embeddings con *feature-extraction* para indexar y recuperar documentos en danes con una memoria menor que la del modelo base completo.
- Relleno de mascaras en herramientas de edicion: emplear la tarea *fill-mask* para sugerir palabras en textos daneses, por ejemplo en correctores o asistentes de redaccion.
- Sistemas de etiquetado y extraccion de entidades: afinar el encoder para tareas token-level en danes, donde el vocabulario reducido acelera la inferencia.
- Despliegue en entornos con recursos limitados: al tener 122,9 millones de parametros y un repo de 0,5 GB, cabe en infraestructura modesta donde el modelo base de 306,9 millones no seria viable.
- Procesamiento por lotes de grandes volumenes de texto danes: la menor huella de memoria permite procesar mas textos por unidad de tiempo en pipelines de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 122,9 millones de parametros en safetensors (repo de 0,5 GB), la inferencia en precision completa requiere aproximadamente 0,5 GB de pesos mas activaciones, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: por el tamano del repo (0,5 GB), es probable que quepa en GPU de consumo, pero no se confirma en la informacion disponible.
- Opciones de despliegue: la model card usa la libreria transformers con AutoModel y AutoTokenizer; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-base-dan-16384 | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face (alphaedge-ai) |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | no disponible en la informacion | Hugging Face (jhu-clsp) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en danes; la model card advierte que puede no rendir bien en otros idiomas porque se eliminaron tokens no comunes del vocabulario.
- Al ser una version podada, puede presentar degradacion en tareas o dominios que dependan de tokens eliminados.
- No se han publicado resultados de benchmarks que permitan verificar el rendimiento real frente al modelo base.
- Riesgo de alucinacion: no aplica de forma directa a un encoder de extraccion de caracteristicas, pero no se documenta.
- Restricciones de licencia: MIT, uso comercial permitido segun la licencia indicada.
- No se documentan sesgos conocidos en la informacion disponible.
- No se documenta la longitud de contexto soportada, dato relevante para produccion.
- El modelo tiene 26 descargas y 0 likes en el Hub, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-dan-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo mmBERT: https://arxiv.org/abs/2509.06888
