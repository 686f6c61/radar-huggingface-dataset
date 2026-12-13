# Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-ngram-mtp es una cuantizacion mixta en formato oQh trellis del modelo Qwen4-35B-A3B de Qwen (Alibaba), un modelo de mezcla de expertos (MoE) multimodal de tipo vision-lenguaje con 35.000 millones de parametros totales y 3.000 millones activos. El checkpoint lo publica el usuario Jundot y esta pensado para ejecutarse con el motor oMLX (a partir de la version 0.8.6rc2) sobre hardware Apple Silicon. Incorpora ademas una tabla de embeddings n-gram de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones, lo que eleva el total logico del checkpoint a 56.823 millones de parametros.

La innovacion principal no esta en el modelo base, sino en el esquema de cuantizacion: oQh almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, lo que permite conservar mas calidad por bit a niveles bajos. Segun la model card, a nivel oQ3 el checkpoint reduce la divergencia KL respecto al modelo BF16 en un 42% (conjunto Aya) y un 49% (codigo) frente al esquema anterior oQe, con un tamano practicamente identico.

Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de 35B con ventana de contexto amplia en memoria unificada de un Mac, manteniendo la tabla n-gram en SSD mediante la opcion SSD N-gram Offload de oMLX. El coste en memoria residente de pesos se situa en 18,2 GB (16,9 GiB) con esa opcion activada, a lo que hay que sumar la cache KV y los buffers de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y modulo MTP |
| Parametros totales | 27.023.387.355 en safetensors publicados; 56.823B logicos segun desglose de la model card (35.038B LM + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 3, 3.5, 4 y 6 bits con escala por fila; affine 4, 6 y 8 bits con grupo 64; affine 8 bits con grupo 128; BF16 para la tabla n-gram y pesos residuales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato oQh trellis v2, libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal que combina capas de atencion con Qwen Sparse Attention (QSA) y capas lineales del tipo Gated DeltaNet, ademas de flujos residuales con compuertas (Gated Residual streams). El checkpoint incluye el codificador de vision (0.447B de parametros), la cabeza de prediccion multi-token (0.859B), el modelo de lenguaje (35.038B) y una tabla de embeddings n-gram de 20.480B que actua como memoria asociativa externa para mejorar la prediccion de siguientes tokens.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card solo describe el proceso de cuantizacion: el planificador oQ asigna bits por tensor segun su sensibilidad, y el codificador trellis sustituye los niveles uniformes por codigos que preservan mas informacion por bit. La tabla n-gram se mantiene en BF16 original en lugar de cuantizarse a affine 4 bits, lo que aumenta el tamano en disco pero permite dejarla en SSD sin coste de memoria residente. El promedio efectivo es de 3,997 bits por peso excluyendo la tabla n-gram, y 8,323 bits por peso para el checkpoint completo.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el checkpoint incluye el codificador de vision.
- Prediccion multi-token (MTP) para decodificacion especulativa interna y mayor velocidad de generacion.
- Memoria n-gram externa de 20.000 millones de parametros que puede residir en SSD y consultarse por filas.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (la model card menciona un conjunto de evaluacion Aya de 304 documentos en 7 idiomas, pero no detalla los idiomas soportados por el modelo).
- Modo thinking: la model card indica que las evaluaciones se hicieron con thinking desactivado, lo que sugiere que el modelo base dispone de ese modo.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX 0.8.6rc2 o superior y ocupa 18,2 GB de pesos residentes con SSD N-gram Offload, lo que permite ejecutarlo en Macs con memoria unificada de 32 GB o mas.
- Asistentes multimodales de escritorio: al incluir codificador de vision, puede procesar capturas de pantalla, documentos escaneados o fotografias junto con instrucciones de texto en aplicaciones locales.
- Prototipado de agentes con contexto largo: el uso de QSA y Gated DeltaNet en el modelo base esta orientado a secuencias largas; conviene validar la longitud de contexto real antes de comprometerse en produccion.
- Generacion de codigo asistida: la model card reporta KL de 0,00957 en un conjunto de 64 documentos Python, lo que indica que la cuantizacion preserva razonablemente el comportamiento en codigo; util para autocompletado y revision en entornos de desarrollo locales.
- Experimentacion en investigacion de cuantizacion: sirve como referencia para comparar oQh trellis frente a oQe y otros esquemas MLX a distintos niveles de bits.
- Evaluacion de decodificacion especulativa: el modulo MTP incluido permite medir el impacto del multi-token prediction en throughput sin necesidad de un modelo borrador separado.
- Despliegue de bajo consumo en equipos de desarrollo: al mantener la tabla n-gram en SSD, el consumo de memoria es compatible con estaciones de trabajo que no pueden alojar el checkpoint completo de 59,1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de divergencia KL respecto al modelo BF16:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 13,09 GB / 13,18 GB | 0,525 -> 0,206 (-61%) | 0,0455 -> 0,0205 (-55%) |
| oQ2.5 | 13,62 GB / 13,68 GB | 0,469 -> 0,186 (-60%) | 0,0438 -> 0,0159 (-64%) |
| oQ3 | 16,68 GB / 16,77 GB | 0,182 -> 0,106 (-42%) | 0,0179 -> 0,00912 (-49%) |
| oQ4 | 21,01 GB / 21,00 GB | 0,0869 -> 0,0672 (-23%) | 0,00963 -> 0,00673 (-30%) |
| oQ6 | 29,19 GB / 29,02 GB | 0,0448 -> 0,0435 (-3%) | 0,0049 -> 0,0044 (-10%) |

Para este build concreto (tabla n-gram en BF16), la model card reporta Aya KL 0,103 y codigo KL 0,00957, frente a 0,106 y 0,00912 del oQ3h-mtp con tabla n-gram de 4 bits.

## Requisitos de hardware

- Pesos residentes: 18,2 GB (16,9 GiB) con SSD N-gram Offload activado; hay que sumar cache KV y buffers de ejecucion.
- Tabla n-gram: 41,0 GB que pueden permanecer en SSD si se activa la opcion correspondiente en oMLX; sin esa opcion, el checkpoint completo ocupa 59,1 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; no se documenta soporte para CUDA ni ROCm.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente (orientativamente 32 GB o mas para margen de cache KV); no aplica a GPUs discretas por la dependencia de MLX.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior; requiere Trust Remote Code activado porque el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio. No es compatible con llama.cpp, vLLM, TGI ni Ollama en este formato.
- Latencia y throughput: no disponibles. La model card indica que la decodificacion es "unos pocos por ciento mas lenta" que oQe al mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-ngram-mtp (este) | 35B MoE (3B activos) + 20B n-gram + 2B MTP | no disponible | oQh trellis MLX | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ3h-mtp (variante) | 35B MoE + 20B n-gram (4 bits) + 2B MTP | no disponible | oQh trellis MLX | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQe (nivel oQ3) | 35B MoE (3B activos) | no disponible | MLX affine estandar | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de referencia con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no pueden cargar el formato oQh trellis v2.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan Python del repositorio, lo que implica revisar el codigo antes de usarlo en entornos sensibles.
- Solo compatible con MLX y Apple Silicon; no hay soporte documentado para CUDA, ROCm ni otras pilas de inferencia.
- La tabla n-gram de 20.480B en BF16 representa el 36,9% de los pesos logicos y 39,0 GiB de almacenamiento; sin SSD N-gram Offload el checkpoint completo ocupa 59,1 GB.
- La cuantizacion introduce divergencia respecto al BF16: KL de 0,103 en Aya y 0,00957 en codigo para este build, superior en Aya a la variante con tabla de 4 bits (0,106 frente a 0,103 no es una mejora; el build BF16 empeora ligeramente en Aya y mejora en codigo).
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al ser una cuantizacion de un modelo base sin informacion de alineamiento, los sesgos heredados no estan caracterizados en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue fuera de los 7 idiomas del conjunto Aya usado en evaluacion.
- Longitud de contexto no disponible: no debe asumirse una ventana concreta sin consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones adicionales del modelo base Qwen4-35B-A3B no se detallan en la informacion proporcionada; conviene verificar la licencia del modelo original.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, lo que aumenta el riesgo de problemas de carga o comportamiento no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/6211
