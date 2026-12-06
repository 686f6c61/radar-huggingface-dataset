# mradermacher/medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564-GGUF

## Resumen

Este repositorio contiene cuantizaciones estáticas en formato GGUF del modelo `fine-tuned/medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564`, un modelo de embeddings de frases derivado de Jina AI jina-embeddings-v2-small-en y afinado para el dominio médico. El trabajo de cuantización lo firma mradermacher, un publicador habitual de quants GGUF en Hugging Face, no el autor original del modelo base.

El modelo subyacente es un encoder de frases de aproximadamente 32,4 millones de parámetros (unos 33 M), orientado a la extracción de características y a la generación de embeddings para búsqueda semántica y recuperación de información en inglés. La nomenclatura del identificador sugiere un proceso de destilación o generación de pares de entrenamiento con GPT-3.5-turbo sobre un conjunto de datos médicos, aunque la model card no documenta ese pipeline.

La relevancia práctica de este repositorio es acotada: se trata de un artefacto de conversión a GGUF que permite ejecutar un modelo de embeddings médico muy ligero en CPU o en GPU de gama baja mediante llama.cpp u Ollama, con ficheros de entre 0,1 y 0,2 GB. No es un modelo generativo, sino un encoder para similitud semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like, derivado de jina-embeddings-v2-small-en); detalles exactos no disponibles en la model card |
| Parametros totales | 32.436.224 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base jina-embeddings-v2-small-en soporta 8.192 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original se distribuye en formato transformers/safetensors |
| Tamano del repo | 0,5 GB |
| Dimension de embedding | no disponible en la informacion proporcionada |
| Tipo de pipeline | feature-extraction (extraccion de caracteristicas) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia jina-embeddings-v2-small-en, un encoder de tipo transformer con atención de ventana larga (ALiBi) diseñado para producir embeddings de frases y pasajes. Sobre esa base se aplicó un fine-tune orientado al dominio médico, presumiblemente con pares de texto generados o filtrados mediante GPT-3.5-turbo, a juzgar por el identificador del modelo. La model card del repositorio GGUF no aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o contrastive learning.

La contribución específica de este repositorio es la cuantización estática a GGUF con `quantize_version: 2` y `output_tensor_quantised: 1`, generada a partir de los pesos en formato Hugging Face (`convert_type: hf`). Se ofrecen tanto cuantizaciones estándar como una variante con imatrix (repositorio `-i1-GGUF`), que suele preservar mejor la calidad en bits bajos. No se documentan innovaciones arquitectónicas adicionales.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés para tareas de similitud semántica y recuperación.
- Extracción de características (`feature-extraction`) apta para búsqueda semántica, clustering y deduplicación de documentos.
- Especialización declarada en el dominio médico (por el nombre del modelo base), aunque sin métricas publicadas que lo confirmen.
- Ejecución en CPU mediante llama.cpp y en GPU de gama baja gracias al reducido tamaño (0,1-0,2 GB por fichero).
- Compatibilidad con endpoints (`endpoints_compatible`) según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en documentación clínica: indexar guías, protocolos y notas en inglés y recuperar pasajes relevantes mediante similitud coseno de embeddings; el tamaño reducido permite indexar corpus grandes con poca huella de memoria.
- Deduplicación de registros médicos: calcular embeddings de historiales o resúmenes y agrupar registros casi idénticos antes de consolidar bases de datos.
- Clasificación temática de artículos biomédicos: usar los embeddings como entrada de un clasificador ligero (regresión logística, SVM) para etiquetar especialidades o tipos de estudio.
- Enrutamiento de consultas en un chatbot sanitario: comparar la consulta del usuario con un conjunto de intenciones predefinidas y derivar al flujo adecuado sin necesidad de un LLM generativo.
- Filtrado previo en pipelines RAG: como primera etapa de recuperación barata en CPU antes de un re-ranking más costoso con un cross-encoder.
- Detección de similitud entre informes clínicos: comparar pares de informes para señalar duplicados o inconsistencias en flujos de revisión.
- Prototipado en entornos sin GPU: al caber en 0,1 GB en cuantización Q4_K_M, permite experimentar con búsqueda semántica en portátiles y contenedores pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 0,5 GB en cualquier cuantización; en Q4_K_M el fichero ocupa aproximadamente 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona igualmente bien en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) y en Raspberry Pi o mini-PC, dado el tamaño del modelo.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF), Ollama, servidores compatibles con endpoints; para los pesos originales en safetensors, transformers con sentence-transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño (33 M de parámetros) se espera un throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (GGUF) | 32,4 M | no disponible | en | no disponible | GGUF |
| jina-embeddings-v2-small-en (base) | ~33 M | 8.192 tokens | en | Apache 2.0 (segun el modelo base original) | safetensors |
| all-MiniLM-L6-v2 | ~22 M | 256 tokens | en | Apache 2.0 | safetensors, ONNX |
| bge-small-en-v1.5 | ~33 M | 512 tokens | en | MIT | safetensors, GGUF |

La comparación con los modelos alternativos se basa en datos públicos de sus respectivas fichas; para este repositorio concreto no se dispone de métricas de calidad que permitan afirmar una ventaja sobre ellos. La licencia del fine-tune médico no está declarada, lo que impide confirmar su uso comercial.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no soporta consultas ni documentos en castellano.
- No es un modelo generativo: no produce texto, solo vectores; no admite tool calling ni razonamiento multi-paso.
- La licencia no está disponible, lo que impide verificar si se permite uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- El autor de la cuantización no es el autor del modelo base; la calidad del fine-tune médico no está validada con benchmarks publicados.
- Riesgo de sesgos y de alucinación semántica: al ser un encoder, puede devolver similitudes altas entre textos no relacionados si el dominio de entrenamiento no cubre el vocabulario del usuario.
- La longitud de contexto efectiva del fine-tune no está documentada; asumir 8.192 tokens sin verificación puede degradar la calidad en documentos largos.
- El identificador del modelo sugiere entrenamiento con datos sintéticos generados por GPT-3.5-turbo, lo que puede introducir sesgos y errores factuales en el espacio de embeddings.
- El repositorio tiene un uso muy bajo (108 descargas, 0 likes), por lo que no hay evidencia comunitaria de su comportamiento en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564-GGUF
- Variante con imatrix: https://huggingface.co/mradermacher/medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564-i1-GGUF
- Modelo base (fine-tune médico): https://huggingface.co/fine-tuned/medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564
- Pagina de descargas del autor: https://hf.tst.eu/model#medical-10-10-1-jinaai_jina-embeddings-v2-small-en-50-gpt-3.5-turbo-01_9062874564-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
