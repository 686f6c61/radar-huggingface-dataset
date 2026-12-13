# Farggin/robo-iq3

## Resumen

Robo IQ3 es una destilación consciente de cuantización (QAD, quantization-aware distillation) del modelo Qwen4-35B-A3B, publicada por el usuario Farggin. Se parte del GGUF mixto UD-IQ3_XXS de Unsloth y se entrena el modelo ya cuantizado para reproducir las probabilidades de siguiente token del modelo original en BF16, incorporando la actualización directamente en los pesos. El resultado son dos shards GGUF que suman 28,74 GB y que, según el autor, acercan el modelo cuantizado a BF16 en un 8,56 % en términos de divergencia KL.

La relevancia principal es práctica: se trata de un MoE de gran tamaño (56.376.690.560 parámetros totales) comprimido a precisión IQ3 de forma que pueda ejecutarse en una GPU de consumo. El autor reporta inferencia sobre una RTX 5070 Ti de 16 GB con un millón de tokens de contexto a 4.516 tokens/s de prefill y una generación mediana de 285,4 tokens/s, usando el motor propio Strata, caché K/V en Q4_0, colocación adaptativa de expertos y un drafter DFlash2 separado.

El modelo conserva la licencia Apache 2.0 del modelo base y de la destilación, aunque el corpus de calibración está sujeto a la NVIDIA Open Model License. Está pensado para generación de texto conversacional y razonamiento de contexto largo en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre del base sugiere 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 1.005.290 posiciones retenidas en la prueba del autor (contexto nativo del base no disponible) |
| Tipos de cuantizacion | IQ3 (UD-IQ3_XXS mixto como punto de partida); tabla de embeddings en IQ4_NL; caché K/V en Q4_0 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (corpus de calibración bajo NVIDIA Open Model License) |
| Formato de pesos | GGUF (2 shards: 17,21 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 56.376 millones de parámetros totales. Robo IQ3 no reentrena el modelo desde cero: parte del GGUF UD-IQ3_XXS de Unsloth y aplica destilación de vocabulario completo en BF16 a través de las 40 capas. La fase de pesos actualiza los pesos latentes de expertos en alta precisión pasando por la operación de cuantización real, y una fase final ajusta 125,8 millones de escalas. La selección de la iteración de publicación (joint update 160) se hizo mediante KL de desarrollo.

El shard 1 contiene los expertos enrutados entrenados; el shard 2 contiene la tabla de embeddings n-gram en IQ4_NL heredada del modelo upstream. La actualización QAD queda incorporada en los pesos, y los metadatos GGUF embebidos conservan el nombre del modelo original. El autor publica scripts de entrenamiento, huellas del dataset, mapa de precisión de tensores y parches opcionales para el motor Strata.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Modo de razonamiento extenso con una asignación configurable de tokens (el autor usa 2.048 y 8.192 tokens en sus pruebas).
- Razonamiento matemático y resolución de problemas (MATH-500, AIME 2025 en la evaluación del autor).
- Conocimiento general y de nivel avanzado (subconjunto MMLU-Pro).
- Procesamiento de contexto largo: hasta aproximadamente un millón de posiciones en el motor Strata.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones con historiales de cientos de miles de tokens gracias a la ventana extendida validada en Strata, útil para atención al cliente con trazabilidad completa de la sesión.
- Análisis de documentación extensa: resumir o responder preguntas sobre contratos, manuales o bases de código de gran tamaño en una sola pasada, sin trocear el contenido.
- Razonamiento matemático asistido: resolución de problemas de competición y cálculo simbólico, respaldado por los resultados en MATH-500 y AIME 2025 reportados por el autor.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM con el motor adecuado, permite servir un MoE de 56B en hardware asequible para prototipado e investigación.
- Evaluación de técnicas de cuantización: sirve como referencia para estudiar el impacto de QAD frente a cuantización estándar, con métricas de KL, acuerdo de top-token y pérdida de siguiente token publicadas.
- Generación de texto en pipelines por lotes: la velocidad de prefill reportada (4.516 tokens/s) permite procesar corpus grandes en local para tareas de anotación o extracción.
- Investigación sobre contextos ultra largos: banco de pruebas para estudiar degradación de razonamiento y asignación de tokens de pensamiento en ventanas de un millón de tokens.

## Benchmarks y rendimiento

Fidelidad respecto a BF16 sobre 61.440 posiciones de respuesta retenidas:

| Checkpoint | KL a BF16 (menor mejor) | Acuerdo top-token | Perdida siguiente token |
|---|---:|---:|---:|
| UD-IQ3_XXS original | 0,047901 | 91,93 % | 1,113756 |
| Robo IQ3 QAD | 0,043799 | 92,27 % | 1,104206 |
| Q4_K_M de referencia | 0,032354 | 93,60 % | 1,136710 |
| BF16 | 0 | 100 % | 1,140716 |

Razonamiento (configuración greedy de razonamiento alto, mismas preguntas):

| Modelo | Aciertos totales | MMLU-Pro | MATH-500 | AIME 2025 |
|---|---:|---:|---:|---:|
| Robo IQ3 QAD | 91/118 | 41/56 | 29/32 | 21/30 |
| IQ3 original | 88/118 | no disponible | no disponible | no disponible |
| Q4_K_M | 83/118 | no disponible | no disponible | no disponible |
| BF16 | 86/118 | no disponible | no disponible | no disponible |

Rendimiento en RTX 5070 Ti (16 GB), Ryzen 7 7800X3D, 64 GB RAM, motor Strata:

| Metrica | Valor |
|---|---|
| Prefill (1M tokens) | 4.516 tokens/s |
| Generación mediana (20 seguimientos) | 285,4 tokens/s |
| VRAM pico | 14,92 GiB |
| Working set pico del proceso | 32,88 GiB |
| Posiciones retenidas | 1.005.290 |
| Seguimientos correctos | 20/20 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GiB en la configuración IQ3 con caché K/V Q4_0 y colocación adaptativa de expertos (pico medido de 14,92 GiB).
- RAM del sistema: al menos 33 GB de working set en la prueba del autor; recomendable 64 GB para contexto largo.
- GPU recomendadas: RTX 5070 Ti (validada por el autor), RTX 4090, RTX 5090 y GPUs profesionales A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con el motor Strata; con runtimes GGUF convencionales el comportamiento puede variar y no está documentado.
- Opciones de despliegue: el autor valida el motor Strata (con parches opcionales); al ser GGUF, es compatible con runtimes GGUF de Qwen4, aunque no se detallan pruebas con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: prefill de 4.516 tokens/s y generación de 285,4 tokens/s en la configuración descrita; no hay datos para otros runtimes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad a BF16 (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robo IQ3 QAD | 56,4B (MoE) | ~1M (Strata) | 0,0438 | apache-2.0 | GGUF, 2 shards |
| UD-IQ3_XXS de Unsloth | 56,4B (MoE) | contexto del base | 0,0479 | apache-2.0 | GGUF |
| Q4_K_M de referencia | 56,4B (MoE) | contexto del base | 0,0324 | apache-2.0 | GGUF |
| Qwen4-35B-A3B BF16 | 56,4B (MoE) | contexto del base | 0 | apache-2.0 | safetensors |

## Limitaciones y advertencias

- La mejora de KL (8,56 %) y de acuerdo de top-token (0,34 puntos) es modesta; el intervalo de confianza del 95 % para la ganancia de acuerdo es de 0,166 a 0,500 puntos porcentuales, por lo que la ventaja es pequeña.
- En un panel secundario de 2.262 posiciones el acuerdo subió pero la pérdida de siguiente token empeoró de 0,6610 a 0,7277.
- En la prueba de razonamiento, la ganancia neta frente al IQ3 original es de +3 aciertos con un intervalo del 95 % que va de −2,54 a +8,47 puntos porcentuales: no es concluyente.
- Con la asignación de razonamiento de 2.048 tokens, el modelo no devolvió ninguno de los cuatro hechos solicitados en el prompt inicial de un millón de tokens; necesitó 8.192 tokens para completarlo.
- Los resultados de velocidad dependen del motor Strata, del drafter DFlash2 y de ajustes específicos; no se garantizan en otros runtimes.
- No hay información sobre idiomas soportados ni sobre sesgos; el corpus de calibración es de NVIDIA y puede introducir sesgos propios.
- Riesgo de alucinación inherente a un modelo destilado y cuantizado; la pérdida de fidelidad frente a BF16 puede agravarse en dominios poco representados.
- El corpus de calibración está bajo NVIDIA Open Model License, lo que puede imponer condiciones adicionales al uso comercial aunque los pesos sean Apache 2.0.
- El shard 2 contiene la tabla de embeddings upstream; si se reutiliza el shard original de Unsloth debe verificarse el hash SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Farggin/robo-iq3
- Shard 1: https://huggingface.co/Farggin/robo-iq3/resolve/main/Robo-IQ3-QAD-00001-of-00002.gguf?download=true
- Shard 2: https://huggingface.co/Farggin/robo-iq3/resolve/main/Robo-IQ3-QAD-00002-of-00002.gguf?download=true
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Dataset de calibración NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data/tree/9f36020daf067f1a8b39336bf619fe30af30bb02
- Avisos legales: https://huggingface.co/Farggin/robo-iq3/blob/main/NOTICE
- Documentación de entrenamiento: TRAINING.md (en el repositorio)
- Resultados de evaluación: carpeta evaluation del repositorio
- Configuración del motor Strata: carpeta strata del repositorio
