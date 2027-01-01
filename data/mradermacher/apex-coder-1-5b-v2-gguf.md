# mradermacher/apex-coder-1.5b-v2-GGUF

## Resumen

apex-coder-1.5b-v2-GGUF es la colección de cuantizaciones en formato GGUF del modelo Gianloko/apex-coder-1.5b-v2, preparada por mradermacher. El modelo original es un modelo de lenguaje de 1.543.714.304 parámetros (~1,5 mil millones) especializado en código Salesforce: Apex, Lightning Web Components (LWC) y SOQL, según las etiquetas de la model card.

El modelo base se entrenó con datos del dataset Gianloko/apex-coder-training-data, utilizando técnicas de Unsloth y DPO (Direct Preference Optimization) para el ajuste de preferencias. Está publicado bajo licencia Apache 2.0 y orientado a conversaciones en inglés.

La relevancia de esta ficha es práctica: al tratarse de cuantizaciones GGUF de un modelo de 1,5B, ofrece una alternativa muy ligera para ejecutar asistencia de código Apex en hardware de consumo, CPUs y GPUs modestas, sin necesidad de infraestructura de inferencia compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; el modelo base es un modelo transformer de 1,5B) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura en detalle; indica únicamente que se trata de cuantizaciones estáticas del modelo base Gianloko/apex-coder-1.5b-v2, con 1.543.714.304 parámetros de pesos completos. El pipeline del modelo base no está disponible en los metadatos del Hub.

Los datos disponibles señalan que el modelo base se ajustó usando Unsloth y DPO (Direct Preference Optimization), y que el entrenamiento utilizó el dataset Gianloko/apex-coder-training-data. Las etiquetas y la temática del modelo indican especialización en código Apex, LWC y SOQL. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases previas de preentrenamiento o SFT.

Las cuantizaciones se generaron con cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y código especializado en Salesforce: Apex, Lightning Web Components (LWC) y SOQL.
- Formato conversacional, según los tags del repositorio.
- Ajuste de preferencias mediante DPO para alinear las respuestas.
- Capacidad multilingüe limitada: solo inglés.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Autocompletado y generación de clases Apex en el IDE: el modelo puede insertarse como backend local en extensiones de VS Code o similares para sugerir y completar código Apex en inglés, aprovechando su tamaño reducido para ejecución en portátiles.
- Revisión de consultas SOQL: generación y corrección de consultas SOQL a partir de descripciones en lenguaje natural, útil en herramientas internas de administración de orgs de Salesforce.
- Generación de componentes LWC: creación de esqueletos de componentes (HTML, JS y XML) a partir de especificaciones, acelerando el desarrollo de interfaces en orgs.
- Asistencia en pipelines de revisión de código: al ser un GGUF ligero, puede desplegarse en servidores de integración continua para tareas de generación o resumen de diffs sobre ficheros Apex.
- Entornos con recursos limitados o sin GPU: las cuantizaciones Q4_K_S y Q4_K_M (1,0–1,1 GB) permiten inferencia en CPU con llama.cpp u Ollama, adecuadas para demos y prototipos.
- Formación y documentación técnica: generación de ejemplos y explicaciones de código Apex/SOQL en inglés para cursos o wikis internas.
- Pruebas de concepto de agentes de código: punto de partida barato para integrar en flujos experimentales con llama.cpp o servidores compatibles con la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,8 GB (Q2_K) y ~1,7 GB (Q8_0) solo para pesos; con overhead de contexto y KV cache, alrededor de 1,5–3 GB en configuraciones típicas. La versión f16 ocupa ~3,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs de gama alta (RTX 4090, A100, H100) el modelo cabe holgadamente y estará limitado por el ancho de banda más que por capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; incluso en iGPU y CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (directo con los GGUF), Ollama, LM Studio, servidores compatibles con la API de OpenAI (el repositorio está marcado como endpoints_compatible). vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían el modelo base en formato Hugging Face.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1,5B en Q4_K_M, se espera alta velocidad en GPU de consumo y throughput usable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen datos de rendimiento ni comparativas con otros modelos de código de tamaño similar.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está orientado a Apex, LWC y SOQL; su rendimiento en lenguajes generales o en otros dominios de Salesforce no está documentado.
- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: al ser un modelo de 1,5B sin benchmarks publicados, la fidelidad del código generado debe validarse siempre en compilación y pruebas.
- Longitud de contexto desconocida: limita el uso en ficheros grandes o conversaciones largas; conviene verificar la configuración del tokenizador del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del dataset de entrenamiento (Gianloko/apex-coder-training-data), cuya licencia no está indicada.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar notablemente la calidad del código generado; se recomienda Q4_K_M o superior para producción.
- No hay cuantizaciones imatrix/ponderadas disponibles por parte del autor de las cuantizaciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/apex-coder-1.5b-v2-GGUF
- Modelo base: https://huggingface.co/Gianloko/apex-coder-1.5b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Gianloko/apex-coder-training-data
- Página de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#apex-coder-1.5b-v2-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes sobre peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
