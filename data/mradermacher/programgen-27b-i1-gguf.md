# mradermacher/ProgramGen-27B-i1-GGUF

## Resumen

ProgramGen-27B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Lego-X/ProgramGen-27B, publicada por mradermacher. El modelo base es un transformer de 27.320.697.856 parámetros (unos 27,3 mil millones) especializado en generación de código, agentes y ingeniería de software, entrenado sobre el dataset Lego-X/ProgramGen y distribuido bajo licencia Apache 2.0. La model card original lo etiqueta además como modelo de visión, ya que el repositorio estático incluye ficheros mmproj.

El interés de esta publicación es práctico: mradermacher ofrece cuantizaciones con imatrix (etiquetadas i1) en prácticamente todos los niveles de calidad, desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), lo que permite ejecutar un modelo de 27B en hardware de consumo y en entornos de servidor con memoria limitada. Las cuantizaciones IQ están calibradas con una matriz de importancia (imatrix) generada a partir del propio modelo, lo que mejora la perplejidad frente a cuantizaciones estáticas del mismo tamaño.

La ficha describe el modelo base y su empaquetado GGUF. Los detalles concretos de arquitectura interna, composición del dataset de entrenamiento y resultados de benchmarks no están publicados en la información disponible, por lo que se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (con imatrix); cuantizaciones estáticas en el repo ProgramGen-27B-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en safetensors en el modelo base |
| Tamano del repo | 220,5 GB |
| Modelo base | Lego-X/ProgramGen-27B |
| Dataset de entrenamiento | Lego-X/ProgramGen |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27,3 mil millones de parámetros. La model card del repositorio cuantizado no detalla la arquitectura interna (número de capas, dimensión oculta, tipo de atención), el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la composición exacta del dataset Lego-X/ProgramGen, más allá de su orientación a código, agentes y ingeniería de software.

La model card menciona que el modelo base es un modelo de visión, ya que los ficheros mmproj (proyector multimodal) se distribuyen en el repositorio estático ProgramGen-27B-GGUF. Esto sugiere que el modelo incorpora capacidad de procesamiento de imágenes además de texto, aunque no se detalla la arquitectura del encoder visual.

La innovación técnica de esta publicación concreta es el uso de imatrix: las cuantizaciones i1 se generan con una matriz de importancia calculada a partir de las activaciones del modelo, lo que permite conservar mejor los pesos relevantes en niveles de compresión agresivos. El autor indica que las cuantizaciones IQ suelen superar a las no-IQ de tamaño similar y que, por ejemplo, i1-IQ3_S supera a las variantes Q3_K*.

## Capacidades

- Generación de código y asistencia a la programación, según los tags del modelo (code, software-engineering).
- Comportamiento orientado a agentes (tag agent), lo que sugiere soporte para flujos multi-paso y uso de herramientas, aunque no se detalla el formato de tool calling.
- Conversación multi-turno (tag conversational).
- Procesamiento de imágenes, ya que el modelo base se describe como modelo de visión y se distribuyen ficheros mmproj.
- Idioma principal: inglés.
- No se documentan capacidades específicas de matemáticas, razonamiento avanzado ni modos de pensamiento extendido.

## Casos de uso

- Asistencia de programación en local: con la cuantización i1-Q4_K_M (17,1 GB) el modelo cabe en una GPU de 24 GB y permite autocompletado y generación de funciones en un IDE sin depender de la nube.
- Revisión de código y detección de errores: el modelo puede analizar fragmentos de código y proponer correcciones, aprovechando su especialización en ingeniería de software.
- Agentes de automatización de tareas de desarrollo: su etiqueta de agente sugiere que puede encadenar pasos para tareas como generar tests, ejecutar comandos o modificar repositorios, aunque el formato exacto de tool calling debe validarse.
- Despliegue en servidores con VRAM limitada: las cuantizaciones i1-IQ3_M (13,1 GB) o i1-Q4_K_S (15,9 GB) permiten servir el modelo en GPUs de 16-24 GB con llama.cpp u Ollama.
- Procesamiento de documentación técnica con imágenes: al tratarse de un modelo multimodal, puede extraer información de capturas de pantalla, diagramas o documentación escaneada y generar explicaciones o código asociado.
- Entornos de investigación con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación sin restricciones de atribución adicionales más allá de las habituales.
- Generación de código en pipelines de CI/CD: integrado mediante llama.cpp u otro runtime GGUF, puede automatizar la generación de parches o la documentación de cambios en un flujo de integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: i1-Q2_K ~11,3 GB; i1-IQ3_M ~13,1 GB; i1-Q4_K_S ~15,9 GB; i1-Q4_K_M ~17,1 GB; i1-Q5_K_M ~19,7 GB; i1-Q6_K ~22,5 GB. A estas cifras hay que sumar la memoria para el contexto y, si se usa la parte visual, los ficheros mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; RTX 3090 (24 GB) para Q4; A100 40/80 GB o H100 para Q6 y contextos largos; GPUs de 16 GB (RTX 4080, A4000) solo con cuantizaciones IQ3 o Q3.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M, y en GPUs de 16 GB con IQ3_M o Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también puede servirse con vLLM o TGI si se usan los pesos safetensors originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia de categoría, este modelo compite con otros transformers de ~27B orientados a código y agentes, pero no se dispone de sus cifras para contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ProgramGen-27B (este) | 27,3B | no disponible | Apache 2.0 | GGUF / safetensors |
| Alternativas de ~27B para código | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado principalmente en inglés puede rendir peor en castellano y otros idiomas.
- Riesgo de alucinación en la generación de código: puede producir APIs inexistentes o fragmentos que no compilan; es necesario validar la salida en producción.
- El contexto máximo no está documentado, lo que impide planificar tareas que requieran ventanas largas.
- Las cuantizaciones de baja calidad (Q2_K, IQ1, IQ2) degradan notablemente la calidad; para uso en producción se recomienda Q4_K_M o superior.
- El modelo base se distribuye bajo Apache 2.0, lo que permite uso comercial, pero esta ficha se refiere a la cuantización de mradermacher, que hereda la misma licencia.
- La información sobre tool calling y comportamiento agéntico proviene solo de los tags, no de documentación técnica; conviene validar su funcionamiento real antes de integrarlo en un pipeline de agentes.
- El tamaño del repositorio (220,5 GB) implica que la descarga completa es costosa; conviene descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ProgramGen-27B-i1-GGUF
- Modelo base: https://huggingface.co/Lego-X/ProgramGen-27B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/ProgramGen-27B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ProgramGen-27B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
