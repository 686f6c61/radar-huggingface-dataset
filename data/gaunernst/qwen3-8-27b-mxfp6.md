# gaunernst/Qwen3.8-27B-MXFP6

## Resumen

Qwen3.8-27B-MXFP6 es una cuantización sin calibración del modelo Qwen/Qwen3.8-27B, publicada por el usuario gaunernst en Hugging Face. El modelo base es un modelo multimodal de tipo image-text-to-text de 27.000 millones de parámetros nominales (23.503.237.872 parámetros reales según los metadatos del Hub), y esta versión lo comprime a un checkpoint de 24,30 GiB para que quepa en una única GPU de 32 GB, como una RTX 5090, manteniendo el tower de visión y la decodificación especulativa MTP.

La relevancia de esta ficha radica en que combina un esquema de cuantización mixto poco habitual (MXFP6 para los MLP densos, MXFP8 para atención y proyecciones MTP, FP8 por canal en el LM Head y BF16 sin cuantizar para embeddings, visión y normas) con el formato `compressed-tensors`, lo que permite desplegar un modelo multimodal de 27B en hardware de consumo de gama alta. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención completa y GDN (atención lineal), más proyecciones MTP para decodificación especulativa |
| Parametros totales | 23.503.237.872 (según metadatos del Hub); 27B nominales en el nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP6 (pesos) / MXFP8 (activaciones) en MLP densos; MXFP8 en atención (full + GDN) y proyecciones MTP; FP8 por canal con activación FP8 dinámica por token en LM Head; BF16 sin cuantizar en embeddings de entrada, vision tower, tensores pequeños de GDN, normas y proyección de entrada MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato `compressed-tensors`, 8 bits |
| Tamano del checkpoint | 24,30 GiB (repo de 52,2 GB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal con atención completa combinada con GDN (atención lineal) y proyecciones MTP (multi-token prediction) para decodificación especulativa. Esta versión no ha sido entrenada, sino cuantizada de forma pura desde el checkpoint BF16 del modelo base mediante el script `quantize.py`, que reconstruye exactamente el mismo checkpoint.

La cuantización es "calibration-free", es decir, no requiere un conjunto de calibración para determinar escalas. El esquema aplica MXFP6 a los pesos de los MLP densos con activaciones MXFP8, MXFP8 a atención (tanto completa como GDN) y proyecciones MTP, FP8 por canal al LM Head con activación FP8 dinámica por token, y deja en BF16 los tensores sensibles: embeddings de entrada, vision tower, tensores pequeños de GDN, normas y proyección de entrada MTP. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con vision tower sin cuantizar en BF16.
- Decodificación especulativa mediante proyecciones MTP, que acelera la generación.
- Atención lineal (GDN) combinada con atención completa, lo que reduce el coste de contexto largo.
- Razonamiento, código y matemáticas: no confirmado explícitamente en la información disponible, aunque son capacidades esperables del modelo base Qwen3.8-27B.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en escritorio con GPU de consumo: el checkpoint de 24,30 GiB cabe en una RTX 5090 de 32 GB, permitiendo ejecutar localmente un modelo de 27B con visión y decodificación especulativa MTP sin depender de la nube.
- Análisis de documentos e imágenes en local: el vision tower en BF16 y la ventana de contexto del modelo base permiten procesar capturas, diagramas o documentos escaneados junto con texto, útil en entornos con requisitos de privacidad.
- Prototipado de agentes multimodales: la combinación de atención GDN y MTP reduce la latencia en conversaciones largas, adecuada para iterar sobre flujos de razonamiento multi-paso antes de pasar a producción.
- Evaluación de cuantizaciones MXFP6/MXFP8: el script `quantize.py` permite reconstruir el checkpoint desde BF16, lo que facilita reproducir experimentos de cuantización y medir la degradación frente al modelo base.
- Servicio de inferencia en una sola GPU: al caber en 32 GB, se puede desplegar como endpoint dedicado con vLLM o TGI (si el backend soporta `compressed-tensors` y MXFP) para cargas moderadas de tráfico.
- Investigación en decodificación especulativa: las proyecciones MTP cuantizadas a MXFP8 permiten estudiar el impacto de la cuantización en el rendimiento de la decodificación especulativa en modelos multimodales.
- Generación de descripciones de imágenes y etiquetado automático: el pipeline image-text-to-text permite generar captions y metadatos para conjuntos de datos de imágenes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 24,30 GiB en disco; con overhead de runtime y caché KV se recomienda al menos 32 GB de VRAM para el modelo completo con visión y MTP.
- GPU recomendadas: RTX 5090 (32 GB), A100 40 GB, H100 80 GB, A6000 48 GB.
- Cabe en consumer GPU: sí, en RTX 5090 de 32 GB, que es el objetivo declarado del autor. No cabe en GPUs de 24 GB (RTX 4090, RTX 3090) sin cuantización adicional.
- Opciones de despliegue: el formato `compressed-tensors` es compatible con vLLM y TGI; llama.cpp y Ollama no soportan MXFP6/MXFP8 de forma estándar, por lo que se requeriría conversión a GGUF. No disponible confirmación de soporte en cada backend.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa MTP debería mejorar el throughput respecto a la decodificación autoregresiva estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-MXFP6 (este) | 23,5B reales (27B nominales) | No disponible | Apache 2.0 | Hugging Face, 73 descargas | Cuantización MXFP6/MXFP8 sin calibración, multimodal, cabe en 32 GB |
| Qwen/Qwen3.8-27B (base) | 27B nominales | No disponible | Apache 2.0 | Hugging Face | Modelo BF16 original; requiere más VRAM (no cabe en 32 GB con visión y MTP) |
| Alternativas de 27B cuantizadas a 8 bits | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La cuantización MXFP6/MXFP8 introduce degradación numérica frente al modelo base BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El esquema es "calibration-free", lo que simplifica la reproducción pero puede no ser óptimo en precisión frente a métodos con calibración.
- El soporte de MXFP6/MXFP8 en backends de inferencia es limitado; es posible que se necesite vLLM o TGI con versiones recientes y soporte de `compressed-tensors`, y que llama.cpp u Ollama no funcionen directamente.
- El checkpoint de 24,30 GiB deja poco margen en GPUs de 32 GB una vez se añaden caché KV, activaciones y el overhead del runtime, especialmente con contextos largos o imágenes de alta resolución.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni restricciones específicas más allá de la licencia Apache 2.0.
- El modelo tiene muy pocas descargas (73) y cero likes, por lo que carece de validación comunitaria extensa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por si añade restricciones adicionales.
- El modelo está etiquetado como `base_model:quantized`; no es un modelo afinado, por lo que su comportamiento en tareas específicas dependerá del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/gaunernst/Qwen3.8-27B-MXFP6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Script de cuantización: `quantize.py` incluido en el repositorio del modelo (https://huggingface.co/gaunernst/Qwen3.8-27B-MXFP6)
