# mradermacher/IteraCoder-2B-Adaptive-i1-GGUF

## Resumen

IteraCoder-2B-Adaptive-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base IteraCoder-2B-Adaptive, publicado por IteraCompute. El repositorio no contiene pesos originales en safetensors ni una model card propia con información técnica: es un artefacto de conversión pensado para ejecutar el modelo base en entornos con recursos limitados mediante llama.cpp y derivados. El nombre sugiere un modelo orientado a generación de código con aproximadamente 2.000 millones de parámetros y algún mecanismo "adaptativo", pero estos extremos no se confirman en la información disponible.

La relevancia de este repositorio es práctica: ofrece el modelo en múltiples niveles de cuantización (desde IQ1_S hasta Q6_K) con quants ponderados por imatrix, lo que permite desplegarlo en CPU, GPUs de consumo y dispositivos con poca VRAM. No obstante, la ausencia de datos verificables sobre arquitectura, licencia, idiomas o rendimiento limita seriamente cualquier evaluación rigurosa.

El dato de parámetros reportado en los metadatos (812.958) es inconsistente con el nombre del modelo (2B) y probablemente refleja un recuento parcial o erróneo durante la conversión, por lo que no debe tomarse como cifra fiable. Cualquier uso en producción debería ir precedido de una validación directa del modelo base original en el repositorio de IteraCompute.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer decoder-only orientado a código; sin confirmar) |
| Parametros totales | no disponible de forma fiable (metadatos: 812.958; nombre del modelo: 2B; discrepancia sin resolver) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas por imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base IteraCoder-2B-Adaptive. El nombre apunta a un transformer decoder-only de aproximadamente 2.000 millones de parámetros especializado en código, pero no hay confirmación en la información proporcionada. Tampoco se detallan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo único verificable es el proceso de cuantización: el repositorio aplica cuantización GGUF con matrices de importancia (imatrix) ponderadas, lo que típicamente mejora la calidad de los quants de baja precisión (IQ1, IQ2, IQ3) frente a la cuantización estándar. La metadata interna indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, señal de que la conversión partió de pesos en formato Hugging Face.

## Capacidades

- Generación de texto y código: el nombre del modelo sugiere especialización en programación, aunque no se confirma en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local: al estar en formato GGUF, es compatible con llama.cpp, Ollama y otros runners que aceptan este formato.

## Casos de uso

- Inferencia en CPU: los quants de baja precisión (IQ1_S, IQ2_XXS, Q2_K) permiten ejecutar el modelo en equipos sin GPU, útil para prototipado y pruebas offline.
- Despliegue en GPUs de consumo: los quants Q4_K_M e IQ4_XS caben previsiblemente en GPUs con 4-8 GB de VRAM, adecuados para asistentes de código locales.
- Autocompletado de código en IDE: un modelo de ~2B en Q4_K_M es viable para sugerencias en tiempo real en un portátil, siempre que se valide su calidad real.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir el impacto de la precisión en la calidad de salida sobre una misma tarea.
- Experimentación académica con modelos pequeños de código: útil para estudiar el equilibrio entre tamaño, cuantización y rendimiento en tareas de generación de código.
- Integración en pipelines de CI/CD para revisión de código: solo si el modelo base demuestra calidad suficiente; actualmente no hay datos que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable al no confirmarse el tamaño real del modelo. Para un modelo de ~2B, las estimaciones orientativas serían: Q4_K_M en torno a 1,5-2 GB, Q6_K en torno a 2,5-3 GB, e IQ2_M en torno a 1 GB; estas cifras son aproximadas y no proceden de la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí para un modelo de 2B en quants Q4 o inferiores (GTX 1650 4 GB, RTX 3060 12 GB, RTX 4090), pero sin confirmación.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para todos los modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento del modelo base ni de alternativas comparables verificadas en la información proporcionada. Como referencia categórica (sin datos de rendimiento contrastados), podrían considerarse modelos de código de ~2B como Qwen2.5-Coder-1.5B o DeepSeek-Coder-1.3B, pero no se puede establecer una comparación rigurosa sin benchmarks.

## Limitaciones y advertencias

- Ausencia total de model card propia: el repositorio no documenta arquitectura, entrenamiento, licencia ni idiomas.
- Licencia no disponible: no se puede garantizar el uso comercial; es imprescindible consultar la licencia del modelo base en IteraCompute/IteraCoder-2B-Adaptive.
- Discrepancia en el recuento de parámetros: los metadatos (812.958) contradicen el nombre (2B), lo que sugiere un posible error de conversión o cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni evaluación, no se puede acotar.
- Sesgos: no documentados.
- Los quants de muy baja precisión (IQ1_S, IQ2_XXS) degradan notablemente la calidad; no se recomiendan para producción.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- Fecha de creación futura en los metadatos (2026-12-10): posible anomalía del registro, a verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-2B-Adaptive-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
