# Jundot/Qwen3.8-Flash-Next-oQ2h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2h-ngram-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot dentro del ecosistema oMLX. El modelo base es una vista previa experimental de la arquitectura que Qwen empleara en su familia Qwen4: un modelo de lenguaje y vision con mezcla de expertos (MoE) de 125.000 millones de parametros totales y 6.000 millones activos, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual). Ademas del transformer, el checkpoint incluye un codificador de vision, un modulo de prediccion multi-token (MTP) de 2.607 millones de parametros y una tabla de embeddings n-gram de 51.200 millones de parametros.

El checkpoint pesa 147,8 GB en disco y almacena los pesos con una mezcla de codigos trellis de 2, 2,5, 3 y 6 bits, junto con capas afines de 4 y 8 bits y la tabla n-gram en BF16. La media efectiva es de 2,819 bits por peso excluyendo la tabla n-gram, o 6,568 bits por peso para el conjunto completo. No es un modelo para usar con cualquier runtime: requiere oMLX 0.8.6rc2 o posterior y el formato oQh trellis v2, y solo funciona en Apple Silicon mediante MLX.

Su relevancia es doble. Por un lado, permite ejecutar en hardware de consumo una arquitectura MoE multimodal de 125.000 millones de parametros con tan solo 45,4 GB de pesos residentes en memoria cuando se activa la descarga de la tabla n-gram a SSD. Por otro, documenta una tecnica de cuantizacion (trellis frente a niveles afines equidistantes) que reduce la divergencia KL respecto al modelo BF16 en torno a un 50-60 % a igualdad de tamano de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision-lenguaje) con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual, modulo MTP y embeddings n-gram |
| Parametros totales | 180.000 millones en el checkpoint (125.744 M de lenguaje, 51.200 M de n-gram, 2.607 M de MTP, 0.449 M de vision); el modelo base declara 125.000 M en el LM |
| Parametros activos | 6.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2, 2,5, 3 y 6 bits con escala por fila; afin 4 bits grupo 64; afin 8 bits grupos 64 y 128; BF16 para la tabla n-gram; media efectiva 2,819 bits/peso (sin n-gram) y 6,568 bits/peso (total) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato oQh trellis v2, libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con dos innovaciones principales en el mecanismo de atencion: Gated DeltaNet, una variante de atencion lineal con estado recurrente y compuertas, y Qwen Sparse Attention (QSA), que reduce el coste cuadratico limitando los pares consulta-clave evaluados. Los flujos residuales tambien incorporan compuertas (Gated Residual). El checkpoint anade un modulo de prediccion multi-token (MTP) de 2.607 millones de parametros, pensado para decodificacion especulativa y generacion de varios tokens por paso, y una tabla de embeddings n-gram de 51.200 millones de parametros que actua como memoria asociativa de secuencias.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card del checkpoint solo describe el proceso de cuantizacion: un planificador oQ asigna bits por tensor y almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, manteniendo el tamano de fichero similar al formato oQe con menor divergencia KL respecto al BF16. La tabla n-gram se conserva en BF16 y puede residir en SSD mediante la opcion SSD N-gram Offload de oMLX, que lee unicamente las filas necesarias por token.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes: el checkpoint incluye el codificador de vision del modelo base.
- Razonamiento y codigo: los benchmarks de divergencia KL del autor incluyen un conjunto de 64 documentos Python, lo que indica soporte de generacion de codigo.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Memoria n-gram de 51.200 millones de parametros para recuperacion asociativa de secuencias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: la model card menciona evaluaciones con thinking desactivado, lo que implica que el modelo base dispone de ese modo.

## Casos de uso

- Inferencia local en Apple Silicon de un MoE de 125.000 millones de parametros: con SSD N-gram Offload los pesos residentes bajan a 45,4 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de 64 GB o superior, algo inviable con el checkpoint BF16 original.
- Asistentes multimodales de escritorio: el codificador de vision integrado permite describir imagenes, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados sin salir del equipo.
- Generacion de codigo en local: el autor mide divergencia KL sobre 64 documentos Python, lo que respalda su uso en autocompletado y generacion de funciones dentro de entornos de desarrollo con requisitos de privacidad.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para comparar trellis frente a afines a igualdad de tamano; el autor publica KL de 0,0685 en Aya y 0,00316 en codigo para esta variante frente a 0,0718 y 0,0034 de la variante con tabla n-gram de 4 bits.
- Evaluacion de arquitecturas hibridas: util para estudiar en la practica el comportamiento de Gated DeltaNet y QSA en tareas de contexto largo, comparandolo con transformers densos.
- Prototipado de decodificacion especulativa: el modulo MTP incluido permite experimentar con generacion multi-token y medir su impacto en latencia sobre MLX.
- Despliegue de bajo consumo energetico: al mantener la tabla n-gram en SSD y usar 2-3 bits en la mayoria de los tensores, el modelo encaja en portatiles Apple de gama alta con consumo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente publica divergencia KL respecto al modelo BF16 en oMLX, con thinking desactivado, sobre 304 documentos en 7 idiomas (Aya) y 64 documentos Python, excluyendo la tabla n-gram y la cabeza MTP.

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL codigo, oQe -> oQh |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 -> 0,0718 (-53 %) | 0,0069 -> 0,0034 (-51 %) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 -> 0,0242 (-60 %) | 0,0021 -> 0,001 (-52 %) |

Esta variante concreta, que solo cambia la tabla n-gram a BF16, obtiene KL Aya de 0,0685 y KL codigo de 0,00316, frente a 0,0718 y 0,0034 de la variante oQ2h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- Pesos residentes con SSD N-gram Offload activado: 45,4 GB (42,3 GiB), a los que se suman la cache KV y los buffers de ejecucion.
- Pesos totales sin descarga a SSD: 147,8 GB (137,6 GiB) en disco; no caben en memoria unificada de consumo.
- Plataforma: exclusivamente Apple Silicon con MLX; requiere oMLX 0.8.6rc2 o posterior. No es compatible con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Memoria unificada recomendada: 64 GB o mas para margen sobre los 42,3 GiB de pesos mas cache KV; 96 GB o 128 GB para contextos largos o lotes mayores.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este checkpoint al estar en formato oQh trellis v2 y libreria MLX.
- Latencia y throughput: el autor indica que la decodificacion es "unos pocos por ciento mas lenta" que el formato oQe; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2h-ngram-mtp (este) | 180.000 M en checkpoint (125.000 M LM, 6.000 M activos) | no disponible | oQh trellis v2, MLX | Qwen Community 1.0 | Hugging Face, requiere oMLX |
| Qwen3.8-Flash-Next-oQ2h-mtp | 180.000 M (tabla n-gram a 4 bits) | no disponible | oQh trellis v2, MLX | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next (BF16) | 125.000 M LM, 6.000 M activos | no disponible | safetensors BF16 | Qwen Community 1.0 | Hugging Face |
| oQe del mismo modelo base | 125.000 M LM (sin n-gram ni MTP en la comparacion de KL) | no disponible | MLX estandar | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento absoluto con modelos de otras familias; la comparacion disponible se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o posterior: versiones anteriores no pueden cargar el formato oQh trellis v2, y ningun otro runtime MLX lo soporta.
- Exclusivo de Apple Silicon: no hay ruta de despliegue en GPU NVIDIA ni en CPU convencional.
- Modelo base experimental: Qwen lo describe como vista previa de la arquitectura Qwen4, por lo que su estabilidad y soporte a largo plazo no estan garantizados.
- Cuantizacion agresiva: 2,819 bits por peso de media en el LM implica perdida de calidad medible (KL de 0,0685 en Aya y 0,00316 en codigo frente al BF16); no es adecuado para tareas que exijan maxima fidelidad.
- La tabla n-gram de 102,4 GB en BF16 exige SSD rapido si se activa el offload; sin el, el modelo no cabe en memoria de consumo.
- Sin datos publicados de sesgos, tasas de alucinacion ni cobertura idiomatica; no se puede evaluar su comportamiento multilingue ni su robustez en dominios sensibles.
- La licencia Qwen Community 1.0 impone condiciones adicionales al uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegarlo en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de calidad.
- El autor advierte de que la decodificacion es ligeramente mas lenta que en oQe, lo que afecta a la latencia en cargas interactivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
