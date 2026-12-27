# ecloudtech/Erk-32B

## Resumen
Erk-32B es un modelo de lenguaje en turco de 32.762 millones de parametros desarrollado por eCloud Tech mediante continuacion del preentrenamiento y ajuste por instrucciones sobre Qwen/Qwen3-32B. Su objetivo es mejorar las capacidades en turco (conocimiento general y morfologia) sin renunciar a las capacidades heredadas del modelo base. El repo ocupa 131,1 GB y la distribucion oficial es en safetensors para transformers, con versiones GGUF cuantizadas mantenidas externamente.

El modelo es relevante porque el autor publica un protocolo de evaluacion abierto con controles de contaminacion, permutacion de opciones, seleccion forzada e intervalos de confianza bootstrap emparejados, ademas de scripts de reproduccion. Segun la model card se mejoran metricas en turco respecto al base (TurkishMMLU y TurkMorfBench), aunque el propio autor advierte de que parte del salto proviene de la adaptacion de formato y de que las diferencias en morfologia bajo seleccion forzada no resultan concluyentes.

La version v2 (rama `main`) se publico el 29 de septiembre de 2026 y se entrenó con continuacion sobre FineWeb-2 en turco, mezclada al 50 % con los pesos de v1. No se dispone de informacion detallada sobre contexto maximo, cuantizaciones internas ni otro soporte de idiomas mas alla del turco.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3-32B; segun el model base, transformer denso con modo de razonamiento; no se publica detalle arquitectonico propio) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en `main` (presumiblemente bf16); GGUF externo Q4_K_M (~20 GB) y Q8_0 (~35 GB) |
| Idiomas soportados | tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorios comunitarios y oficiales |

## Arquitectura y entrenamiento
Erk-32B se construye sobre Qwen3-32B como modelo base y aplica continuacion del preentrenamiento con 1.050 millones de tokens en turco y un ajuste de instrucciones con 423 millones de tokens en turco. La version v2 añade una segunda fase de continuacion usando texto turco de FineWeb-2 y frases de morfologia generadas por un motor de reglas (sin incluir los corpus de evaluacion), entrenada con Adafactor y bf16 con redondeo estable; despues se mezclan los pesos con los de v1 al 50 % para preservar capacidades generales.

El historial de ajuste incluyo LoRA, y el autor describe el punto de operacion como «LoRA escala 0,75 + prompt de sistema» con fusion de pesos. La identidad no queda fijada en los pesos, sino en el prompt de sistema por defecto de la plantilla de chat. Segun el autor, los resultados finales no muestran regresiones significativas en ninguna celda evaluada.

## Capacidades
- Generacion de texto conversacional en turco, con foco en conocimiento general y morfologia del turco.
- Razonamiento y respuesta en modo conversacional; segun el autor, el modelo base tiende a quedar en el bloque de razonamiento (etiquetas think) y el ajuste mejora el formato de respuesta.
- Uso via pipeline text-generation y compatibilidad con endpoints compatibles con text-generation-inference (segun etiquetas del repo).
- Adaptabilidad a prompts de sistema personalizados; si se proporciona prompt de sistema propio, no se aplica el de identidad por defecto.
- Soporte multilingue limitado a turco segun el campo `language: tr`; no hay informacion de otras lenguas.
- Capacidades de tool calling y agentes: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Asistentes turcos y generacion de respuestas conversacionales: el modelo aplica correccion de formato frente al base en produccion; el autor reporta +28 puntos en TurkMorfBench v2 de produccion, adecuado para respuestas estructuradas con prompt de sistema.
- Tareas de conocimiento general en turco: los benchmarks TurkishMMLU temiz-652 (+3,37 puntos frente a Qwen3-32B en el conjunto limpio) lo hacen util para evaluacion y clasificacion multiple-choice en turco.
- Generacion de texto turco con requisitos morfologicos: util en generacion controlada y reescritura en turco, aunque no acelera el dominio morfologico en seleccion forzada segun el autor.
- Prototipado en evaluacion reproducible: para investigadores que necesitan ejecutar protocolos MMLU/morfológicos con controles de contaminacion y scripts de reproduccion abiertos.
- Despliegue local o en servidores con GGUF: Q4_K_M (~20 GB) y Q8_0 (~35 GB) permiten cuantizar para entornos con memoria limitada, usando repositorios GGUF externos.
- Aplicaciones que requieren identidad del modelo controlada por prompt: el modelo sigue el prompt de sistema en lugar de la identidad codificada en pesos, con muestra de 30/30 en pruebas de identidad segun la tarjeta.
- Integracion en pipelines text-generation con transformers: el repo mantiene pesos en safetensors y soporte oficial de la libreria transformers.

## Benchmarks y rendimiento
Datos declarados por el autor (model-index y model card; no verificados externamente, `"verified": false`).

| Benchmark / tarea | Conjunto | Qwen3-32B base | Erk-32B v1 | Erk-32B v2 | Nota |
|---|---:|---:|---:|---:|---|
| TurkishMMLU, temiz 652, permutacion de opciones | AYueksel/TurkishMMLU | 67,64 % | 71,0 % | 71,47 % (71,5 %) | Diferencia base->v1: +3,37 [IC 95 % +0,61, +6,13] |
| TurkMorfBench 3.7 núcleo | ecloudtech/TurkMorfBench | no disponible | 75,7 % | 77,28 % (77,3 %) | Diferencia v1->v2: +1,6, IC 95 % [+0,7, +2,5] |
| TurBLiMP (16 fenómenos × 1.000 pares mínimos) | independiente | no disponible | 95,2 % | 95,4 % | Diferencia v1->v2: +0,3, IC 95 % [+0,1, +0,5] |
| TurkMorfBench v2 producción (512, coincidencia exacta, con prompt de sistema) | ecloudtech/TurkMorfBench | 31,64 % | 59,38 % | no disponible | Diferencia +27,73, IC 95 % [+22,46, +33,01] |
| TurkMorfBench v2 selección forzada, total (502) | ecloudtech/TurkMorfBench | 89,44 % | 91,43 % | no disponible | Diferencia +1,99, IC 95 % [-0,20, +4,18], no demostrable |
| TurkMorfBench v2 selección forzada, palabra real (312) | ecloudtech/TurkMorfBench | 94,55 % | 96,47 % | no disponible | Diferencia +1,92, IC 95 % [-0,32, +4,17], no demostrable |
| TurkMorfBench v2 selección forzada, palabra inventada (190) | ecloudtech/TurkMorfBench | 81,05 % | 83,16 % | no disponible | Diferencia +2,11, IC 95 % [-2,11, +6,32], no demostrable |
| Identidad (30 preguntas con trampa, con prompt de sistema) | no disponible | no disponible | 30/30 | no disponible | Sin IC |

Comparativa de escala a mismo protocolo (temiz 652): Qwen3-14B 60,58 %; Erk-14B 67,18 %; Qwen3-32B 67,64 %; Erk-32B 71,01 %. LoRA escala 0,40: 73,47 % en el conjunto de comparación (el autor lo señala como superior en comparación pero 10 puntos peor en producción; se elige 0,75).

## Requisitos de hardware
- VRAM para inferencia: el repo pesa 131,1 GB en safetensors; con pesos completos en bf16 los requisitos superan ampliamente el hardware consume. Las versiones GGUF publicadas por el autor indican Q4_K_M ~20 GB y Q8_0 ~35 GB; no hay datos oficiales de VRAM para safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo requiere GPUs profesionales o multigpu para full-precision; con GGUF Q4_K_M puede requerir ~20 GB de memoria mas KV cache, por encima de RTX 4090 (24 GB) justo en el limite (no confirmado por el autor).
- Inferencia en hardware de consumo: no disponible; no se publican pruebas en consumer GPU.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta ecloudtech en compatibilidad con endpoints), GGUF via llama.cpp/Ollama no documentado en la tarjeta; repositorios GGUF disponibles en mradermacher/Erk-32B-i1-GGUF, mradermacher/Erk-32B-GGUF y ecloudtech/Erk-32B-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Idiomas | TurkishMMLU (protocolo del autor) | Disponibilidad |
|---|---:|---|---|---|---|---|
| Erk-32B (v2) | 32,762 B | no disponible | Apache 2.0 | tr | 71,47 % (temiz 652) | HF: ecloudtech/Erk-32B, GGUF externos |
| Qwen3-32B (base) | 32 B (según model base) | no disponible | no disponible en la informacion | no disponible | 67,64 % | HF: Qwen/Qwen3-32B |
| Erk-14B | 14 B (según etiqueta del nombre) | no disponible | no disponible en la informacion | tr (según contexto) | 67,18 % (según el autor); 69,7 % en su card con otro protocolo | HF: ecloudtech/Erk-14B |
| Qwen3-14B | 14 B (según nombre) | no disponible | no disponible en la informacion | no disponible | 60,58 % | HF: Qwen/Qwen3-14B |

## Limitaciones y advertencias
- Las mejoras de conocimiento general y formato son modestas o no concluyentes en morfologia; las diferencias en seleccion forzada tienen IC que incluyen el cero y el autor las marca como «no demostrables».
- El +28 % en produccion se explica en gran medida por adaptacion de formato al salir del bloque de razonamiento; hay que validar en cada caso de uso.
- Solo hay un patron de entrenamiento; los intervalos de confianza cubren muestreo de preguntas, no la variabilidad entre semillas de entrenamiento.
- El modelo declara solo turco; no se garantiza el rendimiento multilingue ni la continuidad de capacidades originales de Qwen3-32B (no hay comparativas publicadas para esas tareas).
- La identidad depende de la plantilla de chat y prompt de sistema por defecto; si el usuario pasa una system prompt propia, se desactiva la identidad del modelo.
- Riesgo de alucinacion no cuantificado; no se aportan evaluaciones de veracidad.
- Licencia Apache 2.0 permisiva, pero la cadena de licencias del modelo base Qwen3-32B no está detallada en la informacion proporcionada; un uso comercial conviene verificarla en el repo del base.
- El repo oficial ocupa 131,1 GB; planificar almacenamiento y acondicionamiento.
- No hay aviso oficial de despliegue en produccion ni de tool calling/agentes; capacidades no documentadas.

## Enlaces
- Modelo principal: https://huggingface.co/ecloudtech/Erk-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- GGUF oficial: https://huggingface.co/ecloudtech/Erk-32B-GGUF
- GGUF comunitarios: https://huggingface.co/mradermacher/Erk-32B-GGUF y https://huggingface.co/mradermacher/Erk-32B-i1-GGUF
- Erk-14B: https://huggingface.co/ecloudtech/Erk-14B
- Benchmarks TurkMorfBench: https://huggingface.co/datasets/ecloudtech/TurkMorfBench
- Benchmark TurkishMMLU: https://huggingface.co/datasets/AYueksel/TurkishMMLU
- Metodología/protocolo de medicion: archivo `OLCUM-PROTOKOLU.md` citado en la model card (en repositorio; no se facilita URL directa en la informacion disponible).
