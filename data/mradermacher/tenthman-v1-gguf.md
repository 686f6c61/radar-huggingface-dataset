# mradermacher/tenthman-v1-GGUF

## Resumen

tenthman-v1-GGUF es la versión cuantizada en formato GGUF del modelo AIArch242/tenthman-v1, publicada por el usuario mradermacher, especializado en generar cuantizaciones estáticas de modelos abiertos. El modelo base es un transformer denso de aproximadamente 26.070 millones de parámetros (26,07 B), orientado a tareas de auditoría de código, verificación de cumplimiento de especificaciones y seguridad en IA, según las etiquetas declaradas por el autor (code-audit, spec-compliance, ai-safety). El modelo fue afinado mediante SFT y LoRA sobre una base no especificada, y está pensado para uso conversacional en inglés.

La relevancia de esta publicación es fundamentalmente práctica: el repositorio original en safetensors pesa del orden de 52 GB en precisión completa, mientras que esta versión ofrece 12 cuantizaciones GGUF que van desde 11,0 GB (Q2_K) hasta 27,9 GB (Q8_0), además de dos ficheros mmproj (Q8_0 y f16) que actúan como suplemento multimodal. Esto permite desplegar un modelo de 26 B en hardware de consumo de gama alta con llama.cpp u Ollama, algo inviable con los pesos originales.

No obstante, la información pública disponible es muy limitada: la model card del cuantizador es una plantilla estándar de mradermacher, sin datos sobre arquitectura interna, contexto, dataset de entrenamiento ni benchmarks. La ficha refleja esa escasez de forma explícita, marcando como "no disponible" todo aquello que no consta en la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles internos no disponibles) |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mencionado en metadatos), mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 190,5 GB (incluye todas las cuantizaciones y ficheros mmproj) |
| Modelo base | AIArch242/tenthman-v1 |
| Metodo de ajuste | SFT + LoRA (segun etiquetas del autor) |
| Compatibilidad de endpoints | endpoints_compatible (segun etiquetas) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. Por el recuento de parámetros (26,07 B) y las etiquetas del autor, se trata de un transformer denso de gran tamaño, no de una arquitectura MoE ni de un modelo híbrido SSM. La model card original no documenta el número de capas, la dimensión oculta, el número de cabezas de atención ni el mecanismo de atención empleado.

En cuanto al entrenamiento, las etiquetas indican un proceso de ajuste supervisado (SFT) mediante LoRA sobre un modelo base no identificado, con especialización en dominios de auditoría de código, cumplimiento de especificaciones y seguridad en IA. No consta el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal. La presencia de ficheros mmproj sugiere capacidades multimodales (probablemente visión), pero el autor no lo confirma explícitamente ni detalla el codificador visual.

## Capacidades

- Generación de texto conversacional en inglés, con especialización declarada en auditoría de código y revisión de cumplimiento de especificaciones.
- Análisis de seguridad en IA: las etiquetas ai-safety sugieren uso previsto en evaluación de riesgos y revisión de políticas.
- Capacidades multimodales probables: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que en el ecosistema GGUF indica soporte de entrada de imágenes, aunque el autor no lo documenta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de código automatizada: el modelo puede revisar fragmentos de código en busca de incumplimientos de especificaciones o patrones inseguros, aprovechando su ajuste específico en code-audit. Adecuado para pre-revisión en pipelines de CI antes de la revisión humana.
- Verificación de cumplimiento normativo: dado su ajuste en spec-compliance, puede contrastar documentación técnica o políticas internas contra requisitos predefinidos, generando informes de discrepancias.
- Revisión de seguridad de dependencias y configuraciones: integrado en un flujo de análisis estático, el modelo puede interpretar hallazgos de escáneres y redactar explicaciones priorizadas para el equipo de seguridad.
- Asistente de documentación técnica: con 26 B de parámetros y licencia Apache 2.0, puede desplegarse en local para generar y mantener documentación de proyectos sin enviar código propietario a servicios externos.
- Evaluación de riesgos en IA: las etiquetas ai-safety lo sitúan como candidato para tareas de red-teaming asistido, clasificación de respuestas problemáticas y revisión de políticas de uso.
- Despliegue en entornos air-gapped: al distribuirse en GGUF y con licencia permisiva, puede ejecutarse con llama.cpp u Ollama en máquinas sin conexión, requisito habitual en auditorías de seguridad y sectores regulados.
- Análisis de capturas o diagramas: si se confirma la capacidad multimodal a través de los ficheros mmproj, podría extraer texto de diagramas de arquitectura o capturas de pantalla para tareas de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del cuantizador ni los metadatos del repositorio incluyen puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de auditoría de código o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~11 GB; Q4_K_M ~17,6 GB; Q5_K_M ~20 GB; Q6_K ~23,6 GB; Q8_0 ~27,9 GB. Los ficheros mmproj añaden 0,4 GB (Q8_0) o 0,7 GB (f16) si se usa el modo multimodal.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM con contexto moderado. Para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modo multimodal es necesario un runtime con soporte de mmproj (llama.cpp reciente). vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles. Como referencia orientativa no verificada, un modelo denso de 26 B en Q4_K_M sobre una RTX 4090 suele situarse en el rango de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la misma categoría (auditoría de código y cumplimiento de especificaciones con 26 B de parámetros). La comparación se limita a alternativas genéricas de tamaño similar en el ecosistema GGUF, con datos de sus respectivas fichas públicas:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tenthman-v1 | ~26,07 B | No disponible | Apache 2.0 | GGUF / safetensors | Especializado en code-audit y spec-compliance; solo inglés |
| Qwen3-30B-A3B | ~30 B totales (MoE, ~3 B activos) | No disponible en esta ficha | Apache 2.0 | GGUF / safetensors | Mucho más eficiente en inferencia por su naturaleza MoE; multilingüe |
| Alternativas densas de ~27 B | ~27 B | Variable | Variable | GGUF | No se identifican alternativas equivalentes documentadas en la información disponible |

La comparación cuantitativa de rendimiento no es posible sin benchmarks publicados de tenthman-v1.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en ninguna tarea, lo que impide validar las afirmaciones de especialización del autor.
- Documentación mínima: la model card del cuantizador es una plantilla genérica; no se detalla arquitectura, contexto, dataset ni proceso de entrenamiento del modelo base.
- Sesgos conocidos: no documentados. Al estar entrenado presumiblemente sobre datos en inglés, es esperable un sesgo cultural y lingüístico hacia ese idioma, pero no hay análisis publicado.
- Riesgo de alucinación: no cuantificado. En tareas de auditoría y cumplimiento, una alucinación puede derivar en falsos negativos de seguridad, por lo que se recomienda validación humana.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto desconocido: sin ventana de contexto documentada, no debe asumirse soporte para documentos largos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base podría arrastrar obligaciones adicionales no reflejadas; conviene verificar el repositorio original AIArch242/tenthman-v1.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Fecha de creación anómala (2026-12-12): conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tenthman-v1-GGUF
- Modelo base: https://huggingface.co/AIArch242/tenthman-v1
- Página de descargas del cuantizador: https://hf.tst.eu/model#tenthman-v1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
