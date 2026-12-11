# mradermacher/Gemma-SEA-LION-v3-9B-i1-GGUF

## Resumen

Gemma-SEA-LION-v3-9B-i1-GGUF es la versión cuantizada en formato GGUF del modelo aisingapore/Gemma-SEA-LION-v3-9B, un modelo de lenguaje de aproximadamente 9.240 millones de parámetros desarrollado por AI Singapore como parte de la familia SEA-LION (Southeast Asian Languages In One Network). El modelo original se construye sobre la arquitectura Gemma y se especializa en el soporte de lenguas del sudeste asiático, un nicho tradicionalmente desatendido por los grandes modelos occidentales. Esta versión concreta la publica mradermacher, un conocido cuantizador de la comunidad, que genera cuantizaciones de tipo imatrix (i1) para facilitar el despliegue en hardware de consumo.

El modelo resuelve el problema de la cobertura lingüística limitada en modelos abiertos, ofreciendo capacidades multilingües en once idiomas: inglés, chino, vietnamita, indonesio, tailandés, filipino, tamil, malayo, jemer, lao y birmano. La relevancia actual radica en que permite desplegar un modelo de 9B parámetros con cobertura del sudeste asiático en GPUs de consumo mediante cuantización GGUF, algo imposible con los pesos originales en safetensors.

La cuantización i1 (imatrix) emplea información de calibración para preservar mejor la calidad en comparación con las cuantizaciones estáticas, especialmente en los rangos de baja precisión. El repositorio ocupa 109,8 GB e incluye múltiples variantes desde IQ1_S (2,5 GB) hasta Q6_K (7,7 GB), lo que permite ajustar el equilibrio entre tamaño, velocidad y calidad según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh, vi, id, th, fil, ta, ms, km, lo, my |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es aisingapore/Gemma-SEA-LION-v3-9B, construido sobre la arquitectura Gemma, un transformer decoder-only con atención multi-cabeza y normalización RMSNorm. La familia SEA-LION de AI Singapore se caracteriza por el ajuste fino y la adaptación de modelos base abiertos para mejorar el rendimiento en lenguas del sudeste asiático, combinando datos de entrenamiento multilingües específicos de la región con los del modelo original.

Esta ficha corresponde exclusivamente a la versión cuantizada, por lo que los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y las técnicas de alineación (RLHF, DPO) del modelo original no están disponibles en la información proporcionada. La cuantización i1 utiliza matrices de importancia (imatrix) calculadas sobre un corpus de calibración para minimizar la pérdida de calidad en la cuantización, una técnica que en la práctica suele superar a las cuantizaciones estáticas de tamaño equivalente. El autor indica que las cuantizaciones IQ son a menudo preferibles frente a cuantizaciones no-IQ de tamaño similar.

## Capacidades

- Generación de texto multilingüe en once idiomas, con especial énfasis en lenguas del sudeste asiático (indonesio, vietnamita, tailandés, filipino, malayo, jemer, lao, birmano, tamil).
- Comprensión y generación en inglés y chino, además de las lenguas regionales del sudeste asiático.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Gemma.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible para esta variante.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo es solo de texto).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructuras de despliegue estándar.

## Casos de uso

- Atención al cliente en mercados del sudeste asiático: el modelo puede gestionar conversaciones multi-turno en indonesio, vietnamita, tailandés o malayo, cubriendo usuarios de varios países con un único modelo desplegado en una GPU de consumo mediante cuantización Q4_K_M (5,9 GB).
- Traducción y localización regional: traducción entre inglés y las lenguas del sudeste asiático (tailandés, jemer, lao, birmano) para contenidos de producto, documentación o soporte, aprovechando la cobertura multilingüe del modelo.
- Procesamiento de documentos en lenguas minoritarias: extracción y resumen de información en tamil, filipino o malayo, donde muchos modelos abiertos occidentales rinden por debajo.
- Despliegue en edge o en portátiles: con cuantizaciones IQ3_S (4,4 GB) o IQ4_XS (5,3 GB), el modelo cabe en GPUs de consumo de 8 GB de VRAM y permite inferencia local sin conexión.
- Prototipado rápido de aplicaciones multilingües: usar la variante Q4_K_S (5,6 GB) con llama.cpp u Ollama para validar ideas de producto en varios idiomas antes de escalar a infraestructura mayor.
- Moderación de contenido regional: clasificación y filtrado de texto en lenguas del sudeste asiático en plataformas comunitarias, aprovechando el conocimiento del modelo sobre estas lenguas.
- Investigación lingüística comparada: análisis de rendimiento y sesgos en once idiomas con un único checkpoint, facilitando estudios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~2,5 GB; IQ2_M ~3,5 GB; IQ3_S ~4,4 GB; IQ4_XS ~5,3 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB (más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones Q4-Q6; GPUs de 8 GB (RTX 3070, RTX 4060) para cuantizaciones IQ3-IQ4; A100/H100 solo necesarias para despliegues de alta concurrencia o contexto largo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más de VRAM usando Q4_K_M o inferiores; las cuantizaciones IQ1-IQ2 caben incluso en 4 GB, con pérdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere integración con endpoints tipo TGI o vLLM (vLLM requiere soporte GGUF, con limitaciones).
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de cuantización elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v3-9B-i1-GGUF (este) | 9,24B | no disponible | 11 (SEA + en/zh) | MIT | GGUF |
| aisingapore/Gemma-SEA-LION-v3-9B (original) | 9,24B | no disponible | 11 | MIT | safetensors |
| mradermacher/Gemma-SEA-LION-v3-9B-GGUF (estatico) | 9,24B | no disponible | 11 | MIT | GGUF |
| Gemma 2 9B (Google) | 9B | 8K | principalmente en | Gemma license | safetensors/GGUF |

La comparativa con Gemma 2 9B es relevante porque comparten base arquitectónica y tamaño, pero SEA-LION añade cobertura de lenguas del sudeste asiático que Gemma 2 no ofrece de forma nativa. Frente a la versión estática del mismo autor, la variante i1 (imatrix) suele ofrecer mejor calidad por tamaño, a costa de un proceso de generación más costoso.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad respecto al modelo original en safetensors; las variantes IQ1 e IQ2 son especialmente agresivas y el propio autor las describe como "for the desperate".
- Riesgo de alucinación inherente a los modelos de 9B parámetros, especialmente en tareas de razonamiento complejo o en lenguas de bajos recursos como jemer, lao o birmano.
- Sesgos potenciales heredados del modelo base Gemma y de los datos de entrenamiento de SEA-LION; no se detallan evaluaciones de sesgo en la información disponible.
- Longitud de contexto no confirmada en la información proporcionada; conviene verificar en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene revisar también los términos del modelo base Gemma subyacente, ya que la cadena de licencias puede incluir condiciones de Google.
- El rendimiento en lenguas del sudeste asiático puede variar mucho entre idiomas; tamil y birmano suelen estar peor representados que indonesio o vietnamita.
- No se confirman capacidades de tool calling ni de agentes; verificar antes de integrarlo en pipelines que dependan de function calling.
- El repositorio ocupa 109,8 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-SEA-LION-v3-9B-i1-GGUF
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/Gemma-SEA-LION-v3-9B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Gemma-SEA-LION-v3-9B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
