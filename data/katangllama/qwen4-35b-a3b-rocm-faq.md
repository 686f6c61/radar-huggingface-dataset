# katangllama/Qwen4-35B-A3B-ROCm-FAQ

## Resumen
Qwen4-35B-A3B-ROCm-FAQ es un ajuste fino de parámetros completos de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de los 35.000 millones de parámetros totales por token. Lo publica el usuario katangllama y está diseñado específicamente como asistente en chino para cubrir las dudas de desarrolladores de IA que trabajan con ROCm, el stack de software de AMD para GPUs.

A diferencia de un sistema con recuperación (RAG), el conocimiento está entrenado dentro del modelo: responde a libro cerrado, sin pipeline de recuperación ni base de datos, de modo que puede ejecutarse como un único artefacto en llama.cpp, LM Studio, Ollama o vLLM. El entrenamiento cubre las 1.704 entradas de un FAQ sobre ROCm (edición del 2026-12-07) y aproximadamente 33.000 pares pregunta-respuesta generados a partir de documentación y blog oficiales de ROCm.

Es relevante ahora porque su cuantización con matriz de importancia (imatrix) permite ejecutar un modelo de 35B en GPUs de 32 GB o incluso de 24 GB con Q4_K_M, con porcentajes de acierto en formulaciones reescritas de las preguntas del FAQ que el autor reporta entre el 83,6 % y el 93,3 %. El repositorio contiene pesos bf16 y archivos GGUF, además de una cabeza MTP opcional para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer; el nombre del modelo indica 35B totales con ~3B activos |
| Parametros totales | 35B (según la denominación del modelo y del base model; no se detalla un recuento verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible de forma explícita en la documentación; la model card menciona ventanas de 32K como ejemplo de configuración en GPU de 32 GB |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M y Q6_K con imatrix; archivo MTP en Q8_0; pesos bf16 |
| Idiomas soportados | Chino (zh) y inglés (en); el FAQ, los datos de entrenamiento y el system prompt están en chino y el uso previsto es preguntas en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 para Transformers/vLLM) y GGUF (llama.cpp) |

Tamaños de archivo reportados por el autor: pesos bf16 con 113 GB de memoria para pesos; GGUF Q6_K de 50,6 GB; Q5_K_M de 40,4 GB; Q4_K_M de 35,5 GB; cabeza MTP de 2,0 GB. El tamaño total del repositorio en Hugging Face es de 242,2 GB.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: una red de expertos dispersa que activa aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste de inferencia respecto a un modelo denso de 35B. El pipeline declarado es image-text-to-text (herencia del modelo base), aunque toda la documentación del ajuste describe una aplicación puramente conversacional y textual en chino.

El autor indica que se trata de un ajuste fino de parámetros completos (full-parameter fine-tune) sobre Qwen/Qwen4-35B-A3B. Los datos de entrenamiento consisten en las 1.704 entradas del FAQ de ROCm para desarrolladores de IA de AMD (edición del 2026-12-07), cada una con su redacción original, varias reformulaciones, preguntas sobre hechos individuales y una explicación asociada, más unos 33.000 pares pregunta-respuesta generados a partir de la documentación y el blog oficiales de ROCm. No se detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica más destacable es el uso de una matriz de importancia (imatrix) calculada sobre el texto de entrenamiento para cuantizar los GGUF: el autor reporta que una cuantización Q4_K_M sin imatrix respondía correctamente solo el 72,4 % de las reformulaciones de preguntas frente al 83,6 % con imatrix, lo que indica una sensibilidad inusual del modelo a la cuantización. Incluye además una cabeza MTP (multi-token prediction) en Q8_0 de 2,0 GB como modelo borrador para decodificación especulativa.

## Capacidades
- Generación de texto y respuesta conversacional cerrada sobre el ecosistema ROCm (instalación, drivers, frameworks, librerías, HIP, monitorización, etc.).
- Respuesta a libro cerrado, sin necesidad de recuperación externa ni base de conocimiento.
- Conocimiento entrenado de unas 1.700 entradas de FAQ y unos 33.000 pares pregunta-respuesta sobre ROCm.
- Reformulación y variaciones de preguntas: el autor mide aciertos sobre formulaciones reescritas (held-out rephrasings) del FAQ.
- Cobertura temática amplia: instalación y soporte de GPU (RDNA2 a RDNA4, Instinct, APU integradas), PyTorch y otros frameworks, librerías de cálculo (FlashAttention, AITER, rocWMMA, MIOpen, etc.), programación HIP y migración de CUDA, monitorización y perfilado (amd-smi, rocprofv3, RGP), llama.cpp y sus forks, Ollama/LM Studio/Lemonade, vLLM y SGLang y selección de hardware y cuantizaciones.
- Soporte de llamada a funciones / agentes: no disponible en la documentación.
- Capacidades multilingües: chino e inglés, con uso previsto en chino.
- Capacidades multimodales (visión): el pipeline del modelo figura como image-text-to-text, pero no hay documentación que describa capacidades de imagen específicas de este ajuste.
- Decodificación especulativa soportada mediante la cabeza MTP opcional.

## Casos de uso
- Asistencia técnica a desarrolladores de ROCm sin conexión: el modelo responde a preguntas de instalación, compatibilidad de GPU y resolución de errores a partir del conocimiento entrenado, lo que permite desplegarlo como un único modelo en llama.cpp u Ollama sin infraestructura de recuperación.
- Base de conocimiento interna para equipos de IA sobre AMD: sirve como asistente en un entorno corporativo con GPU AMD, respondiendo en chino sobre drivers, kernels, DKMS y configuración del sistema sin depender de documentación externa.
- Migración de código CUDA a HIP: cubre las diferencias de arquitectura entre GPUs NVIDIA y AMD (unidades de cómputo, registros, LDS, MFMA/WMMA) y las pautas de portabilidad extraídas de la documentación oficial, útil para un equipo que traslada kernels.
- Diagnóstico de problemas en llama.cpp y motores locales: el FAQ dedicado a llama.cpp (197 entradas) permite explicar fallos, cuelgues y salida corrupta en despliegues con ROCm/HIP o Vulkan en Radeon, Radeon PRO e Instinct.
- Selección de modelo y cuantización según hardware: cubre configuraciones desde tarjetas de 4 GB hasta sistemas Ryzen AI Max de 192 GB, lo que sirve como referencia en guías de producto o en asistentes de compra y despliegue.
- Soporte de despliegue con vLLM y SGLang en clústeres: ayuda a responder dudas sobre tensor parallelism, AITER, modelos GPTQ/AWQ/FP8 y errores de salida, y puede ejecutarse él mismo en vLLM o en llama.cpp en las mismas máquinas.
- Escritura y revisión de documentación técnica interna: al estar entrenado en chino con datos de ROCm, puede redactar y aclarar conceptos del stack para guías internas o chat de soporte en equipos de habla china.
- Punto de partida para ajustes adicionales en dominios ROCm: al ser un full-parameter fine-tune con licencia Apache 2.0, puede servir de base para extensiones sobre nuevos documentos o para otros idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor aporta una métrica propia de acierto sobre reformulaciones de preguntas del FAQ (held-out FAQ rephrasings answered correctly):

| Versión | Memoria GPU para pesos | Memoria de sistema (tabla n-gram) | Acierto en reformulaciones del FAQ |
|---|---|---|---|
| Pesos bf16 (vLLM) | 113 GB | — | 93,8 % |
| Q6_K.gguf (50,6 GB) | 28,8 GB | 21,8 GB | 93,3 % |
| Q5_K_M.gguf (40,4 GB) | 25,0 GB | 15,4 GB | 89,5 % |
| Q4_K_M.gguf (35,5 GB) | 21,4 GB | 14,1 GB | 83,6 % |
| Q4_K_M sin imatrix | No indicado | No indicado | 72,4 % |

El autor indica que en una GPU de 32 GB dedicada (por ejemplo, Radeon AI PRO R9700) conviene Q6_K, con unos 2 GB libres de margen con contexto de 32K, y que Q4_K_M cabe en una GPU de 24 GB.

## Requisitos de hardware
- VRAM estimada para inferencia: según el autor, 28,8 GB con Q6_K, 25,0 GB con Q5_K_M y 21,4 GB con Q4_K_M, a lo que se suma memoria de sistema para la tabla n-gram (21,8 GB, 15,4 GB y 14,1 GB respectivamente). Con pesos bf16 se requiere entorno a 113 GB.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) con Q6_K; GPUs AMD compatibles con ROCm en general. Para pesos bf16 hacen falta configuraciones de PCIe o clúster con varios Instinct (MI300X, MI325X, MI350X, MI355X), tal como recoge el propio FAQ.
- Cabe en GPU de consumo: Q4_K_M (21,4 GB de pesos) encaja en una GPU de 24 GB; Q5_K_M y Q6_K encajan en 32 GB.
- Opciones de despliegue: Transformers y vLLM con los pesos bf16; llama.cpp, LM Studio, Ollama y otros motores locales con los GGUF; también se mencionan Gufo, Strata y Halogen en los datos de entrenamiento como forks/engines comunitarios.
- Decodificación especulativa: opcional con la cabeza MTP en Q8_0 (2,0 GB).
- Latencia y throughput: no se publican cifras de tokens por segundo; el FAQ sí cubre metodología y valores esperados para distintos backends (ROCm frente a Vulkan), pero no hay mediciones del modelo concreto en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Comentarios |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCm-FAQ | 35B totales, ~3B activos | No disponible (ejemplos con 32K en el autor) | Fine-tune cerrado sobre FAQ de ROCm en chino | Apache 2.0 | Conocimiento entrenado, senza retriever, imatrix |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Modelo generalista base | Apache 2.0 (del modelo base según el repo) | No especializado en ROCm ni en chino específicamente para este dominio |
| Otros asistentes de la comunidad para ROCm | No disponible | No disponible | RAG o chatbots basados en recuperación | No disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de más comparativas con datos verificables. El único comparable documentado es el modelo base del que parte el ajuste.

## Limitaciones y advertencias
- El conocimiento está orientado a un fino dominio (ROCm para desarrolladores de IA) y a una fecha de snapshot concreta (edición del 2026-12-07 del FAQ); preguntas sobre cambios posteriores pueden quedar sin cubrir.
- Está pensado para preguntas en chino: el FAQ, los datos de entrenamiento y el system prompt están en chino, y es posible que el rendimiento en inglés u otros idiomas sea inferior.
- Riesgo de alucinación en preguntas fuera del dominio o detalles menores de versiones, rutas, flags y versiones de drivers, ya que responde a libro cerrado sin comprobar documentación fuente.
- Sensibilidad inusual a la cuantización: el autor reporta caídas grandes con Q4_K_M sin imatrix (72,4 % frente a 83,6 % con imatrix); no conviene cuantizar por debajo de Q4_K_M ni reutilizar cuantizaciones sin matriz de importancia.
- El coste de memoria no es solo de VRAM: con Q4_K_M y Q6_K hay que reservar además 14-22 GB de memoria de sistema para la tabla n-gram.
- Licencia Apache 2.0, que permite uso comercial, pero es necesario cumplir las obligaciones de atribución y la licencia del modelo base.
- El pipeline declarado es image-text-to-text, pero no hay documentación de capacidades de imagen; no debe asumirse entrada multimodal sin validación.
- Los parámetros "35B-A3B" aparecen en la denominación del modelo; no hay recuento verificado en la información proporcionada.
- El repositorio tiene 242,2 GB y la fecha de creación del modelo es el 2026-12-24.

## Enlaces
- Hugging Face: https://huggingface.co/katangllama/Qwen4-35B-A3B-ROCm-FAQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de ROCm: no se incluye enlace específico en la información disponible
- Blog de ROCm: no se incluye enlace específico en la información disponible
- Papers: no disponible
