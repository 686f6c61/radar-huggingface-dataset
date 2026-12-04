# mradermacher/Swift-Qwen3.8-27b-i1-GGUF

## Resumen

Swift-Qwen3.8-27b-i1-GGUF es la versión cuantizada en formato GGUF del modelo Swift-Qwen3.8-27b, un ajuste fino mediante LoRA del modelo base Qwen3 de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones). La cuantización la ha realizado mradermacher, un conocido publicador de cuantizaciones GGUF, aplicando el método i1 (imatrix) para preservar la calidad en cada nivel de compresión. El modelo original lo desarrolla el usuario ukisai y está orientado a razonamiento eficiente en tokens ("efficient-thinking" y "token-efficient"), es decir, reducir el número de tokens de razonamiento generados sin sacrificar demasiado rendimiento.

El modelo se distribuye bajo la licencia swift-open-license-1.0 (etiquetada como "other" en Hugging Face) y está pensado para despliegue local mediante llama.cpp y herramientas compatibles con GGUF. La model card menciona que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor. La información pública disponible es limitada: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks.

La relevancia actual del modelo radica en su enfoque en eficiencia de razonamiento: los modelos de la familia Qwen3 con modo de pensamiento pueden consumir muchos tokens en cadenas de razonamiento; este ajuste busca mantener capacidad de razonamiento con menor coste computacional y de latencia, algo crítico en despliegues de producción. La disponibilidad de cuantizaciones desde 11 GB hasta 22,5 GB facilita su uso en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), ajuste fino mediante LoRA; no se especifica si es densa o MoE |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también se ofrecen cuantizaciones estáticas en el repositorio Swift-Qwen3.8-27b-GGUF |
| Idiomas soportados | inglés (según la model card); no se detallan otros idiomas |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3, un transformer decoder-only de aproximadamente 27,3 mil millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA (Low-Rank Adaptation), según las etiquetas de la model card, orientado a razonamiento eficiente en tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste. Tampoco se especifica si la arquitectura base es densa o de mezcla de expertos (MoE); el tamaño de 27,3 mil millones de parámetros sugiere una variante densa de la familia Qwen3, pero no se confirma.

La innovación destacable es el enfoque en eficiencia de tokens durante el razonamiento: el modelo está etiquetado como "efficient-thinking" y "token-efficient", lo que indica que el ajuste LoRA busca reducir la longitud de las cadenas de razonamiento (etiquetas think) manteniendo la calidad de las respuestas. La cuantización i1 con imatrix, realizada por mradermacher, emplea una matriz de importancia para minimizar la pérdida de calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento (etiquetas think) optimizado para eficiencia de tokens.
- Procesamiento de visión: la model card indica que es un modelo de visión, con archivos mmproj en el repositorio estático.
- Razonamiento matemático y lógico (heredado del modelo base Qwen3, aunque no se aportan benchmarks específicos).
- Generación de código y asistencia en programación (capacidad esperable de la familia Qwen3, no verificada con datos en la información disponible).
- Capacidades multilingües: la model card solo declara inglés; el modelo base Qwen3 soporta múltiples idiomas, pero no se confirma para este ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo de razonamiento eficiente es compatible con flujos agénticos.

## Casos de uso

- Asistente de razonamiento local en hardware de consumo: con cuantizaciones Q4_K_M de 16,9 GB, el modelo puede ejecutarse en GPUs de 24 GB (RTX 3090/4090) mediante llama.cpp, ofreciendo razonamiento multi-paso sin depender de la nube.
- Automatización de atención al cliente con contexto conversacional: el ajuste LoRA y el formato GGUF permiten desplegar un chatbot multi-turno en servidores modestos, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Análisis de documentos con componentes visuales: al ser un modelo de visión, puede emplearse para extraer información de capturas, diagramas o formularios, usando los archivos mmproj del repositorio estático.
- Generación de código asistida en entornos con restricciones de privacidad: el despliegue local con llama.cpp u Ollama permite integrar el modelo en IDE o pipelines internos sin enviar código a servicios externos.
- Razonamiento eficiente en producción con coste controlado: el enfoque token-efficient reduce el número de tokens generados en cadenas de pensamiento, lo que disminuye latencia y coste en servicios de inferencia con alto volumen.
- Prototipado e investigación de técnicas de razonamiento: al ser un ajuste LoRA público sobre Qwen3, sirve como base para estudiar el equilibrio entre longitud de razonamiento y precisión en tareas de matemáticas y lógica.
- Despliegue en estaciones de trabajo con GPU única: las cuantizaciones IQ3_M (12,9 GB) o IQ4_XS (15,4 GB) caben en GPUs de 16 GB, permitiendo experimentación con visión y texto en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - i1-Q2_K: 11,0 GB.
  - i1-IQ3_M: 12,9 GB.
  - i1-IQ4_XS: 15,4 GB.
  - i1-Q4_K_M: 16,9 GB (recomendada por el autor como equilibrio velocidad/calidad).
  - i1-Q5_K_M: 19,6 GB.
  - i1-Q6_K: 22,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas; A100/H100 para despliegues de mayor concurrencia o cuantizaciones altas con contexto largo.
- Cabe en GPU de consumo: sí, desde GPUs de 12-16 GB con cuantizaciones IQ3/IQ4; en 24 GB caben Q4_K_M, Q5_K_M y Q6_K con margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints ("endpoints_compatible"). Para el modelo base en safetensors, transformers con aceleración CUDA.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27b-i1-GGUF | 27,3 mil millones | no disponible | swift-open-license-1.0 | GGUF (i1) | Ajuste LoRA de Qwen3 orientado a razonamiento eficiente; visión |
| Qwen3-32B (original) | 32,8 mil millones | 32.768 tokens (extensible) | Apache 2.0 | safetensors, GGUF | Modelo denso de referencia de la familia, con modo de pensamiento |
| Qwen3-30B-A3B (MoE) | 30,5 mil millones totales, 3,3 mil millones activos | 32.768 tokens (extensible) | Apache 2.0 | safetensors, GGUF | Alternativa MoE con menor coste de inferencia por token |

La comparación con Qwen3-32B y Qwen3-30B-A3B se basa en la familia base declarada; no se dispone de datos de rendimiento comparativo para este ajuste concreto. La licencia swift-open-license-1.0 es más restrictiva que Apache 2.0, lo que puede limitar el uso comercial frente a las alternativas originales.

## Limitaciones y advertencias

- La información pública es escasa: no se documentan longitud de contexto, dataset de entrenamiento, idiomas adicionales ni resultados de benchmarks, lo que dificulta evaluar su calidad real frente al modelo base.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; el ajuste LoRA no elimina este comportamiento y no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está verificado y podría ser inferior al del modelo base Qwen3.
- Licencia swift-open-license-1.0: debe revisarse el texto completo antes de uso comercial; no es una licencia permisiva estándar como Apache 2.0 y puede imponer restricciones adicionales.
- Las cuantizaciones de baja precisión (Q2_K, IQ2, IQ1) degradan notablemente la calidad; el autor recomienda IQ3 o superior.
- El modelo está etiquetado como de visión, pero los archivos mmproj están en el repositorio estático; debe verificarse su disponibilidad y compatibilidad con el runtime elegido.
- No se confirma soporte de tool calling ni de flujos agénticos; validar antes de integrarlo en pipelines de producción.
- El repositorio ocupa 218,6 GB en total; la descarga de todas las cuantizaciones es inviable en la mayoría de entornos, por lo que conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen3.8-27b-i1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-27b/blob/main/LICENSE
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Swift-Qwen3.8-27b-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Swift-Qwen3.8-27b-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
