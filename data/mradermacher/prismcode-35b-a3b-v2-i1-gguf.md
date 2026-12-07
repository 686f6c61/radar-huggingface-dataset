# mradermacher/PrismCode-35B-A3B-v2-i1-GGUF

## Resumen

PrismCode-35B-A3B-v2-i1-GGUF es una redistribución en formato GGUF del modelo PrismCode-35B-A3B-v2, publicado originalmente por el usuario flintglass en Hugging Face y cuantizado por mradermacher mediante la técnica de cuantización ponderada con matriz de importancia (imatrix). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.505.251.456 parámetros totales y, según la nomenclatura "A3B", aproximadamente 3.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos eficientes en inferencia.

El propósito de esta publicación es ofrecer versiones comprimidas del modelo original para su despliegue en hardware con recursos limitados, manteniendo un equilibrio entre calidad y tamaño. El repositorio contiene múltiples niveles de cuantización que van desde IQ1_S hasta Q6_K, lo que permite elegir el compromiso adecuado entre precisión y requisitos de memoria.

La relevancia de esta ficha radica en que el modelo original está orientado a tareas de código (por el nombre "PrismCode") y conversación, aunque la información pública disponible sobre el modelo base es muy limitada. No se dispone de datos sobre licencia, idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a documentar lo que puede verificarse a partir de los metadatos y la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura "A3B" |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (inferido de "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), tal como indica la nomenclatura "35B-A3B": 35.500 millones de parámetros totales con aproximadamente 3.000 millones activos por token. Esta configuración permite que el coste computacional por token sea comparable al de un modelo denso de 3B, mientras que la capacidad total de parámetros se aproxima a la de un modelo de 35B. Sin embargo, no se dispone de información detallada sobre el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento.

La model card del repositorio no incluye datos sobre el proceso de entrenamiento (número de tokens, mezcla de datos, uso de RLHF/DPO o técnicas de alineación). El repositorio es una cuantización del modelo original de flintglass, y la única información técnica adicional son los metadatos de la cuantización: versión 2 del cuantizador, tensor de salida cuantizado, tipo de conversión "hf" y uso de matriz de importancia (imatrix) ponderada. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el tag "conversational" en los metadatos indica que el modelo está ajustado para diálogo multi-turno.
- Generación de código: el nombre "PrismCode" sugiere especialización en tareas de programación, aunque no se dispone de detalles sobre lenguajes soportados ni evaluación.
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistencia en programación en local: el modelo puede desplegarse con llama.cpp u Ollama en formato GGUF para autocompletar código y responder preguntas técnicas sin conexión a servicios en la nube, gracias a la disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K.
- Prototipado de chatbots conversacionales: el tag "conversational" y la arquitectura MoE permiten gestionar diálogos multi-turno con un coste de inferencia reducido (3B activos) en comparación con modelos densos de 35B.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 24 GB de VRAM (RTX 3090/4090), facilitando entornos de desarrollo sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que permite a investigadores medir el impacto de la compresión en la calidad de generación de código y conversación.
- Generación de código en pipelines de CI/CD: si el modelo base soporta instrucciones, podría integrarse en herramientas de revisión automática de código, aunque esta capacidad no está confirmada.
- Investigación sobre modelos MoE eficientes: la relación 35B totales / 3B activos lo convierte en un sujeto de estudio para analizar el equilibrio entre capacidad y latencia en arquitecturas dispersas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Para Q4_K_M, se estima un tamaño de archivo en torno a 20-22 GB (proporcional a los 35.5B parámetros a ~4.5 bits por peso); para Q2_K, en torno a 12-14 GB; para Q6_K, en torno a 28-30 GB. Estas cifras son estimaciones basadas en el número de parámetros y el tipo de cuantización, no datos confirmados.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M o inferiores; A100 40 GB o H100 para cuantizaciones Q5/Q6 y contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2 (este) | 35.5B | ~3B | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B | 30.5B | 3.3B | 32K (extensible) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46.7B | 12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite | 15.7B | 2.4B | 128K | DeepSeek License | safetensors, GGUF |

La comparativa se ofrece a título orientativo: no se dispone de datos de rendimiento del modelo PrismCode que permitan una comparación cuantitativa con las alternativas. Los modelos citados son referencias habituales en la categoría de MoE eficientes para código y conversación.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor del modelo base (flintglass) antes de un despliegue en producción.
- Idiomas no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos de evaluación que permitan cuantificarlo.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones con documentos largos.
- Cuantizaciones agresivas (IQ1_S, IQ2_XXS): pueden degradar significativamente la calidad de generación de código; se recomienda Q4_K_M o superior para tareas de programación.
- Modelo base con escasa documentación: la ausencia de model card detallada en el repositorio original impide verificar capacidades de tool calling, agentes o alineación.
- Fecha de creación futura (2026-12-07): los metadatos indican una fecha posterior a la actual, lo que puede reflejar un error de registro o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
