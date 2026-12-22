# Kiriti-Ray/stateqat-minihybrid-int4

## Resumen

`Kiriti-Ray/stateqat-minihybrid-int4` es un modelo híbrido de lenguaje con estado recurrente, adaptado mediante la técnica StateQAT (Quantization-Aware Gate Adaptation for Low-Bit Recurrent States) desarrollada por Kiriti-Ray. Se trata de un modelo experimental de arquitectura Gated DeltaNet (atención lineal con estado recurrente) cuantizado en 4 bits con granularidad `per_row` y tamaño de grupo 32, orientado a evaluar cómo afecta la cuantización de baja precisión al estado recurrente de este tipo de arquitecturas.

El modelo tiene 4 capas, todas ellas Gated DeltaNet (0 capas de atención completa GQA), lo que lo convierte en un caso puro de atención lineal híbrida sin componentes de atención cuadrática estándar. Su relevancia radica en que aborda un problema específico de los modelos con estado recurrente: la degradación del estado al cuantizarlo a 4 bits, algo crítico para despliegues en memoria reducida. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB según los metadatos de Hugging Face.

Se trata de un modelo de investigación con muy baja adopción (23 descargas, 0 likes) y sin información pública sobre parámetros totales, contexto o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet híbrida (atención lineal con estado recurrente), 4 capas (4 Gated DeltaNet + 0 Full GQA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (`int`), granularidad `per_row` con group size 32, redondeo `nearest`, schedule `every_step` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido basado en Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que sustituye la atención cuadrática por una recurrencia con compuertas. El modelo consta de 4 capas, todas ellas Gated DeltaNet, sin capas de atención completa GQA, lo que lo sitúa en el extremo puramente lineal del espectro híbrido. La cuantización se aplica con StateQAT, una técnica de adaptación de compuertas consciente de la cuantización diseñada específicamente para estados recurrentes de baja precisión: en lugar de cuantizar únicamente los pesos, adapta las compuertas del estado recurrente para compensar el error introducido por la cuantización a 4 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización utiliza un schedule `every_step` con redondeo `nearest` y granularidad `per_row` (grupo de 32), lo que sugiere un proceso de cuantización aplicado durante cada paso de entrenamiento o adaptación.

## Capacidades

- Generación de texto y modelado de lenguaje autoregresivo (capacidad implícita en la arquitectura, aunque no se documentan resultados de generación abierta).
- Recuperación de información en contexto largo mediante estado recurrente: la evaluación MQAR (Multi-Query Associative Recall) reporta una precisión de recuperación de 0.9836.
- Sobrescritura de claves en streaming: precisión de 0.975 en escenarios de streaming key overwrites, relevante para tareas donde el estado debe actualizarse con nueva información.
- Atención lineal con estado recurrente, adecuada para secuencias largas con coste computacional lineal.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en cuantización de estados recurrentes: el modelo sirve como banco de pruebas para medir el impacto de la cuantización 4-bit en arquitecturas Gated DeltaNet, comparando la precisión de recuperación (0.9836) y sobrescritura (0.975) frente a una versión FP32.
- Evaluación de MQAR (Multi-Query Associative Recall): permite reproducir experimentos de recuperación asociativa en contexto largo con un modelo de 4 capas puro Gated DeltaNet, útil para validar técnicas de compresión de estado.
- Streaming key overwrites: escenarios donde el modelo debe sobrescribir claves en un estado recurrente en tiempo real, como memorias de trabajo en agentes o sistemas de caché semántica.
- Prototipado de modelos híbridos lineales: al tener 0 capas de atención completa GQA, es útil para aislar el comportamiento de la atención lineal pura antes de introducir capas GQA en arquitecturas mayores.
- Despliegue en entornos con memoria muy reducida: la cuantización 4-bit per_row con group size 32 reduce la huella de pesos, adecuada para experimentos en GPUs de gama media o incluso CPU.
- Validación de la librería `stateqat`: el modelo incluye instrucciones de carga con `HybridModelConfig` y `HybridLanguageModel`, sirviendo como ejemplo funcional de la API de la librería.
- Decodificación con estado empaquetado en CUDA: mediante `pip install "stateqat[triton]"` se habilita decodificación con kernels Triton para estado empaquetado, útil para medir throughput en inferencia de baja precisión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Retrieval Accuracy (MQAR) | 0.9836 |
| Overwrite Accuracy (Streaming Key Overwrites) | 0.975 |
| Excess NLL vs FP32 (nats) | -0.0005 |
| Final State Rel-MSE Drift | 0.105135 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores corresponden a evaluaciones específicas de la técnica StateQAT sobre tareas de recuperación y sobrescritura de estado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el número de parámetros totales; con 4 capas y cuantización 4-bit, la huella sería reducida, pero no se puede cuantificar sin el dato de parámetros).
- GPU recomendadas: no disponible. La model card menciona soporte de decodificación con estado empaquetado en CUDA mediante Triton (`pip install "stateqat[triton]"`), lo que implica compatibilidad con GPUs NVIDIA, pero no se especifican modelos concretos.
- Cabe en consumer GPU: previsiblemente sí por el reducido número de capas y la cuantización 4-bit, aunque no se confirma en la información disponible.
- Opciones de despliegue: la librería `stateqat` con `HybridModelConfig` y `HybridLanguageModel`; decodificación Triton para CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La arquitectura Gated DeltaNet pura de 4 capas sin capas GQA es un caso de investigación poco común, y no se han publicado comparativas frente a otros modelos híbridos o de atención lineal en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stateqat-minihybrid-int4 | no disponible | no disponible | MQAR 0.9836; overwrite 0.975 | Apache 2.0 | Hugging Face (23 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación con adopción mínima (23 descargas, 0 likes) y sin validación comunitaria; no apto para producción sin evaluación propia.
- No se documentan parámetros totales, longitud de contexto ni idiomas soportados, lo que impide dimensionar su uso real.
- La cuantización 4-bit introduce un drift de estado relativo (Rel-MSE) de 0.105135, que puede acumularse en secuencias muy largas con estado recurrente.
- El modelo tiene 0 capas de atención completa GQA, por lo que carece de mecanismos de atención global que suelen mejorar el razonamiento y la recuperación en tareas complejas.
- Riesgo de alucinación no evaluado: no hay benchmarks de generación abierta ni de fidelidad factual.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es experimental y no se ofrece garantía de idoneidad.
- El formato de pesos es `pytorch_model.bin`, no safetensors ni GGUF, lo que limita la integración con herramientas estándar de inferencia.
- La librería `stateqat` es específica del autor y no forma parte del ecosistema estándar (transformers, vLLM), lo que añade fricción de integración.

## Enlaces

- Hugging Face: https://huggingface.co/Kiriti-Ray/stateqat-minihybrid-int4
- GitHub del proyecto: https://github.com/Kiriti96-Ray/stateqat
- Demo interactiva (Space): https://huggingface.co/spaces/Kiriti-Ray/stateqat-lab
- Banner del proyecto: https://raw.githubusercontent.com/Kiriti96-Ray/stateqat/main/docs/assets/hero_banner.png
