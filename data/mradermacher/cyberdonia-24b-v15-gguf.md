# mradermacher/Cyberdonia-24B-v15-GGUF

## Resumen

Cyberdonia-24B-v15-GGUF es la version cuantizada en formato GGUF del modelo Cyberdonia-24B-v15, publicada por el usuario mradermacher. El modelo base, alojado en el repositorio 24B-Suite/Cyberdonia-24B-v15, cuenta con 23.572.403.200 parametros segun los metadatos del Hub, lo que lo situa en la categoría de modelos de ~24B. Esta ficha describe la variante GGUF, pensada para ejecución local y despliegue en entornos con recursos limitados mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas en un rango amplio de precisiones (desde Q2_K hasta Q8_0 y F16), lo que permite adaptar el modelo a distintas restricciones de VRAM y RAM. El repositorio ocupa 63,7 GB en total, lo que refleja la suma de todas las variantes cuantizadas incluidas. La información pública disponible sobre el modelo base es muy limitada: no se especifican arquitectura, datos de entrenamiento, licencia ni idiomas en la información proporcionada.

El modelo está etiquetado como "conversational" y "endpoints_compatible", lo que sugiere un uso orientado a conversación y compatibilidad con endpoints de inferencia, si bien no se detallan capacidades adicionales. Al tratarse de una conversión GGUF de terceros, la ficha debe interpretarse con cautela ante la ausencia de documentación técnica del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Cyberdonia-24B-v15 en la documentación disponible. Los metadatos del Hub indican 23.572.403.200 parámetros totales y no mencionan parámetros activos, por lo que no hay evidencia de que se trate de una arquitectura Mixture of Experts; lo más probable es un transformer denso, aunque esto no está confirmado.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica procede de los comentarios de la conversión GGUF: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que la conversión se realizó a partir de pesos en formato Hugging Face (presumiblemente safetensors) mediante la herramienta de cuantización estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de inferencia, segun la etiqueta "endpoints_compatible".
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión o audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (modo pensamiento, visión, audio).

## Casos de uso

- Chat conversacional local: el modelo puede ejecutarse en un equipo con GPU de consumo mediante las cuantizaciones Q4_K_M o Q5_K_M, ofreciendo respuestas conversacionales sin depender de servicios en la nube.
- Prototipado de asistentes en estaciones de trabajo: con la variante Q8_0 o F16 en GPUs de 24-48 GB se puede evaluar la calidad del modelo base antes de decidir un despliegue en producción.
- Integración en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse a través de servidores compatibles con la API de OpenAI, lo que facilita su integración en aplicaciones existentes.
- Experimentación en investigación: los distintos niveles de cuantización (de Q2_K a F16) permiten estudiar el impacto de la precisión en la calidad de las respuestas de un modelo de ~24B.
- Despliegue en entornos con VRAM limitada: la variante IQ4_XS o Q3_K_M permite cargar el modelo en GPUs de 12-16 GB, aunque con pérdida de calidad esperable.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes para medir el equilibrio entre tamaño, velocidad y calidad en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de cada cuantización):
  - F16: ~47 GB (2 bytes por parámetro).
  - Q8_0: ~25 GB.
  - Q6_K: ~19-20 GB.
  - Q5_K_M: ~16-17 GB.
  - Q4_K_M: ~13-14 GB.
  - Q3_K_M: ~10-11 GB.
  - Q2_K: ~8-9 GB.
- GPU recomendadas: A100 80 GB o H100 para F16; RTX 4090 (24 GB) para Q8_0 en adelante; RTX 3090 (24 GB) para Q8_0 o Q6_K; GPUs de 16 GB (RTX 4060 Ti, RTX 4080) para Q5_K_M o Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q8_0, y en GPUs de 12-16 GB con cuantizaciones Q4_K_M o inferiores, siempre que el contexto utilizado no consuma demasiada memoria adicional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; la etiqueta "endpoints_compatible" apunta a compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre el rendimiento ni las características del modelo base que permita una comparación fiable con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyberdonia-24B-v15-GGUF | ~23,6B | no disponible | no disponible | Hugging Face (mradermacher) |
| Modelo comparable 1 | no disponible | no disponible | no disponible | no disponible |
| Modelo comparable 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible consultar el repositorio del modelo base (24B-Suite/Cyberdonia-24B-v15) antes de cualquier uso en producción.
- No hay documentación sobre sesgos, datos de entrenamiento ni evaluación de alucinación.
- No se conoce la longitud de contexto soportada, lo que limita la planificación de aplicaciones con ventanas extensas.
- No se conocen los idiomas soportados; el rendimiento en castellano es incierto.
- Al tratarse de una cuantización de terceros, la calidad puede diferir de la del modelo original, especialmente en Q2_K y Q3_K_S.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y ausencia de validación comunitaria.
- Las cuantizaciones muy bajas (Q2_K) pueden degradar notablemente el razonamiento y la coherencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v15
