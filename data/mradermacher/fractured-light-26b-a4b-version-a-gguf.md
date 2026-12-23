# mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-A-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo original Fractured-Light-26B-A4B-Version-A, publicado por el usuario Sorihon en Hugging Face. El nombre del modelo indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, aunque la model card no detalla la arquitectura de forma explícita.

Los metadatos del Hub confirman un total de 25.971.339.550 parámetros en los pesos. El repositorio ocupa 54,3 GB y ofrece 13 variantes de cuantización (desde Q2_K hasta F16, incluyendo Q4_K_M, Q5_K_M, Q8_0 e IQ4_XS), lo que lo hace relevante para usuarios que necesitan desplegar el modelo en hardware con VRAM limitada mediante llama.cpp u Ollama.

La información pública disponible es muy escasa: no se especifican licencia, idiomas, pipeline ni datos de entrenamiento, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "26B-A4B"); detalles no disponibles |
| Parametros totales | 25.971.339.550 (metadatos del Hub) |
| Parametros activos | ~4.000 millones (inferido del sufijo "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, x-f16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con convert_type: hf) |

## Arquitectura y entrenamiento

El nombre del modelo sugiere una arquitectura de mezcla de expertos con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, un patrón habitual en modelos tipo MoE eficientes en inferencia. Sin embargo, la model card del repositorio GGUF no incluye información sobre el número de expertos, la dimensión del modelo, el número de capas, el mecanismo de atención ni si emplea técnicas híbridas o de atención lineal.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas. La model card únicamente documenta los parámetros del proceso de cuantización (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf) y remite al repositorio original de Sorihon para obtener información del modelo base.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de 26B, aunque no hay documentación específica en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el repositorio puede servirse mediante la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Despliegue en hardware con VRAM limitada: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~26B en GPU de consumo (por ejemplo, RTX 4090 con 24 GB) o en CPU con llama.cpp, algo inviable con los pesos F16 originales de ~52 GB.
- Inferencia local con Ollama o llama.cpp: el formato GGUF es el estándar de estos runtimes, por lo que el modelo puede integrarse directamente en flujos de trabajo locales sin conversión adicional.
- Prototipado de aplicaciones de chat: si el modelo base rinde correctamente en generación de texto, estas cuantizaciones permiten evaluar su comportamiento en entornos de desarrollo antes de invertir en infraestructura de mayor capacidad.
- Servido con vLLM o TGI: las variantes Q8_0 y F16 pueden cargarse en servidores de inferencia compatibles con GGUF para atender peticiones concurrentes en producción.
- Experimentación académica con modelos MoE: investigadores que estudien el comportamiento de modelos de mezcla de expertos pueden comparar el rendimiento entre cuantizaciones (Q2_K frente a Q8_0) para medir el impacto de la precisión en la calidad de salida.
- Evaluación de calidad frente a cuantización: el repositorio ofrece 13 variantes que permiten analizar la degradación de calidad según el nivel de cuantización, útil para elegir el equilibrio adecuado entre tamaño y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF):
  - F16: ~52 GB.
  - Q8_0: ~27-28 GB.
  - Q6_K: ~21-22 GB.
  - Q5_K_M: ~18-19 GB.
  - Q4_K_M: ~15-16 GB.
  - Q3_K_M: ~12-13 GB.
  - Q2_K: ~9-10 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q6_K, Q5_K_M y Q4_K_M; GPUs de 12-16 GB para Q3_K_M y Q2_K.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" indica soporte en Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría (MoE de ~26B con ~4B activos), ya que no se conocen los datos de entrenamiento, la licencia ni el rendimiento del modelo base Fractured-Light-26B-A4B-Version-A.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fractured-Light-26B-A4B-Version-A-GGUF | 25,97B totales (~4B activos, inferido) | no disponible | no disponible | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haber documentación del modelo base, no se pueden evaluar sesgos de entrenamiento.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni análisis de fiabilidad publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en tareas multilingües o de contexto largo.
- Restricciones de licencia: la licencia no está especificada en el repositorio, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio original de Sorihon antes de cualquier despliegue en producción.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad de salida en modelos MoE, donde la precisión de los expertos es crítica.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Dependencia del modelo base: la calidad final depende íntegramente del modelo original Fractured-Light-26B-A4B-Version-A, del que no se dispone de información técnica detallada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-A-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-A
