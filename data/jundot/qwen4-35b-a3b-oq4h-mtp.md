# Jundot/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es un checkpoint cuantizado en formato oQh trellis (oQh v2) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Jundot. El modelo base es un modelo vision-lenguaje de arquitectura mixture-of-experts con 35.038B parametros en el modelo de lenguaje y 3B activos por token, que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y streams con Gated Residual. El checkpoint incluye el modelo de lenguaje, un modulo de n-gram embedding de 20.480B parametros logicos, el codificador de vision (0.447B) y una cabeza de multi-token prediction (MTP) de 0.859B.

La relevancia de esta publicacion esta en la cuantizacion: oQh almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, lo que permite mantener mas calidad por bit que el formato oQe a igual tamano de fichero. El promedio efectivo es de 4.932 bits por peso sin la tabla de n-gram embedding y 4.956 bits por peso para el checkpoint completo. El repositorio ocupa 35.2 GB, de los cuales la tabla de n-gram embedding son 12.8 GB que pueden mantenerse en SSD mediante SSD N-gram Offload en oMLX.

El checkpoint esta pensado para el motor oMLX (0.8.6rc2 o posterior) sobre Apple Silicon. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet y Qwen Sparse Attention (QSA), streams con Gated Residual; incluye codificador de vision y cabeza MTP |
| Parametros totales | 56.823B logicos en el checkpoint completo (35.038B en el modelo de lenguaje, 20.480B en n-gram embedding, 0.447B en vision, 0.859B en MTP) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis v2 con planificador de bits por tensor: trellis 4/5/6-bit con escala por fila, affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupos 64 y 128, BF16, y n-gram affine 4-bit grupo 32. Promedio efectivo 4.956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato oQh trellis v2), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-lenguaje con 35B parametros totales y 3B activos que combina Gated DeltaNet (atencion lineal recurrente) con Qwen Sparse Attention (QSA) y emplea streams con Gated Residual. El checkpoint anade una tabla de n-gram embedding de 20.480B parametros logicos y una cabeza de multi-token prediction de 0.859B que permite decodificacion especulativa en el propio modelo.

La cuantizacion se ha realizado con la herramienta oQ de oMLX en formato oQh trellis v2. El planificador oQ elige el numero de bits por tensor; la distribucion resultante concentra el 32.596% de los pesos logicos en trellis 5-bit (10.851 GiB) y el 24.093% en trellis 4-bit (6.427 GiB), con un 36.042% en n-gram embedding affine 4-bit grupo 32 (11.921 GiB). Solo un 0.827% de los pesos permanece en BF16. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo multimodal image-text-to-text, segun el pipeline declarado.
- Procesamiento de imagenes combinado con texto mediante el codificador de vision incluido (0.447B parametros).
- Decodificacion especulativa nativa mediante la cabeza MTP de 0.859B parametros.
- Memoria estadistica de n-gramas mediante la tabla de n-gram embedding de 20.480B parametros logicos.
- Gestion de secuencias largas con atencion lineal Gated DeltaNet combinada con Qwen Sparse Attention.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint esta disenado para oMLX 0.8.6rc2 o posterior y cabe en memoria unificada de equipos Mac de gama alta, con 22.4 GB / 20.9 GiB de pesos en memoria al activar SSD N-gram Offload, lo que permite ejecutar un modelo MoE de 35B con vision en un portatil o Mac Studio.
- Analisis de documentos con imagenes: el modelo puede recibir imagenes y texto (pipeline image-text-to-text) para extraer informacion de capturas, graficos o formularios en flujos locales sin enviar datos a la nube.
- Asistente de codigo en local: el checkpoint reporta una divergencia KL frente al BF16 de 0.00673 en un conjunto de 64 documentos Python, frente a 0.00963 del formato oQe, lo que indica que mantiene calidad suficiente para autocompletado y generacion de codigo en entornos sin GPU dedicada.
- Despliegue con presupuesto de memoria ajustado: gracias a la tabla de n-gram offload en SSD, se puede mantener la calidad de un modelo de 35B activos 3B con solo 22.4 GB de memoria ocupada por pesos, liberando VRAM para cache KV y buffers en contextos largos.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite integrar y evaluar decodificacion especulativa propia en oMLX sin entrenar un draft model independiente.
- Evaluacion comparativa de cuantizacion: para investigadores que quieran medir el impacto de la cuantizacion trellis frente a affine, el checkpoint publica divergencia KL por nivel (oQ2 a oQ6) sobre Aya (304 documentos en 7 idiomas) y codigo Python, sirviendo como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si publica divergencia KL frente al modelo BF16 en oMLX (menor es mejor), sobre Aya (304 documentos en 7 idiomas) y codigo (64 documentos Python), con thinking desactivado:

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL codigo, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 (este checkpoint) | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

## Requisitos de hardware

- Pesos en memoria: 22.4 GB / 20.9 GiB con SSD N-gram Offload activado. Sin el offload, el checkpoint completo ocupa 35.205 GB / 32.787 GiB; la cache KV y los buffers de ejecucion van adicionalmente.
- Plataforma: unicamente Apple Silicon, al requerir MLX y oMLX 0.8.6rc2 o posterior.
- El offload de n-gram libera 12.8 GB / 11.921 GiB de memoria al dejar la tabla de n-gramas en SSD y leer solo las filas necesarias por token.
- Despliegue: exclusivamente mediante oMLX; el formato oQh trellis v2 no es compatible con otros motores MLX (el formato oQe si lo es, pero esta publicacion usa oQh).
- Latencia y throughput: no disponible. La model card indica que la decodificacion es "unos pocos por ciento mas lenta que oQe", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 56.823B logicos (35.038B LM + 20.480B n-gram + 0.447B vision + 0.859B MTP) / 3B | no disponible | KL Aya 0.0672, KL codigo 0.00673 frente a BF16 (oQh, nivel oQ4) | Apache 2.0 | Hugging Face, solo oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Referencia BF16 (KL 0) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B oQe oQ4 (formato affine) | Mismo modelo base | no disponible | KL Aya 0.0869, KL codigo 0.00963 | Apache 2.0 | Cualquier motor MLX compatible con el modelo |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato oQh trellis v2 solo se carga en oMLX 0.8.6rc2 o posterior; versiones anteriores de oMLX no pueden cargarlo y otros motores MLX (llama.cpp, vLLM, TGI) no lo soportan.
- Seguridad: en oMLX 0.8.6rc2 hay que activar Trust Remote Code antes de cargar el modelo, porque el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio. Desde oMLX 0.8.6 este paso ya no es necesario.
- Divergencia respecto al BF16: la cuantizacion introduce una KL de 0.0672 en Aya y 0.00673 en codigo, lo que puede degradar respuestas en tareas sensibles a precision numerica o de baja frecuencia en el entrenamiento.
- Memoria: los 22.4 GB de pesos en memoria con offload no incluyen la cache KV ni los buffers de ejecucion; contextos muy largos pueden superar la memoria unificada disponible en equipos de 32 GB.
- Idiomas soportados: no disponible en la informacion proporcionada, por lo que no se puede garantizar rendimiento en castellano sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no se publica informacion especifica del modelo base ni de esta cuantizacion sobre sesgos o tasa de alucinacion; debe evaluarse empiricamente antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base y de las dependencias de oMLX.
- El checkpoint es una cuantizacion de terceros (autor Jundot), no del equipo de Qwen; el soporte y las actualizaciones dependen del mantenedor del repositorio.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Release de oMLX 0.8.6rc2: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
