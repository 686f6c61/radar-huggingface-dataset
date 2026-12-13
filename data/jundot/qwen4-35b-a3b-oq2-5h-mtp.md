# Jundot/Qwen4-35B-A3B-oQ2.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario Jundot dentro del ecosistema oMLX, una implementacion de MLX orientada a ejecucion local en hardware Apple Silicon. El checkpoint combina el modelo base con una tabla de embeddings n-gram de 20B parametros y un modulo de prediccion multi-token (MTP) de 2B, lo que eleva el total logico a 56.823B parametros aunque el modelo funcional siga siendo un MoE de 35B con 3B activos.

La relevancia de esta ficha esta en el formato de cuantizacion: oQh trellis, un esquema de codificacion por trellis que sustituye los niveles equiespaciados de la cuantizacion afine clasica por codigos que conservan mas calidad por bit. Segun la model card, a nivel oQ2.5 reduce la divergencia KL respecto al modelo BF16 en un 60% en el conjunto Aya y un 64% en codigo Python frente al formato oQe equivalente, manteniendo un tamano practicamente identico (13.68 GB frente a 13.62 GB). El checkpoint completo ocupa 27.883 GB en disco, con un promedio efectivo de 3.926 bits por peso incluyendo la tabla n-gram, o 3.320 bits por peso excluyendola.

El modelo esta pensado para inferencia local con oMLX 0.8.6rc2 o superior, requiere Trust Remote Code por el tokenizador y el renderizado de chat implementados en Python dentro del repositorio, y esta publicado bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye codificador de vision y cabecera MTP |
| Parametros totales | 35B en el modelo base (26.218.080.987 en safetensors del checkpoint); 56.823B logicos contando tabla n-gram (20.480B) y cabecera MTP (0.859B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2.5-bit, trellis 3-bit, trellis 6-bit, afine 4-bit grupo 64, afine 8-bit grupo 64 y 128, BF16; promedio efectivo 3.926 bits/peso (3.320 sin tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2 (MLX); libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos por token que combina atencion Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams). Es multimodal: incorpora un codificador de vision (0.447B parametros, 0.893 GB en este checkpoint) y una cabecera de prediccion multi-token (MTP) de 0.859B parametros que permite decodificacion especulativa. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

El checkpoint de Jundot no reentrena el modelo: aplica cuantizacion de precision mixta con el planificador oQ, que asigna bits por tensor segun su sensibilidad. La distribucion resultante reparte 17.717B pesos en trellis 2.5-bit, 14.496B en trellis 3-bit, 1.439B en trellis 6-bit, 1.413B en afine 8-bit grupo 64 y 0.805B en afine 4-bit grupo 64, dejando solo 0.470B en BF16. La tabla n-gram de 20.480B se almacena en afine 4-bit grupo 32. La innovacion principal es el formato trellis: codigos que retienen mas informacion por bit que los niveles afines, con una penalizacion de decodificacion de solo unos pocos por ciento frente al formato oQe.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes junto con texto.
- Razonamiento multi-paso y modo de pensamiento: la model card menciona evaluaciones con thinking desactivado, lo que implica que el modelo soporta un modo de razonamiento extendido con etiquetas think.
- Generacion de codigo: evaluado explicitamente sobre 64 documentos Python en la tabla de divergencia KL.
- Decodificacion especulativa mediante la cabecera MTP incluida en el checkpoint.
- Capacidades multilingues: el conjunto de evaluacion Aya cubre 304 documentos en 7 idiomas, aunque la lista concreta de idiomas no se detalla.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Offload de la tabla n-gram a SSD mediante la opcion SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX 0.8.6rc2 o superior y ocupa 15.1 GB en memoria con el offload N-gram activado, lo que permite ejecutar un MoE de 35B en equipos con memoria unificada de 24-32 GB.
- Asistentes multimodales de escritorio: al ser image-text-to-text, puede procesar capturas, documentos escaneados o imagenes junto a instrucciones de texto en aplicaciones locales sin conexion.
- Generacion de codigo en entornos sin GPU dedicada: la evaluacion sobre documentos Python y la calidad mantenida a 2.5 bits lo hacen viable para autocompletado y refactorizacion en portatiles Apple.
- Prototipado de agentes con decodificacion especulativa: la cabecera MTP acelera la generacion en escenarios de multiples llamadas cortas, tipicos de pipelines de agentes.
- Analisis de documentos multilingues: la evaluacion sobre el conjunto Aya en 7 idiomas sugiere utilidad para resumen y extraccion en contextos multilingues, aunque la lista exacta de idiomas no esta publicada.
- Experimentacion en investigacion de cuantizacion: el checkpoint sirve como referencia reproducible para comparar formatos trellis frente a afines midiendo divergencia KL contra BF16.
- Despliegue con memoria limitada: el offload de la tabla n-gram a SSD reduce la huella en RAM a cambio de latencia de lectura, util en equipos con 16 GB de memoria unificada.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. Solo incluye divergencia KL frente al modelo BF16 en oMLX, que mide fidelidad de la cuantizacion, no capacidad absoluta:

| Nivel | Tamano oQe / oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 15.1 GB / 14.0 GiB con los pesos en memoria y el offload N-gram en SSD; el cache KV y los buffers de ejecucion se suman a esa cifra.
- Sin offload, el checkpoint completo ocupa 27.883 GB en disco, de los cuales 12.8 GB corresponden a la tabla n-gram.
- Hardware objetivo: Apple Silicon con MLX; el checkpoint requiere oMLX 0.8.6rc2 o superior y no carga en versiones anteriores.
- Cabe en equipos consumer Apple con 24-32 GB de memoria unificada; con 16 GB es necesario el offload N-gram y margen ajustado para el cache KV.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este checkpoint al estar en formato oQh trellis para MLX.
- Opciones de despliegue: exclusivamente oMLX con Trust Remote Code activado; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: la model card indica que la decodificacion es unos pocos por ciento mas lenta que el formato oQe; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-mtp (este) | 35B MoE, 3B activos + 20B n-gram + 2B MTP | no disponible | oQh trellis v2, MLX | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Mismo modelo en formato oQe oQ2.5 | 35B MoE, 3B activos | no disponible | MLX estandar (oQe) | Apache 2.0 | Hugging Face, compatible con cualquier motor MLX que soporte el modelo |

La comparativa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base BF16, este checkpoint reduce el tamano de 35B a 13.68 GB en el modelo de lenguaje a costa de una divergencia KL de 0.186 en Aya y 0.0159 en codigo.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o superior: versiones anteriores no pueden cargar el formato oQh trellis v2.
- Requiere Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio; esto implica un riesgo de seguridad que debe evaluarse antes de usarlo en produccion.
- La cuantizacion a 2.5 bits introduce perdida de calidad medible: la divergencia KL de 0.186 en Aya es notablemente superior a la de oQ3 (0.106) u oQ4 (0.0672).
- Sin offload N-gram, la tabla de 12.8 GB debe residir en memoria, lo que puede superar la capacidad de equipos con 16 GB.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La lista de idiomas soportados no esta publicada; solo se sabe que la evaluacion cubre 7 idiomas sin especificarlos.
- La longitud de contexto no esta documentada en la model card.
- Uso comercial permitido por la licencia Apache 2.0, pero la dependencia de oMLX y del codigo Python remoto debe revisarse para cumplimiento en entornos corporativos.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
