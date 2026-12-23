# mlx-community/Qwen3.8-27B-oQ4h-mtp

## Resumen

Qwen3.8-27B-oQ4h-mtp es una cuantizacion de 4 bits del modelo multimodal Qwen3.8-27B, publicada por la comunidad mlx-community para su ejecucion en el framework MLX de Apple (Apple Silicon). El checkpoint emplea el formato de cuantizacion oQh trellis (oQh v2), generado con oMLX 0.8.8, y conserva la arquitectura image-text-to-text del modelo original: un backbone de lenguaje de 27 000 millones de parametros con un codificador de vision acoplado y una cabeza de prediccion multi-token (MTP).

La relevancia de este checkpoint radica en que reduce el peso total a 17,5 GB (16,3 GiB), lo que permite ejecutar un modelo multimodal de 27B en equipos con memoria unificada de 32 GB o superior, algo inviable con los pesos en precision completa. Ademas, la inclusion de la cabeza MTP habilita decodificacion especulativa nativa, orientada a mejorar el throughput en inferencia local.

El modelo esta bajo licencia Apache-2.0, igual que el modelo base, lo que facilita su uso comercial. No obstante, el checkpoint exige oMLX 0.8.6rc2 o posterior y no es compatible con otros runtimes como llama.cpp o vLLM, lo que restringe su despliegue al ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis (oQh v2) de 4 bits; distribucion: 88 tensores a 4-bit (22%), 303 a 5-bit (75,75%), 9 a 6-bit (2,25%) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text con un backbone de lenguaje de 27B y un codificador de vision. La cuantizacion se aplica sobre 400 tensores trellis con una mezcla de precisiones (4, 5 y 6 bits), lo que explica que el peso total sea de 17,528 GB (16,325 GiB) frente a los ~54 GB que ocuparian los pesos en bf16. El desglose de almacenamiento es: backbone de lenguaje 16,283 GB (15,165 GiB), codificador de vision 0,921 GB (0,858 GiB) y cabeza MTP 0,323 GB (0,301 GiB).

La cabeza de prediccion multi-token (MTP) es la innovacion tecnica destacable de este checkpoint: permite predecir varios tokens por paso de decodificacion, lo que se traduce en decodificacion especulativa y mayor velocidad de generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato multimodal (entrada de imagen y texto).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion a partir de imagenes, segun el pipeline image-text-to-text.
- Generacion de codigo y matematicas: capacidad inferida del modelo base Qwen3.8-27B, aunque no se documenta explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac con Apple Silicon: el checkpoint de 17,5 GB cabe en equipos con 32 GB de memoria unificada, permitiendo un asistente que responde preguntas sobre imagenes sin depender de la nube.
- Analisis de capturas y documentos escaneados: el codificador de vision permite extraer texto e interpretar graficos o tablas en un flujo local, util para entornos con requisitos de privacidad.
- Prototipado de aplicaciones image-text-to-text en MLX: los desarrolladores pueden integrar el modelo en apps macOS o iOS mediante la libreria mlx y evaluar la calidad del modelo base antes de invertir en infraestructura GPU.
- Generacion asistida de codigo en el editor: con 27B de parametros y cuantizacion de 4 bits, el modelo puede servir de copiloto local en portatiles Apple con memoria unificada suficiente, evitando el envio de codigo a servicios externos.
- Investigacion sobre cuantizacion trellis: la distribucion mixta de 4/5/6 bits por tensor convierte este checkpoint en una referencia para estudiar el impacto de la cuantizacion oQh v2 en calidad y velocidad.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput frente a la decodificacion autoregresiva estandar en el runtime oMLX.
- Despliegue en entornos air-gapped: al ser un checkpoint Apache-2.0 ejecutable en local, encaja en organizaciones que no pueden usar APIs externas por motivos regulatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,5 GB solo para pesos; con overhead de runtime y cache KV, se recomienda un minimo de 24 GB y, de forma realista, 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas (series M1/M2/M3/M4 Pro, Max y Ultra). No es ejecutable en GPUs NVIDIA o AMD con el runtime MLX.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 32 GB o superior; no en GPUs de consumo convencionales con el stack MLX.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (requisito obligatorio); libreria mlx. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La cabeza MTP esta disenada para acelerar la decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ4h-mtp | 27B | no disponible | oQh trellis 4-bit (MLX) | Apache-2.0 | oMLX / MLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors bf16 | Apache-2.0 | Multiples (vLLM, TGI, etc.) |
| Cuantizaciones GGUF de Qwen3.8-27B | 27B | no disponible | GGUF (Q4_K_M, etc.) | Apache-2.0 | llama.cpp, Ollama |

La diferencia principal frente al modelo base es el tamano (17,5 GB frente a ~54 GB en bf16) y la inclusion de la cabeza MTP para decodificacion especulativa. Frente a las cuantizaciones GGUF, este checkpoint esta optimizado para MLX y no es portable a llama.cpp. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el checkpoint.
- Exclusivo del ecosistema MLX (Apple Silicon): no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion a 4/5/6 bits introduce perdida de calidad respecto al modelo base; no se publican evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 27B, no mitigado por la cuantizacion.
- No se informa de los idiomas soportados ni de la longitud de contexto, lo que dificulta planificar aplicaciones multilingues o de contexto largo.
- No hay informacion sobre sesgos, datos de entrenamiento ni fases de alineacion (RLHF/DPO) del modelo base.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado; el tamano del repo (17,5 GB) no debe usarse para inferir el numero de parametros.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen3.8-27B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- oMLX 0.8.8 (release usado para cuantizar): https://github.com/jundot/omlx/releases/tag/v0.8.8
- Licencia: https://huggingface.co/mlx-community/Qwen3.8-27B-oQ4h-mtp/blob/main/LICENSE
