# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3h-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver bajo el identificador de Hugging Face `chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3h-fp16-mtp`. Se trata de un checkpoint cuantizado con la herramienta oQ (oMLX v0.8.5), pensado para su uso con la libreria MLX en hardware Apple Silicon. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, aunque el checkpoint cuantizado contiene 28.149 millones de parametros reales almacenados.

La particularidad de esta publicacion es su esquema de cuantizacion mixta de precision: combina pesos en 4, 5, 6 y 8 bits con capas en FP16 y FP32, ademas de una tabla de embeddings N-gram de 20.480 millones de parametros cuantizada a 4 bits. El resultado es un checkpoint de 31,7 GB que promedia 9,022 bits por peso en el conjunto completo, o 19,763 bits por peso excluyendo la tabla N-gram. Incorpora tambien una cabeza MTP (multi-token prediction) de 0,859 mil millones de parametros y un modulo de vision de 0,447 mil millones.

Es relevante ahora porque demuestra un patron de cuantizacion mixta agresiva orientada a despliegue local en Mac, donde la memoria unificada es el recurso critico y la precision por capa se ajusta segun la sensibilidad de cada tensor. No obstante, la informacion publicada por el autor es exclusivamente tecnica sobre el proceso de cuantizacion: no incluye model card descriptiva, benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y modulo de vision |
| Parametros totales | 28.149.086.867 (checkpoint cuantizado); modelo base nominal 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8-bit (grupo 64 y 128), FP16, FP32, U32, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 9,022 (checkpoint completo); 19,763 excluyendo tabla N-gram |
| Tamano del repo | 31,7 GB (29,565 GiB de tensores) |
| Componentes | LM 6,363B (16,673 GB), N-gram 20,480B (12,800 GB), vision 0,447B (1,786 GB), MTP 0,859B (0,485 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) identificado en los tags como `qwen4_moe`, con una cabeza de prediccion multi-token (MTP) y un modulo de vision integrado. El checkpoint cuantizado distribuye los pesos en varios formatos: la mayor parte de los pesos logicos (20.480B, el 72,757% del total) corresponde a una tabla de embeddings N-gram cuantizada a 4 bits con grupo 32, que ocupa 11,921 GiB. El resto del modelo de lenguaje (6,363B) se almacena en una mezcla de precisiones que va de 4 a 8 bits, con pequenas porciones en FP16 (0,055B) y FP32 (0,447B), y 3,506B en formato U32 (12,457% de los pesos, 13,062 GiB).

La cuantizacion se realizo con oQ (oMLX v0.8.5), una herramienta de cuantizacion mixta que asigna precision por tensor segun su sensibilidad. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. Tampoco se documenta en la informacion proporcionada ninguna innovacion de atencion o decodificacion especulativa mas alla de la presencia de la cabeza MTP, que en modelos de esta familia suele emplearse para decodificacion especulativa o prediccion multi-token.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de gran escala; el checkpoint conserva la cabeza de lenguaje completa.
- Procesamiento de vision: incluye un modulo de vision de 0,447B de parametros, lo que sugiere capacidades multimodales imagen-texto (sin confirmar en la informacion).
- Prediccion multi-token: incorpora una cabeza MTP de 0,859B, orientada a decodificacion especulativa o generacion acelerada.
- Embeddings N-gram a gran escala: la tabla N-gram de 20.480B parametros es una capacidad estructural del modelo base, no un componente opcional.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint esta en formato MLX y cabe en equipos con memoria unificada de 32 GB o mas, lo que permite ejecutar un modelo MoE de gran escala en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite experimentar con tareas imagen-texto en local, util para demos y pruebas de concepto antes de pasar a infraestructura en la nube.
- Investigacion sobre cuantizacion mixta: el checkpoint es un caso de estudio de como oQ distribuye precision por tensor; sirve para comparar calidad frente a cuantizaciones uniformes de 4 u 8 bits.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir el impacto de la prediccion multi-token en latencia y throughput dentro del ecosistema MLX.
- Generacion de texto asistida en local: para tareas de redaccion, resumen o extraccion de informacion en entornos con requisitos de privacidad, donde no se quiere enviar datos a la nube.
- Benchmarking de hardware Apple: util para medir throughput y latencia de un MoE cuantizado en chips M-series y comparar con alternativas GGUF en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 29,565 GiB de tensores y el repo 31,7 GB; se recomienda al menos 32 GB de memoria unificada, con 48-64 GB para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max, M2/M3 Ultra). No esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: si, en equipos Apple con 32 GB o mas de memoria unificada; no en GPU de consumo con 24 GB o menos.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-fp16-mtp | 28,149B (cuantizado) | no disponible | safetensors MLX | no disponible | Hugging Face |
| Modelo base Qwen4-35B-A3B | ~35B (nominal) | no disponible | no disponible | no disponible | no disponible |
| Cuantizaciones GGUF equivalentes | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta licencia, idiomas, contexto ni uso previsto; no se puede confirmar si el uso comercial esta permitido.
- El checkpoint es una cuantizacion mixta agresiva (9,022 bits por peso en el total), lo que puede degradar la calidad frente al modelo base en tareas sensibles a la precision.
- La tabla N-gram de 20.480B parametros domina el almacenamiento (72,757% de los pesos logicos) y esta a 4 bits, lo que puede afectar a la calidad de los embeddings.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin conversion.
- Riesgo de alucinacion: inherente a los LLM; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la informacion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- La fecha de creacion (2026-12-04) y la ausencia de documentacion sugieren que se trata de una publicacion experimental.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3h-fp16-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
