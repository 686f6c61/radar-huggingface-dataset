# fajardc/Qwen3.8-Flash-Next-3.18bpw-h6-ng5-exl3

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 125.000 millones de parametros totales y aproximadamente 6.000 millones activos por token. Esta ficha describe una cuantizacion EXL3 de 3,18 bits por peso (bpw) realizada por turboderp, autor de exllamav3, y reempaquetada por el usuario fajardc junto con una tabla de n-gramas de 5 bits extraida de otra de sus builds. El resultado es un artefacto de 87,3 GB que cabe en un equipo de escritorio con dos GPU de consumo, algo imposible con los pesos originales en 16 bits.

El modelo base incorpora una tabla de embeddings de n-gramas de 51.000 millones de parametros, un codificador de vision y una cabeza de prediccion multi-token (MTP). La ventana de contexto alcanza los 262.144 tokens. Esta version cuantizada conserva tanto la torre de vision (a 6 bits) como la cabeza MTP (a 3 bits), de modo que mantiene las capacidades multimodales imagen-texto del original.

La relevancia de este repositorio es practica: demuestra que un MoE de 125B puede ejecutarse en hardware de consumo (una RTX 3090 y una RTX 3070 Ti en el caso del autor del reempaquetado) con una perdida de calidad acotada, gracias a la calibracion autocontenida y a la asignacion heterogenea de bits por tensor. No es un lanzamiento oficial ni de turboderp ni de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion, Gated DeltaNet, indexador de atencion dispersa, torre de vision y cabeza MTP |
| Parametros totales | 125.000 millones (el recuento de 27.226.398.208 de Hugging Face cuenta valores almacenados, no parametros) |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 a 3,18 bpw global; expertos enrutados a 3 bits (capas 4-43) y 3,5 bits (capas 0-3 y 44-47); atencion, DeltaNet, indexador y expertos compartidos a 7 bits; cabeza de salida y torre de vision a 6 bits; cabeza MTP a 3 bits; embeddings de token a 16 bits; tabla de n-gramas a 5 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato EXL3, para exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que combina capas de atencion con proyecciones Gated DeltaNet y un indexador de atencion dispersa, lo que sugiere un mecanismo de atencion eficiente para contextos largos. Incluye ademas una torre de vision para entrada imagen-texto y una cabeza de prediccion multi-token (MTP), habitual en la familia Qwen para decodificacion especulativa. La tabla de embeddings de n-gramas, con 51.000 millones de parametros, es un componente separado que se consulta mediante recuperacion de n-gramas y que en esta build se cuantiza a 5 bits.

Sobre el entrenamiento del modelo original no se dispone de datos en la informacion proporcionada (numero de tokens, composicion del dataset, fases de RLHF o DPO): no disponible. Lo que si documenta la model card es el proceso de cuantizacion. EXL3 es una variante simplificada de QTIP (paper arXiv:2406.11235): cada matriz de pesos se rota con cambios de signo y transformadas de Hadamard por bloques para homogeneizar sus entradas, se codifica con un codificador de trellis a un numero fijo de bits por peso y el error de redondeo se propaga columna a columna (LDLQ) contra la Hessiana de las entradas que la matriz ve en los datos de calibracion. La calibracion es autocontenida: no usa un corpus de texto, sino una traza generada por el propio modelo (respuestas con razonamiento a un conjunto sembrado de conversaciones en varios idiomas y formatos de tarea), con 217 filas de 2.048 tokens y el codebook de trellis `mul1`. La conversion se hace capa a capa, calibrando cada una sobre la salida de las ya cuantizadas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con plantilla de chat propia.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida a 6 bits.
- Razonamiento multi-paso y modo de pensamiento, segun la traza de calibracion que incluye respuestas con razonamiento.
- Prediccion multi-token mediante la cabeza MTP, util para decodificacion especulativa.
- Recuperacion de n-gramas mediante la tabla de embeddings dedicada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: la calibracion cubre varios idiomas, pero la lista oficial de idiomas no esta disponible.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE de 125B en estacion de trabajo: con 87,3 GB de pesos en EXL3, el modelo cabe en dos GPU de 24 GB y 8 GB mas memoria del sistema, lo que permite experimentar con un modelo de esta escala sin cluster.
- Asistentes conversacionales de contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos o documentos completos en memoria sin truncar.
- Analisis de documentos con imagenes: la torre de vision a 6 bits permite extraer informacion de capturas, diagramas o formularios combinados con texto.
- Evaluacion e investigacion de cuantizacion: el repositorio sirve para reproducir los benchmarks de turboderp y comparar el efecto de la tabla de n-gramas de 5 bits frente a la de 8 bits.
- Generacion asistida con decodificacion especulativa: la cabeza MTP a 3 bits permite acelerar la inferencia en exllamav3 en escenarios de alto throughput.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento del modelo base, preservado en la cuantizacion, encaja en bucles de planificacion y ejecucion.
- Servicio de inferencia en hardware de consumo para equipos pequenos: exllamav3 ofrece un backend ligero que evita la necesidad de GPU de centro de datos.

## Benchmarks y rendimiento

La model card menciona una seccion de benchmarks medida sobre exactamente este emparejamiento de pesos (3,18 bpw con tabla de n-gramas de 5 bits), ejecutada en un equipo con AMD Ryzen 9 5900X, 64 GB de RAM, una RTX 3090 y una RTX 3070 Ti. Sin embargo, los resultados numericos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos suman 87,3 GB (54,49 GB de pesos del modelo mas 32,64 GB de tabla de n-gramas), mas overhead de contexto KV y buffers de exllamav3. Con 262.144 tokens de contexto el coste de KV puede ser considerable y no esta cuantificado en la informacion disponible.
- Configuracion probada por el autor del reempaquetado: RTX 3090 (24 GB) mas RTX 3070 Ti (8 GB) con 64 GB de RAM del sistema, repartiendo pesos entre VRAM y memoria host.
- GPU recomendadas para mayor comodidad: A100 80 GB, H100 80 GB o RTX 4090 24 GB en configuracion multi-GPU.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU con offload a RAM; no cabe en una unica GPU de consumo.
- Opciones de despliegue: exllamav3 (formato nativo EXL3). Otros backends como vLLM, llama.cpp, Ollama o TGI no soportan EXL3 y requeririan otra cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-Flash-Next EXL3 3,18 bpw) | 125B | ~6B | 262.144 | EXL3 | qwen-community-1.0 | Hugging Face, 46 descargas |
| Qwen/Qwen3.8-Flash-Next (original) | 125B | ~6B | 262.144 | safetensors 16 bits | qwen-community-1.0 | Hugging Face |
| turboderp/Qwen3.8-Flash-Next-exl3 (3,18 bpw con tabla de 8 bits) | 125B | ~6B | 262.144 | EXL3 | qwen-community-1.0 | Hugging Face |
| turboderp/Qwen3.8-Flash-Next-exl3 (3,05 bpw con tabla de 5 bits) | 125B | ~6B | 262.144 | EXL3 | qwen-community-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros que muestra Hugging Face (27B) es enganoso: cuenta valores almacenados en los ficheros, no parametros del modelo, que son 125B.
- Los benchmarks fueron ejecutados por una sola persona en un equipo domestico, no en un cluster; su representatividad es limitada.
- No es un lanzamiento oficial de turboderp ni del equipo Qwen; es un reempaquetado de terceros.
- La cuantizacion a 3,18 bpw introduce perdida de calidad respecto al modelo en 16 bits, especialmente en los expertos enrutados a 3 bits; el impacto exacto no esta cuantificado en la informacion disponible.
- La tabla de n-gramas a 5 bits reduce el tamano en 19,2 GB frente a la de 8 bits, pero puede degradar la recuperacion de n-gramas.
- Solo es compatible con exllamav3; no funciona en vLLM, llama.cpp, Ollama ni TGI sin reconvertir.
- La licencia qwen-community-1.0 impone condiciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados no listados oficialmente; la cobertura multilingue solo se infiere de la traza de calibracion.
- El contexto de 262.144 tokens exige memoria KV adicional que puede superar la VRAM disponible en configuraciones de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fajardc/Qwen3.8-Flash-Next-3.18bpw-h6-ng5-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de cuantizaciones de turboderp: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Rama 3.18bpw_h6_ng8: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/3.18bpw_h6_ng8
- Rama 3.05bpw_h5_ng5: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3/tree/3.05bpw_h5_ng5
- Repositorio de exllamav3: https://github.com/turboderp-org/exllamav3
- Documentacion de optimizacion y autoc alibracion de exllamav3: https://github.com/turboderp-org/exllamav3/blob/master/doc/optimize.md
- Paper QTIP: https://arxiv.org/abs/2406.11235
