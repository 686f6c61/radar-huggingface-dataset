# ispras-crawlers/newsxlm-xlmroberta-ae

## Resumen

NewsXLM XLM-RoBERTa AE es un modelo de clasificación de tokens (token-classification) desarrollado por el grupo ispras-crawlers (Instituto de Sistemas de Programación de la Academia de Ciencias de Rusia). Se trata de un ajuste fino de FacebookAI/xlm-roberta-base entrenado para extraer atributos estructurados de paginas HTML de noticias, etiquetando cada nodo del DOM como `title`, `publication_date`, `text`, `author`, `tag` o `none`.

El modelo resuelve el problema del scraping estructural de noticias en entornos multilingues: en lugar de depender de selectores CSS o XPath especificos por sitio, clasifica los nodos del HTML directamente y agrupa los resultados por atributo mediante pipelines personalizados (`extraction` y `node-classification`). Es relevante porque forma parte del conjunto NewsXLM, un dataset y benchmark multilingues publicados en 2026 que cubren diez idiomas (en, es, ru, ar, fr, pt, hr, zh, de, ko).

Con 277 millones de parametros y una ventana de contexto de 512 tokens (la estandar de XLM-RoBERTa base), el modelo esta pensado para inferencia economica en CPU o GPU consumer, con licencia MIT que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion de tokens |
| Parametros totales | 277.457.670 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en, es, ru, ar, fr, pt, hr, zh, de, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 1.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de 12 capas y 277 millones de parametros preentrenado de forma multilingue con enmascaramiento de tokens. Sobre esa base se ha anadido una cabeza de clasificacion de tokens (`AutoModelForTokenClassification`) con seis clases: `title`, `publication_date`, `text`, `author`, `tag` y `none`. El procesador personalizado (`trust_remote_code=True`) combina el texto propio de un elemento HTML con su texto de cola en una sola unidad de clasificacion y devuelve XPaths referidos al DOM limpio.

El ajuste fino se realizo sobre el dataset NewsXLM (`ispras-crawlers/newsxlm`), descrito en el articulo "NewsXLM: A Multilingual Dataset and Model for Information Extraction from News Web Pages" (Proceedings of ISP RAS, 2026). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, lo esperable es entrenamiento supervisado clasico, pero no se confirma. Los pipelines procesan los chunks en lotes de 32 por defecto para limitar el uso de memoria GPU, con el parametro `chunk_batch_size` configurable.

## Capacidades

- Clasificacion de nodos HTML en seis categorias: titulo, fecha de publicacion, texto, autor, etiquetas y ninguno.
- Extraccion agrupada de atributos de una pagina de noticias completa mediante el pipeline `extraction`.
- Clasificacion nodo a nodo con probabilidades por clase y XPath asociado mediante el pipeline `node-classification`.
- Soporte multilingue en diez idiomas: ingles, espanol, ruso, arabe, frances, portugues, croata, chino, aleman y coreano.
- Integracion con la libreria `transformers` de Hugging Face y procesamiento por lotes configurable.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un modelo discriminativo de etiquetado.

## Casos de uso

- Agregadores de noticias multilingues: clasificar el DOM de articulos en diez idiomas para extraer titulo, fecha, autor, cuerpo y etiquetas sin escribir selectores por sitio, aprovechando la cobertura linguistica del modelo.
- Pipelines de scraping a escala: procesar lotes de paginas HTML en lotes de 32 chunks para alimentar bases de datos de noticias con campos estructurados homogeneos.
- Sistemas de archivado y monitorizacion de medios: detectar automaticamente la fecha de publicacion y el autor de notas de prensa para construir indices temporales y de autoria.
- Extraccion de etiquetas tematicas: recuperar las etiquetas (`tag`) de un articulo para clasificacion posterior, sistemas de recomendacion o filtrado por temas.
- Limpieza de DOM en pipelines de extraccion: usar la clase `none` para descartar navegacion, pies de pagina y menus antes de alimentar modelos generativos con el texto relevante.
- Investigacion en extraccion de informacion web: emplear el modelo como baseline reproducible del benchmark NewsXLM para comparar con aproximaciones propias (LLMs, heuristicas, otros encoders).
- Normalizacion de contenido para motores de busqueda: extraer el cuerpo principal (`text`) de paginas de noticias para indexar solo contenido editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (277 M de parametros); en fp16 o bf16, alrededor de 550 MB, mas el overhead de activaciones y los lotes de chunks (32 por defecto).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU con latencias mayores.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True` para los pipelines personalizados), inferencia directa con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos encoder de clasificacion de tokens con codigo personalizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el procesamiento por lotes de 32 chunks sugiere que el autor prioriza el rendimiento en GPU sobre la latencia por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ispras-crawlers/newsxlm-xlmroberta-ae | 277 M | 512 tokens | Clasificacion de nodos HTML en 6 clases, 10 idiomas | MIT | Hugging Face, 43 descargas |
| FacebookAI/xlm-roberta-base | 277 M | 512 tokens | Encoder multilingue base (sin cabeza de tarea) | MIT | Hugging Face |
| Otros modelos de extraccion web (p. ej. ajustes de DistilBERT o modelos de boilerplate) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparte arquitectura y tamano con XLM-RoBERTa base, del que se diferencia por la cabeza de clasificacion de tokens y el ajuste fino sobre NewsXLM. No se dispone en la informacion proporcionada de datos de rendimiento para compararlo cuantitativamente con alternativas.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni razona; solo clasifica nodos HTML. No debe usarse para tareas fuera de la extraccion de atributos de noticias.
- Riesgo de alucinacion bajo en el sentido generativo, pero pueden aparecer etiquetas incorrectas en HTML atipico, paginas con DOM muy dinamico o estructuras no vistas durante el entrenamiento.
- Limitacion de contexto: 512 tokens por fragmento, lo que obliga a trocear paginas largas; el pipeline agrupa por chunks de 32 y los XPath devueltos se refieren al DOM limpio, no al HTML original.
- La cobertura linguistica se limita a los diez idiomas declarados; el rendimiento en otros idiomas no esta documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar `utils.py` antes de desplegarlo en produccion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- El modelo esta pensado como baseline del benchmark NewsXLM; su rendimiento frente a aproximaciones basadas en LLMs no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ispras-crawlers/newsxlm-xlmroberta-ae
- Dataset NewsXLM: https://huggingface.co/datasets/ispras-crawlers/newsxlm
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Articulo arXiv: https://arxiv.org/abs/2502.02167
- Articulo en Proceedings of ISP RAS: https://ispranproceedings.elpub.ru/jour/article/view/2164/1961
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/pbedrin/newsxlm-demo
