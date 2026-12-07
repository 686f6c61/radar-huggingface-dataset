# mradermacher/Swift-Inkling-2-Mini-GGUF

## Resumen

Swift-Inkling-2-Mini es un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado a razonamiento eficiente y uso en entornos agénticos, desarrollado originalmente por ukisai. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y otras herramientas compatibles. El modelo cuenta con 26.070.385.152 parámetros totales según los pesos en safetensors del modelo base.

La propuesta del modelo gira en torno al "efficient-thinking" y la eficiencia de tokens: según las etiquetas de la model card, está entrenado para producir razonamiento con un consumo reducido de tokens, lo que resulta relevante para pipelines agénticos y tareas de terminal (terminal-bench) donde el coste por paso importa. La licencia Apache 2.0 facilita su adopción comercial.

Esta publicación de mradermacher ofrece cuantizaciones estáticas que van desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), además de un suplemento multimodal (mmproj) que sugiere capacidades de visión en el modelo base. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; los datos que no constan se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) según etiquetas del autor; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-Inkling-2-Mini, del que se indica que emplea una arquitectura Mixture of Experts con 26.070 millones de parámetros totales. No se dispone de información pública sobre el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la longitud de contexto nativa. Las etiquetas de la model card mencionan "reasoning", "efficient-thinking", "token-efficient", "post-training" y "agentic", lo que apunta a un entrenamiento posterior (post-training) orientado a mejorar la eficiencia del razonamiento y el comportamiento en tareas de agente.

No consta el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. La presencia de un fichero mmproj en las cuantizaciones indica que el modelo base incorpora un codificador multimodal, presumiblemente para entrada de imágenes, aunque no se detalla su arquitectura.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, según las etiquetas "reasoning" y "conversational".
- Razonamiento eficiente en tokens ("token-efficient", "efficient-thinking"), orientado a reducir el coste por respuesta en cadenas de razonamiento largas.
- Capacidades agénticas y uso en entornos de terminal, según la etiqueta "terminal-bench".
- Soporte multimodal: los ficheros mmproj incluidos en el repositorio sugieren entrada de imágenes en el modelo base.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Automatización de tareas de terminal y línea de comandos: el modelo está etiquetado con "terminal-bench" y "agentic", por lo que encaja en agentes que ejecutan comandos, interpretan su salida y encadenan pasos con razonamiento eficiente en tokens.
- Pipelines de agentes con coste controlado: al optimizar el consumo de tokens en el razonamiento, resulta adecuado para bucles agénticos de muchos pasos donde el coste por iteración es crítico.
- Asistentes conversacionales en inglés: el modelo soporta conversación multi-turno (etiqueta "conversational") y puede desplegarse con llama.cpp u Ollama en infraestructura propia.
- Procesamiento de documentos con imágenes: gracias al suplemento mmproj, puede emplearse en tareas que combinen texto e imagen, como extracción de información de capturas o formularios.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17,6 GB) y Q4_K_S (16,2 GB) permiten ejecución local en GPUs con 24 GB de VRAM, útil para prototipado y entornos sin cloud.
- Evaluación e investigación de modelos MoE: al ser un MoE de 26B con licencia Apache 2.0, sirve como base para experimentos de cuantización, análisis de eficiencia y comparativas de razonamiento.
- Generación de código asistida: aunque no se confirma soporte de tool calling, el perfil de razonamiento y las tareas de terminal sugieren utilidad en asistencia a programación, con validación adicional necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ≈ 11 GB, Q3_K_M ≈ 13,8 GB, IQ4_XS ≈ 14,9 GB, Q4_K_S ≈ 16,2 GB, Q4_K_M ≈ 17,6 GB, Q5_K_M ≈ 20 GB, Q6_K ≈ 23,6 GB, Q8_0 ≈ 27,9 GB. Añadir aproximadamente 0,4-0,7 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para cuantizaciones Q4; A100 40/80 GB o H100 para Q6_K y Q8_0 con contexto largo; GPUs de 16 GB pueden ejecutar Q3_K_S o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 4080 (16 GB, con cuantizaciones bajas). En GPUs de 12 GB solo cabrían cuantizaciones Q2_K con contexto muy limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini (esta ficha) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF / safetensors | Razonamiento eficiente en tokens, agéntico, multimodal |
| Modelos MoE de ~20-30B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- No se han publicado benchmarks que permitan validar las afirmaciones de eficiencia y razonamiento del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre tasas de error.
- No se confirma soporte de tool calling ni de modo de razonamiento con etiquetas think; conviene verificar en pruebas propias antes de integrarlo en producción.
- Los sesgos conocidos no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base.
- El tamaño del repositorio (190,5 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; el autor recomienda Q4_K_S y Q4_K_M como equilibrio velocidad/calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Swift-Inkling-2-Mini-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Swift-Inkling-2-Mini-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
