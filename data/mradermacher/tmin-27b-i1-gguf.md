# mradermacher/TMin-27B-i1-GGUF

## Resumen

TMin-27B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo TMin-27B, publicada por el usuario mradermacher. El repositorio no contiene un modelo original, sino un conjunto de ficheros derivados generados mediante cuantización con imatrix (matriz de importancia) a partir del modelo base alojado en joykirat/TMin-27B. Está pensado para su uso con llama.cpp y herramientas compatibles con GGUF, como Ollama o LM Studio.

La información disponible sobre el repositorio es muy limitada: no se declara licencia, idiomas soportados ni pipeline, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que los metadatos están incompletos. El dato de parámetros reportado en safetensors (5.805.136) resulta inconsistente con la denominación "27B" del nombre, por lo que debe tratarse con cautela.

A pesar de la denominación, no hay información verificable sobre arquitectura, contexto, datos de entrenamiento ni rendimiento del modelo base. Esta ficha recoge únicamente lo que puede confirmarse a partir de los metadatos y la model card, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 5.805.136 (según safetensors; inconsistente con el nombre "27B") |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base TMin-27B. La model card del repositorio de cuantización no incluye detalles sobre el transformer subyacente, el número de capas, la dimensión de los embeddings ni el tipo de atención empleado.

Respecto al proceso de cuantización, la model card indica que se trata de cuantizaciones "weighted/imatrix", es decir, generadas usando una matriz de importancia calculada a partir de datos de calibración, técnica que mejora la calidad respecto a la cuantización uniforme, especialmente en bits bajos (Q2, IQ2, IQ3). El campo `quantize_version: 2` y `output_tensor_quantised: 1` confirman el uso del pipeline de cuantización de llama.cpp. No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas del modelo original.

## Capacidades

- No se dispone de información verificable sobre las capacidades del modelo base.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirman capacidades multilingües.
- No se confirman capacidades de visión, audio ni modo de razonamiento explícito.
- El único uso verificable es la inferencia de texto mediante llama.cpp y herramientas compatibles con GGUF.

## Casos de uso

- Inferencia local en CPU: los ficheros GGUF pueden cargarse con llama.cpp para ejecutar el modelo en equipos sin GPU, aprovechando las cuantizaciones de 2 a 4 bits para reducir requisitos de memoria.
- Despliegue en GPU de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar el modelo en tarjetas con VRAM limitada mediante llama.cpp u Ollama, siempre que el tamaño real del modelo lo permita.
- Prototipado rápido: usar Ollama o LM Studio para probar el modelo sin infraestructura dedicada, gracias a la disponibilidad de múltiples niveles de cuantización.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes distintas, útil para medir el impacto de la cuantización en la calidad de salida sobre el mismo modelo base.
- Integración en pipelines de generación de texto offline: al ser GGUF, puede embeberse en aplicaciones de escritorio o entornos air-gapped sin dependencias de servicios en la nube.
- Experimentación académica: permite estudiar el comportamiento de técnicas imatrix en bits bajos (IQ1, IQ2, IQ3) sobre un modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que el tamaño real de los pesos no está confirmado (el repo figura como 0.0 GB y el recuento de parámetros en safetensors es inconsistente con el nombre).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmable sin conocer el tamaño real de los pesos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables de la misma categoría para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El recuento de parámetros reportado (5.805.136) es incompatible con la denominación "27B"; podría tratarse de un error de metadatos o de un modelo distinto al que sugiere el nombre.
- El tamaño del repositorio aparece como 0.0 GB, lo que puede indicar que los ficheros GGUF no están efectivamente disponibles o que la información está incompleta.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- Las cuantizaciones de bits muy bajos (IQ1, IQ2) degradan notablemente la calidad de salida; deben validarse antes de usarse en producción.
- Al ser un repositorio derivado de terceros, la trazabilidad y el soporte dependen del autor original (joykirat/TMin-27B).
- No se recomienda su uso en producción sin verificar previamente la licencia, la integridad de los pesos y el comportamiento del modelo.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/TMin-27B-i1-GGUF
- Modelo base: https://huggingface.co/joykirat/TMin-27B
