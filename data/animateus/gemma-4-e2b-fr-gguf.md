# Animateus/gemma-4-E2B-fr-GGUF

## Resumen

`Animateus/gemma-4-E2B-fr-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y optimizada para su uso en llama.cpp. Su particularidad principal es que el vocabulario original de 262.144 tokens se ha recortado a 49.896 entradas, conservando únicamente los tokens relevantes para el francés (y los necesarios para el tokenizador). El resultado es un fichero de 2,01 GB frente a los 3,85 GB de la conversión GGUF completa del mismo modelo base.

El modelo está pensado para sugerencias de texto en dispositivo (on-device) dentro de la aplicación TypeSeer, no como un asistente conversacional general. No es una versión ajustada por instrucciones: es un checkpoint base que debe alimentarse con texto en bruto para continuar la secuencia. Tiene 2.419.695.139 parámetros totales y, según la model card, aproximadamente la mitad de ellos corresponden a tablas de embeddings con una fila por token, lo que explica que el recorte del vocabulario reduzca el tamaño de forma tan drástica.

La relevancia de esta ficha radica en que ilustra una técnica poco habitual: la poda del vocabulario de un modelo para reducir peso y memoria en inferencia local, con métricas concretas de degradación en idiomas distintos del objetivo. Es un caso útil para quien evalúe despliegues de modelos pequeños en CPU o dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (checkpoint base `google/gemma-4-E2B`); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 2.419.695.139 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, importance matrix); unico fichero publicado |
| Idiomas soportados | Frances (objetivo del recorte); otros idiomas funcionan con peor calidad; lista oficial no disponible |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (`gemma-4-E2B-fr.Q6_K.gguf`, 2,01 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2.419.695.139 parametros. Segun la model card, el vocabulario original tiene 262.144 tokens y aproximadamente la mitad de los parametros del modelo corresponden a tablas con una fila por token (`token_embd` y `per_layer_token_embd`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el checkpoint original.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en la poda del vocabulario. Se conservaron 49.896 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los necesarios para que los merges del tokenizador construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de las tablas de embeddings y las entradas y merges correspondientes del tokenizador, renumerando los ids de token y remapeando los ids de tokens especiales. El resto de capas y pesos permanece intacto. El proceso fue: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, recorte con scripts propios de TypeSeer y cuantizacion a Q6_K con la misma importance matrix que la version completa. Los codificadores de audio y vision no estan incluidos.

## Capacidades

- Generacion de texto y continuacion de secuencias en modo base (no instrucciones).
- Sugerencia de texto y autocompletado en dispositivo, que es el caso de uso declarado.
- Capacidad multilingue residual: el texto en otros idiomas sigue funcionando, pero las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, y el modelo las predice notablemente peor.
- No incluye capacidades de vision ni audio: los codificadores correspondientes no estan en el fichero.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- Al ser un checkpoint base, no responde de forma fiable a instrucciones en formato chat.

## Casos de uso

- Autocompletado y sugerencias de texto en aplicaciones de escritorio o moviles en frances: el modelo esta recortado especificamente para este idioma y su tamano de 2,01 GB permite ejecutarlo en CPU con un pico de memoria de 237 MB segun las mediciones del autor.
- Correccion ortografica y de continuacion de frases en editores de texto: la medicion de "primer palabra correcta" del 48,0% en frances indica que sirve como generador de candidatos de continuacion a corto plazo, no como corrector completo.
- Teclados predictivos y barras de sugerencia en sistemas con recursos limitados: el consumo medido de 0,5 s de CPU y 237 MB de pico para 120 pulsaciones lo hace viable en hardware modesto.
- Prototipado de funciones de escritura asistida en frances dentro de aplicaciones web o de escritorio mediante llama.cpp embebido.
- Generacion de texto corto y continuaciones en lotes para tareas de aumentacion de datos en frances, aceptando la perdida de calidad en otros idiomas.
- Evaluacion comparativa de tecnicas de poda de vocabulario: el propio modelo sirve como referencia para medir el impacto del recorte en distintos idiomas con las metricas publicadas.
- Despliegue en entornos sin GPU: la inferencia esta pensada para llama.cpp en CPU, con `llama-cli` o la API compatible de llama.cpp.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Si aporta mediciones propias de calidad y rendimiento comparando el modelo recortado con la version completa `Animateus/gemma-4-E2B-GGUF`:

| Metrica | Frances (recortado para fr) | Ingles (no recortado para en) |
|---|---|---|
| Mismos tokens | 100,0% | 22,9% |
| Misma sugerencia | 94,7% | 54,1% |
| Caracteres ahorrados, completo → recortado | 1,95 → 1,96 | 2,36 → 2,21 |
| Primera palabra correcta, completo → recortado | 48,2% → 48,0% | 56,0% → 54,2% |

Mediciones de ejecucion con 120 pulsaciones: version completa 2,3 s de tiempo total, 0,9 s de CPU y 373 MB de pico; version recortada 2,4 s, 0,5 s de CPU y 237 MB de pico.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 2,01 GB en disco; en CPU el pico de memoria medido es de 237 MB durante la prueba de 120 pulsaciones, aunque la carga completa del modelo requiere espacio para los pesos (del orden de 2 GB).
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta orientado a inferencia en CPU mediante llama.cpp.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas de VRAM, aunque no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli -hf Animateus/gemma-4-E2B-fr-GGUF:Q6_K`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla.
- Latencia y throughput: para 120 pulsaciones, 2,4 s de tiempo total y 0,5 s de CPU en la version recortada; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-fr-GGUF` (este) | 2.419.695.139 | no disponible | 49.896 tokens (recortado para frances) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,01 GB |
| `Animateus/gemma-4-E2B-GGUF` | 2.419.695.139 | no disponible | 262.144 tokens (completo) | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| `google/gemma-4-E2B` | 2.419.695.139 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Pesos originales en safetensors |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato chat ni esperar respuestas a ordenes.
- El recorte del vocabulario degrada el rendimiento en idiomas distintos del frances: en ingles solo el 22,9% de las lineas se tokenizan igual y la primera palabra correcta baja del 56,0% al 54,2%.
- Los codificadores de vision y audio no estan incluidos, por lo que no hay capacidades multimodales.
- No hay informacion publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto; en tareas de continuacion el riesgo se limita a continuaciones plausibles pero incorrectas.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma de Google (Terminos de uso, Politica de usos prohibidos y Declaracion de uso previsto), que siguen aplicando a estos pesos.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni patrocinado por la compania.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con entradas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-fr-GGUF
- Version GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
