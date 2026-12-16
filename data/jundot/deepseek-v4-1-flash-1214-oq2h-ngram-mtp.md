# Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp es un checkpoint cuantizado en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Jundot. Se trata de un modelo de vision-lenguaje de arquitectura mixta de expertos (MoE) con 552B parametros en el modelo de lenguaje, 197B en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B, lo que da un total logico de 763.205B parametros.

La relevancia de este checkpoint es que aplica cuantizacion mixta de precision (oQ) en formato trellis oQh, alcanzando 4.119 bits/peso de media para el checkpoint completo (2.686 bits/peso excluyendo las tablas Engram). Esto permite ejecutar un modelo de esta escala en hardware Apple Silicon mediante la libreria oMLX, con la opcion de mantener las tablas Engram en SSD (SSD N-gram Offload), reduciendo la memoria residente a 190.2 GB / 177.2 GiB.

El modelo esta disenado para tareas de image-text-to-text, con mejoras en agentes de codigo, razonamiento de largo horizonte, matematicas de investigacion y llamadas a herramientas en paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) vision-lenguaje con tablas Engram de n-gramas y modulo MTP |
| Parametros totales | 763.205B logicos (551.881B LM + 196.614B Engram + 0.485B vision + 14.225B MTP); 246.211.658.786 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit (row scale), MXFP4 group 32, MXFP8 group 32, Affine 8-bit group 64, BF16, FP32; media efectiva 4.119 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (formato oQh trellis v2) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una version mejorada sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. Emplea una arquitectura MoE con un modulo de lenguaje de 552B parametros, un encoder de vision de 0.485B, tablas Engram de n-gramas de 197B (almacenadas en MXFP8 group 32 en este checkpoint, 188.833 GiB) y una cabeza MTP de 14.225B para decodificacion especulativa con prediccion de multiples tokens.

La cuantizacion oQh almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, lo que conserva mas calidad por bit. El planificador oQ elige los bits por tensor. Segun la model card, la decodificacion es unos pocos por ciento mas lenta que en oQe. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte.
- Generacion de codigo y tareas de agentes de codigo.
- Matematicas de investigacion.
- Capacidades de vision (pipeline image-text-to-text, encoder de vision incluido).
- Llamadas a herramientas en paralelo (parallel tool calling), que reducen el tiempo total de tarea.
- Prediccion de multiples tokens (MTP) para decodificacion especulativa.
- Tablas Engram de n-gramas para modelado de secuencias largas.
- Capacidades multilingues: no disponible en la informacion proporcionada (la evaluacion Aya usa 304 documentos en 7 idiomas, pero no se detallan los idiomas).

## Casos de uso

- Agentes de codigo autonomos: el modelo soporta llamadas a herramientas en paralelo y razonamiento multi-paso, adecuado para pipelines que editan repositorios y ejecutan comandos.
- Asistencia en investigacion matematica: mejoras declaradas en research-math lo hacen util para demostraciones y verificacion simbolica asistida.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas y PDF renderizados.
- Tareas de largo horizonte: la combinacion de contexto extendido (no cuantificado en la ficha) y tablas Engram favorece flujos de trabajo con muchas iteraciones.
- Despliegue local en Apple Silicon: gracias al formato MLX y al SSD N-gram Offload, se puede ejecutar en estaciones Mac con memoria unificada amplia sin cargar las tablas Engram en RAM.
- Evaluacion comparativa de cuantizaciones: util para investigadores que miden el impacto de trellis frente a affine en modelos MoE grandes (KL de 0.0867 en Aya y 0.00437 en codigo frente a oQe).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta divergencia KL frente a la referencia oQ4e-ngram-mtp:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 393.1 GB / 393.0 GB | 0.169 -> 0.0867 (-49%) | 0.0128 -> 0.00437 (-66%) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 190.2 GB / 177.2 GiB con SSD N-gram Offload activado (las tablas Engram de 202.8 GB permanecen en SSD); el tamano completo del repo es de 393.0 GB / 366.012 GiB.
- GPU recomendadas: no disponible de forma explicita; el formato MLX esta orientado a Apple Silicon (memoria unificada de al menos ~192 GB para el modo con offload).
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere equipos Apple Silicon de gama alta con memoria unificada amplia.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (obligatorio para cargar el formato oQh trellis v2). Otros motores MLX no pueden cargar este formato; el formato oQe equivalente (mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp) si es compatible con motores MLX estandar.
- Latencia y throughput: no disponible; la model card indica que la decodificacion es unos pocos por ciento mas lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp | 763.205B logicos (552B LM) | no disponible | MIT | MLX oQh trellis | Cuantizacion trellis, requiere oMLX 0.8.6rc2+ |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp | mismo modelo base | no disponible | MIT (heredada) | MLX oQe | Compatible con motores MLX estandar; referencia de calidad |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | mismo modelo base | no disponible | MIT | safetensors originales | Checkpoint sin cuantizar |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o posterior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- No es compatible con otros motores MLX distintos de oMLX para este formato concreto.
- El checkpoint completo ocupa 393.0 GB en disco; el modo con offload necesita 190.2 GB de memoria residente mas KV cache y buffers de ejecucion.
- La decodificacion es unos pocos por ciento mas lenta que en oQe.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados no especificados; la evaluacion Aya cubre 7 idiomas pero no se listan.
- Licencia MIT, permisiva para uso comercial, heredada del modelo base.
- Los datos de entrenamiento y los parametros activos no estan disponibles, lo que dificulta evaluar el coste real de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de formato oQh trellis: https://github.com/jundot/omlx/pull/6211
