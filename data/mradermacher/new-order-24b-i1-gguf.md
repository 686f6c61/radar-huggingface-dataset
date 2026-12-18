# mradermacher/New-Order-24B-i1-GGUF

## Resumen

New-Order-24B-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/New-Order-24B, un modelo de aproximadamente 23.570 millones de parámetros (23,57B) creado mediante técnicas de fusión de modelos (mergekit). El repositorio ofrece versiones cuantizadas con calibración imatrix (denominadas i1) en un amplio rango de niveles de compresión, desde IQ1_S (5,4 GB) hasta Q6_K (19,4 GB), lo que permite ejecutar el modelo en hardware muy diverso, incluidas GPU de consumo.

El propósito de esta publicación es facilitar el despliegue local del modelo base en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF. Las cuantizaciones i1 emplean una matriz de importancia (imatrix) para preservar mejor la calidad en niveles de compresión agresivos, lo que resulta especialmente relevante en un modelo de 24B donde las cuantizaciones bajas son inevitables en GPU de gama media.

La relevancia actual radica en que los modelos fusionados de ~24B representan un punto dulce entre capacidad y requisitos de hardware, y disponer de cuantizaciones GGUF bien calibradas permite su uso en estaciones de trabajo con 16-24 GB de VRAM. No obstante, la información disponible sobre el modelo base es muy escasa: no se documentan arquitectura detallada, datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida por el formato transformers/GGUF; detalles no disponibles) |
| Parametros totales | 23.572.403.200 (~23,57B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base Sorihon/New-Order-24B es, segun las etiquetas del repositorio, un modelo resultante de una fusión con mergekit (etiquetas "mergekit" y "merge"). La model card no proporciona detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención, uso de GQA, etc.), ni sobre el proceso de entrenamiento del modelo base, los datos utilizados o si hubo fases de RLHF/DPO.

La contribución de este repositorio es exclusivamente la cuantización: mradermacher ha generado versiones GGUF con calibración imatrix (i1), lo que implica el uso de una matriz de importancia calculada sobre un corpus de calibración para mejorar la asignación de bits en las capas más sensibles. Se incluye el archivo imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. También existe una colección de cuantizaciones estáticas (sin imatrix) en el repositorio mradermacher/New-Order-24B-GGUF.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en los metadatos).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, aunque es esperable en un modelo de 24B de propósito general.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos ("language: en").
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en inglés: el modelo está etiquetado como conversacional y puede desplegarse con llama.cpp u Ollama en una estación de trabajo con GPU de 24 GB usando cuantizaciones Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB), ofreciendo respuestas de un modelo de 24B sin depender de la nube.
- Prototipado de aplicaciones de chat en entornos con VRAM limitada: las cuantizaciones IQ3_S (10,5 GB) o Q3_K_M (11,6 GB) permiten ejecutar el modelo en GPU de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti) para pruebas de concepto y desarrollo de prompts.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 23 niveles de cuantización más el archivo imatrix, lo que lo convierte en un banco de pruebas ideal para medir el impacto de la compresión en perplejidad y calidad de generación en un modelo de 24B.
- Generación de cuantizaciones propias: el archivo imatrix incluido permite a desarrolladores generar cuantizaciones personalizadas con llama.cpp (llama-quantize) adaptadas a su hardware y requisitos de calidad.
- Despliegue en servidores de inferencia compatibles con GGUF: el tag "endpoints_compatible" indica que el repositorio puede servirse a través de endpoints de inferencia compatibles con la API de Hugging Face, útil para integraciones ligeras.
- Experimentación con modelos fusionados: investigadores interesados en el efecto de las fusiones (mergekit) pueden comparar el comportamiento de este modelo frente a sus componentes originales usando las cuantizaciones como formato de despliegue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el tamaño del archivo GGUF es una aproximación del peso en memoria; añadir ~1-3 GB para KV cache y overhead según contexto):
  - IQ1_S (5,4 GB) / IQ1_M (5,9 GB): apto para GPU de 8 GB, con calidad muy degradada.
  - IQ2_M (8,2 GB) / Q2_K (9,0 GB): GPU de 10-12 GB.
  - IQ3_S (10,5 GB) / Q3_K_M (11,6 GB): GPU de 12-16 GB.
  - IQ4_XS (12,9 GB) / Q4_K_S (13,6 GB) / Q4_K_M (14,4 GB): GPU de 16-24 GB (RTX 4080, RTX 4090, A5000).
  - Q5_K_M (16,9 GB) / Q6_K (19,4 GB): GPU de 24 GB (RTX 3090/4090, A6000) o A100 40GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M-Q6_K; RTX 3090 (24 GB) equivalente; A100/H100 para despliegues de mayor concurrencia; GPU de 12 GB para cuantizaciones IQ3.
- Cabe en GPU de consumo: sí, desde 8 GB (cuantizaciones IQ1/IQ2) hasta 24 GB (Q5/Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama-server, text-generation-webui). No se indica soporte de vLLM para GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de características detalladas del modelo base que permitan una comparativa rigurosa. Como referencia estructural, se compara con otros modelos de tamaño similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|
| New-Order-24B-i1-GGUF | ~23,57B | no disponible | no disponible | Sí (i1/imatrix) | Fusión mergekit; solo inglés |
| Mistral Small 24B (referencia) | ~24B | 32K (típico) | Apache 2.0 | Sí (comunidad) | Modelo oficial con documentación completa |
| Gemma 2 27B (referencia) | ~27B | 8K | Gemma License | Sí (comunidad) | Multilingüe, benchmarks publicados |
| Qwen2.5 32B (referencia) | ~32B | 128K | Apache 2.0 (mayoría) | Sí (comunidad) | Multilingüe, tool calling |

Los datos de los modelos de referencia son orientativos y no provienen de la información proporcionada; la comparativa detallada no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio del modelo base (Sorihon/New-Order-24B) antes de cualquier despliegue en producción.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está garantizado.
- Modelo fusionado sin documentación: al ser un merge con mergekit sin model card detallada, se desconocen los datos de entrenamiento, la arquitectura exacta y el contexto máximo, lo que dificulta predecir su comportamiento en tareas específicas.
- Riesgo de alucinación: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual del modelo.
- Cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K): la propia model card advierte de calidad degradada ("for the desperate", "very low quality"); no son recomendables para producción.
- Sesgos conocidos: no disponibles; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos.
- Sin soporte confirmado de tool calling ni de agentes: no hay evidencia en la información disponible de que el modelo maneje function calling de forma fiable.
- Fecha de creación futura en los metadatos (2026-12-15): posible inconsistencia en los datos del Hub que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/New-Order-24B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Order-24B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/New-Order-24B-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#New-Order-24B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
