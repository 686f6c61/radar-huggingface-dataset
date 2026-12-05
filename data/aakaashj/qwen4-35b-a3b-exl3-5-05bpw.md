# aakaashj/Qwen4-35B-A3B-EXL3-5.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.05bpw es una cuantizacion EXL3 del checkpoint post-entrenado Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado originalmente por Alibaba Qwen. La cuantizacion la firma el usuario aakaashj y emplea el formato EXL3 (ExLlamaV3) con un objetivo de 5,05 bits por peso y codebook MUL1, pensada para ejecucion eficiente en una unica GPU mediante el motor ExLlamaV3. El modelo conserva la licencia Apache 2.0 del original.

El checkpoint empaqueta los pesos cuantizados en cuatro shards (26,32 GB en total) y separa las embeddings n-gram en un fichero independiente de 8 bits (20,80 GB), lo que eleva el repositorio completo a 47,20 GB. Esta separacion permite mapear en memoria la tabla de embeddings desde SSD y recuperar solo las filas necesarias por token, una estrategia relevante para despliegues con memoria limitada.

La relevancia actual del modelo radica en su formato: es una de las primeras cuantizaciones EXL3 publicas de la familia Qwen4 MoE, probada con ExLlamaV3 en una NVIDIA GB10 y con soporte experimental de TensorFold CUDA para contextos de hasta 1.048.576 tokens. No obstante, el modelo base declarado (Qwen4-35B-A3B) no aparece en la informacion proporcionada como checkpoint oficial verificable, por lo que los datos de arquitectura y entrenamiento del original no estan disponibles mas alla de lo que refleja la model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; tag `qwen4_moe` |
| Parametros totales | 13.152.759.152 (segun safetensors del repo cuantizado); el nombre del modelo base indica 35B-A3B, no verificado en la informacion disponible |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | hasta 1.048.576 tokens probados con TensorFold CUDA; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 5,05 bpw, codebook MUL1, cabeza de salida a 8 bits, embeddings n-gram en fichero aparte a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con ExLlamaV3); shards indexados en `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, segun el tag `qwen4_moe` y el nombre Qwen4-35B-A3B. La cuantizacion EXL3 se genero con la version 1.7.0 de EXL3, a 5,05 bits por peso, con codebook MUL1 y calibracion sobre 250 filas de 2.048 tokens. La cabeza de salida se mantiene a 8 bits y las embeddings n-gram se almacenan por separado en un fichero de 8 bits (`ngram_embedding.safetensors`), que el runtime abre de forma independiente a los cuatro shards del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. La innovacion tecnica destacable de esta publicacion es el propio pipeline de cuantizacion EXL3 y la estrategia de separacion de las embeddings n-gram para permitir memory-mapping en SSD. Ademas, el autor reporta pruebas de TensorFold CUDA (PR #6414) en las que el motor sirvio un contexto de 1.048.576 tokens con KV en BF16 y recupero la clave exacta de una entrada de 132.096 tokens y de otra de 1.048.064 tokens.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmetico y geografico basico, segun las pruebas comparativas del autor frente a ExLlamaV3.
- Recuperacion de informacion en contextos muy largos: probado con exito a 1.048.576 tokens con TensorFold CUDA.
- Decodificacion greedy determinista en el motor ExLlamaV3 (referencia usada en las pruebas de equivalencia).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos muy largos: gracias a los 1.048.576 tokens de contexto probados con TensorFold CUDA, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada sin trocear el texto.
- Recuperacion aumentada con contexto masivo: la separacion de las embeddings n-gram en un fichero de 8 bits con memory-mapping permite servir recuperacion de filas bajo demanda en entornos con RAM limitada.
- Despliegue en una unica GPU de gama profesional: los 26,32 GB de shards cuantizados a 5,05 bpw caben en GPUs de 32 GB o mas (por ejemplo, GB10, A100 40 GB, RTX 5090), lo que facilita inferencia local sin cluster.
- Sustitucion de motores de inferencia en produccion: al ser compatible con ExLlamaV3, el modelo se puede integrar en pipelines existentes que ya usen ese runtime y comparar su salida frente a la referencia BF16.
- Evaluacion de cuantizaciones: el checkpoint incluye configuracion de calibracion explicita (250 filas de 2.048 tokens), lo que lo hace util para estudiar el impacto de 5,05 bpw frente al modelo original en tareas de codigo, matemticas y recuperacion.
- Investigacion en atencion de largo contexto: las pruebas de TensorFold con 1M de tokens y KV en BF16 permiten experimentar con tecnicas de atencion eficiente sobre un modelo MoE cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas cualitativas de equivalencia entre TensorFold CUDA y ExLlamaV3 sobre cuatro prompts fijos: coincidencia en las salidas greedy para aritmetica, geografia y recuperacion corta, divergencia en el quinto token generado del prompt de codigo, y coincidencia en 24 de 25 posiciones con prefijos de referencia identicos (diferencia maxima de logits de 5,52 frente a un limite de prueba de 0,5).

## Requisitos de hardware

- VRAM estimada para inferencia: los cuatro shards cuantizados ocupan 26,32 GB en disco; a eso hay que sumar el fichero de embeddings n-gram de 20,80 GB si se carga completo, aunque puede mapearse desde SSD y recuperar solo las filas necesarias.
- GPU recomendadas: NVIDIA GB10 (probada por el autor), A100 40 GB, H100, RTX 5090 y cualquier GPU con 32 GB o mas de VRAM para cargar los shards sin el fichero n-gram completo.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) o superior; en GPUs de 24 GB probablemente no con el fichero n-gram completo cargado en VRAM.
- Opciones de despliegue: ExLlamaV3 (motor principal probado) y TensorFold CUDA (soporte experimental en PR #6414). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.05bpw | 13,15B en safetensors cuantizados (base 35B-A3B) | hasta 1.048.576 tokens probados | EXL3 / safetensors | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors | Apache 2.0 (segun este repo) | Hugging Face (referenciado) |
| Otras cuantizaciones EXL3 de Qwen4 MoE | no disponible | no disponible | EXL3 | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base Qwen4-35B-A3B no aparece verificado en la informacion proporcionada; los datos de arquitectura y entrenamiento del original son desconocidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.
- La cuantizacion a 5,05 bpw introduce perdida de precision frente al checkpoint BF16 original; el autor reporta divergencia en el quinto token del prompt de codigo frente a ExLlamaV3 y una diferencia maxima de logits de 5,52 (limite de prueba 0,5).
- El fichero de embeddings n-gram (20,80 GB) debe mantenerse junto a los shards; su carga completa en VRAM puede exceder la capacidad de GPUs de consumo.
- El soporte de TensorFold CUDA esta en revision (PR #6414) y no es estable para produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original antes de desplegar.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-EXL3-5.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision probada de ExLlamaV3: https://github.com/turboderp-org/exllamav3/tree/56e52987512477e61531ea52b9faaf2b885b0f8f
- PR de TensorFold #6414: https://github.com/ashhart/TensorFold/pull/6414
- Datos de cualificacion CUDA de TensorFold: https://github.com/aakaash9/TensorFold/blob/250bca95d1078a317861a8c500e837974e186dcf/docs/receipts/qwen4-exl3-cuda/gb10.json
- Licencia: https://huggingface.co/aakaashj/Qwen4-35B-A3B-EXL3-5.05bpw/blob/main/LICENSE
