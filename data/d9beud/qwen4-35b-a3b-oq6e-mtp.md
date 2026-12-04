# d9beuD/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantización MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de un transformer de tipo Mixture of Experts (MoE) con arquitectura `qwen4_moe`, orientado a tareas image-text-to-text, que conserva tanto el codificador de visión como la cabeza de predicción multi-token (MTP) del modelo original. El resultado es un checkpoint de aproximadamente 49 GB en pesos cuantizados que mantiene la funcionalidad completa del modelo base, incluida la decodificación especulativa mediante MTP.

La cuantización se ha realizado con oQe (oMLX v0.8.5), una técnica de cuantización de precisión mixta ponderada por matriz de importancia (imatrix). El nivel oQ aplicado es 6, con un tamaño efectivo de aproximadamente 6,86 bits por peso: el 94,9% de los parámetros se cuantizan a 6 bits y el 5,1% restante se mantiene a 8 bits para preservar los módulos más sensibles. Los pesos no cuantizados, escalas y sesgos se almacenan en bfloat16.

El modelo es relevante porque permite ejecutar un MoE multimodal de gran tamaño en hardware Apple Silicon con memoria unificada, algo que las herramientas estándar de MLX (mlx-lm, mlx-vlm) todavía no soportan para esta arquitectura. Requiere oMLX v0.8.5 o superior y el tokenizador oficial de Qwen4 con `trust_remote_code=True`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (`qwen4_moe`) con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 6 (precisión mixta: 94,9% a 6 bits, 5,1% a 8 bits); tamaño efectivo ~6,86 bits por peso; group size 64 por defecto, con módulos a 32 y 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con arquitectura `qwen4_moe`, que combina capas de atención con capas de expertos enrutados. El checkpoint cuantizado conserva el codificador de visión (entrada de imagen), una tabla de embeddings de n-gramas y una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificación especulativa. El tokenizador es el oficial de Qwen4, con codificación de chat propia implementada en Python (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`).

La cuantización oQe se realizó con una matriz de importancia calculada sobre el checkpoint bf16, transmitiendo una capa decodificadora a la vez desde los safetensors de origen, sin modelo proxy. El conjunto de calibración fue `oqe_code_multilingual`, con 1.024 muestras de 512 tokens (ajuste adaptativo de 128 a 1.024 muestras en 8 rondas). Se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibración usan cuantización oQ estándar. El mapa de sensibilidad por capas se midió igualmente sobre el checkpoint bf16 original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imágenes mediante el codificador de visión incluido en el checkpoint.
- Decodificación especulativa mediante la cabeza MTP conservada, que acelera la inferencia.
- Capacidades multilingües: el conjunto de calibración es multilingüe y orientado a código, aunque no se detallan los idiomas soportados.
- Razonamiento multi-paso y agentes: presumiblemente soportado por el modelo base, aunque no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: despliegue de un MoE multimodal de ~57B parámetros en Macs con 64 GB o más de memoria unificada, usando oMLX v0.8.5 o superior, para experimentación sin GPU dedicada.
- Análisis de documentos con imágenes: el codificador de visión permite extraer información de capturas, diagramas o formularios combinados con instrucciones de texto en un mismo prompt.
- Asistencia de código en local: el conjunto de calibración orientado a código (`oqe_code_multilingual`) sugiere buen comportamiento en tareas de programación, adecuado para autocompletado y revisión en entornos de desarrollo sin conexión.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificación especulativa, reduciendo la latencia en bucles de razonamiento multi-paso donde se generan secuencias largas.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización imatrix de precisión mixta (6/8 bits) sobre un MoE multimodal, comparándolo con la variante estándar oQ6.
- Evaluación de pipelines image-text-to-text: útil para probar flujos de descripción de imágenes, respuesta visual a preguntas (VQA) o generación de texto condicionada por imagen en un entorno MLX.
- Despliegue de demostraciones privadas: al ser Apache 2.0, permite integrar el modelo en aplicaciones internas o comerciales sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~49 GB solo para los pesos; se recomienda un Mac con más de 49 GB de memoria unificada (por ejemplo, 64 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (series M con 64 GB o más). No se documenta soporte para GPU NVIDIA en esta información.
- ¿Cabe en GPU consumer? No en GPUs de consumo con 24 GB o menos. Requiere memoria unificada de Apple Silicon de gama alta.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con soporte de texto, imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura todavía. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | ~56,8B totales | no disponible | oQ6e MLX (~6,86 bits/peso) | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ6-mtp | ~56,8B totales | no disponible | oQ6 MLX estándar | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no soportan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial de Qwen4, lo que implica ejecutar código Python del repositorio.
- El tokenizador-compat (plantillas Jinja y tokenizador rápido en `tokenizer-compat/`) es solo para compatibilidad hacia atrás y puede no reproducir exactamente el comportamiento del codificador Python.
- Huella de memoria elevada: ~49 GB de pesos exigen hardware con memoria unificada superior a esa cifra; no cabe en GPUs de consumo convencionales.
- La cuantización introduce pérdida de precisión: el 94,9% de los parámetros a 6 bits y el 5,1% a 8 bits; los 12 expertos sin calibración usan cuantización estándar, lo que puede afectar a dominios poco representados en el conjunto de calibración.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no especificados; el conjunto de calibración es multilingüe orientado a código, pero no se garantiza cobertura de todos los idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (oMLX, tokenizador Qwen4).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ6 estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp
- Repositorio oMLX / oQe: https://github.com/jundot/omlx
- Informe de imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentación del tokenizador: `README-tokenizer.md` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)
