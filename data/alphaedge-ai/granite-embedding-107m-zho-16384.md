# alphaedge-ai/granite-embedding-107m-zho-16384

## Resumen

granite-embedding-107m-zho-16384 es un modelo de embeddings de frases derivado de ibm-granite/granite-embedding-107m-multilingual, publicado por alphaedge-ai. Se trata de una version "trimmed" (podada) del modelo original, en la que se ha reducido drasticamente el vocabulario para optimizarlo exclusivamente al chino. El modelo base es un transformer tipo XLM-RoBERTa de IBM, disenado para similitud semantica y recuperacion de informacion multilingue.

La poda se ha realizado mediante la tecnica de trimming descrita en el blog de Hugging Face, que consiste en eliminar del vocabulario los tokens poco frecuentes en el idioma objetivo y recortar las matrices de embedding correspondientes. El resultado es un modelo un 83,84% mas pequeno en parametros (de 106.994.304 a 17.284.992) y con un vocabulario reducido de 250.002 a 16.384 tokens (una reduccion del 93,45%). Esto reduce significativamente el uso de memoria y el tamano del repositorio (0,1 GB).

Es relevante para desarrolladores que necesitan un modelo de embeddings ligero y especializado en chino para busqueda semantica, RAG o clustering de documentos, con un coste de despliegue muy inferior al del modelo original. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El modelo se publico en febrero de 2026 y se actualizo en diciembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), derivado de granite-embedding-107m-multilingual |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en la arquitectura XLM-RoBERTa, heredada del modelo base granite-embedding-107m-multilingual de IBM. No es un modelo generativo, sino un modelo de embeddings que produce representaciones vectoriales densas de frases y documentos para tareas de similitud semantica. La innovacion principal no reside en la arquitectura, sino en el proceso de trimming: se analizaron 200.000 textos en chino del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario original resultaban relevantes, y se eliminaron los restantes, recortando en consecuencia las matrices de embedding y la capa de salida.

El resultado es un modelo con un vocabulario de 16.384 tokens (frente a los 250.002 del original) y 17,28 millones de parametros (frente a 106,99 millones). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de preentrenamiento original ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings). La model card indica que el modelo podado deberia comportarse de forma similar al original en chino, pero puede rendir peor en otros idiomas porque se han eliminado tokens no frecuentes en el idioma seleccionado.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion de informacion.
- Soporte de codificacion asimetrica mediante los metodos `encode_query` y `encode_document` de sentence-transformers.
- Capacidad multilingue limitada: el modelo esta optimizado exclusivamente para chino; el resto de idiomas puede degradarse por la poda del vocabulario.
- Integracion con la libreria sentence-transformers y con text-embeddings-inference (segun los tags del Hub).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en chino: el modelo genera embeddings de consultas y documentos para un motor de recuperacion; su vocabulario podado a 16.384 tokens reduce el coste de memoria y almacenamiento del indice vectorial, lo que lo hace adecuado para corpus grandes en chino.
- RAG (retrieval-augmented generation) sobre documentacion en chino: se usa como retriever para alimentar un LLM generativo con fragmentos relevantes; su tamano reducido permite desplegarlo junto al generador en la misma GPU o en CPU.
- Clustering y deduplicacion de documentos: los embeddings permiten agrupar articulos, tickets o registros similares en chino; el bajo numero de parametros acelera el proceso sobre lotes grandes.
- Moderacion de contenido y deteccion de duplicados: comparar embeddings de mensajes entrantes contra una base de referencia para identificar contenido repetido o similar, con un coste de inferencia minimo.
- Recomendacion de contenidos: calcular similitud entre el historial de un usuario y el catalogo de articulos en chino para generar recomendaciones semanticas.
- Clasificacion zero-shot mediante similitud: comparar el embedding de un texto con embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento adicional.
- Indexacion de bajo coste en entornos con recursos limitados: al ocupar 0,1 GB, puede desplegarse en contenedores pequenos o en CPU para tareas de embeddings por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, MTEB, retrieval ni ninguna otra metrica comparativa; solo indica cualitativamente que el modelo podado deberia rendir de forma similar al original en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,28 M de parametros, aproximadamente 69 MB de pesos) y menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe holgadamente en cualquier GPU consumer e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (segun tags), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-zho-16384 | 17,28 M | no disponible | zh | Apache 2.0 | Version podada del modelo de IBM, 83,84% mas pequena |
| ibm-granite/granite-embedding-107m-multilingual | 106,99 M | no disponible | multilingue | Apache 2.0 | Modelo original, mayor cobertura idiomatica y mayor huella de memoria |
| Modelos de embeddings chinos de proposito general | no disponible | no disponible | zh | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni especificaciones de alternativas comparables. El modelo podado ofrece una reduccion del 83,84% en parametros y del 93,45% en vocabulario frente al original, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para chino; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en el idioma objetivo.
- Riesgo de alucinacion no aplicable en sentido estricto (no es generativo), pero los embeddings pueden producir similitudes erroneas en dominios muy especializados o con vocabulario fuera del vocabulario podado.
- Sesgos conocidos: no se documentan en la model card; al derivar del dataset fineweb-2, puede heredar sesgos presentes en textos web en chino.
- Limitaciones de contexto: la longitud maxima de secuencia no se especifica en la informacion disponible; conviene verificarla antes de usarlo con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- Caveat para produccion: al ser un modelo podado, conviene validar su rendimiento en el dominio concreto antes de sustituir al modelo original; la model card advierte explicitamente de que puede no rendir bien en otros idiomas.
- El numero de descargas (24) y de likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-zho-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Blog Introduction to Trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
