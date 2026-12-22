# mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, en una variante "uncensored" (sin las capas de rechazo habituales) publicada por el usuario JoemamaAI. El repositorio analizado es una recuantización en formato GGUF realizada por mradermacher a partir de los pesos BF16 en safetensors del modelo base, con el objetivo de facilitar su despliegue en hardware de consumo mediante llama.cpp y derivados.

El modelo emplea una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), lo que permite un rendimiento de inferencia propio de un modelo mucho más pequeño manteniendo la capacidad de representación de uno grande. Los metadatos del Hub indican 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con la nomenclatura del nombre y que conviene verificar antes de planificar el despliegue.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido, con capacidades multimodales (visión) y cuantizaciones listas para usar en un rango amplio de tamaños (desde 25,7 GB en Q2_K hasta 60,4 GB en Q8_0), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, multimodal (vision) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; ~35B segun nomenclatura del modelo |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con enrutamiento disperso: de los ~35.000 millones de parámetros totales (o 56.376 millones segun los metadatos del Hub), solo unos 3.000 millones se activan por token, lo que reduce el coste computacional por paso de decodificación. Incluye un componente multimodal de visión, evidenciado por los ficheros `mmproj` (proyección multimodal) presentes en el repositorio GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La variante "Uncensored" sugiere que se ha eliminado o reducido el entrenamiento de rechazo, pero no se documenta el procedimiento. Tampoco se detallan innovaciones técnicas específicas más allá de la propia arquitectura MoE y el soporte multimodal.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta multilingual).
- Razonamiento y matemáticas (capacidad esperable en la familia Qwen4, sin datos concretos publicados en esta ficha).
- Generación de código (capacidad esperable, sin benchmarks disponibles).
- Procesamiento de imágenes y entrada multimodal mediante el módulo mmproj.
- Conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ausencia de filtros de rechazo (variante uncensored), lo que permite respuestas sin negativas por contenido sensible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como caso de estudio para comparar el comportamiento de una variante uncensored frente a la versión alineada de Qwen4, midiendo tasas de rechazo y calidad de respuesta en prompts sensibles.
- Generación de código en local: gracias a las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB), puede ejecutarse en estaciones de trabajo con 48 GB de VRAM para asistencia de programación sin depender de APIs externas.
- Análisis de imágenes en pipelines de investigación: el módulo mmproj permite describir y extraer información de imágenes en entornos donde no se quiere enviar datos a servicios en la nube.
- Atención al cliente y chat multi-turno: la etiqueta conversational y el soporte multilingüe (en, zh) lo hacen apto para prototipos de asistentes conversacionales, siempre que se añada una capa de moderación propia al no existir filtros internos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantización, lo que permite medir el impacto de la compresión en calidad (perplejidad) y velocidad para elegir el punto óptimo en producción.
- Despliegue en hardware de consumo: la cuantización Q2_K (25,7 GB) o Q3_K_S (27,9 GB) permite ejecutar el modelo en GPUs de 24-32 GB con sacrificio de calidad, útil para pruebas y desarrollo.
- Procesamiento de documentos con texto e imágenes: combinando la ventana de contexto (no documentada) y la capacidad de visión, puede usarse para extraer información de PDFs escaneados o capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~25,7 GB
  - Q3_K_S: ~27,9 GB
  - Q3_K_M: ~29,6 GB
  - Q3_K_L: ~31,0 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_S: ~35,3 GB
  - Q4_K_M: ~36,7 GB
  - Q5_K_S: ~40,8 GB
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
  - Módulo multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16)
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; A100 40 GB o RTX 6000 Ada (48 GB) para Q4_K_M/Q5_K_M; RTX 4090 (24 GB) solo es viable con cuantizaciones Q2_K/Q3_K_S y descarga parcial a RAM (offloading), con penalización de latencia.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) únicamente con Q2_K o Q3_K_S y offloading parcial; en GPUs de 32 GB (RTX 5090 si está disponible) con Q3_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (BF16 requiere ~112 GB).
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B parámetros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis (este) | ~35B (56,4B segun Hub) | ~3B | no disponible | Apache 2.0 | GGUF, safetensors | Variante uncensored, multimodal |
| Qwen3-30B-A3B | ~30B | ~3B | 128K (segun documentacion publica de Qwen3) | Apache 2.0 | GGUF, safetensors | Modelo denso-MoE oficial de Qwen, alineado |
| Mixtral 8x7B | ~47B | ~13B | 32K | Apache 2.0 | GGUF, safetensors | MoE clasico, sin visión |
| DeepSeek-V2-Lite | ~16B | ~2,4B | 32K | MIT | GGUF, safetensors | MoE mas pequeno, sin visión |

La comparativa con Qwen3-30B-A3B es la más directa por arquitectura y tamaño de parámetros activos, aunque este modelo añade multimodalidad y elimina la alineación de seguridad. Frente a Mixtral 8x7B, el modelo analizado activa menos parámetros por token (~3B frente a ~13B), lo que favorece la velocidad de inferencia.

## Limitaciones y advertencias

- Al ser una variante "uncensored", no aplica filtros de rechazo: puede generar contenido sensible, ofensivo o potencialmente dañino. Requiere moderación externa en cualquier despliegue de producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Discrepancia entre el nombre (35B) y los metadatos del Hub (56,4B parámetros): conviene verificar el tamaño real antes de dimensionar hardware.
- Longitud de contexto no documentada: no se puede garantizar el soporte de ventanas largas.
- Idiomas: solo se declaran inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es una modificación no oficial de Qwen4 y no está respaldado por el equipo de Qwen; el cumplimiento de la licencia original debe revisarse.
- El repositorio GGUF es una recuantización de terceros (mradermacher); la calidad de las cuantizaciones bajas (Q2_K, Q3_K) puede degradar notablemente el rendimiento.
- El módulo multimodal mmproj debe descargarse por separado para usar la capacidad de visión.
- Fecha de creación del repositorio (diciembre de 2026) y ausencia de likes o documentación detallada sugieren un modelo poco validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Modelo base: https://huggingface.co/JoemamaAI/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
