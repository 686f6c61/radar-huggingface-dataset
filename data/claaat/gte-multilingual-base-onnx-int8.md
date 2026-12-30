# claaat/gte-multilingual-base-onnx-int8

## Resumen

gte-multilingual-base-onnx-int8 es una version cuantizada a int8 y exportada a ONNX del modelo de embeddings Alibaba-NLP/gte-multilingual-base, publicada por el usuario claaat. Convierte textos en vectores densos de 768 dimensiones para tareas de similitud semantica, busqueda y recuperacion de informacion (RAG). Su rasgo diferencial es que esta optimizado para ejecutarse en CPU: segun la model card, es 2,9 veces mas rapido que el original en CPU manteniendo el 99 % de la calidad de busqueda, con un repositorio de 0,8 GB y un archivo ONNX cuantizado de 376 MB.

El modelo base es un transformer encoder de Alibaba-NLP, orientado a la extraccion de caracteristicas y a la similitud de frases, con soporte para 18 idiomas. Esta version mantiene la salida de embedding de 768 dimensiones y se integra con la libreria transformers.js para JavaScript, ademas de Sentence Transformers, FastEmbed, LangChain y LlamaIndex en Python.

Es relevante ahora porque permite desplegar busqueda semantica y pipelines RAG multilingues sin GPU, con un modelo pequeno y sin codigo remoto, lo que simplifica el despliegue en entornos de CPU, servidores modestos o navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Alibaba-NLP/gte-multilingual-base), exportado a ONNX |
| Parametros totales | no disponible (el modelo base es "base"; no consta el numero exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (recomendado; los textos mas largos deben dividirse) |
| Tipos de cuantizacion | int8 (archivo ONNX cuantizado) |
| Idiomas soportados | 18: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (archivo cuantizado int8); tokenizer.json |
| Dimension del embedding | 768 |
| Libreria | transformers.js |
| Tamano del repo | 0,8 GB (archivo int8: 376 MB) |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

Se trata de un transformer encoder de tipo GTE (General Text Embeddings) perteneciente a la familia de Alibaba-NLP, con un modelo base de tamano "base". Esta publicacion no reinenta desde cero: es una version cuantizada a int8 y exportada a ONNX del modelo Alibaba-NLP/gte-multilingual-base, realizada por el usuario claaat. La model card menciona un articulo asociado (arXiv 2407.19669) en las etiquetas del repositorio.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas de pooling o normalizacion) no estan disponibles en la informacion proporcionada. La model card indica que no requiere codigo remoto y que la salida sigue el formato de sentence-transformers con pooling deshabilitado en la integracion de FastEmbed (la normalizacion se gestiona a nivel de usuario, ya que la similitud coseno se calcula por producto escalar de los embeddings en los ejemplos mostrados).

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para similitud semantica.
- Busqueda semantica multilingue en 18 idiomas.
- Recuperacion de informacion para RAG y question answering sobre corpus de documentos.
- Extraccion de caracteristicas (feature-extraction).
- Integracion con Sentence Transformers, FastEmbed, LangChain, LlamaIndex y transformers.js.
- Ejecucion en CPU sin GPU y sin codigo remoto.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento de multiples pasos.

## Casos de uso

- Busqueda semantica multilingue en un sitio web o base de conocimiento: se indexan documentos cortos de hasta 256 tokens y se recuperan los mas similares a una consulta, funcionando bien en entornos sin GPU.
- Pipeline RAG para chatbots: usar los embeddings como componente de recuperacion en LangChain o LlamaIndex, aprovechando la integracion lista para usar y el tamanio de 376 MB.
- Deduplicacion y agrupacion de textos: calcular similitud coseno entre pares de textos para detectar duplicados o clusters, con coste de inferencia bajo en CPU.
- Clasificacion zero-shot por similitud: comparar la embedding de un texto con las embeddings de etiquetas descriptivas para asignar categorias, util en entornos de moderacion o etiquetado.
- Busqueda en navegador con transformers.js: ejecutar la extraccion de caracteristicas del lado del cliente en JavaScript sin servidor de inferencia.
- Recomendacion de contenido por similitud: embeber articulos, productos o preguntas frecuentes y sugerir el contenido mas afine a la consulta del usuario.
- Enrutamiento de consultas en call centers: asignar una pregunta entrante al articulo o departamento mas relevante mediante la similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion proporcionada. La model card solo aporta datos comparativos frente al modelo original:

| Metrica | Valor |
|---|---|
| Velocidad en CPU respecto a Alibaba-NLP/gte-multilingual-base | 2,9 veces mas rapido |
| Calidad de busqueda conservada | 99 % respecto al original |
| Calidad del archivo int8 de onnx-community (referencia) | 96 % del original |

## Requisitos de hardware

- VRAM necesaria: ninguna; el modelo esta optimizado para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier maquina con CPU razonable.
- Cabeen GPU de consumo (RTX 4090, etc.): si, aunque no es su caso de uso principal.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), Sentence Transformers con backend ONNX, FastEmbed, LangChain, LlamaIndex, transformers.js en JavaScript, y ONNX Runtime para el ejemplo Python sin PyTorch.
- Latencia y throughput: la model card no da valores absolutos; solo la mejora de 2,9 veces frente al original en CPU.
- Tamano en disco: 0,8 GB de repositorio; archivo cuantizado int8 de 376 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/gte-multilingual-base-onnx-int8 | no disponible (base) | 256 tokens | 99 % del original en busqueda | apache-2.0 | ONNX int8 para CPU |
| Alibaba-NLP/gte-multilingual-base | no disponible (base) | no disponible | referencias del original | apache-2.0 | Hugging Face y sentence-transformers |
| onnx-community/gte-multilingual-base (int8) | no disponible (base) | no disponible | 96 % del original | apache-2.0 | ONNX int8 |

No está disponible el detalle de otros modelos comparables fuera del ecosistema GTE.

## Limitaciones y advertencias

- Ventana de contexto corta: la model card recomienda textos de hasta 256 tokens; los documentos largos deben dividirse en fragmentos.
- No es un modelo generativo: no responde preguntas ni genera texto, solo produce embeddings.
- Riesgo de sesgos y alucinacion: al no generar texto, no alucina contenido, pero los sesgos del corpus de entrenamiento del modelo base pueden reflejarse en las recuperaciones.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Alibaba-NLP/gte-multilingual-base por si hubiera restricciones adicionales no reflejadas aqui.
- Dependencias: el ejemplo de Sentence Transformers requiere versiones concretas (sentence-transformers >=5.7,<6 y transformers<4.58) para evitar conflictos con el componente ONNX.
- El archivo int8 de este repo no es oficial de onnx-community: es una cuantizacion de terceros (usuario claaat) y conviene validar su calidad en el caso de uso concreto.
- No se dispone de benchmarks independientes que confirmen las cifras del 99 % de calidad y 2,9x de velocidad declaradas en la model card.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/claaat/gte-multilingual-base-onnx-int8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/claaat/multilingual-search-demo
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Articulo arXiv referenciado: https://arxiv.org/abs/2407.19669
