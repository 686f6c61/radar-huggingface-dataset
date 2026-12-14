# DatologyAI/luxical-two

## Resumen

Luxical-Two es un modelo de embeddings de texto desarrollado por DatologyAI que combina representaciones lexicas y densas ("lexical-dense") para generar vectores de 256 dimensiones a partir de documentos completos. Se construye sobre la libreria propietaria Luxical 2.0 y se ha destilado a partir de un ensamble de cuatro modelos docentes de embeddings neuronales complementarios, entrenado sobre 500 millones de documentos. Su proposito es ofrecer similitud semantica y recuperacion de informacion de alta calidad con un coste computacional bajo, sin necesidad de GPU.

El modelo esta disenado explicitamente para inferencia en CPU con alto throughput, lo que lo hace atractivo para pipelines de recuperacion a gran escala, busqueda semantica y sistemas RAG donde el coste por embedding es un factor critico. Cubre prosa en ingles, texto web multilingue, codigo fuente y documentos tecnicos y matematicos. Con 518 millones de parametros y una licencia Apache 2.0, se posiciona como una alternativa ligera y permisiva frente a modelos de embeddings densos de mayor tamano.

Su relevancia actual radica en la combinacion de una dimensionalidad reducida (256), soporte multilingue declarado para diez idiomas y un enfoque hibrido lexico-denso que busca conservar la precision de la coincidencia exacta de terminos sin renunciar a la generalizacion semantica de los embeddings neuronales. La integracion con `transformers` y `sentence-transformers` facilita su adopcion, si bien requiere instalar el paquete `luxical` y confiar en el codigo remoto del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Luxical 2.0 (lexical-dense), destilada de un ensamble de cuatro docentes neuronales; codigo personalizado |
| Parametros totales | 518.068.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, zh, de, fr, hi, ja, pt, ru, es, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 2,1 GB) |
| Dimension del embedding | 256 |
| Pipeline | feature-extraction / sentence-similarity |
| Libreria | sentence-transformers, transformers (custom_code) |
| Requisitos de ejecucion | `luxical>=2.0.0`, CPython 3.11-3.13, macOS/Linux |

## Arquitectura y entrenamiento

Luxical-Two emplea la arquitectura propietaria Luxical 2.0, descrita por el autor como un modelo "lexical-dense" que fusiona senales de coincidencia lexica con representaciones densas. El modelo se ha destilado a partir de un ensamble de cuatro modelos docentes de embeddings neuronales complementarios, lo que permite transferir capacidad de representacion semantica a una arquitectura mas ligera y eficiente en CPU. El entrenamiento se realizo sobre 500 millones de documentos, con cobertura declarada de prosa en ingles, texto web multilingue, codigo fuente y documentos tecnicos y matematicos.

La innovacion principal es la generacion de embeddings de documento completo de 256 dimensiones optimizados para alto throughput sin aceleracion por GPU. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion precisa del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco especifica la longitud maxima de contexto soportada. El modelo requiere cargar codigo remoto (`trust_remote_code=True`) y depende del paquete nativo `luxical>=2.0.0`, que solo da soporte a CPython 3.11-3.13 en macOS y Linux.

## Capacidades

- Generacion de embeddings de texto de 256 dimensiones para similitud semantica y recuperacion.
- Extraccion de caracteristicas (feature extraction) para pipelines de busqueda y clasificacion.
- Representacion de documentos completos, no solo frases cortas.
- Soporte multilingue declarado para arabe, chino, aleman, frances, hindi, japones, portugues, ruso, espanol e ingles.
- Manejo de codigo fuente y documentos tecnicos y matematicos.
- Inferencia en CPU con optimizacion de throughput, sin requerir GPU.
- Integracion con `transformers`, `sentence-transformers` y el paquete nativo `luxical`.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica a gran escala: indexar millones de documentos con vectores de 256 dimensiones reduce el coste de almacenamiento y acelera la busqueda por similitud, y la inferencia en CPU permite desplegar la indexacion en clusters sin GPU.
- Sistemas RAG (retrieval-augmented generation): el modelo actua como recuperador de pasajes para alimentar a un LLM generativo; su soporte de documentos completos y multilingue encaja en bases de conocimiento heterogeneas.
- Deduplicacion y agrupamiento de corpus: generar embeddings de grandes volumenes de texto web para detectar near-duplicates y agrupar documentos por similitud, aprovechando el throughput en CPU.
- Busqueda de codigo: representar fragmentos de codigo fuente y consultas en lenguaje natural para construir buscadores internos de repositorios o asistentes de documentacion tecnica.
- Clasificacion y enrutamiento de tickets: usar los embeddings como caracteristicas de entrada para clasificadores ligeros que enrutan consultas de soporte por tema o idioma.
- Moderacion y analisis de contenido multilingue: comparar textos contra taxonomias de referencia en diez idiomas para detectar contenido similar o duplicado.
- Recuperacion en entornos con recursos limitados: desplegar busqueda semantica en dispositivos o servidores sin GPU gracias a la optimizacion para CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU por diseno; no requiere GPU.
- VRAM estimada para inferencia: no aplica en el flujo principal (CPU); el modelo pesa 2,1 GB en safetensors.
- GPU recomendadas: no disponibles; el autor no declara soporte GPU para inferencia estandar (el fine-tuning acelerado por GPU se ofrece via el paquete nativo `luxical`).
- Cabe en cualquier maquina consumer con suficiente RAM para cargar los pesos (aproximadamente 2 GB mas overhead).
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, `sentence-transformers`, paquete nativo `luxical>=2.0.0`.
- Entornos soportados: CPython 3.11-3.13 en macOS y Linux.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Multilingue | Licencia |
|---|---|---|---|---|---|
| Luxical-Two | 518 M | 256 | no disponible | Si (10 idiomas) | Apache 2.0 |
| Alternativas densas de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables que permitan una comparacion cuantitativa fiable. Se recomienda consultar el informe tecnico del autor para obtener referencias comparativas.

## Limitaciones y advertencias

- Requiere cargar codigo remoto (`trust_remote_code=True`) y confiar en el repositorio; supone un riesgo de seguridad en entornos de produccion.
- Depende del paquete propietario `luxical>=2.0.0`, con soporte limitado a CPython 3.11-3.13 y macOS/Linux; no se declara soporte para Windows.
- La longitud maxima de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- No se detallan sesgos conocidos ni evaluaciones de robustez; al entrenarse sobre texto web, es probable que herede sesgos del corpus, aunque no se cuantifican.
- Riesgo de que la similitud lexica favorezca coincidencias superficiales de terminos frente a equivalencias semanticas profundas; conviene validar en el dominio de uso.
- No se publican resultados de benchmarks en la informacion disponible, por lo que su rendimiento relativo frente a alternativas no puede verificarse.
- Es un modelo exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes, vision o audio.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del paquete `luxical` puede imponer condiciones adicionales no detalladas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DatologyAI/luxical-two
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.17639
- Blog post: https://www.datologyai.com/blog/luxical-two
- Repositorio GitHub: https://github.com/datologyai/luxical
