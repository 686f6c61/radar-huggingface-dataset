# mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF` es una recopilación de cuantizaciones GGUF generadas con el método imatrix (quantize_version 2, output_tensor_quantised 1) a partir del modelo base `MuXodious/gemma-4-E4B-it-SCA-heresy`. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source para su uso con llama.cpp y derivados. El modelo de origen es un ajuste (fine-tune) de la familia Gemma 4 E4B en su variante instruida (it), con un total de 7.463.013.674 parámetros según los metadatos del Hub.

La relevancia de esta publicación es eminentemente práctica: ofrece variantes cuantizadas en un rango muy amplio de precisiones, desde Q2_K e IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo. El repositorio ocupa 4,4 GB, coherente con un paquete multi-cuantización de un modelo de ~7,5B parámetros.

No obstante, la información disponible es escasa: no se publican en la ficha datos sobre licencia, idiomas, pipeline ni resultados de benchmarks, y la model card se limita a metadatos técnicos de la cuantización y a la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer; detalles no especificados en la información proporcionada) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 en variante E4B instruida. Los metadatos de la cuantización indican `convert_type: hf`, es decir, la conversión se realizó desde pesos en formato Hugging Face a GGUF, con `quantize_version: 2` y `output_tensor_quantised: 1`. Se emplearon cuantizaciones ponderadas con imatrix (matriz de importancia), una técnica que reduce el error de cuantización en capas sensibles asignando más bits a los pesos con mayor impacto en la salida.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste SCA-heresy aplicó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas del fine-tune.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Razonamiento y generación de código: capacidades esperables de la familia Gemma 4, aunque no verificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Despliegue local en equipos de desarrollo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse con llama.cpp u Ollama en portátiles con GPU de consumo, permitiendo prototipado de asistentes conversacionales sin depender de APIs externas.
- Inferencia en servidores con VRAM limitada: las variantes Q2_K e IQ2_M permiten cargar el modelo en GPUs de 8 GB o menos, útil para entornos de pruebas o CI donde el presupuesto de memoria es reducido.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 variantes de cuantización, lo que permite medir empíricamente el compromiso entre tamaño, latencia y calidad de salida para un mismo modelo base.
- Integración en pipelines de generación aumentada (RAG): el formato GGUF es compatible con servidores de inferencia locales (llama.cpp server, Ollama), facilitando su uso como componente generador en sistemas RAG con recuperación documental.
- Asistente conversacional de propósito general: el tag `conversational` y la variante `it` (instruida) indican que el modelo está orientado a diálogo multi-turno, adecuado para chatbots internos o asistentes de documentación.
- Experimentación en investigación sobre cuantización: el uso de imatrix y el amplio rango de precisiones (desde IQ1_S hasta Q6_K) lo convierten en un banco de pruebas para estudiar el impacto de la cuantización en modelos de ~7,5B parámetros.
- Despliegue en entornos air-gapped: al ser pesos GGUF autocontenidos, puede distribuirse en redes aisladas sin acceso a internet, escenario común en entornos industriales o sanitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,46B parámetros, aproximada según cuantización):
  - Q6_K: ~6,5-7 GB
  - Q5_K_M: ~5,5-6 GB
  - Q4_K_M: ~4,5-5 GB
  - Q3_K_M: ~3,5-4 GB
  - Q2_K: ~2,5-3 GB
  - IQ1_S: ~1,5-2 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K con contexto amplio; RTX 3080/4070 (10-12 GB) para Q4_K_M y Q5_K_M; GPUs de 8 GB para Q3_K_M o inferiores; A100/H100 solo si se requiere contexto muy largo o batch grande.
- Cabe en GPU de consumo: sí, en todas las variantes hasta Q6_K en GPUs de 8 GB o más (Q4_K_M y superiores requieren 8-12 GB para contexto moderado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con endpoints GGUF; vLLM y TGI no soportan GGUF de forma nativa (requieren conversión a safetensors).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-SCA-heresy-i1-GGUF (este) | 7,46B | no disponible | no disponible | GGUF (24 cuantizaciones) | Hugging Face |
| Modelo base MuXodious/gemma-4-E4B-it-SCA-heresy | no disponible | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Gemma 4 E4B-it oficial | ~7-8B (familia E4B) | no disponible | no disponible | safetensors / GGUF | Hugging Face / Google |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada benchmarks ni especificaciones detalladas de los modelos alternativos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base (`MuXodious/gemma-4-E4B-it-SCA-heresy`) y de la familia Gemma 4 antes de usarlo en producción.
- Idiomas no disponibles: no se especifica qué idiomas soporta el modelo; el rendimiento en castellano no está verificado.
- Riesgo de alucinación: inherente a los modelos de lenguaje de ~7,5B parámetros; no hay datos de evaluación que permitan cuantificarlo.
- El fine-tune "SCA-heresy" no documenta su proceso de entrenamiento ni sus datos, lo que impide evaluar sesgos introducidos.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS, Q2_K_S) degradan notablemente la calidad de salida; no se recomiendan para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se publican resultados de benchmarks ni evaluaciones de seguridad.
- La fecha de creación (2026-12-16) y la escasa documentación sugieren un artefacto experimental sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/gemma-4-E4B-it-SCA-heresy
