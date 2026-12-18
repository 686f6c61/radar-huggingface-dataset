# Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp es una cuantizacion mixta en formato oQh trellis (oQh v2) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario Jundot en Hugging Face. Se trata de un checkpoint para MLX, la libreria de Apple para ejecutar modelos en silicio propio, y requiere oMLX 0.8.6rc2 o superior para cargarse. El modelo base es un vision-language mixture-of-experts de DeepSeek con 552B parametros en el modelo de lenguaje, 197B en tablas Engram de n-gramas y un modulo MTP de 14B, orientado a tareas de coding-agent, razonamiento de largo horizonte, matematicas de investigacion y tool calling paralelo.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar modelos de escala frontera (763.205B parametros logicos en total) en hardware Apple con memoria unificada, mediante cuantizacion agresiva a 2,5 bits promedio efectivos (3,094 bits/peso excluyendo las tablas Engram, 4,422 bits/peso en el checkpoint completo). El truco clave es mantener las tablas Engram en FP8 original y descargarlas a SSD con la opcion SSD N-gram Offload de oMLX, de modo que solo ocupan 219,1 GB de memoria residente (204,1 GiB) en lugar de los 421,9 GB que ocupa el repositorio en disco.

El pipeline declarado es image-text-to-text, con licencia MIT heredada del modelo fuente. El checkpoint fue actualizado el 2026-12-18 con una re-cuantizacion de los expertos enrutados usando la nueva puntuacion de sensibilidad de capa oQ, que reduce la divergencia KL aproximadamente un 10% manteniendo el mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-language con tablas Engram de n-gramas y cabeza MTP (multi-token prediction) |
| Parametros totales | 763.205B logicos en el checkpoint (551.881B LM + 196.614B Engram + 0.485B vision + 14.225B MTP); metadatos del Hub: 253.431.104.546 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis mixto: trellis 2-bit, 2,5-bit, 3-bit y 6-bit con row scale; MXFP4 grupo 32; affine 8-bit grupo 64; MXFP8 grupo 32; BF16; FP32; Engram en MXFP8 grupo 32 (FP8 original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oQh trellis v2 para MLX (libreria mlx) |
| Bits efectivos por peso | 3,094 excluyendo Engram; 4,422 en el checkpoint completo |
| Tamano del repositorio | 474,9 GB en disco; 421,880 GB / 392,906 GiB de pesos |
| Memoria residente con SSD N-gram Offload | 219,1 GB / 204,1 GiB (mas KV cache y buffers de runtime) |
| Requisito de runtime | oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts vision-language de DeepSeek. El checkpoint incluye el modelo de lenguaje (551.881B parametros logicos), las tablas Engram de n-gramas (196.614B), el codificador de vision (0.485B) y la cabeza MTP (14.225B). Las tablas Engram son un mecanismo de memoria n-grama que el runtime puede descargar a SSD leyendo solo las filas que necesita cada token, lo que permite mantener el checkpoint en disco sin penalizar la memoria residente. La cabeza MTP implementa multi-token prediction, una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion.

La cuantizacion oQh trellis v2 almacena la mayoria de pesos como codigos trellis en lugar de niveles equiespaciados, lo que conserva mas calidad por bit que la cuantizacion affine estandar. El planificador oQ elige los bits por tensor segun su sensibilidad. La distribucion resultante es: trellis 3-bit (64,101% de los pesos logicos, 171,380 GiB), trellis 2,5-bit (5,342%, 11,909 GiB), trellis 2-bit (1,781%, 3,179 GiB), MXFP4 (1,781%, 6,724 GiB), trellis 6-bit (0,679%, 3,626 GiB), BF16 (0,445%, 6,332 GiB), MXFP8 (0,102%, 0,748 GiB), affine 8-bit (0,003%, 0,019 GiB), FP32 (0,006%, 0,158 GiB) y Engram MXFP8 (25,762%, 188,833 GiB). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con resultados reforzados en tareas de coding-agent y matematicas de investigacion segun la model card.
- Generacion y comprension de codigo, con enfasis en flujos de agente de programacion.
- Capacidades de vision: el pipeline declarado es image-text-to-text y el checkpoint incluye el codificador de vision.
- Tool calling y function calling, incluyendo tool calling paralelo que reduce el tiempo total de tarea.
- Razonamiento multi-paso y soporte de agentes.
- Multi-token prediction (MTP) para decodificacion especulativa.
- Memoria n-grama via tablas Engram con descarga selectiva a SSD.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).

## Casos de uso

- Agentes de programacion en produccion: el modelo base esta optimizado para coding-agent y soporta tool calling paralelo, lo que permite integrarlo en pipelines de CI/CD donde el agente ejecuta varias herramientas (lectura de ficheros, ejecucion de tests, consultas a APIs) en paralelo para reducir la latencia end-to-end.
- Asistentes de investigacion matematica: el checkpoint hereda los resultados reforzados en research-math del modelo base, adecuado para entornos donde se necesita razonamiento simbolico de largo horizonte con verificacion por herramientas.
- Analisis de imagenes con contexto textual: al ser un modelo vision-language, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones de texto, por ejemplo en tareas de extraccion de datos de formularios o revision de interfaces.
- Ejecucion local en estaciones de trabajo Apple: con SSD N-gram Offload el modelo cabe en 219,1 GB de memoria unificada, lo que lo hace viable en Mac Studio con memoria alta para prototipado privado sin enviar datos a la nube.
- Evaluacion de calidad de cuantizacion: el checkpoint sirve como referencia para investigadores que comparan oQh trellis frente a oQe affine en el mismo nivel (oQ2.5), con metricas KL medidas sobre Aya (304 documentos, 7 idiomas) y codigo Python (64 documentos).
- Investigacion sobre memoria n-grama: las tablas Engram de 196,614B parametros logicos permiten estudiar mecanismos de recuperacion n-grama y su efecto en la perplejidad sin cargar todo el modelo en RAM.
- Despliegue de agentes multi-herramienta con MTP: la cabeza de multi-token prediction acelera la generacion en flujos de agente donde las respuestas son cortas pero frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta divergencia KL frente a la referencia oQ4e-ngram-mtp (oQ4e con tablas Engram FP8 originales), con thinking desactivado:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Code KL, oQe -> oQh |
|---|---|---|---|
| oQ2.5 | 422,6 GB / 421,9 GB | 0,0995 -> 0,0484 (-51%) | 0,00548 -> 0,00205 (-63%) |

Aya corresponde a 304 documentos en 7 idiomas y Code a 64 documentos Python. Menor KL es mejor. El build oQe de referencia es mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp con las tablas Engram sustituidas por las FP8 originales.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 219,1 GB / 204,1 GiB con SSD N-gram Offload activado, mas KV cache y buffers de runtime. Sin offload, el checkpoint completo ocupa 421,880 GB / 392,906 GiB de pesos.
- GPU recomendadas: no disponible. El checkpoint es exclusivo para MLX (Apple Silicon) y requiere oMLX 0.8.6rc2 o superior; no se ha publicado compatibilidad con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en consumer GPU: no disponible para GPUs de consumo; en Apple Silicon requiere equipos con memoria unificada de al menos 256 GB para margen operativo.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior con la opcion SSD N-gram Offload. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que la decodificacion oQh es "unos pocos por ciento mas lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp | 763,205B logicos (551,881B LM + 196,614B Engram + 14,225B MTP + 0,485B vision) | no disponible | oQh trellis v2 (MLX) | MIT | Hugging Face, 2.221 descargas, 23 likes |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp | mismo modelo base | no disponible | oQe (MLX estandar) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 552B LM + 197B Engram + 14B MTP | no disponible | safetensors (formato original) | MIT | Hugging Face |

La diferencia principal entre el checkpoint oQh y el oQe del mismo nivel es la calidad a igual tamano: oQh reduce la KL un 51% en Aya y un 63% en codigo, a costa de una decodificacion ligeramente mas lenta y de requerir oMLX (el oQe funciona en cualquier motor MLX compatible). Frente al modelo base sin cuantizar, el checkpoint oQh reduce el almacenamiento de 763,205B parametros logicos a 421,880 GB en disco y 219,1 GB residentes con offload.

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el checkpoint.
- Exclusivo de MLX y Apple Silicon: no hay soporte declarado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion a 2,5 bits promedio introduce perdida de calidad medible (KL de 0,0484 en Aya y 0,00205 en codigo frente a la referencia oQ4e), aunque menor que la del build oQe equivalente.
- El checkpoint fue re-cuantizado el 2026-12-18; las descargas anteriores a esa fecha deben repetirse para obtener la mejora de KL del 10%.
- El offload de tablas Engram a SSD depende de la velocidad del almacenamiento; discos lentos pueden degradar la latencia.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplican las advertencias habituales de modelos de lenguaje de gran escala.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, heredada del modelo fuente.
- Los metadatos del Hub indican 253.431.104.546 parametros de pesos completos, cifra que no coincide con los 763,205B logicos de la model card; conviene verificar el conteo real antes de planificar recursos.
- El repositorio ocupa 474,9 GB en disco, lo que exige espacio de almacenamiento considerable incluso con offload.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build oQe de referencia: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request de re-cuantizacion de expertos: https://github.com/jundot/omlx/pull/6554
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
