# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4

## Resumen

Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4 es una conversión comunitaria cuantizada del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario magiccodingman. Se trata de un paquete de pesos en formato RAD2 pensado para ejecutarse con el motor Radiance (proyecto vllm-radiance) sobre GPU AMD RDNA4 (gfx1201), en concreto la Radeon AI PRO R9700 de 32 GiB. El modelo base es la release INT4 de Meta, y esta variante aplica cuantización trellis calibrada con asignación de precisión por sensibilidad (receta IQ4R V4), manteniendo la representación de offset fraccional entrenada en el embedding de tokens y la proyección de salida.

El paquete incluye dos ficheros: un target solo (13,38 GiB) y un bundle DFlash2 (17,24 GiB) que añade un modelo asistente de precisión mixta para decodificación especulativa. El autor reporta 124,3 tokens/s de decodificación ponderada en una R9700 y 204,6 tokens/s en dos, con una latencia al primer token de 201 ms y 123 ms respectivamente. Es relevante porque demuestra inferencia de un modelo de 30B en cuantización INT4 sobre hardware AMD de consumo/profesional con decodificación especulativa, un nicho con poca oferta frente al ecosistema NVIDIA.

No se ha realizado entrenamiento adicional: es una conversión de pesos y un experimento de runtime. Los ficheros requieren plugins específicos de arquitectura Muse y vocabulario QAD empaquetado, por lo que no cargan con Transformers o vLLM estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Muse), con decodificación especulativa DFlash2 en el bundle |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens máximos totales en la configuración medida; límite de benchmark de 8.192 tokens |
| Tipos de cuantizacion | INT4 con cuantización trellis calibrada y asignación por sensibilidad (receta IQ4R V4); asistente con proyecciones de 4 bits en input/atención y 3 bits en feed-forward; KV cache INT8 en las mediciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | RAD2 (.rad), específico de Radiance; no compatible con safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El target parte del checkpoint INT4 de Meta (revisión `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`) y el asistente del checkpoint INT4-assistant (revisión `1966a87abdb368b106ae19d1382667ecf6d0b928`). El embedding de tokens y la proyección de salida conservan la representación de offset fraccional entrenada; el decodificador usa cuantización trellis calibrada con asignación basada en sensibilidad, de modo que tensores individuales pueden tener precisiones distintas dentro de la familia IQ4R V4. El asistente de precisión mixta emplea proyecciones trellis de 4 bits para input y atención y de 3 bits para las capas feed-forward.

La innovación principal es de runtime: el bundle DFlash2 combina target y draft model para decodificación especulativa, con una optimización de cabeza compartida que evita mantener residente en GPU una proyección de vocabulario adicional del draft (aunque los bytes siguen en el fichero). El kernel de salida empaquetado agrupa el trabajo por filas; con dos GPU el particionador mantiene juntas las secuencias trellis completas y con una sola GPU el plugin verifica que posee el vocabulario completo de 202.048 filas. No hubo entrenamiento adicional en esta conversión.

## Capacidades

- Generación de texto en modo chat, código, edición de ficheros, JSON estructurado, matemáticas, prosa, razonamiento y resumen (categorías evaluadas en BetterBench).
- Decodificación especulativa mediante el asistente DFlash2, con streaming de varios tokens simultáneos.
- Enrutado automático (`--route auto`) para cargas de peticiones cambiantes y modo `--route long` para sesiones largas de programación de unos 32K tokens de entrada.
- Soporte de hasta 32 slots concurrentes y caché de prefijos de 2.048 MiB en la configuración medida.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y uso de agentes: no disponible en la información proporcionada.
- Modo thinking: la información disponible no menciona etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Asistente de programación de sesión larga: con `--route long` y un contexto de hasta 131.072 tokens totales, el modelo puede mantener una sesión de edición de código de ~32K tokens de entrada sin perder el hilo del repositorio, aprovechando la decodificación especulativa para reducir la latencia por token.
- Generación de JSON estructurado en servicios backend: la categoría JSON alcanza 145,6 tokens/s en TP1 y 238,6 tokens/s en TP2, lo que permite usarlo para extracción de datos y respuestas con esquema fijo en pipelines de integración.
- Edición de ficheros automatizada: la categoría File edit rinde 157,1 tokens/s (TP1) y 277,0 tokens/s (TP2), adecuada para agentes que aplican parches y reescrituras sobre ficheros de código.
- Resumen de documentos largos: con 183,6 tokens/s en TP1 y 273,3 tokens/s en TP2 en la categoría de resumen, y una ventana de 131.072 tokens, sirve para condensar informes o transcripciones extensas.
- Servicio de chat multi-usuario en una sola GPU: la configuración de un R9700 soporta 32 slots y 96 peticiones concurrentes completadas (96/96), con 332,4 tokens/s agregados en C8, suficiente para un equipo pequeño.
- Despliegue escalado en dos GPU para mayor concurrencia: con TP2 se alcanzan 577,0 tokens/s agregados en C8 y 93,1 tokens/s de decodificación mediana por petición, útil para cargas de producción con muchas peticiones simultáneas.
- Evaluación comparativa de cuantizaciones: el fichero target-only (13,38 GiB) sirve como línea base no especulativa para validar que las salidas del bundle DFlash2 coinciden con la inferencia estándar.

## Benchmarks y rendimiento

BetterBench 0.2.2 sobre Radeon AI PRO R9700 (32 GiB, gfx1201), Radiance 2.11.0, solo texto, KV INT8, 4.096 tokens por lote, 32 slots, 131.072 tokens totales máximos, caché de prefijos de 2.048 MiB, muestreo greedy, límite de benchmark de 8.192 tokens.

| Metrica | Una R9700 | Dos R9700 |
|---|---:|---:|
| Decodificacion ponderada mediana (tokens/s) | 124,3 | 204,6 |
| TTFT ponderado mediano (ms) | 201 | 123 |
| Agregado C1 (tokens/s) | 109,0 | 172,9 |
| Agregado C2 (tokens/s) | 162,0 | 259,6 |
| Agregado C4 (tokens/s) | 249,7 | 406,3 |
| Agregado C8 (tokens/s) | 332,4 | 577,0 |
| Decodificacion mediana por peticion en C8 (tokens/s) | 54,6 | 93,1 |
| Flujos individuales / peticiones concurrentes completadas | 80/80 · 96/96 | 80/80 · 96/96 |

Desglose por tarea (decodificación mediana en tokens/s y TTFT en ms):

| Tarea | TP1 decode | TP2 decode | TP1 TTFT | TP2 TTFT |
|---|---:|---:|---:|---:|
| Chat | 159,4 | 267,0 | 200,7 | 123,7 |
| Code | 113,7 | 192,8 | 200,2 | 122,7 |
| File edit | 157,1 | 277,0 | 202,5 | 125,2 |
| JSON | 145,6 | 238,6 | 200,2 | 122,9 |
| Math | 137,6 | 230,8 | 198,5 | 121,3 |
| Prose | 76,8 | 152,9 | 200,2 | 122,3 |
| Reasoning | 96,7 | 138,4 | 200,4 | 122,7 |
| Summarization | 183,6 | 273,3 | 202,7 | 125,6 |
| Ponderado | 124,3 | 204,6 | 200,6 | 123,1 |

Nota del autor: el perfil de una tarjeta usó drafting adaptativo y el de dos tarjetas usó cabeza compartida con 15 propuestas bajando a tres, por lo que la comparación no aísla el escalado por número de GPU. Cada nivel de concurrencia cubrió 24 peticiones y el agregado incluye la espera del primer token. No se publican resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero target ocupa 13,38 GiB y el bundle DFlash2 17,24 GiB en disco; en las mediciones se usó una Radeon AI PRO R9700 de 32 GiB por tarjeta con KV INT8, caché de prefijos de 2.048 MiB y 32 slots.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, RDNA4), una o dos unidades en TP1/TP2. No se documenta soporte para otras GPU AMD ni para NVIDIA.
- GPU de consumo: no se indica compatibilidad con GPU consumer; el runtime exige arquitectura RDNA4 (gfx1201).
- Opciones de despliegue: Radiance 2.11.0 standalone con plugins personalizados de arquitectura Muse y vocabulario QAD empaquetado, desde el repositorio vllm-radiance. No es cargable con Transformers o vLLM estándar, ni se mencionan llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT mediano de 201 ms (TP1) y 123 ms (TP2); decodificación ponderada de 124,3 y 204,6 tokens/s; agregado de hasta 332,4 tokens/s (TP1) y 577,0 tokens/s (TP2) en C8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4 (este) | 30B | 131.072 tokens totales en la config. medida | INT4 trellis IQ4R V4, RAD2 | apache-2.0 | AMD RDNA4 (R9700) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | INT4, checkpoint de Meta | no disponible en la información | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | no disponible (modelo asistente) | no disponible | INT4, checkpoint de Meta | no disponible en la información | no disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | pesos originales | no disponible en la información | no disponible |

No se dispone de datos de rendimiento de los modelos base de Meta en la información proporcionada, por lo que no es posible comparar cifras de benchmarks. Tampoco se identifican alternativas de otros fabricantes con datos verificables en esta ficha.

## Limitaciones y advertencias

- Requiere el runtime Radiance con plugins de arquitectura Muse y vocabulario QAD empaquetado; un cargador estándar de Transformers o vLLM no puede abrir los ficheros.
- Los pesos son experimentales (RAD2) y están orientados a RDNA4/gfx1201; no hay evidencia de funcionamiento en otras GPU.
- La comparación TP1 frente a TP2 no aísla el efecto del número de GPU, porque las configuraciones de drafting difieren.
- El asistente usa proyecciones de 3 bits en feed-forward, lo que puede degradar la calidad respecto al target; el autor recomienda el fichero target-only como línea base para verificar salidas especulativas.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni datos de sesgo o alucinación en la información disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La licencia del paquete es apache-2.0, pero el autor remite a una política de uso upstream (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta; es una conversión comunitaria sin validación externa extensa.
- No se debe concatenar ficheros ni suministrar un segundo asistente: cada fichero es un paquete de pesos autónomo.
- El límite de benchmark fue de 8.192 tokens, aunque la configuración admite 131.072 tokens totales; el rendimiento en contextos muy largos no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4
- Repositorio Radiance (runtime, instalación y documentación): https://github.com/magiccodingman/vllm-radiance
- Modelo original Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 target de Meta (revisión a40eef960bfbb0afd41ced4ba1fc168f46d968bf): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Checkpoint INT4 assistant de Meta (revisión 1966a87abdb368b106ae19d1382667ecf6d0b928): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant/tree/1966a87abdb368b106ae19d1382667ecf6d0b928
- Fichero target: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4.rad
- Bundle DFlash2: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2.rad
- Checksums: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/LICENSE
- Política de uso upstream: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4/blob/main/USAGE_POLICY.md
