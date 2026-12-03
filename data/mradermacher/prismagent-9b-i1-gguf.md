# mradermacher/PrismAgent-9B-i1-GGUF

## Resumen

PrismAgent-9B-i1-GGUF es la versión cuantizada en formato GGUF, generada por mradermacher, del modelo PrismAgent-9B desarrollado por flintglass. Se trata de un modelo de lenguaje de aproximadamente 9.197 millones de parámetros (9,2 mil millones) orientado específicamente a tareas de agente: function calling, tool calling, salidas estructuradas y text-to-SQL. El modelo base emplea una arquitectura de la familia Qwen 3.5, según la etiqueta `qwen3_5` de la model card, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en que el repositorio de mradermacher ofrece un conjunto amplio de cuantizaciones con calibración imatrix (desde Q2_K hasta Q6_K e IQ1 a IQ4), lo que permite desplegar un modelo de 9B en hardware de consumo con pérdidas de calidad controladas. El modelo base fue afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre el dataset `flintglass/PrismAgent-RLVR-Dataset`, un enfoque que busca mejorar la fiabilidad en tareas verificables como la generación de código, las consultas SQL y las llamadas a herramientas.

El interés práctico del modelo está en su especialización: no es un modelo generalista, sino un modelo de agente pensado para integrarse en pipelines que requieren salidas estructuradas y uso de herramientas. La versión GGUF lo hace accesible a despliegues locales con llama.cpp u Ollama, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (según etiqueta `qwen3_5`) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de cuantizaciones estáticas en el repo hermano) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base PrismAgent-9B es un transformer denso de 9,2 mil millones de parámetros construido sobre la arquitectura Qwen 3.5, según la etiqueta `qwen3_5` incluida en la model card. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto nativa en la información proporcionada.

El entrenamiento del modelo base se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el dataset `flintglass/PrismAgent-RLVR-Dataset`. Este enfoque de aprendizaje por refuerzo con recompensas verificables está diseñado para mejorar el rendimiento en tareas donde la corrección es comprobable automáticamente, como la generación de código, las consultas SQL y las llamadas a funciones con esquemas estructurados. Las cuantizaciones i1 de mradermacher emplean calibración imatrix (importance matrix), lo que según el autor mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño. La model card indica además que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático hermano.

## Capacidades

- Generación de texto y razonamiento general en inglés y otros idiomas.
- Function calling y tool calling: el modelo está afinado específicamente para invocar herramientas con esquemas estructurados.
- Salidas estructuradas (structured outputs): capacidad de generar JSON y otros formatos validables.
- Text-to-SQL: conversión de lenguaje natural a consultas SQL.
- Generación de código.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües (etiqueta `multilingual`).
- Capacidades de visión según la model card (archivos mmproj en el repositorio estático), aunque no se detallan en la información disponible.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Agentes de automatización de tareas: el modelo puede encadenar llamadas a herramientas con salidas estructuradas, lo que lo hace adecuado para orquestadores de agentes que necesitan decidir qué función invocar y con qué parámetros en cada paso.
- Generación de consultas SQL en producción: gracias a su especialización en text-to-SQL y su entrenamiento con RLVR, puede traducir preguntas de negocio a consultas SQL verificables, integrándose en asistentes de análisis de datos.
- Integración en pipelines de CI/CD para generación de código: su soporte de function calling y código permite usarlo en herramientas que generan parches, tests o scripts con validación automática.
- Asistentes de atención al cliente con tool calling: puede gestionar conversaciones multi-turno e invocar APIs de backend (consultas de pedidos, cambios de estado) mediante llamadas estructuradas.
- Extracción de datos estructurados de texto libre: su capacidad de structured outputs permite convertir documentos no estructurados en JSON validable para ingestión en bases de datos.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (5,9 GB) e IQ4_XS (5,5 GB) permiten ejecutar el modelo en GPU de consumo con llama.cpp u Ollama para prototipado de agentes sin depender de la nube.
- Automatización de flujos RPA con verificación: el entrenamiento con recompensas verificables lo hace adecuado para tareas donde el resultado puede comprobarse programáticamente (tests, validación de esquemas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): i1-Q2_K ~4,1 GB; i1-IQ3_S ~4,6 GB; i1-Q4_K_M ~5,9 GB; i1-Q5_K_M ~6,8 GB; i1-Q6_K ~7,7 GB. Añadir entre 1 y 3 GB adicionales para la caché KV según la longitud de contexto.
- GPU recomendadas: para Q4_K_M o IQ4_XS, una RTX 3060 de 12 GB o RTX 4070 de 12 GB es suficiente; para Q6_K, se recomienda 12-16 GB de VRAM (RTX 4080, RTX 4090, A10). Para despliegues de mayor throughput, A100 o H100 con vLLM (usando el modelo base en safetensors, no GGUF).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q2_K hasta Q6_K con GPUs de 8 GB o más (Q6_K requiere ~8 GB solo para pesos, por lo que se recomienda 12 GB para dejar margen al contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base sin cuantizar, vLLM o TGI con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-9B (este) | 9,2B | No disponible | Agentes, tool calling, text-to-SQL | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-7B-Instruct | 7,6B | 128K (según versión) | Generalista, tool calling | Apache 2.0 | GGUF, safetensors |
| Llama-3.1-8B-Instruct | 8B | 128K | Generalista, tool calling | Llama 3.1 Community | GGUF, safetensors |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Generalista, function calling | Apache 2.0 | GGUF, safetensors |

La comparación se basa en categoría y tamaño; no se dispone de datos de benchmarks de PrismAgent-9B para comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni evaluaciones independientes en la información disponible, por lo que el rendimiento real frente a las alternativas no está verificado.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o contextos largos.
- La longitud de contexto no está documentada en la información proporcionada; conviene verificarla en la model card del modelo base antes de usarlo en producción con documentos largos.
- El entrenamiento está orientado principalmente al inglés; aunque la etiqueta indica multilingüe, no se especifica el nivel de calidad en castellano.
- Las cuantizaciones de baja precisión (Q2_K, IQ1, IQ2) degradan notablemente la calidad; para uso en agentes se recomienda Q4_K_M o superior.
- La model card indica que es un modelo de visión, pero los archivos mmproj no están en este repositorio sino en el estático; verificar su disponibilidad antes de asumir capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y del dataset de entrenamiento por si hubiera restricciones adicionales no reflejadas.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/PrismAgent-9B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-9B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/PrismAgent-9B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#PrismAgent-9B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
