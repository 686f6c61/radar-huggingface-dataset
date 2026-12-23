# mradermacher/Fractured-Light-26B-A4B-Version-B-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-B-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Fractured-Light-26B-A4B-Version-B, publicado originalmente por el usuario Sorihon en Hugging Face. La ficha corresponde al repositorio de mradermacher, un autor habitual en la conversión de modelos a GGUF para su uso con llama.cpp y herramientas compatibles. El modelo base tiene 25.971.339.550 parámetros totales según los metadatos del Hub (aproximadamente 26B), y la nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con unos 4B de parámetros activos, aunque este dato no está confirmado en la información disponible.

El repositorio ocupa 26,7 GB e incluye múltiples niveles de cuantización (Q2_K hasta Q8_0, además de IQ4_XS y x-f16), lo que permite desplegar el modelo en hardware con distintos presupuestos de memoria. No se dispone de información sobre la arquitectura exacta, los datos de entrenamiento, la licencia ni los idiomas soportados, por lo que esta ficha se limita a documentar lo que consta en los metadatos y la model card del repositorio.

La relevancia de esta ficha es limitada por la ausencia de documentación técnica del modelo base: se trata de un artefacto de cuantización derivado de un modelo del que no se han publicado especificaciones detalladas en las fuentes consultadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "A4B" sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | No disponible (posiblemente ~4B segun la nomenclatura, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en las fuentes disponibles. Los metadatos de cuantización indican que la conversión se realizó desde un checkpoint en formato Hugging Face (`convert_type: hf`) con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que es consistente con el flujo estándar de llama.cpp. La nomenclatura "26B-A4B" es típica de modelos de mezcla de expertos con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, pero no hay confirmación documental de esta interpretación.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card del repositorio de cuantización es mínima y se limita a indicar que se trata de cuantizaciones estáticas del modelo original de Sorihon.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de este tamaño, aunque no documentada explícitamente.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~26B en GPUs de consumo con 16-24 GB de VRAM mediante llama.cpp u Ollama, aunque el rendimiento real no está documentado.
- Despliegue en servidores con GPU de gama alta: las variantes Q8_0 y x-f16 ofrecen mayor fidelidad para entornos con A100 o H100, si el modelo base resulta adecuado para la tarea.
- Evaluación comparativa de cuantizaciones: el repositorio incluye doce niveles de cuantización, lo que facilita estudios de degradación de calidad frente a tamaño en memoria.
- Integración en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere compatibilidad con la infraestructura de Inference Endpoints de Hugging Face, aunque no hay documentación de configuración.
- Prototipado de aplicaciones de chat: el formato GGUF permite cargar el modelo en herramientas como llama.cpp o LM Studio para pruebas exploratorias.
- Investigación sobre modelos MoE: si se confirma la arquitectura MoE con ~4B activos, podría interesar para estudiar el equilibrio entre parámetros totales y activos en inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de ~26B en Q4_K_M ocupa aproximadamente 15-16 GB, en Q8_0 unos 27-28 GB y en x-f16 unos 52 GB, aunque estas cifras son estimaciones basadas en el tamaño de parámetros y no en mediciones publicadas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente en GPUs con 24 GB (RTX 3090, RTX 4090) usando cuantizaciones Q4 o inferiores, sin confirmación documental.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` apunta a Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en las fuentes consultadas modelos comparables con especificaciones verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Ausencia de documentación técnica: no hay información sobre arquitectura, entrenamiento, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia desconocida: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio del modelo base (Sorihon/Fractured-Light-26B-A4B-Version-B) antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card detallada no es posible estimar la fiabilidad factual.
- Sesgos: desconocidos, al no haber información sobre los datos de entrenamiento.
- Idiomas: no especificados; no se garantiza soporte de castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo poco validado por la comunidad.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda validar antes de usar en tareas sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-B
