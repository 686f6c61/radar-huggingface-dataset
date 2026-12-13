# Jundot/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma Jundot y utiliza el formato propietario oQh trellis (oQh v2), disenado especificamente para el motor de inferencia oMLX. El checkpoint incorpora el modelo de lenguaje, el codificador de vision, una tabla de embeddings n-gram de 20.480 millones de parametros logicos y una cabeza de prediccion multi-token (MTP) de 0.859 mil millones de parametros.

El modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), una arquitectura hibrida que mezcla atencion lineal y atencion dispersa. Con 35.038 mil millones de parametros en el modelo de lenguaje y 3 mil millones activados por token, el checkpoint cuantizado ocupa 35.2 GB en disco y mantiene una media efectiva de 4.956 bits por peso. La tabla n-gram puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX, reduciendo el peso en memoria a 22.4 GB.

La relevancia de esta ficha radica en que muestra el estado del arte en cuantizacion de precisión mixta para Apple Silicon: el formato oQh trellis reduce la divergencia KL frente al modelo BF16 entre un 23% y un 61% respecto al formato oQe a igual tamano de archivo, segun los datos del autor. Es un checkpoint pensado exclusivamente para el ecosistema oMLX 0.8.6rc2 o superior, no para vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye cabeza MTP y embeddings n-gram |
| Parametros totales | 56.823 mil millones logicos en el checkpoint (35.038B en el modelo de lenguaje; 28.080.351.963 segun safetensors) |
| Parametros activos | 3 mil millones (modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 4/5/6 bits con escala por fila, affine 4/6/8 bits con grupo 64/128, BF16 e I64; media efectiva 4.956 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2 (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35.038 mil millones de parametros con 3 mil millones activados por token. Su arquitectura combina Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, con Qwen Sparse Attention (QSA), lo que reduce el coste computacional en contextos largos frente a la atencion densa clasica. Los flujos residuales incorporan compuertas (Gated Residual streams) para estabilizar el entrenamiento de una red de esta profundidad. El checkpoint incluye ademas un codificador de vision de 0.447 mil millones de parametros, una cabeza de prediccion multi-token (MTP) de 0.859 mil millones y una tabla de embeddings n-gram de 20.480 mil millones de parametros logicos.

La cuantizacion aplicada por Jundot usa el planificador oQ, que asigna bits por tensor segun su sensibilidad. La mayor parte del peso (32.596%) se almacena en trellis de 5 bits con escala por fila, seguida de trellis de 4 bits (24.093%) y de la tabla n-gram en affine 4 bits con grupo 32 (36.042% de los pesos logicos). Solo el 0.827% de los pesos permanece en BF16. El formato trellis codifica los pesos como codigos de rejilla en lugar de niveles equiespaciados, lo que segun el autor conserva mas calidad por bit a costa de una decodificacion unos pocos por ciento mas lenta que el formato oQe. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de vision: incorpora un codificador visual de 0.447 mil millones de parametros.
- Prediccion multi-token (MTP): la cabeza MTP de 0.859 mil millones permite decodificacion especulativa y generacion de varios tokens por paso.
- Embeddings n-gram: tabla de 20.480 mil millones de parametros logicos que puede residir en SSD y consultarse por filas bajo demanda.
- Capacidades de codigo: el autor reporta divergencia KL sobre un conjunto de 64 documentos Python, lo que indica uso previsto en generacion de codigo.
- Capacidades multilingues: el conjunto de evaluacion Aya cubre 304 documentos en 7 idiomas, aunque la lista concreta de idiomas no esta publicada.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion del autor se realiza con thinking desactivado, lo que sugiere que el modelo base dispone de modo de razonamiento, pero no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta pensado para oMLX sobre chips Apple; con SSD N-gram Offload el modelo ocupa 22.4 GB en memoria, lo que permite ejecutarlo en equipos con 32 GB o 64 GB de memoria unificada.
- Asistente multimodal de escritorio: al aceptar image-text-to-text, puede analizar capturas de pantalla, diagramas o documentos escaneados junto a instrucciones en texto dentro de una aplicacion nativa de macOS.
- Generacion de codigo en local: la evaluacion KL sobre documentos Python y la cabeza MTP para decodificacion especulativa lo hacen adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Prototipado de agentes con contexto largo: la combinacion de Gated DeltaNet y QSA esta disenada para reducir el coste de atencion en secuencias largas, util para pipelines de varios pasos con historial extenso.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para medir la perdida de calidad de formatos trellis frente a affine a igual tamano, comparando las divergencias KL publicadas por nivel.
- Despliegue de bajo consumo en portatiles: los niveles oQ2 y oQ3 del mismo planificador ocupan 13-17 GB, por lo que esta familia de checkpoints permite ajustar el equilibrio calidad/memoria al hardware disponible.
- Evaluacion comparativa de decodificacion especulativa: la cabeza MTP incluida permite medir el impacto del multi-token prediction en latencia dentro de oMLX.

## Benchmarks y rendimiento

El autor publica divergencia KL frente al modelo BF16 en oMLX (menor es mejor), con thinking desactivado. Aya corresponde a 304 documentos en 7 idiomas y Code a 64 documentos Python. Los tamanos excluyen la tabla n-gram y la cabeza MTP.

| Nivel | Tamano oQe / oQh | KL Aya, oQe -> oQh | KL Code, oQe -> oQh |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria en inferencia: 22.4 GB (20.9 GiB) con SSD N-gram Offload activado; sin esa opcion hay que sumar los 12.8 GB de la tabla n-gram, mas la cache KV y los buffers de ejecucion.
- GPU compatibles: exclusivamente Apple Silicon mediante oMLX; no hay soporte para A100, H100 ni RTX 4090 en este formato.
- Memoria unificada recomendada: 32 GB como minimo para el modo con offload; 64 GB o mas para cargar la tabla n-gram completa en memoria.
- Motor de despliegue: oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargar el formato oQh v2.
- Requisito de seguridad: es necesario activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: no disponibles; el autor solo indica que la decodificacion es unos pocos por ciento mas lenta que el formato oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 35B MoE (3B activos) + 20B n-gram + 0.86B MTP | no disponible | oQh trellis v2 / oMLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | safetensors BF16 / varios | Apache 2.0 | Hugging Face |
| Mismo modelo en formato oQe | 35B MoE (3B activos) | no disponible | MLX estandar / cualquier motor MLX | Apache 2.0 | Hugging Face (familia oQ) |

La comparativa se limita a variantes del propio modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el formato oQh trellis v2 solo lo carga oMLX 0.8.6rc2 o superior; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Ejecucion de codigo remoto: el tokenizador y el renderizado de chat requieren Trust Remote Code, lo que implica ejecutar Python del repositorio y aumenta la superficie de ataque en produccion.
- Plataforma restringida: disenado para Apple Silicon; no hay soporte CUDA ni ROCm en este checkpoint.
- Perdida de calidad por cuantizacion: la divergencia KL frente a BF16 es de 0.0672 en Aya y 0.00673 en Code para el nivel oQ4, no nula; los niveles inferiores degradan mas.
- Tabla n-gram de gran tamano: 12.8 GB que deben residir en SSD o en memoria; sin offload el requisito de RAM crece de forma significativa.
- Idiomas no documentados: la model card no enumera los idiomas soportados, aunque la evaluacion cubre 7 idiomas no especificados.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval ni GSM8K publicados en la informacion disponible, solo divergencias KL.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplican los riesgos habituales de los modelos generativos.
- Sesgos: no documentados en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del codigo de oMLX por separado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
