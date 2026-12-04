# gatilin/granite-docling-v2-500m-visual

## Resumen

Granite Docling v2 500M visual components es un repositorio derivado que contiene exclusivamente los pesos de la torre de visión del modelo ibm-granite/granite-docling-v2-500m, publicado por el usuario gatilin. No es un modelo completo: se han extraido los tensores correspondientes a la torre visual, su conector y las proyecciones DeepStack, junto con el enrutador de densidad (density router) y el conector fino. El modelo de lenguaje y el pipeline completo de comprensión documental no estan incluidos.

El objetivo de esta extraccion es permitir reutilizar el componente visual de Docling v2 de forma aislada, por ejemplo para extraccion de caracteristicas (feature-extraction) sobre imagenes de documentos, sin necesidad de cargar el modelo completo. La model card indica que los 250 tensores coincidieron estrictamente con la implementacion oficial de Transformers y que se realizo una prueba de humo con dos fotografias de COCO128 redimensionadas a 512x512, pero se advierte explicitamente de que no es una prueba de precision documental ni de equivalencia extremo a extremo.

El repositorio tiene 0,3 GB, licencia Apache-2.0 heredada del modelo base y solo declara soporte de ingles. Es relevante para quienes necesiten el front-end visual de Docling en pipelines propios de analisis de documentos, pero debe tratarse como un componente, no como un modelo autonomo de OCR o de comprension de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision (vision tower) con conector y proyecciones DeepStack, mas density router y conector fino; el backbone del modelo base es no disponible en la informacion proporcionada |
| Parametros totales | 156.898.562 (segun safetensors del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | feature-extraction |
| Entrada esperada | teselas de imagen normalizadas de 512 x 512 |
| Modelo base | ibm-granite/granite-docling-v2-500m (revision b2c4996c32b9f2279bd4fd04f74804324792e016) |
| Tamano del repositorio | 0,3 GB |
| SHA-256 del archivo extraido | f379ffb105d5da68fcfe5aa687eefb4eb67efaf4c5e7b229756be39341343702 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: extrae y redistribuye un subconjunto de tensores del modelo base ibm-granite/granite-docling-v2-500m. Concretamente incluye la torre de vision, su conector y las proyecciones DeepStack, el density router y el conector fino. Se conservan los nombres originales de los tensores. La model card no detalla la arquitectura interna de la torre de vision (tipo de encoder, numero de capas, dimensiones ocultas), por lo que esa informacion no esta disponible.

En cuanto a validacion, los 250 tensores coincidieron estrictamente con la implementacion oficial de Transformers. La prueba de humo consistio en redimensionar dos fotografias de COCO128 a 512x512, normalizarlas con la media y desviacion tipica del modelo fuente y comprobar que las salidas visuales, del conector, del enrutador y del conector fino eran finitas. El autor advierte que esto no constituye un benchmark de precision documental ni una prueba de equivalencia extremo a extremo. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas visuales a partir de teselas de imagen de 512x512 normalizadas.
- Generacion de caracteristicas DeepStack adicionales para las capas del conector.
- Puntuacion de estados de tesela codificados mediante el density router (relevante para el enrutamiento de densidad del pipeline original).
- Integracion como componente dentro de pipelines propios de comprension de documentos.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni tool calling: el modelo de lenguaje no esta en el repositorio.
- No incluye capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues limitadas a lo declarado por el modelo base (en); no se documentan otras lenguas.
- No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Extraccion de embeddings visuales de paginas de documento: se pueden pasar teselas de 512x512 al componente para obtener caracteristicas que alimenten un buscador vectorial o un clasificador posterior, sin cargar el modelo completo de Docling.
- Preprocesamiento para pipelines de OCR o layout analysis: el componente actua como front-end visual y entrega caracteristicas al resto del pipeline que el usuario construya por su cuenta.
- Investigacion sobre enrutamiento de densidad: el density router incluido permite experimentar con la seleccion de teselas relevantes en funcion de su estado codificado.
- Prototipado de sistemas de comprension documental: util para validar la parte visual de Docling v2 en un entorno controlado antes de integrar el modelo base completo.
- Analisis de imagenes de documentos en lotes: al ser un componente ligero (0,3 GB) se puede desplegar en entornos con recursos limitados para generar caracteristicas de forma masiva.
- Verificacion de reproducibilidad: util para comparar las salidas del componente extraido con las del modelo oficial y comprobar la integridad de los tensores en un despliegue propio.
- Fine-tuning de cabezas posteriores: las caracteristicas visuales y DeepStack pueden servir como entrada congelada para entrenar clasificadores o regresores especificos de documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es una prueba de humo con dos imagenes de COCO128 que comprueba que las salidas son finitas, sin metricas de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 156,9 millones de parametros en safetensors, el peso en precision nativa ronda los 0,3 GB, por lo que en fp32 serian aproximadamente 0,6 GB y en fp16 unos 0,3 GB, sin contar activaciones ni el resto del pipeline.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojar el componente, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: si, segun el recuento de parametros, aunque no hay confirmacion oficial ni pruebas de rendimiento publicadas.
- Opciones de despliegue: el repositorio proporciona un modulo `component.py` con la funcion `load_components` y un `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un componente visual de feature-extraction estos motores no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/granite-docling-v2-500m-visual | 156,9 M (solo vision) | no disponible | feature-extraction visual | apache-2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m | no disponible en la informacion proporcionada | no disponible | comprension documental completa | no disponible en la informacion proporcionada | Hugging Face |
| Otros extractores visuales de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La unica referencia directa es el modelo base del que se extrajo el componente.

## Limitaciones y advertencias

- No es un modelo autonomo: carece de modelo de lenguaje y de pipeline de documento completo, por lo que no puede generar texto ni responder preguntas por si solo.
- La validacion es una prueba de humo, no un benchmark: no hay garantia de equivalencia extremo a extremo con el modelo oficial.
- Solo declara ingles como idioma soportado.
- La extraccion se realizo leyendo rangos del safetensors fuente desde un espejo de ModelScope fijado; el shard completo no se descargo ni se verifico de forma independiente, segun la propia model card.
- Riesgo de sesgos y de alucinacion: no evaluado en la informacion disponible; al ser un extractor de caracteristicas, el riesgo de alucinacion textual no aplica directamente, pero las caracteristicas pueden heredar sesgos del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que el texto de licencia incluido se suministra por comodidad y que la declaracion proviene de la model card original; conviene verificar la licencia del modelo base antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se documentan requisitos de contexto, cuantizacion ni latencia, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio del componente: https://huggingface.co/gatilin/granite-docling-v2-500m-visual
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revision del modelo base citada: b2c4996c32b9f2279bd4fd04f74804324792e016
- Archivos de validacion y procedencia citados en la model card: `validation.json`, `extraction.json`, `tensor_mapping.json`
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
