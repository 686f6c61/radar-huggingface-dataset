# mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" (también etiquetada como heretic, uncensored y decensored) del Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4. Esta versión GGUF está pensada para ejecución local con llama.cpp y derivados, e incluye un complemento multimodal (mmproj) que sugiere capacidades de visión.

El repositorio ofrece 11 cuantizaciones estáticas que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de dos ficheros mmproj (Q8_0 y f16) para el proyector multimodal. El dato de safetensors reportado indica 56.376.690.560 parámetros totales, aunque la nomenclatura del modelo (35B-A3B) sugiere 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta un caso de cuantización de un modelo derivado con modificaciones de alineación (abliteration), lo que afecta directamente a las consideraciones de seguridad y uso responsable en producción. No se dispone de información publicada sobre benchmarks, contexto o datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (detalles de capas y atención no disponibles) |
| Parametros totales | 56.376.690.560 (según safetensors); la nomenclatura indica 35B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts en el que se activan aproximadamente 3 mil millones de parámetros por token sobre un total nominal de 35 mil millones (el recuento de safetensors reportado, 56,4 mil millones, no coincide con esa cifra y podría incluir componentes adicionales o un error de metadatos). La variante Rebel-Think ha sido sometida a un proceso de abliteration o decensoring, una técnica que modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, reduciendo las negativas del modelo ante peticiones sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación posteriores al entrenamiento base. La presencia de ficheros mmproj indica que el modelo incorpora un proyector multimodal para entrada de imágenes, aunque no se detalla la arquitectura del encoder visual ni los datos de entrenamiento multimodal. El sufijo Think sugiere un modo de razonamiento explícito con etiquetas think, pero la model card no lo confirma ni describe su funcionamiento.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno.
- Razonamiento explícito presumiblemente mediante etiquetas think (indicado por el sufijo Think; no confirmado en la documentación).
- Procesamiento multimodal de imágenes gracias a los ficheros mmproj incluidos (Q8_0 y f16), aunque no se detallan las tareas visuales soportadas.
- Arquitectura MoE con activación dispersa, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total.
- Comportamiento "uncensored" o "abliterated": menor tendencia a rechazar peticiones, orientado a investigación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original, en entornos controlados y con supervisión.
- Evaluación de cuantizaciones GGUF: los 11 niveles de cuantización permiten medir la degradación de calidad (perplejidad, coherencia) entre Q2_K y Q8_0 sobre el mismo modelo base, útil para calibrar políticas de despliegue.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: las variantes Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) caben en GPUs de 48 GB como la A6000 o la RTX 6000 Ada, permitiendo inferencia privada sin conexión.
- Prototipado de asistentes conversacionales sin filtros: para equipos que necesitan explorar respuestas del modelo en dominios donde los rechazos del alineamiento estándar resultan un obstáculo, siempre con revisión humana posterior.
- Procesamiento de documentos con imágenes: el proyector mmproj permite alimentar capturas o páginas escaneadas junto con texto, por ejemplo para extracción de información en pipelines locales con llama.cpp.
- Experimentación con arquitecturas MoE en hardware de consumo: la activación de unos 3B parámetros por token hace que las variantes Q2_K y Q3_K puedan ejecutarse en configuraciones con 24-32 GB de VRAM, aunque con pérdida de calidad apreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 26 GB (Q2_K) y 61 GB (Q8_0) solo para los pesos; añadir entre 0,7 y 1 GB si se usa el proyector multimodal, más el espacio para el contexto KV cache.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; A6000 48 GB o RTX 6000 Ada para Q4_K_M y Q5_K_M; para Q2_K y Q3_K_S podría bastar una RTX 4090 de 24 GB si se limita el contexto y se recurre a offloading parcial.
- Cabe en GPU de consumo: solo las cuantizaciones más agresivas (Q2_K, Q3_K_S) con contexto reducido y posible descarga de capas a CPU; no es un modelo cómodo para 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible; la naturaleza MoE con unos 3B parámetros activos debería ofrecer un throughput por token notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Think-GGUF (este) | 35B nominales / ~3B activos (56,4B según safetensors) | no disponible | apache-2.0 | GGUF | Variante abliterated, solo inglés, con mmproj |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 35B nominales / ~3B activos | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar de esta ficha |
| Qwen4-35B-A3B (original) | 35B nominales / ~3B activos | no disponible | apache-2.0 | safetensors | Modelo de referencia con alineamiento estándar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration elimina las barreras de rechazo del alineamiento, lo que incrementa el riesgo de generar contenido dañino, ilegal o inexacto; no es adecuado para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo elevado de alucinación inherente a los modelos de lenguaje; la ausencia de benchmarks impide cuantificarlo.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto desconocida, lo que dificulta planificar casos de uso con documentos largos.
- Discrepancia entre el nombre (35B) y el recuento de safetensors (56,4B): verificar el tamaño real antes de dimensionar hardware.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- Licencia apache-2.0 permite uso comercial, pero la modificación de alineación puede contravenir políticas de proveedores cloud y plataformas de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de calidad independientes.
- El autor indica que no hay cuantizaciones con imatrix disponibles, lo que limita la calidad de las cuantizaciones de baja precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Think-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
