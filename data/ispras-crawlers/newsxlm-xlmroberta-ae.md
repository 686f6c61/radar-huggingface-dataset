# ispras-crawlers/newsxlm-xlmroberta-ae

## Resumen

newsxlm-xlmroberta-ae es un modelo de clasificación de tokens (token classification) desarrollado por el grupo ispras-crawlers del Instituto de Sistemas de Software de la Academia de Ciencias de Rusia (ISP RAS). Se trata de un fine-tuning de XLM-RoBERTa base sobre el dataset NewsXLM, diseñado especificamente para extraer atributos estructurados de paginas HTML de noticias: titulo, fecha de publicacion, cuerpo del texto, autor y etiquetas.

El modelo resuelve un problema concreto del scraping y la extraccion de informacion a escala: dado el HTML de una pagina de noticias, clasifica cada nodo del DOM en una de seis categorias (title, publication_date, text, author, tag o none). Esto evita tener que escribir extractores ad hoc por medio y permite un pipeline unico multilingue para diez idiomas.

Es relevante porque combina la cobertura multilingue de XLM-RoBERTa con un dataset anotado especificamente para estructura de noticias, y porque se publica como baseline reproducible del paper NewsXLM (Proceedings of ISP RAS, 2026). Con 277 millones de parametros, es lo bastante pequeno para desplegarse en hardware modesto, y su licencia MIT permite uso comercial sin restricciones. No es un modelo generativo: no produce texto, solo etiqueta nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion de tokens |
| Parametros totales | 277.457.670 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base soporta hasta 512 tokens por secuencia; el modelo procesa el HTML en chunks) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, ru, ar, fr, pt, hr, zh, de, ko |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | FacebookAI/xlm-roberta-base |
| Dataset de fine-tuning | ispras-crawlers/newsxlm |
| Tamano del repo | 1.1 GB |
| Codigo personalizado | si (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer XLM-RoBERTa base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, aproximadamente 277 millones de parametros) sobre el que se anade una cabeza de clasificacion de tokens. El modelo recibe como entrada el HTML serializado y devuelve, para cada nodo del DOM, una distribucion de probabilidad sobre las seis etiquetas. Un procesador personalizado (AutoProcessor con codigo remoto) se encarga de combinar el texto propio de cada elemento con su tail en una sola unidad de clasificacion y de generar los XPaths correspondientes al DOM limpiado.

El fine-tuning se realizo sobre el dataset NewsXLM, un corpus multilingue de paginas de noticias anotadas a nivel de nodo HTML en diez idiomas. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al ser una tarea de clasificacion supervisada, lo habitual seria entrenamiento con perdida de entropia cruzada, pero ese dato no esta disponible en la informacion proporcionada. El paper asociado (Bedrin, Varlamov y Yatskov, 2026) documenta el dataset y la evaluacion del baseline.

Los pipelines incluidos procesan el HTML en lotes de 32 chunks por defecto para limitar el consumo de memoria GPU, y el parametro chunk_batch_size es configurable tanto en la creacion del pipeline como en cada llamada.

## Capacidades

- Clasificacion de nodos HTML de paginas de noticias en seis categorias: title, publication_date, text, author, tag y none.
- Extraccion agrupada por atributo mediante el pipeline "extraction", que devuelve directamente los valores de cada campo.
- Clasificacion nodo a nodo con probabilidades mediante el pipeline "node-classification", que devuelve el XPath, la etiqueta predicha, las probabilidades y el texto de cada nodo.
- Soporte multilingue en diez idiomas: ingles, espanol, ruso, arabe, frances, portugues, croata, chino, aleman y coreano.
- Procesamiento por lotes de chunks para controlar el uso de VRAM.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo discriminativo de etiquetado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Construccion de un crawler de noticias generico: el modelo permite extraer titulo, fecha, autor, cuerpo y etiquetas de cualquier medio en los diez idiomas soportados sin escribir extractores especificos por dominio. Se integraria como etapa de post-procesado tras la descarga del HTML.
- Monitorizacion de medios y analisis de reputacion: al normalizar la estructura de miles de articulos diarios, se pueden agregar titulares y autores de forma fiable para alimentar paneles de seguimiento de menciones.
- Creacion de corpus para investigacion: extraccion automatizada de articulos completos y metadatos para construir datasets de PLN (por ejemplo, para entrenar modelos de resumen o clasificacion tematica) con trazabilidad por XPath.
- Agregadores de noticias y lectores RSS mejorados: cuando el feed solo ofrece un enlace, el modelo recupera el contenido estructurado de la pagina original para presentarlo en formato limpio.
- Archivado y preservacion digital: extraccion de metadatos bibliograficos (autor, fecha) de hemerotecas web para catalogacion automatica.
- Verificacion de datos periodisticos: comprobacion automatica de autor y fecha de publicacion en articulos citados, util en flujos de fact-checking.
- Enriquecimiento de pipelines de RAG: limpieza y segmentacion de paginas de noticias antes de indexarlas en un sistema de recuperacion, eliminando navegacion, pies de pagina y elementos residuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall o F1 sobre el conjunto de test de NewsXLM, ni comparaciones numericas con otros modelos. El paper citado (doi: 10.15514/ISPRAS-2026-38(2)-10) podria contener dichos resultados, pero no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 277 millones de parametros en fp32 se necesitan aproximadamente 1,1 GB solo para los pesos, mas activaciones y memoria del procesador; en la practica, unos 2-4 GB de VRAM para lotes moderados. Con cuantizacion a int8 o fp16 el consumo se reduce a la mitad, aunque la disponibilidad de pesos cuantizados no esta confirmada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema; en estas ultimas el cuello de botella sera el preprocesado del HTML, no el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con pipeline (requiere trust_remote_code=True por el codigo personalizado del procesador); vLLM no es adecuado al no ser un modelo generativo; llama.cpp y Ollama no soportan esta arquitectura de clasificacion con procesador personalizado. El despliegue recomendado es via Hugging Face transformers o un servidor de inferencia que soporte token-classification.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento por lotes de 32 chunks sugiere que el throughput esta limitado por el troceado del HTML mas que por la inferencia del encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia |
|---|---|---|---|---|---|
| newsxlm-xlmroberta-ae | 277 M | no disponible (chunks) | Clasificacion de nodos HTML | 10 | MIT |
| XLM-RoBERTa base (original) | 278 M | 512 tokens | Representaciones generales; requiere fine-tuning | 100 | MIT |
| Modelos de extraccion tipo boilerplate (p. ej. trafilatura, reglas heuristicas) | no aplica | no aplica | Extraccion de contenido principal | multi | variable |

La comparacion directa con alternativas es limitada porque la tarea de clasificacion de nodos HTML con etiquetas semanticas de noticias es especifica. XLM-RoBERTa base es el punto de partida sin fine-tuning y no resuelve la tarea por si solo. Las herramientas heuristicas como trafilatura no son modelos neuronales y su cobertura de atributos (autor, fecha, etiquetas) es menor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto ni mantiene conversaciones; cualquier expectativa de uso como LLM es incorrecta.
- El dominio esta restringido a paginas HTML de noticias. Su rendimiento en otros tipos de pagina (e-commerce, documentacion, foros) no esta documentado y probablemente sea deficiente.
- Riesgo de error en paginas con estructuras atipicas, HTML mal formado o contenido generado dinamicamente por JavaScript, ya que el modelo opera sobre el DOM recibido.
- La longitud de contexto efectiva depende del troceado del HTML; articulos muy largos se dividen en chunks y la coherencia entre chunks no esta garantizada.
- No se han publicado metricas de sesgo ni evaluaciones de robustez por idioma; el rendimiento puede variar notablemente entre los diez idiomas declarados, especialmente en los de menor representacion como el croata o el coreano.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor; conviene revisar utils.py antes de desplegarlo en produccion.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base XLM-RoBERTa tambien es MIT, por lo que no hay conflicto conocido.
- La fecha de actualizacion del repositorio (2026) y el bajo numero de descargas (40) indican que es un modelo reciente y poco validado por la comunidad; conviene evaluarlo sobre el propio corpus antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ispras-crawlers/newsxlm-xlmroberta-ae
- Dataset NewsXLM: https://huggingface.co/datasets/ispras-crawlers/newsxlm
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/pbedrin/newsxlm-demo
- Paper (Proceedings of ISP RAS): https://ispranproceedings.elpub.ru/jour/article/view/2164/1961
- DOI del paper: 10.15514/ISPRAS-2026-38(2)-10
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
