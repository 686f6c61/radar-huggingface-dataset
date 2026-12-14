# alphaedge-ai/granite-embedding-107m-kor-32768

## Resumen

`alphaedge-ai/granite-embedding-107m-kor-32768` es un modelo de embeddings de frases derivado de `ibm-granite/granite-embedding-107m-multilingual` de IBM, especializado para coreano mediante la tecnica de trimming (reduccion de vocabulario). El autor, alphaedge-ai, ha recortado el vocabulario original de 250.002 tokens a 32.768, eliminando los tokens poco frecuentes en coreano, lo que reduce el tamano del modelo un 77,96% (de 106.994.304 a 23.576.448 parametros) y su huella de memoria de forma proporcional.

El modelo conserva la arquitectura XLM-RoBERTa del original y la funcionalidad de similitud semantica (pipeline `sentence-similarity`), pero pierde cobertura multilingue: solo esta optimizado para coreano. Es relevante para despliegues en produccion con recursos limitados que necesiten busqueda semantica o RAG exclusivamente en coreano, donde el recorte de vocabulario reduce costes de inferencia y almacenamiento sin degradar significativamente la calidad en ese idioma.

El contexto maximo de 32.768 tokens (reflejado en el nombre) lo hace util para embeber documentos largos en una sola pasada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 23.576.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa obtenido por trimming del modelo base `ibm-granite/granite-embedding-107m-multilingual`. El proceso de trimming consiste en identificar los tokens del vocabulario original (250.002) que son relevantes para coreano, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y eliminar el resto. Esto reduce el vocabulario a 32.768 tokens y, con ello, la matriz de embeddings y la capa de salida, que concentran la mayor parte de los parametros en este tipo de modelos. El resultado es un modelo de 23.576.448 parametros frente a los 106.994.304 del original.

No se especifica en la informacion disponible si hubo un re-entrenamiento adicional tras el trimming ni detalles sobre la composicion exacta del dataset de mineria mas alla de los 200.000 textos. El modelo base de IBM se entreno con objetivos de similitud de frases (contrastivo) y esta disenado para tareas de retrieval y sentence-similarity. La innovacion principal de esta variante es puramente de eficiencia: mismo comportamiento esperado en coreano con una huella mucho menor.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Soporte de `encode_query` y `encode_document` (interfaz sentence-transformers) para pipelines de retrieval asimetrico.
- Busqueda semantica y ranking por similitud coseno.
- Embedding de documentos largos gracias a su ventana de 32.768 tokens.
- Capacidad multilingue: no (solo coreano; el vocabulario recortado elimina tokens de otros idiomas).
- Tool calling / function calling: no aplica (es un modelo de embeddings, no generativo).
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Capacidad especial: reduccion de vocabulario especifica para coreano, lo que reduce el coste de almacenamiento de embeddings y el tiempo de inferencia.

## Casos de uso

- Busqueda semantica en coreano: indexar un corpus de documentos coreanos y recuperar los mas relevantes para una consulta, usando `encode_document` para el indice y `encode_query` para las busquedas. El vocabulario recortado reduce el tamano del indice y acelera la codificacion.
- RAG (retrieval-augmented generation) sobre documentacion en coreano: embeber chunks de documentacion interna o bases de conocimiento y alimentar un LLM generativo con los fragmentos recuperados. La ventana de 32.768 tokens permite chunks largos sin truncar.
- Deduplicacion y clustering de textos coreanos: calcular similitudes entre pares de documentos para agrupar noticias, tickets o registros duplicados en pipelines de limpieza de datos.
- Moderacion y clasificacion semantica: comparar mensajes de usuarios contra un conjunto de patrones etiquetados para detectar contenido similar a casos conocidos, con bajo coste por inferencia.
- Sistemas de recomendacion de contenido en coreano: embeber articulos, productos o publicaciones y calcular similitud con el historial del usuario para generar recomendaciones.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 0,1 GB en el repositorio y ~24M de parametros, cabe en CPU y en GPUs consumer, lo que permite servir embeddings en edge o en contenedores pequenos sin GPU dedicada.
- Motor de busqueda para e-commerce coreano: embeber descripciones de producto y consultas de usuarios para busqueda por intencion semantica en lugar de coincidencia exacta de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" en coreano, sin cifras concretas de MMLU, retrieval o similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,6M de parametros, ~94 MB de pesos); en fp16 ~47 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para lotes pequenos; A100/H100 solo necesarias para alto throughput en batch.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: sentence-transformers (nativo), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` en el Hub), integracion via endpoints compatibles, y exportacion a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el recorte de vocabulario reduce el coste de la capa de embeddings, por lo que se espera un throughput superior al del modelo base de 107M en coreano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-kor-32768 | 23.576.448 | 32.768 | coreano | Apache 2.0 | Version trimmed del modelo de IBM, solo coreano |
| ibm-granite/granite-embedding-107m-multilingual | 106.994.304 | 32.768 (segun modelo base) | multilingue | Apache 2.0 | Modelo original, mayor cobertura pero 4,5x mas parametros |
| Modelos de embeddings coreanos especializados (p. ej. variantes de KoSBERT) | no disponible | no disponible | coreano | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento en cualquier otro idioma sera deficiente o nulo.
- Riesgo de perdida de calidad frente al modelo original si el corpus de mineria (200.000 textos) no cubre dominios especializados (medico, legal, tecnico) del caso de uso.
- Alucinacion: no aplica directamente (no es generativo), pero los embeddings pueden producir similitudes enganosas en textos ambiguos o muy cortos.
- Sesgos: heredados del dataset FineWeb-2 y del modelo base de IBM; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar la atribucion al modelo base de IBM y citar los papers correspondientes.
- Para produccion: validar el rendimiento en el dominio concreto antes de sustituir el modelo multilingue original, ya que la model card no aporta metricas de evaluacion.
- El contexto de 32.768 tokens debe confirmarse en la practica; modelos XLM-RoBERTa con posiciones extendidas pueden degradarse en secuencias muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-kor-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
