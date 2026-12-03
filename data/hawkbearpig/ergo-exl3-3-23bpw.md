# HawkBearPig/Ergo-EXL3-3.23bpw

## Resumen

Ergo-EXL3-3.23bpw es una cuantizacion en formato EXL3 del modelo Ergo de Amazon (Amazon-FMR/Ergo-bf16), un transformer con arquitectura de mezcla de expertos (MoE) de 1,1 billones de parametros, 64 capas y 256 expertos enrutados por capa. La publica el usuario HawkBearPig como checkpoint de precision mixta orientado a desarrolladores de runtimes, no como un modelo listo para usar en produccion. El objetivo es comprimir los 2,2 TB de pesos BF16 hasta 456,2 GB (3,23 bits por peso) para que el modelo quepa en cuatro maquinas con 128 GB de memoria unificada cada una, un presupuesto que la propia release de 4 bits de Amazon (MXFP4, 626 GB) supera.

La innovacion principal es la asignacion de anchos de bit por capa y por matriz: los expertos enrutados (el 98 % de los pesos) usan 2, 3 o 4 bits segun la capa, mientras que las matrices de atencion, el experto compartido y la feed-forward densa de la capa 0 se guardan a 5 bits, y la cabeza de salida a 6. El resultado es una variante que lee aproximadamente un 8 % menos de bytes por token decodificado que su hermana de 3,25 bpw, con un incremento de divergencia KL de alrededor del 3 %.

Es relevante ahora porque demuestra que es posible llevar un modelo de escala trillonaria a un formato que cabe en hardware de memoria unificada moderada, con una perdida de fidelidad frente a BF16 inferior a la de la cuantizacion oficial de 4 bits en sesiones de chat, tool calling, codigo y escritura tecnica. No obstante, ningun runtime publicado carga aun este layout: exllamav3 no implementa la arquitectura Ergo y transformers no lee EXL3, por lo que el repositorio debe tratarse como material de referencia para quien desarrolle cargadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 64 capas, 256 expertos enrutados por capa |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; precision mixta: expertos enrutados 2/3/4 bits, atencion y experto compartido 5 bits, cabeza de salida 6 bits; media 3,23 bits por peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (amazon-ergo-open-weight-license) |
| Formato de pesos | safetensors EXL3, un fichero por capa (65 ficheros) |

## Arquitectura y entrenamiento

El modelo base es Ergo de Amazon, un transformer de mezcla de expertos con 64 capas y 256 expertos enrutados por capa, con 1,1 billones de parametros totales. El 98 % de los pesos reside en los expertos enrutados, dos matrices por experto (up_proj y down_proj), por lo que el ancho de estas determina el tamano del paquete cuantizado. La model card no detalla el numero de parametros activos por token ni la composicion del dataset de entrenamiento original, ni si hubo fases de RLHF o DPO.

Esta variante aplica el cuantizador de exllamav3: retroalimentacion de error LDLQ contra una matriz hessiana de calibracion, seguida de codificacion trellis. La calibracion usa 720 filas de 2.048 tokens que mezclan texto general, codigo y sesiones de chat en el formato propio de Ergo, incluyendo bloques de razonamiento y llamadas a herramientas. Cada capa se calibra sobre la salida de las capas cuantizadas anteriores, y cada experto sobre los tokens que el router le envia. La receta asigna a cada capa su par de anchos de bit en funcion de mediciones de esa capa: gasta menos bits en las primeras capas, donde el modelo absorbe mejor el error, y mas bits donde el error cuesta mas, en la salida. Los expertos enrutados de esta variante son identicos byte a byte a los de la version de 6 bits (Ergo-EXL3-3.25bpw); la diferencia esta en que las matrices de atencion, el experto compartido y la feed-forward densa de la capa 0 bajan de 6 a 5 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con bloques de pensamiento (reasoning blocks), segun el formato de calibracion empleado.
- Llamadas a herramientas (tool calling) y sesiones con function calling.
- Generacion y comprension de codigo fuente.
- Escritura tecnica (documentacion, RFC) y prosa literaria.
- Capacidades de agente y razonamiento multi-paso, derivadas del modelo base.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponible.
- Nota: estas capacidades corresponden al modelo base Ergo; este checkpoint no ha generado texto con ningun runtime publicado.

## Casos de uso

- Desarrollo de runtimes de inferencia: el repositorio sirve como referencia de layout para quien implemente el cargador EXL3 de la arquitectura Ergo en exllamav3 u otro motor, ya que la model card describe el formato que debe leer un loader.
- Despliegue en clusters de memoria unificada: con 456 GB, el modelo cabe en cuatro maquinas de 128 GB de memoria unificada, lo que permite servir un modelo de 1,1T en hardware que no admite la release MXFP4 de 626 GB.
- Evaluacion de tecnicas de cuantizacion de precision mixta: los datos de error por profundidad y de matrices densas aisladas permiten estudiar como se propaga el error capa a capa en modelos MoE de gran escala.
- Investigacion sobre fidelidad de cuantizacion: las metricas de KL y acuerdo con BF16 sobre distintos tipos de texto (chat, tool calls, codigo, prosa) permiten comparar recetas de cuantizacion con criterios medibles.
- Atencion al cliente automatizada: una vez exista runtime, el modelo puede gestionar conversaciones multi-turno con tool calling, terreno donde este paquete iguala o supera a MXFP4 en acuerdo con BF16 (92,35 % frente a 91,78 % en sesiones de herramientas).
- Asistencia a la programacion: con un 98,64 % de acuerdo con BF16 en codigo fuente y perplexity de 1,149, es adecuado para autocompletado y generacion en pipelines de desarrollo, siempre que se resuelva la falta de runtime.
- Generacion de documentacion tecnica: el 98,94 % de acuerdo en escritura tecnica lo hace apto para redactar RFC y documentacion una vez desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark de tarea sobre este paquete y que ningun runtime ha generado texto con el. Si se ofrecen metricas de fidelidad frente a BF16 sobre texto retenido:

| Texto | Tokens | KL (este paquete) | KL (MXFP4) | Acuerdo (este paquete) | Acuerdo (MXFP4) | Perplexity BF16 | Este paquete | MXFP4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sesiones de chat, tokens del asistente | 103.416 | 0,0103 | 0,0140 | 97,70 % | 97,27 % | 2,253 | 2,257 | 2,252 |
| Sesiones con tool calls, tokens del asistente | 24.767 | 0,1000 | 0,1104 | 92,35 % | 91,78 % | 2,738 | 2,810 | 2,799 |
| Codigo fuente | 32.752 | 0,0123 | 0,0143 | 98,64 % | 98,62 % | 1,140 | 1,149 | 1,151 |
| Escritura tecnica | 12.282 | 0,0113 | 0,0126 | 98,94 % | 98,63 % | 1,122 | 1,130 | 1,134 |
| Prosa literaria | 24.564 | 0,0054 | 0,0053 | 99,42 % | 99,37 % | 1,083 | 1,087 | 1,086 |
| Conjunto total | 197.781 | 0,0213 | 0,0250 | 97,47 % | 97,15 % | 1,803 | 1,815 | 1,812 |

Error relativo mediano del estado oculto frente a BF16 por profundidad (sobre todo el texto retenido):

| Tras capa | 7 | 15 | 23 | 31 | 39 | 47 | 55 | 63 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este paquete | 2,4 % | 5,0 % | 6,2 % | 6,6 % | 7,8 % | 5,8 % | 11,9 % | 16,0 % |
| MXFP4 | 3,1 % | 5,0 % | 7,1 % | 7,0 % | 8,7 % | 6,4 % | 12,6 % | 17,9 % |

Matrices densas aisladas (expertos enrutados en BF16), sobre filas de codigo, tecnica y prosa:

| Ancho | KL | Acuerdo | Error del estado oculto tras la ultima capa |
|---|---:|---:|---:|
| 6 bits | 0,0021 | 99,54 % | 7,1 % |
| 5 bits | 0,0025 | 99,53 % | 8,0 % |
| 4 bits | 0,0038 | 99,34 % | no disponible |

## Requisitos de hardware

- Tamano del checkpoint: 456,2 GB en 65 ficheros safetensors (3,23 bits por peso).
- VRAM o memoria unificada estimada para inferencia: al menos 456 GB solo para pesos; el objetivo declarado son cuatro maquinas con 128 GB de memoria unificada cada una.
- Comparativa de espacio: BF16 ocupa 2,2 TB; la release MXFP4 de Amazon ocupa 626 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el diseno apunta a nodos con memoria unificada de 128 GB, no a GPUs discretas convencionales.
- Cabe en GPU de consumo: no; el tamano excede con mucho la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: exllamav3 es el motor de referencia del formato EXL3, pero no implementa la arquitectura Ergo; transformers no lee EXL3. No hay runtime funcional publicado para este paquete.
- Latencia y throughput: no disponible; la model card solo senala que un token decodificado lee aproximadamente un 8 % menos de bytes de pesos que la variante de 3,25 bpw.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bits | Tamano | Licencia | Runtime disponible |
|---|---|---|---|---|---|
| Ergo-EXL3-3.23bpw (este) | 1,1T | EXL3, 3,23 bpw | 456,2 GB | Amazon Ergo Open-Weights | No |
| Ergo-EXL3-3.25bpw | 1,1T | EXL3, 3,25 bpw | no disponible | Amazon Ergo Open-Weights | No |
| Ergo MXFP4 (Amazon) | 1,1T | MXFP4, 4 bits | 626 GB | Amazon Ergo Open-Weights | Si (release oficial de Amazon) |
| Ergo-bf16 (Amazon) | 1,1T | BF16 | 2,2 TB | Amazon Ergo Open-Weights | Si |

Frente a su hermana de 3,25 bpw, este paquete reduce bytes leidos por token alrededor de un 8 % a cambio de subir la KL de 0,0208 a 0,0213 y bajar el acuerdo del 97,51 % al 97,47 % en el conjunto total. Frente a MXFP4, mejora en KL y acuerdo en chat, tool calls, codigo y escritura tecnica, empata en prosa literaria y ocupa 170 GB menos, pero carece de runtime funcional, a diferencia de la release oficial.

## Limitaciones y advertencias

- No hay runtime que cargue este layout: exllamav3 no soporta la arquitectura Ergo y transformers no lee EXL3; no se ha generado texto con este paquete.
- No se ha ejecutado ningun benchmark de tarea; las metricas disponibles miden solo fidelidad frente a BF16 sobre texto retenido, no calidad absoluta.
- Ergo amplifica pequenas diferencias numericas capa a capa, de modo que incluso una variante casi sin perdida muestra divergencia medible; las cifras deben leerse contra MXFP4, no contra cero.
- El error del estado oculto crece con la profundidad y alcanza el 16,0 % tras la capa 63, lo que puede afectar a tareas que dependen de la representacion final.
- Idiomas: solo ingles declarado; el rendimiento en castellano u otras lenguas no esta caracterizado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales del modelo base.
- Licencia Amazon Ergo Open-Weights: es una licencia propia distinta de las licencias open source estandar; deben revisarse los terminos de uso comercial en el fichero LICENSE.md antes de cualquier despliegue productivo.
- El repositorio ocupa 456,2 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.23bpw
- Variante de 3,25 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia: LICENSE.md (en el repositorio del modelo)
