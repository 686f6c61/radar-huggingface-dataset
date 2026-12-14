# alphaedge-ai/granite-embedding-278m-ces-16384

## Resumen

`granite-embedding-278m-ces-16384` es un modelo de embeddings de frases para checo desarrollado por alphaedge-ai, derivado de `ibm-granite/granite-embedding-278m-multilingual` mediante la tecnica de *trimming* de vocabulario. El proceso reduce el vocabulario original de 250.002 tokens a 16.384, lo que recorta el numero de parametros un 64,53% (de 278.043.648 a 98.625.024) y disminuye drasticamente la huella de memoria en inferencia. El modelo conserva la arquitectura XLM-RoBERTa del original y la licencia Apache 2.0.

La relevancia practica esta en el despliegue: un encoder de 98M de parametros con contexto de 16.384 tokens es adecuado para indexacion semantica de documentos largos en checo sobre hardware modesto, sin renunciar a la calidad de representacion del modelo base para ese idioma. El recorte se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente utiles en checo.

La contrapartida es clara: al eliminar del vocabulario los tokens poco frecuentes en checo, el modelo pierde capacidad multilingue y solo debe usarse con texto en ese idioma. Es un modelo de similitud semantica (sentence-similarity), no un generador: produce vectores de embedding para busqueda, clustering y recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 98.625.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun nombre del modelo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, heredado del modelo base `ibm-granite/granite-embedding-278m-multilingual`. No se ha reentrenado desde cero: la intervencion consiste en el recorte del vocabulario (trimming). Se minaron 200.000 textos en checo del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original de 250.002 entradas son relevantes para ese idioma; los restantes se eliminaron, dejando 16.384 tokens. Esto reduce las matrices de embedding de entrada y de la cabeza de salida, que son las que concentran la mayor parte de los parametros en este tipo de encoders.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus de preentrenamiento original ni si hubo etapas de ajuste contrastivo especificas mas alla de las del modelo base. La model card indica que el modelo recortado deberia rendir de forma similar al original en checo, con una huella de memoria mucho menor, y advierte que el rendimiento en otros idiomas puede degradarse. El modelo expone las funciones `encode_query` y `encode_document` de sentence-transformers, lo que sugiere un entrenamiento asimetrico query/documento heredado del base.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y ranking.
- Codificacion asimetrica mediante `encode_query` y `encode_document`.
- Procesamiento de contextos largos de hasta 16.384 tokens, adecuado para fragmentos de documento extensos.
- Soporte de similitud coseno a traves de `model.similarity` de sentence-transformers.
- Integracion con Text Embeddings Inference (TEI) y endpoints compatibles, segun los tags del repositorio.
- Uso como encoder para busqueda semantica, recuperacion aumentada (RAG) y clustering sobre texto en checo.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en checo: indexar un corpus documental checo con `encode_document` y consultar con `encode_query` para recuperar pasajes relevantes por similitud coseno, aprovechando el contexto de 16.384 tokens para fragmentos largos sin trocear en exceso.
- RAG sobre documentacion corporativa checa: generar embeddings de chunks normativos o tecnicos y alimentar un pipeline de recuperacion previo a un LLM generador, con una huella de memoria reducida que permite ejecutar el encoder junto al generador en la misma GPU.
- Deduplicacion y clustering de articulos: agrupar noticias o registros en checo por similitud de embeddings para detectar duplicados o clasificar tematicamente sin etiquetas.
- Motor de recomendacion de contenido: calcular similitud entre el historial de lectura de un usuario y el catalogo de articulos en checo para ordenar recomendaciones.
- Filtrado de moderacion y near-duplicate detection: comparar mensajes entrantes con una base de casos conocidos usando similitud de embeddings, con latencia baja gracias al tamano reducido del modelo.
- Evaluacion de similitud en pipelines de traduccion o resumen: medir la cercania semantica entre un texto fuente en checo y su resumen o traduccion para control de calidad automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las metricas de reduccion de vocabulario y de parametros (93,45% y 64,53% respectivamente) y la afirmacion cualitativa de que el rendimiento en checo deberia ser similar al del modelo base, sin cifras de MMLU, MTEB ni tareas de recuperacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4 GB en fp32 para los pesos (98,6M de parametros); aproximadamente 0,2 GB en fp16. El pico real depende del tamano de lote y de la longitud de secuencia, ya que el contexto de 16.384 tokens incrementa la memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes moderados; para lotes grandes o secuencias de 16.384 tokens conviene una GPU de 16 GB o superior (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso con margen para el resto del pipeline.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI) para servicio HTTP de alto rendimiento, y endpoints compatibles segun los tags del repositorio. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-278m-ces-16384 | 98,6M | 16.384 | checo | Apache 2.0 | Version recortada del base, vocabulario de 16.384 tokens |
| ibm-granite/granite-embedding-278m-multilingual | 278M | no disponible en la informacion | multilingue | Apache 2.0 | Modelo original; mayor huella, cobertura multilingue |
| Modelos de embeddings multilingues de la familia XLM-R (p. ej. paraphrase-multilingual) | variable | 512 tipico | multilingue | variable | Contexto corto, no comparable en longitud de secuencia |

La comparativa se limita al modelo base y a la familia XLM-R; no se dispone de datos de rendimiento para comparar con alternativas especificas en checo.

## Limitaciones y advertencias

- Solo checo: el recorte elimino tokens de otros idiomas, por lo que el rendimiento multilingue del modelo base se degrada y no debe usarse con textos en otros idiomas.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero los embeddings pueden producir similitudes espurias en dominios muy alejados del corpus de minado.
- El minado de vocabulario se hizo sobre 200.000 textos de fineweb-2 en checo; dominios especializados (juridico, medico, tecnico) pueden tener cobertura de tokens insuficiente y perder calidad.
- La model card no reporta evaluacion cuantitativa del rendimiento tras el recorte; la afirmacion de calidad similar al base es cualitativa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de minado.
- Contexto de 16.384 tokens: aunque el modelo lo soporta, secuencias largas aumentan el coste computacional y la memoria de activaciones en inferencia.
- Repositorio con muy pocas descargas y sin likes en el momento de la consulta; madurez y mantenimiento no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-278m-ces-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
