# ispras-crawlers/newsxlm-markuplm-ae

## Resumen

NewsXLM-MarkupLM-AE es un modelo de clasificacion de tokens (etiquetado de nodos HTML) desarrollado por el grupo ispras-crawlers del Instituto de Sistemas de Programacion de la Academia de Ciencias de Rusia (ISP RAS). Se trata de un ajuste fino del modelo base microsoft/markuplm-base, entrenado sobre el dataset multilingue NewsXLM, y su objetivo es extraer automaticamente atributos de paginas de noticias a partir de su HTML: titulo, fecha de publicacion, texto, autor, etiquetas y nodos irrelevantes.

A diferencia de los enfoques que traducen el HTML al ingles antes de procesarlo, esta version trabaja con el texto original en el idioma de la pagina. El modelo clasifica cada nodo del DOM en una de seis categorias (`title`, `publication_date`, `text`, `author`, `tag` o `none`) y soporta granularidad de texto tail, de modo que distingue el texto propio de un elemento del texto que le sigue. Con 134,6 millones de parametros, esta pensado para integrarse en pipelines de scraping y extraccion de informacion con bajo coste computacional.

Publicado como baseline en el articulo NewsXLM (arXiv:2502.02167), se distribuye con licencia MIT y cubre diez idiomas, lo que lo hace util para agregadores de noticias, sistemas de monitorizacion de medios y corpus multilingues que requieren extraer estructura de paginas web heterogeneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarkupLM (transformer basado en BERT, con embeddings de marca y XPath para nodos HTML) |
| Parametros totales | 134.617.094 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la configuracion de MarkupLM base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, ru, ar, fr, pt, hr, zh, de, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo se basa en microsoft/markuplm-base, una variante de BERT que incorpora informacion estructural del HTML: ademas de los embeddings de tokens, anade embeddings de etiquetas de marca (tags) y de rutas XPath, de modo que el modelo puede razonar directamente sobre la posicion de cada nodo en el arbol DOM sin necesidad de preprocesamiento manual de la estructura. La tarea se formula como clasificacion de tokens (token-classification), prediciendo una etiqueta por nodo HTML.

El ajuste fino se realizo sobre el dataset ispras-crawlers/newsxlm, tambien publicado por el equipo, con paginas de noticias en los diez idiomas enumerados. De la model card se desprende que esta variante entrena con el texto original sin traducirlo al ingles, a diferencia de otras versiones del baseline. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO, por lo que dichos datos se consideran no disponibles. El modelo incluye codigo personalizado (`trust_remote_code=True`) que implementa los pipelines de extraccion y de clasificacion de nodos.

## Capacidades

- Extraccion de atributos de paginas de noticias en HTML: titulo, fecha de publicacion, texto del cuerpo, autor y etiquetas.
- Clasificacion individual de nodos del DOM devolviendo etiqueta predicha, probabilidades por clase y texto del nodo.
- Granularidad tail: clasificacion separada del texto posterior a un elemento (devuelto con el sufijo XPath `/following-sibling::text()[1]`).
- Procesamiento por lotes de chunks (32 por defecto) para limitar el uso de memoria GPU.
- Soporte multilingue nativo en diez idiomas (en, es, ru, ar, fr, pt, hr, zh, de, ko).
- Integracion directa con los pipelines `extraction` y `node-classification` de Transformers y con `AutoModelForTokenClassification` y `AutoProcessor`.
- No es un modelo generativo: no realiza tool calling, no tiene modo de razonamiento y no soporta otras modalidades como vision o audio.

## Casos de uso

- Agregadores de noticias multilingues: el modelo permite extraer titulo, cuerpo y fecha de paginas de medios en diez idiomas sin traducir el contenido, lo que reduce el coste de procesar fuentes heterogeneas.
- Sistemas de monitorizacion de medios y alertas: al clasificar autor, fecha y etiquetas, se pueden construir feeds estructurados para seguimiento de audiencia por tema y periodista.
- Construccion de corpus de investigacion: util para extraer automaticamente miles de articulos con metadatos limpios en multiples idiomas, facilitando estudios de linguistica de corpus o de analisis de discurso.
- Pipelines de scraping en produccion: al clasificar nodos del DOM en categorias como `none`, elimina automaticamente menus, pies de pagina y elementos de navegacion, reduciendo el ruido en los datos extraidos.
- Deteccion de autoria y fechado en archivos periodisticos: aprovecha las probabilidades por nodo (`title`, `author`, `publication_date`) para poblar bases de datos historicas de medios que no ofrecen metadatos estructurados.
- Alimentacion de motores de busqueda y plataformas de archivo: la separacion entre `text`, `title` y `tag` facilita la indexacion y la fragmentacion por secciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 134,6 millones de parametros en float32 ocupa aproximadamente 0,5 GB de pesos; en precision reducida o cuantizacion deberia caber con holgura en tarjetas de 4-8 GB, aunque no se especifican datos oficiales de cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090) es suficiente para cargar el modelo; para mayor throughput se puede usar A10, A100 o H100 con procesamiento por lotes de chunks.
- Cabe en GPU consumer: si, practicamente en todas las tarjetas con 4 GB o mas, dada la escala del modelo.
- Opciones de despliegue: Transformers con `pipeline` (`extraction` o `node-classification`) usando `trust_remote_code=True`, o carga manual con `AutoModelForTokenClassification` y `AutoProcessor`; no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ispras-crawlers/newsxlm-markuplm-ae | 134,6 M | no disponible | Clasificacion de nodos HTML multilingue | MIT | Hugging Face |
| microsoft/markuplm-base | ~110-140 M (no disponible exacto) | no disponible | Modelo base de representacion HTML | MIT (segun repo base) | Hugging Face |
| Modelos basados en BERT para NER HTML (por ejemplo, variantes de LayoutLM) | no disponible | no disponible | Extraccion de campos | no disponible | Hugging Face |

Los modelos comparables de la misma familia son las variantes originales de MarkupLM, pero no se dispone de resultados de evaluacion comparativa en la informacion proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Al ser un modelo de clasificacion entrenado con corpus de noticias, puede presentar sesgos derivados de la distribucion de idiomas y medios presentes en NewsXLM; no se documenta ningun analisis de sesgos.
- Riesgo de alucinacion: al no ser generativo, no produce texto inventado, pero puede asignar etiquetas erroneas a nodos ambiguos, especialmente en HTML muy dinamico o generado por JavaScript.
- La longitud de contexto de MarkupLM base limita el tamano maximo del HTML procesable; el pipeline trocea en chunks de 32 nodos por defecto, lo que puede fragmentar documentos muy largos.
- El modelo requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de desplegarlo en entornos de produccion.
- No soporta otras tareas como generacion, pregunta-respuesta o vision; solo clasificacion de nodos.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene revisar la licencia del modelo base y del dataset NewsXLM.
- No hay resultados publicados de benchmarks en la informacion disponible, por lo que la calidad deberia validarse en un conjunto propio antes de usarlo en produccion.

## Enlaces

- [Hugging Face: ispras-crawlers/newsxlm-markuplm-ae](https://huggingface.co/ispras-crawlers/newsxlm-markuplm-ae)
- [Modelo base: microsoft/markuplm-base](https://huggingface.co/microsoft/markuplm-base)
- [Dataset: ispras-crawlers/newsxlm](https://huggingface.co/datasets/ispras-crawlers/newsxlm)
- [Articulo arXiv:2502.02167](https://arxiv.org/abs/2502.02167)
- [Articulo en Proceedings of ISP RAS](https://ispranproceedings.elpub.ru/jour/article/view/2164/1961)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/pbedrin/newsxlm-demo)
