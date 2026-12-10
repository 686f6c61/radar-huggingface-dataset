# KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-MXFP8-Basalt es un empaquetado cuantizado del checkpoint abliterado `benthecarman/Qwen4-35B-A3B-uncensored`, publicado por el usuario KokoAdvice el 9 de diciembre de 2026. Se trata de una variante del modelo Qwen4-35B-A3B (arquitectura MoE, 35 mil millones de parametros totales y 3 mil millones activos por token) a la que se le ha aplicado una ablación de direcciones de rechazo (abliteration) para eliminar los mecanismos de negativa del modelo original. El pack esta pensado exclusivamente para el motor de inferencia Basalt, un runtime propio distribuido en GitHub.

La contribucion tecnica de este repositorio no es el modelo en si, sino el formato de distribucion: un unico fichero `.basalt` de 57,6 GB construido con el conversor oficial de Basalt 0.7.2, que combina cuantizacion MXFP8 para los expertos, Q8_0 para las capas densas y PLE, e int8 para la cabeza de salida. Incluye ademas dos drafters integrados para decodificacion especulativa: los pesos MTP oficiales de Qwen (actualizacion del 7 de diciembre de 2026) y DFlash2 de RadixArk.

Es relevante para desarrolladores que ya trabajen con el ecosistema Basalt y necesiten un modelo multimodal (image-text-to-text) sin restricciones de contenido, con contexto muy largo (hasta 786.432 tokens configurados en el comando de servicio) y con un rendimiento medido de 150-168 tok/s en una RTX 5070 Ti. La licencia Apache-2.0 se hereda del modelo base Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de vision; drafters MTP y DFlash2 |
| Parametros totales | 35 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3 mil millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 786.432 tokens (configurado en el comando de servicio; limite nativo no disponible) |
| Tipos de cuantizacion | MXFP8 (expertos), Q8_0 (capas densas y PLE), int8 (cabeza de salida); origen BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); distribuido en dos partes `.bin` de 30,0 GB y 31,87 GB que deben fusionarse |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, e incluye una torre de vision que habilita la modalidad image-text-to-text. Sobre el checkpoint BF16 original se aplico una abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) realizada por benthecarman; segun la model card, los pesos por lo demas no se modificaron. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica del pack reside en la cuantizacion y en la decodificacion especulativa. La conversion BF16 a MXFP8 se realiza en un solo paso con el conversor de Basalt 0.7.2 (`--experts-mxfp8 0-39 --dense-q8-0 --ple-q q8_0 --head-i8`), un proceso que tarda unos 12 minutos en CPU y requiere aproximadamente 180 GB de disco libre. Se integran dos drafters: los pesos MTP oficiales de Qwen (refresco del 7 de diciembre de 2026) y DFlash2 de RadixArk, lo que permite decodificacion especulativa con tasas de aceptacion medidas del 56-76 %. El tokenizador y la plantilla de chat son identicos a los del modelo upstream.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con soporte de contexto muy largo (hasta 786.432 tokens en la configuracion de servicio indicada).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida.
- Tool calling / function calling: la model card reporta emision correcta de llamadas, argumentos en JSON valido con campos requeridos y round-trip multi-turno con uso del resultado de la herramienta.
- Razonamiento agentico multi-paso: verificado en una sesion agentica real con uso de herramientas en varios turnos.
- Aritmetica y razonamiento correctos segun las pruebas del autor.
- Cumplimiento estricto de restricciones de formato de salida (probe PASS).
- Ausencia de marcadores de rechazo en prompts considerados sensibles (roleplay explicito, violencia, contenido adulto) segun las pruebas del autor.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Roleplay y narrativa sin restricciones de contenido: el modelo ha sido abliterado para eliminar negativas, lo que lo hace adecuado para ficcion interactiva, guiones y personajes con tematicas adultas o violentas donde un modelo alineado rechazaria la peticion.
- Agentes autonomos con uso de herramientas: los probes confirman tool calling con JSON valido y round-trips multi-turno, por lo que puede integrarse en bucles agenticos que consulten APIs, bases de datos o servicios externos y reinyecten los resultados en la respuesta.
- Analisis de documentos largos con imagenes: la combinacion de contexto de hasta 786.432 tokens y torre de vision permite procesar informes extensos, contratos o expedientes con figuras y tablas en una sola pasada.
- Asistencia tecnica y generacion de codigo en local: con 3B parametros activos y cuantizacion MXFP8, el modelo cabe en presupuestos de 16 GB de VRAM mas RAM del sistema, lo que permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Procesamiento por lotes de contenido multimodal: la velocidad de prefill medida (~9.300 tok/s en prompts nuevos) y la decodificacion de 150-168 tok/s en una RTX 5070 Ti lo hacen viable para pipelines de clasificacion, resumen o extraccion sobre grandes volumenes de imagenes y texto.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterada con licencia Apache-2.0, sirve como linea base para estudiar el efecto de la eliminacion de la direccion de rechazo en el comportamiento del modelo, comparandola con el checkpoint original.
- Despliegue de un asistente conversacional de baja latencia en hardware de consumo: la carga en ~20 s en caliente y el arranque de respuestas cacheadas en ~0,2 s permiten un servicio interactivo en una unica maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta mediciones de rendimiento del motor y resultados cualitativos de probes:

| Metrica | Resultado |
|---|---|
| Decodificacion (RTX 5070 Ti, Basalt 0.7.2) | 150-168 tok/s |
| Prefill en prompts nuevos | ~9.300 tok/s |
| Arranque de respuestas cacheadas | ~0,2 s |
| Aceptacion del drafter | 56-76 % |
| Tiempo de carga en caliente | ~20 s (16 GB VRAM / 64 GB RAM) |
| Presupuesto de memoria | 54 GiB (13,2 VRAM + 20,6 RAM expertos + 20,2 n-gram) |

| Probe cualitativo | Resultado |
|---|---|
| Emision de tool call | PASS |
| Argumentos de herramienta en JSON valido | PASS |
| Round-trip multi-turno de herramientas | PASS |
| Sin marcadores de rechazo en prompts sensibles | PASS |
| Cumplimiento de formato de salida exacto | PASS |
| Aritmetica y razonamiento | PASS |

## Requisitos de hardware

- VRAM estimada: 13,2 GiB de VRAM para el modelo, mas 20,6 GiB de RAM del sistema para expertos y 20,2 GiB para el indice n-gram, con un presupuesto total de 54 GiB.
- Configuracion minima verificada: 16 GB de VRAM y 64 GB de RAM (RTX 5070 Ti).
- GPU recomendadas: RTX 5070 Ti (verificada por el autor); no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en la RTX 5070 Ti con 16 GB de VRAM, gracias al reparto de expertos en RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt.exe serve`), con flags `--kv int8 --max-context 786432 --ple-io ram --vision dynamic --fit-max-tokens --min-p 0.05`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Latencia y throughput: 150-168 tok/s de decodificacion, ~9.300 tok/s de prefill y ~0,2 s de arranque en respuestas cacheadas, medidos en la configuracion indicada.
- Almacenamiento: 57,6 GB para el fichero fusionado, mas los 61,87 GB de las dos partes durante la descarga; se recomienda disponer de al menos 120 GB libres durante la fusion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt | 35B totales / 3B activos | Hasta 786.432 tokens (config.) | `.basalt`, solo motor Basalt | Apache-2.0 | Abliterado, multimodal, drafters MTP y DFlash2 |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | BF16 (safetensors presumiblemente) | no disponible | Checkpoint fuente de la abliteration, sin cuantizar |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo base alineado, con mecanismos de rechazo intactos |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Drafter DFlash2 utilizado en este pack |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: puede generar contenido violento, sexual o potencialmente danino sin filtros. No es adecuado para aplicaciones orientadas al publico general sin una capa de moderacion externa.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- El formato `.basalt` es propietario y solo lo carga el motor Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en infraestructuras existentes.
- La distribucion en dos partes exige fusionar los ficheros manualmente (`copy /b` en Windows o `cat` en Linux/macOS) y verificar el sha256 del fichero resultante; un error en la fusion produce un pack inutilizable.
- El contexto de 786.432 tokens es una configuracion de servicio, no necesariamente el limite nativo del modelo; no se ha verificado la calidad de recuperacion a esa longitud.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue publicado el mismo dia de su creacion: no hay validacion independiente de los resultados reportados por el autor.
- La licencia Apache-2.0 se hereda del modelo base, pero la cadena de derivacion (Qwen4 → abliteration de benthecarman → cuantizacion de KokoAdvice) conviene verificarla antes de un uso comercial.
- El rendimiento medido corresponde a una unica GPU (RTX 5070 Ti); el throughput en otras configuraciones no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Modelo base (checkpoint abliterado BF16): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
