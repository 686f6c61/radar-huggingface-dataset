# kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4

## Resumen

MedGemma-2-26B-A4B-IT-WHT128-HLUT4 es una cuantización del modelo multimodal médico google/medgemma-2-26b-a4b-it, publicada por el usuario kapitoshkina-ai (bespoke ontology). El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Gemma 4, orientado a tareas de salud y con capacidad image-text-to-text (pipeline any-to-any). Esta versión concreta aplica una cuantización propietaria denominada WHT128-HLUT4, que reduce las matrices lineales y de expertos a 4.125 bits por peso (bpw) mediante transformada de Walsh-Hadamard de 128 puntos y cuantización vectorial con centroides Lloyd-Max de 16 niveles (0..15).

El interés de esta ficha radica en que demuestra una técnica de compresión agresiva (de BF16 a ~4 bpw) sobre un modelo médico MoE, manteniendo en BF16 sin tocar los componentes sensibles: embeddings, torre de visión, proyección de visión, atención, routers, MLPs densos compartidos, layer_scalar y pesos de RMSNorm. El resultado son 7680 matrices cuantizadas (183.828.480 bloques de 1x128) con un SQNR medio de 20,5993 dB, y un peso total de shards de 16,8283 GiB.

Es relevante para desarrolladores e investigadores que necesiten desplegar un modelo médico multimodal en hardware con VRAM limitada, o que quieran estudiar el impacto de la cuantización extrema sobre un MoE con componentes multimodales. La licencia es la de los términos de Health AI Developer Foundations de Google, no una licencia open source permisiva, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Gemma 4, base medgemma-2-26b-a4b-it) |
| Parametros totales | 6.093.526.606 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos en el modelo base, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WHT128-HLUT4 (4.125 bpw, bloques 1x128, centroides Lloyd-Max 0..15, padding cero para K % 128 != 0); componentes críticos en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (términos de uso de Google; no es open source permisiva) |
| Formato de pesos | safetensors (shards, 16,8283 GiB en total, sin ficheros .part) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Gemma 4, con una torre de visión (gemma4_vision) y una proyección de embeddings de visión (model.embed_vision.embedding_projection.weight), lo que lo convierte en un modelo multimodal image-text-to-text. La nomenclatura del modelo base (26B-A4B) indica un total de 26B parámetros con aproximadamente 4B activos por token, aunque la información disponible no detalla la configuración exacta de expertos ni el número de capas.

Sobre el entrenamiento del modelo base no se aportan datos en la información disponible: no se especifica el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Lo que sí está documentado es el proceso de cuantización de esta versión: se cuantizaron 7680 matrices lineales y de expertos (183.828.480 bloques de 1x128) con un SQNR medio de 20,5993 dB, aplicando una transformada de Walsh-Hadamard de 128 puntos y cuantización vectorial con centroides Lloyd-Max monotónicos de 0 a 15. Se dejaron intactos en BF16 los embeddings (con lm_head atado), la torre de visión, la proyección de visión, la atención, los routers, los MLPs densos compartidos de 2112, layer_scalar y los pesos de RMSNorm. El empaquetado usa un formato planar SoA de 64 bytes y gestiona correctamente el padding cero cuando K no es múltiplo de 128.

## Capacidades

- Generación de texto y razonamiento en el dominio médico, heredado del modelo base MedGemma-2.
- Procesamiento de imagen y texto (image-text-to-text), gracias a la torre de visión gemma4_vision conservada en BF16.
- Pipeline any-to-any, lo que en principio permite entradas y salidas multimodales, aunque la información disponible no detalla qué modalidades de salida soporta exactamente.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Despliegue de un asistente médico multimodal en hardware con VRAM limitada: la cuantización a 4.125 bpw y los 16,83 GiB de shards permiten cargar el modelo en GPUs de gama alta de consumo o en una sola GPU profesional, algo inviable con el modelo base en BF16.
- Investigación sobre cuantización extrema en MoE multimodales: el repo documenta SQNR por matriz y la estrategia de preservar componentes críticos en BF16, lo que sirve como referencia para estudiar la degradación de calidad en tareas médicas.
- Análisis de imágenes clínicas con texto asociado (por ejemplo, descripción de hallazgos en radiografías): la torre de visión se mantiene sin cuantizar, lo que reduce el riesgo de degradación en la extracción de características visuales.
- Evaluación comparativa de calidad pre/post cuantización: al conservar atención, routers y MLPs densos en BF16, se puede aislar el efecto de la cuantización de las matrices de expertos sobre las respuestas del modelo.
- Prototipado de pipelines any-to-any en entornos de investigación con presupuesto de GPU ajustado: el formato safetensors y la compatibilidad con transformers permiten integrarlo en flujos existentes.
- Docencia y experimentación con técnicas de compresión (Walsh-Hadamard, Lloyd-Max, empaquetado SoA): el modelo sirve como caso de estudio reproducible de una cuantización de 4.125 bpw con padding cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el SQNR medio de la cuantización (20,5993 dB) sobre las 7680 matrices cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards suman 16,8283 GiB en safetensors; a ello hay que añadir la caché KV, activaciones y overhead del runtime, por lo que se recomienda al menos 24 GB de VRAM para contexto corto y más para contextos largos (la longitud de contexto no está disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contexto moderado. En GPUs de 16 GB el modelo no cabe en su totalidad sin offloading.
- ¿Cabe en consumer GPU? Sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB requeriría offloading a CPU o memoria unificada.
- Opciones de despliegue: transformers (librería declarada en el repo). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; dado que la cuantización es propietaria (WHT128-HLUT4), es probable que requiera el runtime específico del autor (repositorios companion bespokeontology/medgemma-mi50-p150a y bespokeontology/medgemma-tpu, licenciados Apache-2.0).
- Latencia y throughput: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-26B-A4B-IT-WHT128-HLUT4 (este) | 6.093.526.606 (repo cuantizado) | no disponible | WHT128-HLUT4, 4.125 bpw | health-ai-developer-foundations | Hugging Face |
| google/medgemma-2-26b-a4b-it (base) | no disponible (nombre indica 26B totales, ~4B activos) | no disponible | BF16 | health-ai-developer-foundations | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF/AWQ/GPTQ) | no disponible | no disponible | no disponible | según autor | no disponible |

La información disponible no permite comparar rendimiento (benchmarks) con alternativas, ya que no se han publicado resultados.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se rigen por los términos de Health AI Developer Foundations de Google, no por una licencia open source. El uso comercial y la redistribución están sujetos a dichos términos; es imprescindible revisar LICENSE y NOTICE antes de cualquier despliegue en producción.
- Modelo médico: no está validado para uso clínico ni diagnóstico. Cualquier aplicación en salud requiere supervisión humana y evaluación regulatoria independiente.
- Cuantización agresiva: 4.125 bpw con SQNR medio de 20,5993 dB implica una pérdida de fidelidad numérica respecto al BF16. Aunque se preservan atención, routers y componentes de visión, el impacto en precisión clínica no está cuantificado en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos sobre la tasa de alucinación de esta versión.
- Idiomas y contexto: no se documentan los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento multilingüe o conversaciones de contexto largo.
- Compatibilidad de runtime: al usar una cuantización propietaria, es posible que no funcione con herramientas estándar de inferencia (vLLM, llama.cpp, TGI) sin adaptaciones; el repo solo declara transformers.
- Sesgos: no disponible en la información; se heredan los del modelo base, no documentados aquí.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/MedGemma-2-26B-A4B-IT-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/medgemma-2-26b-a4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio companion (motor C++, Apache-2.0): bespokeontology/medgemma-mi50-p150a
- Repositorio companion (TPU, Apache-2.0): bespokeontology/medgemma-tpu
