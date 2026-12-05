# mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF

## Resumen

Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF es una redistribución en formato GGUF de los pesos BF16 del modelo Moonlight-16B-OBLITERATED-Full-BF16-v1, publicado por el usuario OBLITERATUS y reconvertido por mradermacher. Se trata de una variante afinada (fine-tune) del modelo base Moonlight-16B, un transformer de aproximadamente 15.960 millones de parámetros según los datos de safetensors. El repositorio contiene únicamente cuantizaciones estáticas generadas con llama.cpp, con el objetivo de facilitar la inferencia local en hardware de consumo.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo original es un fine-tune comunitario del que no se documentan datos de entrenamiento, licencia ni idiomas soportados en la información disponible. El repositorio acumula cero descargas y cero likes en el momento de la consulta, y la model card se limita a indicar que se trata de cuantizaciones estáticas del modelo de OBLITERATUS, sin aportar detalles técnicos adicionales.

El interés práctico reside en que permite ejecutar un modelo de ~16B parámetros en formato GGUF con distintas cuantizaciones (desde Q2_K hasta Q8_0, además de F16), lo que lo hace desplegable en GPUs de consumo y en CPU mediante llama.cpp u Ollama. No obstante, al carecer de documentación sobre el proceso de entrenamiento y de benchmarks publicados, cualquier evaluación de calidad debe realizarse empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 15.960.110.208 (~16B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (origen BF16 en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Moonlight-16B más allá de su tamaño (~16B parámetros) y de que se distribuye como transformer conversacional. No se especifica si emplea atención estándar o variantes como GQA, ni la longitud de contexto nativa. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El único dato técnico verificable es el proceso de conversión: el repositorio contiene cuantizaciones estáticas generadas con llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf) a partir de los pesos BF16 del modelo de OBLITERATUS. No hay información sobre el fine-tune "OBLITERATED" que da nombre al modelo, por lo que se desconoce qué modificaciones introduce respecto al Moonlight-16B original.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere uso en diálogo multi-turno, aunque no se documentan capacidades específicas.
- Razonamiento y código: no disponible en la información proporcionada.
- Matemáticas: no disponible.
- Visión: no disponible (no se menciona componente multimodal).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones Q4_K_M o Q5_K_M, un modelo de ~16B puede ejecutarse en GPUs con 12-16 GB de VRAM, lo que permite desplegarlo en estaciones de trabajo sin hardware de datacenter.
- Prototipado de chatbots conversacionales: la etiqueta "conversational" y el formato GGUF permiten montar rápidamente un endpoint de chat con llama.cpp server u Ollama para pruebas internas.
- Evaluación comparativa de fine-tunes comunitarios: sirve como sujeto de prueba para medir empíricamente la calidad del fine-tune OBLITERATED frente al Moonlight-16B base, dado que no hay benchmarks publicados.
- Despliegue en CPU: las cuantizaciones Q2_K y Q3_K permiten ejecución en CPU con RAM suficiente (aproximadamente 8-12 GB para Q2_K), útil para entornos sin GPU.
- Experimentación con cuantización: el repositorio ofrece un espectro amplio de cuantizaciones (desde IQ4_XS hasta F16), lo que facilita estudiar el impacto de la precisión en la calidad de salida.
- Integración en pipelines de generación de texto offline: mediante llama.cpp o bindings de Python, se puede incorporar en scripts de procesamiento por lotes para tareas de generación conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de ~16B parámetros):
  - F16: ~32 GB
  - Q8_0: ~17 GB
  - Q6_K: ~13 GB
  - Q5_K_M: ~11 GB
  - Q4_K_M: ~10 GB
  - Q3_K_M: ~8 GB
  - Q2_K: ~6 GB
  - IQ4_XS: ~8,5 GB
- GPU recomendadas: A100 40 GB o H100 para F16; RTX 4090 (24 GB) para Q8_0 y Q6_K; RTX 4080/4070 Ti (16 GB) para Q5_K_M y Q4_K_M; RTX 3060 12 GB para Q4_K_S y Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en GPUs de 12 GB o más; las cuantizaciones Q2_K y Q3_K pueden ejecutarse en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y cualquier runtime compatible con GGUF (vLLM no soporta GGUF de forma nativa estable).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-OBLITERATED (este) | ~16B | no disponible | no disponible | GGUF | Fine-tune comunitario sin documentación |
| Moonlight-16B (base, referencia) | ~16B | no disponible | no disponible | safetensors/BF16 | Modelo original del que deriva |
| Mistral-Nemo-12B | 12B | 128k | Apache 2.0 | safetensors, GGUF | Alternativa documentada y con benchmarks |
| Qwen2.5-14B | 14B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa con licencia clara y amplia documentación |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio original de OBLITERATUS antes de cualquier despliegue en producción.
- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad del fine-tune ni sobre su comportamiento en tareas estándar.
- Documentación mínima: se desconoce el proceso de entrenamiento, los datos usados y las modificaciones introducidas por el fine-tune "OBLITERATED".
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en este caso por falta de evaluaciones.
- Sesgos conocidos: no documentados; al no conocerse el dataset de entrenamiento, no se pueden identificar sesgos específicos.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Contexto: no disponible, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la posibilidad de encontrar reportes de la comunidad sobre su comportamiento.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de salida en modelos de este tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-OBLITERATED-Full-BF16-v1-GGUF
- Modelo original (referencia de la model card): https://huggingface.co/OBLITERATUS/Moonlight-16B-OBLITERATED-Full-BF16-v1
