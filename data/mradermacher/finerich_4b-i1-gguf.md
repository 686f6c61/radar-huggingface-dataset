# mradermacher/finerich_4B-i1-GGUF

## Resumen

`mradermacher/finerich_4B-i1-GGUF` es una recopilación de cuantizaciones en formato GGUF del modelo `inclusionAI/finerich_4B`, publicada por el usuario mradermacher (conocido por generar versiones cuantizadas de modelos open source para su uso con llama.cpp y derivados). El repositorio no contiene pesos originales en safetensors, sino únicamente ficheros GGUF derivados, generados con el método de cuantización con importance matrix (imatrix) que el autor aplica habitualmente.

El modelo base, `finerich_4B`, procede de inclusionAI y tiene del orden de 4.000 millones de parámetros según su nombre; los metadatos del Hub indican un total de 1.920.204 parámetros de pesos completos, dato que no coincide con la nomenclatura del modelo y que conviene tratar con cautela. La información pública disponible en el repositorio es muy limitada: no se especifican licencia, idiomas, pipeline ni detalles de arquitectura o entrenamiento.

Su relevancia práctica reside en que permite ejecutar el modelo base en hardware de consumo mediante cuantizaciones de 1 a 6 bits, con múltiples variantes (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K e IQ1 a IQ4) para ajustar el equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (según nombre del modelo); metadatos del Hub: 1.920.204 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `inclusionAI/finerich_4B` en la documentación proporcionada: no se indica si es un transformer denso, MoE o híbrido, ni el número de capas, dimensión de atención o tipo de tokenizador. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único verificable es el proceso de cuantización: el repositorio incluye cuantizaciones con importance matrix (imatrix) generadas por mradermacher a partir del modelo base, con `quantize_version: 2` y `convert_type: hf`, lo que indica una conversión desde el formato Hugging Face original a GGUF. La disponibilidad de variantes IQ (IQ1 a IQ4) sugiere el uso de cuantización de precisión mixta basada en imatrix para preservar mejor la calidad en bits bajos.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp y runtimes compatibles.
- No se documentan capacidades específicas de razonamiento, código, matemáticas o visión en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: las variantes Q4_K_M y Q5_K_M permiten ejecutar un modelo de 4B en GPUs con 4-8 GB de VRAM o en CPU con llama.cpp, útil para prototipado offline sin dependencia de API.
- Despliegue en dispositivos con memoria restringida: las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS reducen la huella por debajo de los 2 GB, adecuadas para entornos embebidos o portátiles antiguos donde prima el ahorro de memoria sobre la calidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece hasta 24 variantes del mismo modelo, lo que permite medir empíricamente la degradación de calidad entre bits en tareas concretas del usuario.
- Integración en pipelines con Ollama o llama.cpp server: los ficheros GGUF son directamente cargables por estos runtimes, facilitando servir el modelo como endpoint HTTP local para aplicaciones internas.
- Experimentación académica con modelos pequeños: investigadores que necesitan un modelo de ~4B para pruebas de prompting, fine-tuning ligero o estudios de cuantización pueden usar estas variantes sin infraestructura GPU dedicada.
- Uso como base para destilación o evaluación de técnicas de compresión: las variantes IQ con imatrix sirven como referencia para comparar métodos de cuantización de precisión mixta frente a cuantizaciones K-quant clásicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización y modelo base de ~4B): aproximadamente 1,5-2,5 GB para IQ1/IQ2, 2,5-3,5 GB para Q3/IQ3, 3,5-4,5 GB para Q4, 4,5-5,5 GB para Q5 y 5,5-7 GB para Q6, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para cuantizaciones Q4-Q6; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4 o inferiores; las variantes IQ1/IQ2 caben incluso en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| finerich_4B-i1-GGUF (este) | ~4B (según nombre) | no disponible | no disponible | GGUF | Cuantizaciones imatrix de inclusionAI/finerich_4B |
| inclusionAI/finerich_4B (base) | ~4B | no disponible | no disponible | safetensors | Modelo original del que derivan las cuantizaciones |
| Qwen2.5-3B-Instruct (referencia) | 3B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa conocida de tamaño similar con licencia permisiva |
| Llama-3.2-3B-Instruct (referencia) | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Alternativa de Meta con contexto amplio y cuantizaciones comunitarias |

La comparación con Qwen2.5-3B y Llama-3.2-3B es orientativa por tamaño; no hay datos de rendimiento del modelo finerich que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio; no se puede asumir uso comercial sin consultar la licencia del modelo base `inclusionAI/finerich_4B`.
- Los metadatos del Hub indican 1.920.204 parámetros de pesos, lo que contradice el nombre "4B"; conviene verificar el tamaño real antes de planificar recursos.
- El repositorio aparece con 0 descargas y 0 likes, sin pipeline ni idiomas declarados, lo que sugiere un modelo poco validado por la comunidad.
- Al ser cuantizaciones derivadas, heredan cualquier sesgo, riesgo de alucinación o limitación del modelo base, del que no hay documentación disponible.
- Las cuantizaciones IQ1 e IQ2 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- No hay información sobre longitud de contexto soportada, por lo que no se debe asumir una ventana amplia.
- El tamaño del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los ficheros no están completamente subidos o que la información está desactualizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/finerich_4B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_4B
- Perfil del autor: https://huggingface.co/mradermacher
