# mradermacher/Ornith-DeepThought-9B-i1-GGUF

## Resumen

Ornith-DeepThought-9B-i1-GGUF es una colección de cuantizaciones en formato GGUF (con método imatrix) del modelo base DanMurdoch/Ornith-DeepThought-9B, publicada por mradermacher. El modelo base es un merge de tipo SLERP construido con mergekit sobre arquitectura etiquetada como qwen3_5, con 9.197.093.888 parámetros, orientado a tareas de código, razonamiento conversacional, contexto largo y capacidades multimodales (visión), además de estar marcado como abliterated/uncensored.

La relevancia de esta publicación reside en que facilita la ejecución local del modelo en hardware de consumo mediante cuantizaciones de 2 a 8 bits (desde 3,2 GB hasta 7,7 GB), lo que permite desplegarlo con llama.cpp, Ollama o servidores compatibles con GGUF sin necesidad de GPUs de datacenter. La licencia Apache 2.0 y la disponibilidad de ficheros imatrix para generar cuantizaciones propias lo hacen útil para desarrolladores que necesitan ajustar el equilibrio entre tamaño, velocidad y calidad.

No se dispone de información sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en los metadatos; merge SLERP con mergekit) |
| Parámetros totales | 9.197.093.888 (~9,2 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la etiqueta long-context sugiere contexto extendido, sin cifra) |
| Tipos de cuantización | i1-IQ1_M, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q6_K; además fichero imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |
| Tamaño del repositorio | 58,2 GB (incluye todos los ficheros GGUF) |
| Cuantizaciones disponibles (tamaño) | IQ1_M 3,2 GB · IQ2_M 3,9 GB · Q2_K_S 4,0 GB · Q2_K 4,1 GB · IQ3_XXS 4,2 GB · IQ3_M 4,7 GB · Q3_K_M 4,9 GB · IQ4_XS 5,5 GB · Q4_K_S 5,6 GB · IQ4_NL 5,7 GB · Q4_K_M 5,9 GB · Q6_K 7,7 GB |

## Arquitectura y entrenamiento

El modelo base es un merge realizado con mergekit mediante el método SLERP, a partir de componentes etiquetados con la arquitectura qwen3_5. Se trata de un transformer de aproximadamente 9,2 mil millones de parámetros. Los metadatos incluyen las etiquetas heretic y abliterated, lo que indica que el merge incorpora técnicas de abliteración (eliminación de direcciones de rechazo en los pesos) para reducir las negativas del modelo, y la etiqueta mtp sugiere soporte de multi-token prediction. También aparecen etiquetas de multimodal y vision, aunque no se detalla la arquitectura del proyector visual.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La cuantización publicada por mradermacher utiliza el método imatrix (importance matrix) de llama.cpp, que calibra la cuantización con estadísticas de activaciones para mejorar la calidad en bits bajos; se incluye el fichero imatrix (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones. Los ficheros mmproj para la parte de visión, si existen, se encuentran en el repositorio estático de cuantizaciones (mradermacher/Ornith-DeepThought-9B-GGUF), no en este repositorio i1.

## Capacidades

- Generación de texto conversacional en inglés, con etiqueta conversational en los metadatos.
- Generación y asistencia de código (etiqueta coding).
- Razonamiento y tareas STEM (etiqueta stem).
- Capacidades multimodales de visión (etiquetas multimodal y vision), sujetas a la disponibilidad de ficheros mmproj en el repositorio estático.
- Soporte de contexto largo (etiqueta long-context, sin cifra de tokens disponible).
- Comportamiento uncensored/abliterated: menor tasa de rechazo en peticiones, con las implicaciones de seguridad que ello conlleva.
- Multi-token prediction (etiqueta mtp), potencialmente útil para acelerar la decodificación.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- Ejecución local en estaciones de trabajo sin GPU de datacenter: la cuantización Q4_K_M (5,9 GB) permite cargar el modelo en GPUs de consumo de 8 GB o más, y las variantes IQ2/IQ3 (3,9-4,9 GB) permiten ejecutarlo en GPUs de 6 GB o en CPU con llama.cpp, manteniendo el modelo completo en memoria.
- Asistente de programación offline: con la etiqueta coding y el formato GGUF, puede integrarse en editores o CLIs que hablen con servidores compatibles con llama.cpp (por ejemplo, llama-server) para autocompletado y explicación de código sin conexión a servicios en la nube.
- Procesamiento de documentos con imágenes: si se añade el fichero mmproj del repositorio estático, el modelo puede describir o extraer información de capturas, diagramas o páginas escaneadas en flujos de extracción de datos.
- Chat conversacional de contexto largo: la etiqueta long-context indica que el modelo está pensado para mantener conversaciones o resumir documentos extensos; conviene verificar la ventana real antes de fijar el tamaño de los prompts en producción.
- Prototipado de aplicaciones con contenido sensible a filtros: al ser un modelo abliterated, puede emplearse en entornos de investigación donde los rechazos del modelo interfieren con la evaluación, siempre con las salvaguardas adecuadas a nivel de aplicación.
- Generación de cuantizaciones propias: el fichero imatrix incluido permite a equipos con requisitos específicos de tamaño o calidad generar variantes GGUF personalizadas con llama.cpp, ajustando el equilibrio entre 3,2 GB y 7,7 GB.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración en productos comerciales, siempre que se cumplan las obligaciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): ~3,2 GB con IQ1_M, ~4,2 GB con IQ3_XXS, ~5,9 GB con Q4_K_M, ~7,7 GB con Q6_K. Para contexto largo, añadir el espacio del KV cache, que depende de la ventana configurada.
- GPUs recomendadas: para Q4_K_M o Q6_K, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) dejan margen amplio para contexto largo; una RTX 4070 (12 GB) es suficiente para Q4_K_M con contexto moderado.
- ¿Cabe en GPU de consumo? Sí: las cuantizaciones IQ2/IQ3 caben en GPUs de 6-8 GB; Q4_K_M cabe en 8 GB con contexto corto y en 12 GB con margen; Q6_K requiere 10-12 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; los endpoints son compatibles según la etiqueta endpoints_compatible del Hub.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, las cuantizaciones Q4 y superiores son las recomendadas por el autor para velocidad y calidad (Q4_K_M marcada como "fast, recommended").

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la información proporcionada. A continuación se compara únicamente en términos de especificaciones verificables frente a alternativas de tamaño similar de la familia Qwen (la arquitectura etiquetada como qwen3_5 sugiere parentesco con esa familia):

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF disponible | Notas |
|---|---|---|---|---|---|
| Ornith-DeepThought-9B-i1-GGUF | ~9,2 B | No disponible (etiqueta long-context) | Apache 2.0 | Sí (i1, 12 cuantizaciones) | Merge SLERP, abliterated, visión, mtp |
| Qwen2.5-7B-Instruct (referencia de familia) | ~7,6 B | 128K (según documentación pública de Qwen) | Apache 2.0 (mayoría de variantes) | Sí, ampliamente | Sin visión en la variante de texto |
| Llama 3.1 8B Instruct (referencia de tamaño) | ~8 B | 128K (según documentación pública de Meta) | Llama 3.1 Community License | Sí, ampliamente | Licencia con restricciones comerciales adicionales |
| Gemma 2 9B (referencia de tamaño) | ~9,2 B | 8K (según documentación pública de Google) | Gemma Terms of Use | Sí, ampliamente | Contexto más corto |

Los datos de contexto y licencia de los modelos de referencia provienen de documentación pública general y deben verificarse en sus respectivas fichas; no se comparan resultados de benchmarks porque no hay cifras disponibles para Ornith-DeepThought-9B.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la eliminación de direcciones de rechazo reduce las salvaguardas del modelo; en producción es imprescindible añadir filtros y políticas a nivel de aplicación.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la fiabilidad; un merge SLERP de componentes abliterated puede degradar la coherencia en tareas de razonamiento frente al modelo original.
- Idiomas: solo inglés según los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- Contexto: la etiqueta long-context no viene acompañada de una cifra; hay que validar empíricamente la ventana efectiva antes de usarla en producción.
- Visión: los ficheros mmproj no están en este repositorio i1, sino en el repositorio estático; sin ellos, las capacidades multimodales no están operativas.
- Cuantizaciones de muy baja precisión (IQ1_M, IQ2_M, Q2_K_S): el propio autor las marca como "mostly desperate" o "very low quality"; no son adecuadas para tareas sensibles a la calidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar la procedencia de los componentes del merge y las licencias de los modelos base originales.
- Procedencia del merge: al ser un merge de terceros con etiquetas heretic/abliterated, la trazabilidad de los datos de entrenamiento y de los componentes no está documentada en la información disponible.
- Sin métricas de rendimiento ni de seguridad publicadas: cualquier decisión de despliegue debe apoyarse en evaluaciones propias.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Ornith-DeepThought-9B-i1-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Cuantizaciones estáticas (incluye mmproj de visión si existe): https://huggingface.co/mradermacher/Ornith-DeepThought-9B-GGUF
- Página de resumen y descargas del autor: https://hf.tst.eu/model#Ornith-DeepThought-9B-i1-GGUF
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
