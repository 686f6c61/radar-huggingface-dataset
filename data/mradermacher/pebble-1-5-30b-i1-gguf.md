# mradermacher/Pebble-1.5-30B-i1-GGUF

## Resumen

Pebble-1.5-30B-i1-GGUF es una cuantización en formato GGUF del modelo Pebble-1.5-30B, realizada por el usuario mradermacher. Se trata de una conversión a formatos cuantizados de distintos niveles (desde Q2_K hasta Q6_K, además de variantes IQ) generada a partir del modelo original publicado por asashepard. El propósito de este repositorio es ofrecer versiones comprimidas del modelo para su ejecución en hardware con recursos limitados mediante herramientas compatibles con GGUF, como llama.cpp u Ollama.

El modelo base tiene 30.000 millones de parámetros según su denominación, y el repositorio ocupa 10,7 GB, lo que corresponde a la suma de todos los archivos cuantizados disponibles. La información pública del repositorio es muy escasa: no se detallan la arquitectura, los datos de entrenamiento, los idiomas soportados ni la licencia. La model card únicamente indica que se trata de cuantizaciones ponderadas con imatrix del modelo original de asashepard.

La relevancia de este repositorio radica en que permite desplegar un modelo de 30B en equipos con VRAM moderada eligiendo el nivel de cuantización adecuado, aunque la ausencia de documentación sobre el modelo base limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (según denominación del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Pebble-1.5-30B en la documentación disponible. Se desconoce si emplea un transformer estándar, una arquitectura MoE o híbrida, así como el número de capas, dimensiones de atención o mecanismos de atención utilizados.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) o innovaciones técnicas. La única información técnica disponible en la model card corresponde al proceso de cuantización: se han generado cuantizaciones ponderadas con imatrix (indicado por el sufijo i1 en el nombre del repositorio), lo que mejora la calidad de los formatos de baja precisión respecto a cuantizaciones sin ponderación. Los metadatos de la model card indican `convert_type: hf`, lo que sugiere que la conversión se realizó desde pesos en formato Hugging Face.

## Capacidades

- Generación de texto: capacidad presumible por tratarse de un modelo de lenguaje, aunque no documentada.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Ejecución local en equipos de consumo: las cuantizaciones Q4_K_M o Q4_K_S permiten ejecutar un modelo de 30B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos originales en precisión completa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte niveles de cuantización, lo que permite medir el impacto de la compresión en la calidad de las respuestas para un mismo modelo base.
- Despliegue en entornos con memoria restringida: las variantes IQ2 e IQ3 reducen el tamaño a unos pocos GB, útiles para prototipos en máquinas con poca VRAM o CPU.
- Integración en pipelines de inferencia con llama.cpp: el formato GGUF es compatible con servidores de inferencia locales que exponen API compatible con OpenAI.
- Experimentación en investigación: útil para estudiar el comportamiento de cuantizaciones ponderadas con imatrix en modelos de 30B.
- Pruebas de latencia y throughput: permite caracterizar el rendimiento de distintas cuantizaciones en hardware concreto antes de decidir un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño nominal de 30B y cuantización; no verificada):
  - Q2_K / IQ2: aproximadamente 10-12 GB.
  - Q3_K: aproximadamente 13-15 GB.
  - Q4_K_M: aproximadamente 17-19 GB.
  - Q5_K_M: aproximadamente 20-22 GB.
  - Q6_K: aproximadamente 24-26 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para Q3_K o Q2_K.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB con Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base Pebble-1.5-30B ni sobre sus métricas que permita una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación del modelo base: se desconocen arquitectura, datos de entrenamiento, licencia e idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio original (asashepard/Pebble-1.5-30B) antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado por falta de benchmarks.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para usos exigentes.
- El tamaño de parámetros indicado en el nombre no está verificado y no debe usarse para inferir requisitos de VRAM con precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pebble-1.5-30B-i1-GGUF
- Modelo base: https://huggingface.co/asashepard/Pebble-1.5-30B
