# arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-4bpw

## Resumen

Qwen4-35B-A3B-GoMLX-V4-4bpw es una cuantizacion de 4 bits por peso (4-bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente arnavprabhu. El modelo base, desarrollado por Alibaba Qwen, es un transformer de tipo Mixture-of-Experts (MoE) con capacidad de vision y lenguaje (image-text-to-text), y esta cuantizado con el motor propietario GoMLX V4, disenado especificamente para Apple Silicon con kernels Metal 4 NAX. El checkpoint conserva tanto la torre de vision (VLM) como la cabeza especulativa MTP (multi-token prediction) del modelo original.

La relevancia de esta ficha radica en que se trata de una cuantizacion optimizada para hardware Apple (chips M1-M6), con un enfoque en calidad de cuantizacion medida mediante divergencia KL frente al profesor BF16, y en velocidad de prefill. Segun la model card, supera en calidad a alternativas como oQ4e-mtp, oQ4h-fp16-mtp y Unsloth UD-Q4_K_XL, con un tamano en disco de 35,16 GB.

El modelo esta pensado para despliegue local en Macs con 48-64 GB de RAM o mas, y se sirve mediante el servidor oMLX, que expone APIs compatibles con OpenAI y Anthropic. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP; cuantizacion GoMLX sym-block-int |
| Parametros totales | 28.425.493.139 (segun safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (4-bpw); formatos W5N / W6S / W8S, grupo GS=128, FWHT-128 fusionado en registro |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx, custom_code gomlx_sym_block_int) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidades multimodales (procesa imagen y texto y genera texto). Esta version concreta es una cuantizacion, no un reentrenamiento: los pesos se han comprimido a 4 bits por peso mediante el esquema GoMLX `gomlx_sym_block_int`, que emplea cuantizacion simetrica por bloques con transformada rapida de Walsh-Hadamard (FWHT-128) fusionada en registro y sin sobrecarga de zero-point ni bias. El checkpoint preserva la torre de vision completa y la cabeza especulativa MTP del modelo original.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card se centra en el proceso de cuantizacion y en las metricas de fidelidad frente al profesor BF16 (divergencia KL media de 0,0333 y top-1 del 93,1% en 2.040 tokens estrictamente reservados), no en el entrenamiento del modelo subyacente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagenes junto con texto (VLM), con torre de vision preservada en la cuantizacion.
- Razonamiento y decodificacion especulativa mediante la cabeza MTP (multi-token prediction) conservada.
- Capacidades multilingues: ingles, chino y otros idiomas (tag multilingual).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Servido mediante APIs compatibles con OpenAI y Anthropic a traves de oMLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en ingles y chino ejecutandose integramente en Apple Silicon con 48-64 GB de RAM, sin depender de la nube.
- Analisis de imagenes y documentos: al conservar la torre de vision, permite describir, resumir o extraer informacion de imagenes junto a instrucciones textuales, adecuado para prototipos de OCR asistido o catalogacion de contenido visual.
- Desarrollo y pruebas de aplicaciones LLM en local: el servidor oMLX expone APIs compatibles con OpenAI y Anthropic, lo que facilita sustituir endpoints en la nube por este checkpoint durante el desarrollo sin cambiar el codigo cliente.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la fidelidad (KL, top-1) de esta cuantizacion frente a BF16 y a alternativas GGUF/MLX en sus propios conjuntos de validacion.
- Procesamiento por lotes en estacion de trabajo Apple: con un prefill medido de 2.146 tok/s en M5 Pro, resulta adecuado para tareas de resumen o clasificacion de lotes de texto en local.
- Inferencia con decodificacion especulativa: la cabeza MTP permite acelerar la generacion en escenarios interactivos donde la latencia de decodificacion importa (58,7 tok/s medidos).
- Despliegue de demostraciones privadas: al ejecutarse en hardware local y con licencia Apache 2.0, sirve para demos internas con datos sensibles que no deben salir del equipo.

## Benchmarks y rendimiento

Los datos de la model card comparan cuantizaciones del mismo modelo base midiendo divergencia KL frente al profesor BF16 en 2.040 tokens reservados, sobre un Apple M5 Pro de 64 GB (GPU de 20 nucleos, Metal 4 NAX).

| Modelo | Tamano | KL medio | KL P99 | Top-1 | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|
| GoMLX V4-4bpw (este) | 35,16 GB | 0,0333 (A16: 0,0320) | 0,279 | 93,1% (A16: 93,4%) | 2.146 tok/s | 58,7 tok/s |
| Unsloth UD-Q4_K_XL (GGUF, solo texto) | 36,24 GB | 0,0346 | 0,291 | 92,7% | 1.250 tok/s | 57,4 tok/s |
| oQ4h-fp16-mtp | 36,08 GB | 0,0433 | 0,346 | 92,2% | 2.001 tok/s | 62,8 tok/s |
| oQ4e-mtp | 35,22 GB | 0,0508 | 0,412 | 91,5% | 2.003 tok/s | 62,6 tok/s |
| MLX Q4 (gs=64) | 33,79 GB | 0,1229 | 0,995 | 85,9% | 1.761 tok/s | 66,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas presentadas son de fidelidad de cuantizacion y velocidad.

## Requisitos de hardware

- RAM recomendada: 48-64 GB o mas en Mac (Apple Silicon M1-M6); el checkpoint ocupa 35,16 GB en disco.
- GPU: Apple Silicon con GPU integrada; optimizado para M5 y M6 con Metal 4 NAX. Las metricas de velocidad se midieron en un M5 Pro de 64 GB (GPU de 20 nucleos).
- Cabe en GPU de consumo: si, en el sentido de que se ejecuta en GPUs integradas de Apple Silicon con RAM unificada suficiente; no esta pensado para GPUs discretas NVIDIA/AMD.
- Opciones de despliegue: GoMLX (motor de cuantizacion e inferencia) y servidor oMLX (`omlx serve`), que expone APIs OpenAI y Anthropic con interfaz web en /admin. Requiere compilar GoMLX con kernels Metal 4 NAX (Xcode completo recomendado).
- Latencia y throughput medidos (M5 Pro, 64 GB): prefill de 2.146 tok/s y decodificacion de 58,7 tok/s para esta cuantizacion de 4 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoMLX V4-4bpw (este) | 28,4B totales | no disponible | 0,0333 | Apache 2.0 | Hugging Face (mlx) |
| Unsloth UD-Q4_K_XL | mismo base | no disponible | 0,0346 | Apache 2.0 | GGUF, solo texto |
| oQ4h-fp16-mtp | mismo base | no disponible | 0,0433 | Apache 2.0 | oMLX |
| MLX Q4 (gs=64) | mismo base | no disponible | 0,1229 | Apache 2.0 | MLX estandar |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen/Qwen4-35B-A3B, por lo que comparten parametros y licencia; las diferencias estan en el esquema de cuantizacion, el tamano resultante, la fidelidad y la velocidad. No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: introduce perdida de fidelidad frente al BF16 (KL medio 0,0333, top-1 93,1%), aceptable para muchos usos pero no identica al modelo original.
- Dirigido exclusivamente a Apple Silicon con Metal 4 NAX; no es portable a CUDA ni a otros backends sin conversion.
- Requiere el motor GoMLX y el servidor oMLX; no funciona con llama.cpp, vLLM, TGI ni Ollama de forma directa.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base; deben evaluarse con el modelo original Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- El rendimiento medido corresponde a un unico hardware (M5 Pro, 64 GB); en equipos con menos RAM o GPUs inferiores el throughput y la viabilidad pueden degradarse.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion de cuantizacion SYM_BLOCK_INT: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor oMLX (upstream): https://github.com/jundot/omlx
- Variante 2-bpw: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-2bpw
- Variante 8-bpw: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-8bpw
