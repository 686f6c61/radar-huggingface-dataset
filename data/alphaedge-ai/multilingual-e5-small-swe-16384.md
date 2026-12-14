# alphaedge-ai/multilingual-e5-small-swe-16384

## Resumen

`multilingual-e5-small-swe-16384` es un modelo de embeddings de frases (sentence-similarity) publicado por alphaedge-ai, derivado de `intfloat/multilingual-e5-small` mediante la tecnica de *trimming* de vocabulario. El objetivo es reducir drasticamente el tamano del modelo eliminando los tokens del vocabulario que no son relevantes para el sueco, manteniendo el comportamiento del modelo original para esa lengua. El resultado es un modelo un 76,26 % mas pequeno (27,93 M de parametros frente a 117,65 M) con un vocabulario de 16.384 tokens frente a los 250.037 originales, una reduccion del 93,44 %.

La relevancia de este modelo es practica: un encoder BERT de embeddings con menos de 28 M de parametros y un repositorio de 0,1 GB puede desplegarse en entornos con recursos muy limitados (CPU, dispositivos edge, contenedores pequenos) y sirve para tareas de busqueda semantica y recuperacion de informacion en sueco. No es un modelo generativo: no produce texto, solo representaciones vectoriales.

Al estar especializado en sueco, el modelo pierde la cobertura multilingue del original: los tokens de otros idiomas fueron eliminados del vocabulario, por lo que su uso fuera del sueco no esta garantizado. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, derivado de multilingual-e5-small) |
| Parametros totales | 27.931.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base E5-small admite 512 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 250.037) |
| Dimension de embedding | no disponible en la informacion proporcionada |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de `intfloat/multilingual-e5-small`, sobre el que se ha aplicado la tecnica de *trimming* descrita por Bourdois et al. (2026). Esta tecnica consiste en reducir el vocabulario del tokenizador a un subconjunto de tokens seleccionados mediante mineria sobre un corpus representativo del idioma objetivo, y recortar en consecuencia las matrices de embedding de entrada y de salida del modelo. En este caso, el corpus de mineria fue `lbourdois/fineweb-2-trimming`, con 200.000 textos en sueco.

El resultado es un modelo de 27,93 M de parametros (frente a 117,65 M del original) con un vocabulario de 16.384 tokens. No se ha realizado un reentrenamiento completo ni un ajuste fino adicional segun la informacion disponible: el trimming conserva los pesos de las capas internas y solo recorta las filas del embedding asociadas a tokens descartados. La model card indica que el modelo deberia comportarse de forma similar al original en sueco, pero advierte que puede degradarse en otros idiomas. No se especifican datos sobre RLHF, DPO ni composicion del dataset de entrenamiento original mas alla de la referencia al paper de Multilingual E5.

## Capacidades

- Generacion de embeddings de frases para tareas de similitud semantica y recuperacion de informacion.
- Codificacion separada de consultas y documentos (`encode_query` / `encode_document`), siguiendo la convencion del modelo E5.
- Busqueda semantica y ranking de documentos en sueco.
- Clustering y deduplicacion de textos en sueco.
- Clasificacion de textos mediante embeddings (con un cabezal externo).
- Compatible con `sentence-transformers` y con `text-embeddings-inference` para despliegue como servicio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en sueco dentro de un corpus documental: el modelo genera embeddings de consultas y fragmentos y permite ordenar por similitud coseno con un coste computacional minimo gracias a sus 27,93 M de parametros.
- Motor de recuperacion para RAG (retrieval-augmented generation) en sueco: se usa como recuperador ligero que alimenta a un LLM generativo, con la ventaja de que cabe en CPU y no compite por VRAM con el modelo generador.
- Deduplicacion de articulos o registros en sueco: se calculan embeddings y se agrupan por similitud para detectar contenido repetido en pipelines de datos.
- Clasificacion y enrutado de tickets de soporte en sueco: los embeddings alimentan un clasificador ligero (regresion logistica, kNN) para asignar categoria o departamento.
- Despliegue en entornos edge o contenedores con poca memoria: el repositorio de 0,1 GB y los 28 M de parametros permiten servirlo en dispositivos con recursos limitados o en funciones serverless.
- Filtrado de candidatos en sistemas de recomendacion de contenido en sueco: se compara la similitud entre el perfil del usuario y los items para preordenar resultados antes de un ranking mas costoso.
- Moderacion o agrupacion de comentarios en sueco: se agrupan mensajes por tematica para revision manual o para detectar duplicados en foros y redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las metricas de reduccion de vocabulario y de parametros (93,44 % y 76,26 % respectivamente), sin evaluaciones de MTEB, retrieval ni similitud semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (27,93 M de parametros, aproximadamente 112 MB de pesos); menos de 60 MB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere GPU dedicada. Una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, etc.) e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `endpoints_compatible`), ONNX Runtime, y en general cualquier runtime compatible con BERT.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-swe-16384 | 27,93 M | 16.384 | sueco | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,65 M | 250.037 | multilingue | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible en esta ficha | no disponible | multilingue | MIT | no disponible |
| Modelos de embeddings especificos para sueco (p. ej. variantes de KBLab) | no disponible | no disponible | sueco | variable | no disponible |

La comparacion principal es contra el modelo base: el trimmed es un 76,26 % mas pequeno y un 93,44 % mas ligero en vocabulario, a cambio de perder cobertura multilingue. Frente a otros modelos de embeddings para sueco no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en sueco; los tokens de otros idiomas fueron eliminados del vocabulario, por lo que su rendimiento en lenguas distintas del sueco puede degradarse notablemente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de recuperacion irrelevante si se usa fuera de dominio o idioma.
- No se han publicado evaluaciones de calidad (MTEB u otras) que confirmen que el rendimiento en sueco se mantiene respecto al original; la model card solo afirma que "deberia" comportarse de forma similar.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y del dataset de mineria (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- El modelo tiene solo 24 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se especifica la dimension de embedding ni la longitud de contexto en la informacion disponible; para produccion conviene verificar ambos datos contra el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-swe-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
