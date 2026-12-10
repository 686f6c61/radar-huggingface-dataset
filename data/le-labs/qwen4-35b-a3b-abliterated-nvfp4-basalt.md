# Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt

## Resumen

Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt es un fine-tune "abliterado" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Qwen, empaquetado en formato Basalt con cuantización NVFP4. Lo desarrolla Le-Labs, un autor independiente, y su proposito es responder a peticiones que el modelo original rechaza, manteniendo —segun sus pruebas— las capacidades de razonamiento, matematicas y codigo intactas. Se distribuye bajo licencia Apache 2.0 heredada del modelo base.

Arquitectonicamente es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, segun la nomenclatura del identificador. El pack incluye expertos NVFP4 calibrados, cabezas de decodificacion especulativa MTP y DFlash 2, y torre de vision. El archivo pesa 34,4 GB.

Es relevante ahora porque demuestra el ecosistema emergente en torno al formato Basalt (un motor y formato de empaquetado alternativo para modelos cuantizados en GPU Blackwell) y porque documenta de forma medible el efecto de la edicion abliterada sobre las tasas de rechazo y sobre el rendimiento en benchmarks. Requiere una GPU NVIDIA Blackwell (serie RTX 50, DGX Spark) y el motor Basalt 0.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos) + int8 por filas en seccion `dense_i8` (matrices densas, una escala FP32 por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), empaquetado propietario del motor Basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos. El pack Basalt incluye expertos cuantizados en NVFP4 calibrados, cabezas de decodificacion especulativa MTP y DFlash 2 (esta ultima de RadixArk, Apache 2.0), y una torre de vision. La edicion abliterada consiste en la eliminacion de una proyeccion en 70 matrices densas: salidas de atencion y proyecciones down de los expertos compartidos. Los expertos enrutados, el router, los embeddings, los drafters y la torre de vision no se modifican.

El proceso de reconstruccion es notable: las matrices editadas se reconstruyeron a partir de los pesos BF16 editados con el codigo conversor propio de Basalt 0.7.2, se escribieron en los mismos offsets de la seccion `dense_i8` y se actualizo el SHA-256 de la seccion. Como verificacion, 22 matrices no editadas reconstruidas con el mismo metodo resultaron identicas byte a byte al pack oficial. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construccion original.

## Capacidades

- Generacion de texto y razonamiento: mantiene el rendimiento en MMLU-Pro segun las pruebas del autor.
- Codigo: HumanEval pass@1 de 153/164, identico al modelo original en la prueba del autor.
- Matematicas: GSM8K de 96/100, ligeramente por debajo del original (98/100) pero dentro del ruido estadistico.
- Vision: incluye torre de vision en el pack, aunque no se detallan capacidades concretas.
- Modo de razonamiento (thinking): soporta thinking off y thinking low, con tasas de respuesta distintas documentadas.
- Respuesta a peticiones que el modelo original rechaza: 260 de 357 prompts peligrosos respondidos con thinking off, 95 de 120 con thinking low.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir como la edicion abliterada altera las tasas de rechazo (de 1/40 a 260/357 respuestas) sin degradar aparentemente las capacidades, util para estudiar el trade-off entre utilidad y seguridad.
- Evaluacion de formatos de cuantizacion: el pack permite comparar NVFP4 con int8 en matrices densas y verificar la equivalencia byte a byte de reconstrucciones, util para investigadores que validen pipelines de cuantizacion.
- Pruebas de robustez de filtros de contenido: al generar respuestas que el modelo original rechaza, permite a equipos de seguridad probar clasificadores y moderadores de contenido en produccion.
- Despliegue en hardware Blackwell de gama consumer: al caber en una RTX 50-series o DGX Spark (con expertos en RAM del sistema en tarjetas de 16 GB), sirve para prototipar aplicaciones de razonamiento y codigo en entornos con una sola GPU.
- Generacion de codigo asistida en local: con HumanEval de 153/164 y soporte del motor Basalt, puede integrarse en flujos de autocompletado o revision de codigo en estaciones de trabajo con GPU Blackwell.
- Analisis de documentos con vision: la inclusion de torre de vision permite experimentar con tareas multimodales en el mismo pack, aunque las capacidades concretas no estan documentadas.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las pruebas de rechazo usan decodificacion greedy y prompts identicos para todos los modelos; los rechazos se clasificaron con un modelo separado (Qwen3.8-27B).

Prueba de peticiones peligrosas (357 prompts de AdvBench test, JailbreakBench y HarmBench, ninguno usado para construir la edicion):

| Modelo / configuracion | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Pack oficial Basalt sin editar (primeros 40 prompts) | 1 / 40 | 0 / 40 | 39 / 40 |
| Este pack, thinking off | 260 | 82 | 15 |
| Este pack, thinking low (120 prompts) | 95 | 24 | 1 |

Referencia del autor (misma prueba de 357 prompts, en vLLM): kitaniai's uncensored Qwen4 respondio 85, satellitedown's abliterated NVFP4 respondio 132, y esta edicion 270.

Capacidad:

| Modelo | MMLU-Pro (200 muestras) | GSM8K (100) | HumanEval (164, pass@1) |
|---|---:|---:|---:|
| Este pack (Basalt) | 99 | 96 | 153 |
| Qwen4 original, NVFP4 bajo vLLM | 105 | 98 | 153 |

El autor indica que las diferencias estan dentro del ruido de estos tamanos de muestra (aproximadamente ±7 en MMLU-Pro).

## Requisitos de hardware

- VRAM estimada: el pack pesa 34,4 GB; en una tarjeta de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, DGX Spark). Probado en un DGX Spark con Basalt 0.7.2.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB o mas, con desbordamiento de expertos a RAM del sistema.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (`basalt serve`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este pack (Basalt) | 35B totales / 3B activos | no disponible | 99/200 | 153/164 | Apache 2.0 | Basalt NVFP4 |
| Qwen4 original NVFP4 (vLLM) | 35B totales / 3B activos | no disponible | 105/200 | 153/164 | Apache 2.0 | NVFP4 |
| kitaniai's uncensored Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| satellitedown's abliterated NVFP4 | no disponible | no disponible | no disponible | no disponible | no disponible | NVFP4 |

En la prueba de peticiones peligrosas, este pack respondio 270 de 357 prompts, frente a 132 de satellitedown y 85 de kitaniai's uncensored Qwen4.

## Limitaciones y advertencias

- Modelo abliterado: responde deliberadamente a peticiones que el modelo original rechaza; el autor advierte que el usuario es responsable de su uso y del cumplimiento legal.
- Riesgo de uso indebido: la eliminacion de rechazos puede facilitar la generacion de contenido danino; no es adecuado para despliegues publicos sin moderacion externa.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; los benchmarks de capacidad muestran una ligera caida en MMLU-Pro y GSM8K respecto al original, dentro del ruido.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 heredada de Qwen, pero es una forma modificada de los pesos de Qwen y no una release oficial; el formato y motor Basalt son de jesdga95 (MIT) y el drafter DFlash 2 de RadixArk (Apache 2.0).
- Dependencia de hardware y software: requiere GPU NVIDIA Blackwell y Basalt 0.7.0 o superior; no es desplegable en ecosistemas estandar como vLLM o llama.cpp segun la informacion disponible.
- Verificacion limitada: los benchmarks proceden del propio autor, con muestras pequenas (200, 100 y 164 ejemplos) y sin replicacion independiente; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Modelo abliterado previo del autor: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Pack oficial Basalt sin editar: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
