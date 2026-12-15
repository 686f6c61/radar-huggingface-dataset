# Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp es un checkpoint cuantizado en formato oQh trellis del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Jundot bajo licencia MIT. El modelo base es un mixture-of-experts vision-language de DeepSeek con 552B de parametros en el modelo de lenguaje, 197B en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B, orientado a tareas de coding-agent, razonamiento de largo horizonte y matematicas de investigacion.

La cuantizacion oQh almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, con un planificador que asigna bits por tensor. El checkpoint completo ocupa 421,9 GB en disco, con una media efectiva de 3,094 bits/peso excluyendo las tablas Engram y 4,422 bits/peso para el conjunto completo. Las tablas Engram se mantienen en FP8 original (202,8 GB) y pueden residir en SSD mediante la opcion SSD N-gram Offload de oMLX, reduciendo la memoria residente a 219,1 GB / 204,1 GiB.

Es relevante porque permite ejecutar un modelo de 763B parametros logicos en hardware Apple Silicon mediante MLX con una perdida de calidad medida frente a la referencia FP8 (KL de 0,0548 en Aya y 0,00227 en codigo, frente a 0,0995 y 0,00548 del build oQe equivalente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts vision-language con tablas Engram de n-gramas y modulo MTP |
| Parametros totales | 763,205B logicos (551,881B LM + 196,614B Engram + 0,485B vision + 14,225B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2/2.5/3/6-bit, MXFP4, MXFP8, Affine 8-bit, BF16, FP32; media efectiva 3,094 bits/peso sin Engram, 4,422 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), formato oQh trellis v2 |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts vision-language que integra un modelo de lenguaje de 551,881B parametros, un encoder de vision de 0,485B, tablas Engram de n-gramas de 196,614B y una cabeza de multi-token prediction de 14,225B. La arquitectura exacta (numero de expertos, capas, dimensiones) no esta disponible en la informacion proporcionada. El checkpoint incluye el modelo de lenguaje, las tablas Engram, el encoder de vision y la cabeza MTP.

La cuantizacion oQh, desarrollada en el proyecto oMLX, sustituye los niveles equiespaciados por codigos trellis para conservar mas calidad por bit. La distribucion de bits incluye 489,224B en trellis 3-bit (64,1% de los pesos logicos), 40,769B en trellis 2,5-bit, 13,590B en trellis 2-bit, 13,590B en MXFP4, 5,180B en trellis 6-bit y 196,614B en Engram MXFP8. El decodificado es unos pocos por ciento mas lento que el formato oQe. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento de largo horizonte.
- Codigo orientado a agentes de programacion.
- Matematicas de investigacion.
- Vision: pipeline image-text-to-text con encoder de vision incluido.
- Tool calling en paralelo, que reduce el tiempo total de tarea.
- Capacidades de agente y razonamiento multi-paso.
- Multi-token prediction mediante la cabeza MTP incluida.
- Tablas Engram de n-gramas para memoria asociativa de secuencias.
- Capacidades multilingues: no disponible (la evaluacion Aya cubre 7 idiomas, pero no se detalla el soporte del modelo).

## Casos de uso

- Agentes de programacion autonoma: el modelo esta optimizado para coding-agent y tool calling en paralelo, lo que permite ejecutar pipelines de edicion de codigo con multiples llamadas a herramientas en una sola tarea y reducir el tiempo extremo a extremo.
- Razonamiento matematico de investigacion: los resultados del autor indican mejoras en research-math frente a DeepSeek-V4.1-Flash-1017, adecuado para asistencia en derivaciones y comprobacion de resultados.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y el encoder de vision permiten procesar capturas, diagramas y documentos escaneados junto con texto.
- Inferencia local en Apple Silicon: el formato MLX y la opcion SSD N-gram Offload permiten ejecutar el modelo en equipos con memoria unificada alta manteniendo las tablas Engram en SSD.
- Tareas de largo horizonte: el modelo esta orientado a tareas con muchos pasos encadenados, como refactorizaciones extensas o investigacion multi-fuente.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de tecnicas trellis frente a FP8 en un modelo de gran escala.
- Despliegue con MTP: la cabeza de multi-token prediction puede acelerar la generacion especulativa en entornos compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona unicamente metricas de divergencia KL frente al build oQ4e con tablas Engram FP8 original:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2.5 | 422,6 GB / 421,9 GB | 0,0995 -> 0,0548 (-45%) | 0,00548 -> 0,00227 (-59%) |

Aya comprende 304 documentos en 7 idiomas y Code 64 documentos Python, con thinking desactivado.

## Requisitos de hardware

- Memoria residente: 219,1 GB / 204,1 GiB con SSD N-gram Offload activado; el cache KV y los buffers de runtime se suman a esa cifra.
- Sin SSD N-gram Offload, las tablas Engram (202,8 GB) deben residir en memoria, elevando el requisito por encima de 400 GB.
- Tamano en disco: 421,9 GB (392,906 GiB).
- GPU recomendadas: no disponible. El checkpoint esta en formato MLX y requiere Apple Silicon con memoria unificada; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; el volumen de memoria lo descarta para GPUs de consumo convencionales.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (obligatorio para el formato oQh v2); versiones anteriores no pueden cargarlo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que el decodificado es unos pocos por ciento mas lento que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp | 763,2B logicos | no disponible | oQh trellis, MLX | MIT | KL Aya 0,0548; KL Code 0,00227 |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp | 763,2B logicos | no disponible | oQe, MLX | MIT | Mismo tamano (422,6 GB); KL Aya 0,0995; KL Code 0,00548 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | safetensors | MIT | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no cargan el formato oQh v2.
- El requisito de memoria (219,1 GiB residentes con offload) limita el despliegue a equipos Apple Silicon de gama muy alta.
- El decodificado es unos pocos por ciento mas lento que el formato oQe.
- La cuantizacion introduce divergencia respecto a la referencia FP8 (KL 0,0548 en Aya y 0,00227 en codigo); no es equivalente al modelo sin cuantizar.
- Las tablas Engram en SSD implican lecturas por token que pueden afectar la latencia segun el almacenamiento.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, longitud de contexto ni idiomas soportados.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y conviene verificar el LICENSE del repositorio.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
