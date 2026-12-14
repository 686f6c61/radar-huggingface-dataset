# alphaedge-ai/granite-embedding-107m-jpn-32768

## Resumen

`alphaedge-ai/granite-embedding-107m-jpn-32768` es un modelo de embeddings de frases (sentence-transformers) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la tecnica de *trimming* de vocabulario, especializado para el idioma japones. El autor del modelo derivado es alphaedge-ai, mientras que el modelo base original fue desarrollado por IBM Research dentro de la familia Granite Embedding. El problema que resuelve es el sobredimensionamiento del vocabulario multilingue original (250.002 tokens) cuando solo se necesita cubrir un idioma: al recortar el vocabulario a 32.768 tokens, el modelo pasa de 106.994.304 a 23.576.448 parametros, una reduccion del 77,96 %.

La arquitectura subyacente es XLM-RoBERTa (encoder transformer), reutilizada como modelo de embeddings con cabecera de similitud de frases. El modelo conserva la longitud de contexto del original (hasta 32.768 tokens, segun el sufijo del nombre), lo que lo hace adecuado para tareas de recuperacion sobre documentos largos en japones. Su relevancia actual radica en que permite desplegar un encoder de embeddings japones con una huella de memoria muy reducida (repo de 0,1 GB), apto para entornos con recursos limitados o para indexacion masiva de corpus japoneses.

El modelo se publica bajo licencia Apache 2.0 y esta pensado exclusivamente para japones: los tokens no frecuentes en ese idioma fueron eliminados del vocabulario, por lo que su rendimiento en otras lenguas se degrada de forma notable. No es un modelo generativo, sino un encoder para similitud semantica y recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), sentence-transformers |
| Parametros totales | 23.576.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun nombre del modelo; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa con cabecera de similitud de frases, derivado por *trimming* del modelo base `ibm-granite/granite-embedding-107m-multilingual`. El proceso de trimming consiste en identificar los tokens del vocabulario original (250.002) que son relevantes para el japones y conservar solo esos, reduciendo el vocabulario a 32.768 tokens. La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que aporta la frecuencia de uso de tokens en corpus japoneses reales. Tras el recorte se reajustan las matrices de embedding y de salida para que coincidan con el nuevo tamano de vocabulario.

No se indica en la informacion disponible si hubo un reentrenamiento adicional, fine-tuning o fases de RLHF/DPO tras el trimming; el autor afirma que el modelo recortado "deberia comportarse de forma similar al original" en japones, lo que sugiere que el ajuste es principalmente estructural y no un reentrenamiento completo. La innovacion tecnica destacable es precisamente el trimming de vocabulario: reduce el numero de parametros en un 77,96 % y el vocabulario en un 86,89 % manteniendo, en teoria, la calidad en el idioma objetivo. El modelo base Granite Embedding esta descrito en el paper arXiv:2502.20204.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion en japones.
- Codificacion diferenciada de consultas y documentos (`encode_query` / `encode_document`), orientada a motores de busqueda semantica.
- Calculo de similitud entre embeddings para ranking de documentos.
- Soporte de contexto largo (hasta 32.768 tokens segun el nombre del modelo), util para fragmentos de documento extensos.
- Integracion con la libreria `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder puro.
- Capacidad multilingue limitada al japones; el resto de idiomas no esta cubierto de forma fiable.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos en japones y recuperar los fragmentos mas relevantes ante una consulta en el mismo idioma, aprovechando el contexto largo para indexar pasajes extensos sin trocear en exceso.
- RAG (generacion aumentada por recuperacion) sobre documentacion japonesa: usar el modelo como recuperador en un pipeline RAG donde el generador sea otro LLM; la huella reducida permite ejecutar el recuperador en la misma GPU que el generador o en CPU.
- Deduplicacion y clustering de textos japoneses: calcular embeddings de grandes volumenes de articulos o registros y agrupar por similitud coseno para eliminar duplicados o clasificar tematicamente.
- Moderacion y filtrado de contenido: comparar mensajes entrantes contra una base de ejemplos etiquetados en japones para detectar contenido similar a casos conocidos.
- Sistemas de recomendacion de contenido en japones: representar articulos, productos o entradas de blog como vectores y recomendar elementos cercanos al historial del usuario.
- Clasificacion de tickets de soporte en japones: generar embeddings de las consultas y entrenar un clasificador ligero (regresion logistica, kNN) sobre ellos para enrutar tickets por categoria.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB en el repositorio y ~23,5 M de parametros, cabe en CPU y en GPUs de consumo, lo que permite servir recuperacion en produccion con coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,5 M de parametros en FP32 el modelo ocupa aproximadamente 0,09 GB, y en FP16 unos 0,05 GB. La memoria adicional depende del tamano de lote y de la longitud de secuencia (hasta 32.768 tokens).
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes y secuencias largas se recomienda A100, H100 o L40S. Para uso ligero basta una RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM libre, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y exportacion a ONNX si se necesita. No se indica soporte explicito de llama.cpp u Ollama (no aplica a encoders de este tipo en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; a titulo orientativo, un encoder de este tamano procesa lotes de cientos de frases por segundo en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-jpn-32768 | 23,5 M | 32.768 (segun nombre) | ja | Apache 2.0 | Version recortada para japones |
| ibm-granite/granite-embedding-107m-multilingual | 107,0 M | 32.768 (modelo base) | multilingue | Apache 2.0 | Modelo original sin recortar |
| Modelos de embeddings japoneses de terceros (p. ej. variantes de sentence-transformers para ja) | no disponible | no disponible | ja | variable | No se dispone de datos comparativos en la informacion |

La comparativa directa mas relevante es con su modelo base: el recorte reduce parametros un 77,96 % y vocabulario un 86,89 %, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparado con otros encoders japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japones: el rendimiento en otros idiomas se degrada de forma significativa porque los tokens no frecuentes en japones fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo: al derivar del modelo base y minar datos de FineWeb-2, puede heredar sesgos presentes en el corpus web japones utilizado para la seleccion de tokens.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud semantica puede producir recuperaciones erroneas si los embeddings no discriminan bien dominios tecnicos especializados.
- La longitud de contexto de 32.768 tokens se deduce del nombre del modelo y no esta confirmada de forma explicita en la model card; conviene validarla antes de usarla en produccion.
- No se documentan procesos de evaluacion ni benchmarks: la afirmacion de que "deberia comportarse de forma similar al original" no esta respaldada con metricas en la informacion disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- El modelo tiene muy poca traccion en el Hub (35 descargas, 0 likes) y fue creado en 2026; no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-jpn-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Blog Introduction to Trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
