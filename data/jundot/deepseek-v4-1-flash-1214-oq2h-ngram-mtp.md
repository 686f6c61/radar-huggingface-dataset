# Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) de deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo vision-lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por DeepSeek. La cuantizacion la ha realizado el usuario Jundot mediante la herramienta oQ de oMLX, un motor de inferencia para Apple Silicon basado en MLX. El modelo base parte de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con mejoras en tareas de coding-agent, razonamiento de largo horizonte, matematicas de investigacion y llamada paralela a herramientas.

El checkpoint es relevante porque comprime un modelo de 552B parametros en el language model (mas 197B de tablas Engram n-gram, un encoder de vision de 0,485B y una cabeza MTP de 14,2B) hasta una media efectiva de 2,686 bits/peso excluyendo las tablas Engram, o 4,119 bits/peso para el checkpoint completo. El almacenamiento total es de 393,0 GB / 366,0 GiB, y con la opcion SSD N-gram Offload de oMLX los pesos residentes en memoria bajan a 190,2 GB / 177,2 GiB, lo que permite ejecutar el modelo en equipos Apple Silicon de memoria unificada muy alta.

La cuantizacion emplea codigos trellis en lugar de niveles equiespaciados, con un planificador oQ que asigna bits por tensor, y conserva las tablas Engram en su formato original FP8 (MXFP8, grupo 32). Segun el autor, frente al formato oQe de igual nivel (oQ2), la divergencia KL baja un 58% en el conjunto Aya (304 documentos en 7 idiomas) y un 75% en codigo (64 documentos Python), con un coste de decodificacion de apenas unos puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) vision-lenguaje, con tablas Engram n-gram y cabeza MTP (multi-token prediction) |
| Parametros totales | 763,205B logicos en el checkpoint (551,881B language model + 196,614B tablas Engram + 14,225B MTP head + 0,485B vision) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2,5-bit, 3-bit y 6-bit (row scale), MXFP4 (grupo 32), MXFP8 (grupo 32), affine 8-bit (grupo 64), BF16 y FP32; media efectiva de 4,119 bits/peso en el checkpoint completo (2,686 bits/peso excluyendo Engram) |
| Idiomas soportados | No disponible (la evaluacion Aya cubre 7 idiomas) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors en formato oQh trellis v2 (requiere oMLX 0.8.6rc2 o superior) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de vision y lenguaje: 551,881B parametros logicos en el language model, 0,485B en el encoder de vision, 14,225B en la cabeza MTP y 196,614B en las tablas Engram n-gram. Las tablas Engram son un mecanismo de memoria n-gram que almacena asociaciones de secuencias; en este checkpoint se mantienen en su formato original FP8 (MXFP8, grupo 32) en lugar de cuantizarse a 4-bit affine, lo que ocupa 202,758 GB / 188,833 GiB en disco pero puede residir en SSD con la opcion SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token.

La cuantizacion oQh trellis v2 distribuye los bits de forma no uniforme: 122,306B pesos logicos en trellis 2-bit (2,01 bits/peso), 285,380B en trellis 2,5-bit (2,51 bits/peso), 135,895B en trellis 3-bit (3,01 bits/peso), 13,590B en MXFP4 (4,25 bits/peso), 5,180B en trellis 6-bit (6,01 bits/peso), 3,399B en BF16 y 0,779B en MXFP8, entre otras categorias. El planificador oQ decide los bits por tensor y el codificador trellis sustituye niveles equiespaciados por codigos que conservan mas calidad por bit. El modelo base se entreno con datos no detallados en la informacion disponible; la model card no indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El checkpoint fue re-cuantizado el 2026-12-18 con una nueva puntuacion de sensibilidad de capa oQ, que reduce la divergencia KL un 17% en Aya y un 28% en codigo respecto a la version anterior.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con mejoras especificas del base DeepSeek-V4.1-Flash-1214 en tareas de investigacion y matematicas.
- Generacion de codigo y tareas de coding-agent.
- Llamada paralela a herramientas (parallel tool calling), que segun el autor acorta el tiempo de extremo a extremo de las tareas.
- Capacidades de vision: el checkpoint incluye el encoder de vision (0,485B parametros) y el pipeline declarado es image-text-to-text.
- Prediccion multi-token (MTP) mediante una cabeza dedicada de 14,225B parametros, util para decodificacion especulativa.
- Memoria n-gram mediante tablas Engram de 196,614B parametros logicos, con offload a SSD en oMLX.
- Multilingue: la evaluacion Aya cubre 7 idiomas, aunque la lista oficial de idiomas no esta disponible.
- Modo thinking: la evaluacion de calidad se realizo con thinking desactivado; no se detallan mas capacidades de razonamiento explicito.

## Casos de uso

- Coding-agent en produccion: el modelo soporta llamada paralela a herramientas y esta optimizado para tareas de agente de codigo; puede integrarse en pipelines que requieran ejecutar varias herramientas en paralelo para reducir latencia de extremo a extremo.
- Asistente de investigacion matematica: el base incorpora mejoras en research-math, por lo que es adecuado para resolver problemas matematicos complejos con razonamiento de largo horizonte y uso de herramientas de calculo.
- Analisis de documentos con imagenes: al incluir encoder de vision y pipeline image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion estructurada.
- Generacion de codigo asistida con contexto largo: la combinacion de MTP y tablas Engram n-gram permite manejar contexto extenso y acelerar la decodificacion mediante prediccion multi-token.
- Despliegue local en Apple Silicon de gran memoria: con SSD N-gram Offload los pesos residentes bajan a 190,2 GB / 177,2 GiB, lo que hace viable ejecutar un MoE de 552B en estaciones de trabajo Mac con memoria unificada muy alta.
- Evaluacion comparativa de cuantizacion: como checkpoint oQ2h con metricas KL publicadas frente a oQe (Aya y codigo), sirve para estudiar el compromiso calidad-tamano en cuantizacion de MoE de gran escala.
- Servicio de atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas y llamadas a herramientas para consultar sistemas internos, aunque el contexto maximo no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta divergencia KL frente a la referencia oQ4e-ngram-mtp (oQ4e con tablas Engram FP8 originales):

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 393,1 GB / 393,0 GB | 0,169 -> 0,0716 (-58%) | 0,0128 -> 0,00314 (-75%) |

Aya comprende 304 documentos en 7 idiomas y Code 64 documentos Python, ambos con thinking desactivado. La build oQe de referencia es mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp con sus tablas Engram sustituidas por las FP8 originales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 190,2 GB / 177,2 GiB de pesos residentes con SSD N-gram Offload activado (las tablas Engram de 202,8 GB permanecen en SSD); sin offload, el checkpoint completo ocupa 393,0 GB / 366,0 GiB. La KV cache y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: el checkpoint es MLX y esta pensado para Apple Silicon con memoria unificada muy alta (no se especifican modelos concretos de Mac en la informacion disponible).
- Compatibilidad con GPU consumer: no es viable en GPUs consumer de 24-48 GB por el tamano del modelo; no se documenta soporte para CUDA.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (las versiones anteriores no cargan el formato oQh trellis v2). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion es unos pocos por ciento mas lenta que oQe, y que la cabeza MTP y el offload a SSD pueden afectar al rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp (este) | 763,205B logicos (551,881B LM + 196,614B Engram + 14,225B MTP + 0,485B vision) | No disponible | MLX oQh trellis v2, 4,119 bits/peso | MIT | Hugging Face, requiere oMLX >= 0.8.6rc2 |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp | Mismo base | No disponible | MLX oQe estandar | MIT (segun base) | Hugging Face, cualquier motor MLX compatible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Mismo base en precision original | No disponible | Pesos originales del base | MIT | Hugging Face |

La diferencia principal entre este checkpoint y la build oQ2e es el formato: oQh usa codigos trellis y requiere oMLX, mientras que oQe usa el formato MLX estandar y es compatible con cualquier motor MLX. A igual nivel oQ2 y tamano practicamente identico (393,0 GB frente a 393,1 GB), oQh reduce la KL un 58% en Aya y un 75% en codigo.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh trellis v2.
- El checkpoint fue re-cuantizado el 2026-12-18; las descargas anteriores a esa fecha deben repetirse para obtener la mejora de KL.
- Tamano muy elevado: 393,0 GB / 366,0 GiB en disco y 190,2 GB / 177,2 GiB residentes incluso con SSD N-gram Offload, mas KV cache y buffers.
- La decodificacion es unos pocos por ciento mas lenta que el formato oQe.
- Las tablas Engram se mantienen en FP8 (202,8 GB) en lugar de cuantizarse; sin offload a SSD el requisito de memoria se dispara.
- No hay resultados de benchmarks estandar publicados en la informacion disponible; la unica evaluacion es KL frente a una referencia interna.
- La longitud de contexto, los parametros activos y la lista oficial de idiomas no estan disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser una cuantizacion de 2,686 bits/peso efectivos (excluyendo Engram), cabe esperar degradacion adicional respecto al modelo base, aunque no cuantificada en tareas de seguridad o sesgo.
- Licencia MIT, heredada del modelo base; permite uso comercial segun los terminos de MIT, pero deben revisarse las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de cuantizacion oQh trellis: https://github.com/jundot/omlx/pull/6211
- PR de sensibilidad de capa oQ: https://github.com/jundot/omlx/pull/6554
