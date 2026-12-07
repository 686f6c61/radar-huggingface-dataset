# Metric-AI/UTE-1

## Resumen

UTE-1 es un modelo de embeddings de texto especializado en uzbeko, desarrollado por Metric-AI y publicado junto con el articulo de la Industry Track de EMNLP 2026 "Cloud and On-Premises Deployment of Uzbek Legal RAG via Targeted Retriever Fine-Tuning". Se trata de un fine-tuning del modelo multilingue Snowflake/snowflake-arctic-embed-l-v2.0, ajustado especificamente para recuperacion de informacion en el dominio legal uzbeko, lo que lo hace relevante para sistemas RAG (retrieval-augmented generation) sobre corpus juridicos en ese idioma.

El modelo cuenta con 567.754.752 parametros (568M), una dimension de embedding de 1024 y una longitud maxima de secuencia de 8192 tokens, lo que permite indexar y comparar fragmentos de documentos legales extensos sin truncar el contexto. La similitud se calcula por coseno y se integra de forma nativa con la libreria sentence-transformers, incluyendo metodos separados `encode_query` y `encode_document` para el patron asimetrico tipico de los sistemas de busqueda.

Su relevancia actual radica en que cubre un hueco poco atendido: los idiomas de bajos recursos como el uzbeko rara vez disponen de retrievers especializados de calidad, y menos aun en el ambito legal, donde el vocabulario tecnico y las variantes ortograficas (latino/cirilico) complican la recuperacion. La licencia Apache 2.0 y los pesos en safetensors facilitan su despliegue tanto en la nube como en infraestructura on-premises.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de XLM-RoBERTa, via Snowflake/snowflake-arctic-embed-l-v2.0) |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 |
| Metrica de similitud | coseno |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2.3 GB |

## Arquitectura y entrenamiento

UTE-1 es un modelo de embeddings denso basado en un encoder Transformer de la familia XLM-RoBERTa, heredado a traves de Snowflake/snowflake-arctic-embed-l-v2.0. El fine-tuning se realizo con la libreria sentence-transformers y produce representaciones de 1024 dimensiones con similitud coseno, con una ventana maxima de 8192 tokens que cubre articulos y secciones legales completas. El modelo expone la API asimetrica `encode_query` / `encode_document`, propia de los retrievers entrenados con pares pregunta-documento.

Segun el articulo asociado, el ajuste se centro en "targeted retriever fine-tuning" sobre corpus legales uzbecos, es decir, un entrenamiento supervisado sobre pares de consulta y fragmento juridico relevante en lugar de un preentrenamiento desde cero. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma habitual a modelos de embeddings). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo es un encoder bidireccional estandar optimizado para recuperacion.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion en uzbeko.
- Codificacion asimetrica de consultas y documentos mediante `encode_query` y `encode_document`.
- Manejo de contexto largo: hasta 8192 tokens por fragmento, adecuado para articulos y secciones legales extensas.
- Similitud coseno entre embeddings de 1024 dimensiones para ranking de candidatos.
- Integracion con sentence-transformers y compatibilidad con text-embeddings-inference y endpoints compatibles.
- Especializacion en dominio legal uzbeko, con vocabulario y estructuras propias de la legislacion.
- Soporte de feature-extraction para pipelines de RAG y busqueda vectorial.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de representacion.

## Casos de uso

- RAG legal en uzbeko: indexar el codigo fiscal, civil o laboral en una base vectorial y recuperar los articulos relevantes para cada consulta ciudadana; la ventana de 8192 tokens permite indexar secciones completas sin fragmentar en exceso.
- Asistente de atencion al ciudadano: dado un formulario o pregunta en uzbeko, recuperar los fragmentos normativos aplicables y pasarlos a un LLM generador para redactar la respuesta.
- Busqueda semantica en portales gubernamentales: sustituir la busqueda por palabras clave por recuperacion densa que tolere variaciones morfologicas y ortograficas del uzbeko.
- Deduplicacion y agrupacion de documentos juridicos: calcular similitud entre resoluciones o contratos para detectar duplicados o clausulas equivalentes.
- Despliegue on-premises en administraciones publicas: al ser Apache 2.0 y pesar 2.3 GB, puede ejecutarse en infraestructura propia sin dependencia de servicios en la nube, tal como plantea el articulo.
- Evaluacion de similitud entre pares pregunta-respuesta en conjuntos de datos legales uzbecos para construir benchmarks de recuperacion.
- Filtrado previo en pipelines de revision contractual: recuperar clausulas candidatas de un corpus de contratos antes de la revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos consultados no incluyen tablas de metricas (por ejemplo, Recall@k, nDCG o MRR) sobre conjuntos de evaluacion uzbekos, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB solo para pesos, mas memoria para activaciones y lote; en la practica, entre 3 y 4 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: alrededor de 1,2 GB para pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; A100, H100, L40S o RTX 4090 para indexacion a gran escala y alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores, e incluso en GPUs con 6-8 GB para lotes pequenos.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (TEI), endpoints compatibles con Hugging Face, y servidores de embeddings vectoriales que acepten safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, la longitud de secuencia y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metric-AI/UTE-1 | 568M | 8192 | 1024 | uzbeko | Apache 2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 (base) | ~568M | 8192 | 1024 | multilingue | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 | ~568M | 8192 | 1024 | multilingue (100+) | MIT | Hugging Face |
| intfloat/multilingual-e5-large | ~560M | 512 | 1024 | multilingue (100) | MIT | Hugging Face |

UTE-1 se diferencia de los alternativas multilingues en su especializacion en uzbeko y en el dominio legal, a costa de no cubrir otros idiomas. Frente a bge-m3 y multilingual-e5-large, ofrece la misma dimension de embedding y una ventana comparable a bge-m3, pero no se dispone de datos de rendimiento publicados para comparar metricas de recuperacion.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta uzbeko; su uso con otros idiomas producira embeddings de baja calidad.
- Especializado en dominio legal: el rendimiento puede degradarse en textos generales o de otros dominios frente a un modelo multilingue generico.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo: al entrenarse sobre corpus legales uzbecos, puede heredar sesgos presentes en la legislacion y en la documentacion administrativa.
- Alucinacion: como retriever, no genera contenido, pero un RAG construido sobre el puede recuperar fragmentos irrelevantes si la consulta es ambigua; conviene validar el ranking.
- Cobertura ortografica: no se documenta el tratamiento de las variantes latina y cirilica del uzbeko, lo que puede afectar a la recuperacion si el corpus mezcla alfabetos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener el aviso de licencia y la atribucion correspondiente.
- Datos de rendimiento ausentes: no hay benchmarks publicados, por lo que la evaluacion en produccion debe hacerse con un conjunto propio.
- Adopcion muy baja en el momento de la ficha (12 descargas, 0 likes), lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metric-AI/UTE-1
- Articulo en arXiv: https://arxiv.org/abs/2608.29284
- Articulo en ACL Anthology (EMNLP 2026 Industry Track): https://aclanthology.org/2026.emnlp-industry.266/
- Pagina del proyecto: https://metric-ai-lab.github.io/Uzbek-Legal-RAG/
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
