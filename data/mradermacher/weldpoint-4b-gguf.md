# mradermacher/WeldPoint-4B-GGUF

## Resumen

WeldPoint-4B es un modelo de lenguaje y visión (vision-language model) especializado en isométricos de tuberías, soldadura y control de calidad en construcción e industria. Lo desarrolla el usuario qcdatabase y esta versión GGUF ha sido cuantizada por mradermacher a partir del modelo base qcdatabase/WeldPoint-4B. El modelo resuelve tareas de comprensión de documentación técnica industrial, combinando procesamiento de imagen y texto para interpretar planos, isométricos y especificaciones de soldadura.

El modelo cuenta con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y está etiquetado con la arquitectura qwen3.5 en los metadatos del repositorio. Su relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) para automatizar tareas de inspección y control de calidad en entornos industriales donde habitualmente se depende de revisión manual de documentación. El repositorio GGUF ocupa 40,3 GB e incluye múltiples niveles de cuantización, desde Q2_K hasta f16, además de los ficheros mmproj necesarios para el componente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language model basada en qwen3.5 (según etiquetas del repositorio) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers |

## Arquitectura y entrenamiento

La información disponible indica que WeldPoint-4B es un modelo vision-language basado en la arquitectura qwen3.5, con 4.205.751.296 parámetros. Al tratarse de un modelo multimodal, incorpora un componente de proyección visual (mmproj) que permite procesar imágenes junto con texto. Esta versión GGUF es una cuantización estática del modelo original qcdatabase/WeldPoint-4B realizada por mradermacher; las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación según el autor de la cuantización.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del repositorio apuntan a un entrenamiento o ajuste orientado a dominios específicos: isométricos de tuberías (piping-isometrics), soldadura (welding), control de calidad en construcción (construction-qc), IA industrial y comprensión de documentos.

## Capacidades

- Comprensión de imágenes y documentos técnicos: procesamiento de isométricos de tuberías, planos y documentación de soldadura mediante el componente multimodal (mmproj).
- Generación de texto y respuestas conversacionales en inglés.
- Comprensión de documentación industrial y extracción de información de especificaciones técnicas.
- Control de calidad en construcción: interpretación de requisitos de soldadura y verificación de documentación asociada.
- Procesamiento multimodal imagen-texto (vision-language).
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Revisión automatizada de isométricos de tuberías: el modelo puede analizar imágenes de planos isométricos y extraer información sobre componentes, diámetros y trazados, reduciendo el tiempo de revisión manual en proyectos de piping.
- Inspección de documentación de soldadura: permite verificar que los procedimientos y certificados de soldadura cumplen con las especificaciones del proyecto a partir de imágenes de documentos y texto asociado.
- Control de calidad en obra: integrado en flujos de trabajo de construcción, el modelo puede procesar fotografías de uniones soldadas junto con su documentación para detectar discrepancias.
- Asistencia en la interpretación de planos para personal técnico: un asistente conversacional que responde preguntas sobre documentación industrial en inglés, apoyándose en imágenes de planos.
- Extracción de datos estructurados de documentación técnica: conversión de información contenida en isométricos y fichas de soldadura en texto estructurado para su carga en sistemas de gestión.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 2,1 GB en Q2_K), puede ejecutarse en equipos con GPU de consumo o incluso CPU para tareas de inferencia puntual.
- Prototipado de pipelines de IA industrial: al tener licencia Apache 2.0, sirve como base para experimentación y ajuste en proyectos de automatización de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K) hasta 8,5 GB (f16), más el componente mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) si se usa la modalidad de visión.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo es viable en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en configuraciones desde 4-6 GB de VRAM con cuantizaciones Q3/Q4, y en GPUs de 8 GB o más sin problemas con Q5/Q6/Q8.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y otros runners compatibles con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeldPoint-4B-GGUF | 4,2 B | no disponible | Apache 2.0 | GGUF | Especializado en piping, soldadura y QC industrial; multimodal |
| qcdatabase/WeldPoint-4B | 4,2 B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva esta versión |
| Alternativas generalistas de ~4B (p. ej. modelos Qwen de 4B) | ~4 B | no disponible | variable | variable | No disponibles en la información proporcionada para comparación directa |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría. La principal diferencia de WeldPoint-4B frente a modelos generalistas es su especialización declarada en dominios industriales (isométricos, soldadura, QC de construcción) y su naturaleza multimodal.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés (en); no hay garantía de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información incorrecta sobre especificaciones técnicas; en contextos de control de calidad industrial, sus salidas deben ser verificadas por personal cualificado.
- Sesgos: no se dispone de información sobre sesgos conocidos; el entrenamiento en un dominio tan específico puede limitar su generalización fuera de ese dominio.
- Longitud de contexto: no disponible; se desconoce si es adecuada para documentación extensa.
- Licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de atribución y aviso de licencia; el modelo cuantizado mantiene la licencia del modelo base.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación según el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- El pipeline no está definido en los metadatos del Hub ("no disponible"), lo que puede dificultar la integración automática con algunas herramientas.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/mradermacher/WeldPoint-4B-GGUF
- Modelo base: https://huggingface.co/qcdatabase/WeldPoint-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#WeldPoint-4B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
