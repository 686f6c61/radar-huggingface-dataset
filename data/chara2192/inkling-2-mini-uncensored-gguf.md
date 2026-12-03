# Chara2192/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini Uncensored GGUF es una compilación no censurada del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario Chara2192. El modelo original es un transformer de arquitectura MoE (mixture of experts) con núcleo en bucle (looped core), 26.070.385.152 parámetros totales y aproximadamente 3.400 millones de parámetros activos por token, según indica la model card. Acepta entrada de texto e imagen (pipeline image-text-to-text) y se distribuye bajo licencia Apache-2.0.

La versión publicada aquí se ofrece en formato GGUF listo para llama.cpp, con la edición "uncensored" ya fusionada en los pesos, además de un adaptador LoRA separado que puede aplicarse sobre cualquier GGUF del repositorio base. El objetivo es ofrecer una variante sin los filtros de rechazo del modelo original, manteniendo la arquitectura y el rendimiento del modelo de referencia.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo multimodal de tamaño medio con requisitos de VRAM moderados (a partir de unos 8,67 GB en cuantización IQ2_M) y que quieran control total sobre el comportamiento de rechazo del modelo. La compilación incluye mediciones de divergencia (KLD y top-1) frente al BF16 original, lo que permite evaluar la pérdida de calidad de cada cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo en bucle (looped core), soporte multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (26,4B segun model card) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | Hasta 185.000 tokens en configuracion probada (32.768 en ejemplo estandar) |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS (mencionada en configuracion), LoRA en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), adaptador LoRA en GGUF, proyector vision mmproj F16/BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con un "núcleo en bucle" (looped core), una innovación arquitectónica que consiste en reutilizar bloques del modelo en múltiples pasadas, aumentando la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Cuenta con 26,4B parámetros totales y unos 3,4B activos por token, lo que reduce el coste computacional de inferencia. Incorpora un proyector de visión (mmproj) que permite entrada de imágenes junto con texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta compilación no detalla el proceso de entrenamiento del modelo base. La edición "uncensored" se implementa mediante un adaptador LoRA que se fusiona en los pesos, presumiblemente entrenado para eliminar los comportamientos de rechazo, aunque no se especifican los datos ni el método de ese ajuste.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entrada de imagen junto con texto (image-text-to-text).
- Razonamiento y generación de código (capacidades heredadas del modelo base, no detalladas en la model card).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo "uncensored": eliminación de los filtros de rechazo del modelo original mediante LoRA fusionado.
- Compatible con decodificación especulativa mediante el drafter DSpark Q8_0 opcional (481 MiB), que requiere una build específica de llama.cpp (PR #32218).

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparando respuestas con la versión original para analizar qué tipos de contenido se bloquean y por qué. Es adecuado por su licencia Apache-2.0 y su disponibilidad en GGUF.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin los rechazos del modelo base. El adaptador LoRA permite ajustar el grado de censura según el caso.
- Asistente local multimodal: despliegue en estación de trabajo con GPU de consumo para tareas de descripción de imágenes, respuesta a preguntas sobre documentos escaneados o análisis de capturas, gracias al proyector de visión incluido.
- Procesamiento de documentos largos: con contexto de hasta 185.000 tokens en configuraciones probadas, puede resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Evaluación de cuantizaciones: los datos de KLD y top-1 publicados permiten a investigadores medir el impacto de cada nivel de cuantización en la calidad, usando el modelo como caso de estudio de compresión MoE.
- Despliegue en hardware limitado: la cuantización IQ2_M (8,67 GB) permite ejecutar el modelo en GPUs de 12 GB o en configuraciones con expertos en CPU, adecuado para prototipos y entornos con VRAM restringida.
- Fine-tuning posterior: el adaptador LoRA separado puede aplicarse sobre otros GGUF del repositorio base, sirviendo como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia frente al BF16 original (KLD y top-1) sobre un corpus neutral de 87 fragmentos de 4096 tokens, no benchmarks de tareas estándar como MMLU o HumanEval.

| Archivo | Tamano en disco (GB) | KLD vs BF16 original | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| Referencia base AD-Q4_K | — | 0,0080 | 96,3% |
| Referencia base AD-IQ3_S | — | 0,0205 | 94,2% |
| Referencia base AD-IQ2_M | — | 0,130 | 85,7% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 8,67 GB en IQ2_M hasta 16,53 GB en Q4_K, más 0,64 GB del proyector de visión.
- GPU recomendadas: NVIDIA A10 (probada con IQ4_XS, 16,70 GiB de pico con todos los expertos en GPU), RTX 3060 (configuración de referencia compartida por un usuario), RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con IQ2_M o IQ3_S; en RTX 4090 24 GB con Q4_K sin problemas.
- Opciones de despliegue: llama.cpp build b12600 o superior (obligatorio por la arquitectura de bucle Inkling 2, PR #32694), llama-server. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: en A10 con IQ4_XS y 2.048 tokens de entrada, 44,1 tok/s de decodificación con todos los expertos en GPU y 39,3 tok/s con expertos divididos a CPU; con 185.000 tokens de contexto, 104,4 tok/s de procesamiento de prompt y 19,2 tok/s de generación.
- Decodificación especulativa: drafter DSpark Q8_0 opcional (481 MiB) que requiere la build del PR #32218 de llama.cpp (commit e4b1cb5 probado).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored | 26,4B | 3,4B | Hasta 185K (probado) | Apache-2.0 | GGUF, LoRA |
| Inkling-2-Mini (original) | 26,4B | 3,4B | No disponible | Apache-2.0 | Safetensors, GGUF |
| Modelos MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada. La comparación más directa es con el modelo base original, del que esta versión difiere únicamente por la eliminación de filtros de rechazo y el formato GGUF.

## Limitaciones y advertencias

- La edición "uncensored" elimina los filtros de rechazo del modelo original, lo que puede producir contenido inapropiado, ofensivo o peligroso sin advertencia. No es apta para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta compilación.
- Idiomas soportados no especificados; el rendimiento en castellano u otros idiomas distintos del inglés no está documentado.
- La cuantización IQ2_M presenta una divergencia notable (KLD 0,132, top-1 85,7%), lo que puede degradar la calidad de forma perceptible en tareas complejas.
- Requiere llama.cpp b12600 o superior con soporte de la arquitectura de bucle Inkling 2; builds anteriores no funcionarán.
- El drafter DSpark requiere una build específica (PR #32218) que puede no estar fusionada en la rama principal.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo sin censura en entornos productivos.
- El repositorio ocupa 222,2 GB, lo que implica una descarga considerable si se quieren todas las variantes.
- No se han publicado datos sobre sesgos demográficos, sociales o culturales del modelo base ni de esta edición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chara2192/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- PR llama.cpp #32694 (arquitectura de bucle Inkling 2): https://github.com/ggml-org/llama.cpp/pull/32694
- PR llama.cpp #32695 (implementación antigua): https://github.com/ggml-org/llama.cpp/pull/32695
- PR llama.cpp #32218 (drafter DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de prueba del drafter: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Discusión con configuraciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
