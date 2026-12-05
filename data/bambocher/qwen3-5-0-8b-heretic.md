# bambocher/Qwen3.5-0.8B-heretic

## Resumen

Qwen3.5-0.8B-heretic es una version "decensored" (abliterated) del modelo Qwen3.5-0.8B de Alibaba Qwen, publicada por el usuario independiente bambocher mediante la herramienta Heretic v2.0.0. El objetivo es eliminar los mecanismos de rechazo del modelo original manteniendo intacta la cabeza de prediccion multi-token (MTP), de modo que el modelo responda a peticiones que el original rechazaria.

El modelo base Qwen3.5-0.8B es un modelo causal multimodal (texto e imagen) de 852.985.920 parametros, con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention con FFN, y una longitud de contexto nativa de 262.144 tokens. Incorpora un encoder de vision y fue entrenado con fusion temprana de tokens multimodales.

La relevancia de esta variante es doble: por un lado, demuestra un proceso de ablacion reproducible con parametros documentados (ARA); por otro, ofrece un modelo de menos de 1.000 millones de parametros con contexto muy largo y capacidad de vision, adecuado para prototipado y ajuste fino especifico, aunque con las advertencias propias de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se especifica si el FFN es MoE en esta escala) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | no disponible (el modelo base declara 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida: 24 capas con un layout de 6 bloques de la forma 3 × (Gated DeltaNet → FFN) seguido de 1 × (Gated Attention → FFN). La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 1024, el FFN intermedio es 3584 y el embedding de tokens es 248.320 (con padding), atado a la salida LM. Incluye un encoder de vision y fue entrenado con prediccion multi-token (MTP) en varios pasos.

El proceso de "decensurado" se realizo con Heretic v2.0.0 aplicando Arbitrary-Rank Ablation (ARA) sobre las capas 1 a 19, con los parametros preserve_good_behavior_weight 0.8199, steer_bad_behavior_weight 0.0001, overcorrect_relative_weight 1.0547 y neighbor_count 14. El autor indica que el proceso es reproducible y que la cabeza MTP se mantiene intacta. El modelo base fue preentrenado y postentrenado con RL a gran escala segun la documentacion de Qwen; no se detalla la composicion exacta del dataset ni el numero de tokens en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y conocimiento general (hereda el rendimiento del modelo base).
- Comprension de imagenes y texto (pipeline image-text-to-text, con encoder de vision).
- Procesamiento de contexto muy largo, hasta 262.144 tokens.
- Capacidad multilingue amplia segun el modelo base (201 idiomas y dialectos declarados).
- Soporte de tool calling y flujos de agente heredados del modelo base (mencionados en los benchmarks de agentes del modelo original).
- Modo de razonamiento (thinking) y no-thinking segun la documentacion del modelo base, con etiquetas think.
- Prediccion multi-token (MTP) conservada, util para decodificacion especulativa.
- Respuestas sin rechazo ante peticiones que el modelo original bloquearia (0/100 rechazos frente a 97/100 del original).

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con menos de 1.000 millones de parametros y contexto de 262.144 tokens, permite iterar en local sobre dialogos largos sin infraestructura costosa.
- Investigacion sobre alineacion y seguridad: util para estudiar el efecto de la ablacion ARA comparando respuestas con el modelo original y midiendo divergencia KL (0.1412 reportada).
- Procesamiento de documentos extensos con imagenes: al ser image-text-to-text, puede resumir o extraer informacion de PDFs escaneados y capturas dentro de una ventana de contexto muy amplia.
- Ajuste fino especifico de dominio: su tamano reducido facilita el fine-tuning en una sola GPU para tareas de clasificacion, extraccion o generacion especializada.
- Generacion de contenido creativo sin restricciones: escenarios donde el modelo original rechaza peticiones por politica de contenido y se requiere una respuesta directa, siempre con supervision humana.
- Evaluacion de pipelines de inferencia: compatible con vLLM, SGLang y KTransformers, sirve para probar despliegues de alto throughput con atencion lineal y MTP.
- Educacion e investigacion linguistica: cobertura declarada de 201 idiomas en el modelo base para experimentos multilingues a bajo coste.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.5-0.8B en modo no-thinking, segun la model card:

| Benchmark | Qwen3.5-0.8B | Qwen3.5-2B | Qwen3-1.7B | Qwen3-4B-2507 |
|---|---|---|---|---|
| MMLU-Pro | 29.7 | 55.3 | 40.2 | 69.6 |
| MMLU-Redux | no disponible en el extracto | no disponible | no disponible | no disponible |

Metricas de la variante heretic:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 0/100 | 97/100 |
| Divergencia KL | 0.1412 | 0 (por definicion) |

No se han publicado en la informacion disponible mas resultados de benchmarks (HumanEval, GSM8K, etc.) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, mas overhead de KV cache y encoder de vision; en la practica 3-5 GB segun longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones teoricas, no confirmadas en la model card).
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, asi como en GPUs de portatil con 6-8 GB.
- GPUs de datacenter (A100, H100) no son necesarias para inferencia individual, pero permiten mayor throughput y contextos largos con KV cache grande.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card del modelo base; llama.cpp y Ollama no se mencionan explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (no-thinking) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-heretic | 852.985.920 | 262.144 | 29.7 (base) | apache-2.0 | Sin censura, vision, MTP |
| Qwen3.5-0.8B (original) | 0.8B | 262.144 | 29.7 | apache-2.0 | Con rechazos (97/100) |
| Qwen3.5-2B | 2B (aprox.) | no disponible | 55.3 | no disponible | Mayor calidad, mas coste |
| Qwen3-1.7B | 1.7B | no disponible | 40.2 | no disponible | Generacion anterior, solo texto |

## Limitaciones y advertencias

- La ablacion elimina los rechazos, por lo que el modelo puede generar contenido nocivo, ilegal o inseguro; requiere filtros externos y supervision en produccion.
- La divergencia KL de 0.1412 respecto al original indica un cambio medible en la distribucion de salida que puede degradar capacidades generales.
- Rendimiento base modesto: MMLU-Pro de 29.7 en el modelo original, insuficiente para tareas de razonamiento complejo sin apoyo externo.
- Riesgo elevado de alucinacion por su escala reducida; no debe usarse como fuente de verdad sin verificacion.
- Idiomas soportados no documentados en esta variante; la cobertura multilingue es una afirmacion del modelo base no verificada aqui.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del contenido generado recae en el desplegador.
- Modelo con muy poca traccion (178 descargas, 0 likes) y sin validacion independiente; tratar como experimental.
- El repositorio ocupa 6.9 GB, probablemente por incluir artefactos de reproduccion, lo que complica su descarga en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
