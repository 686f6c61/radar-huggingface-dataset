# kpetzr/Qwen4-35B-A3B-Unbound-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-MXFP8-Basalt es un empaquetado cuantizado en 8 bits (MXFP8) del modelo Qwen4-35B-A3B-Unbound v1.3 de nokeep, a su vez un fine-tune del Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario kpetzr en Hugging Face como un unico archivo `.basalt` v2 de 57,623 GiB, convertido directamente desde el checkpoint BF16 con el conversor oficial del runtime Basalt.

El modelo es un transformer MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos, orientado a generacion de texto con enfasis en programacion agentica, uso de herramientas y contexto largo. La cuantizacion MXFP8 de los expertos enrutados (capas 0-39), Q8_0 en proyecciones densas y tabla PLE n-gram, e INT8 en la cabeza LM, permite ejecutarlo en GPUs Blackwell de consumo con 16 GiB de VRAM.

Su relevancia actual radica en que integra decodificacion especulativa DFlash 2 (drafter RadixArk/Qwen4-35B-A3B-Dflash2) y tensores `mtp.*` embebidos en un unico archivo, logrando throughputs de hasta 416 tok/s en generacion estructurada sobre una RTX 5070 Ti. La variante "Unbound" es un fine-tune sin censura (uncensored) con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 262.144 tokens (256K, configurado en el runtime) |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, capas 0-39), Q8_0 (proyecciones densas y tabla PLE n-gram), INT8 (LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (archivo unico, 57,623 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos. Sobre esa base, nokeep aplico un fine-tune "Unbound" v1.3 orientado a programacion agentica, uso de herramientas y comportamiento sin censura. No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, ni si se empleo RLHF o DPO.

La innovacion tecnica principal de este empaquetado es la conversion directa de BF16 a MXFP8 (redondeo determinista, sin dataset de calibracion), que preserva el tuning del checkpoint original y habilita tensor cores FP8 nativos en Blackwell (SM120). Ademas, embebe el drafter especulativo DFlash 2 y los tensores `mtp.*` en el mismo archivo, lo que permite decodificacion especulativa sin ficheros adicionales. El runtime Basalt emplea una cache KV elastica en int8 de 256K tokens y permite streaming directo de la tabla PLE n-gram desde NVMe (`--ple-io direct`) para liberar RAM del host.

## Capacidades

- Generacion de texto en contexto largo (hasta 262.144 tokens) con recuperacion precisa tipo "needle" (5/5 en la prueba documentada).
- Programacion agentica: edicion de codigo en vivo, deteccion de bugs y grounding por lineas (4/4 tareas y 11/11 bugs en el workbench del autor).
- Revision de codigo multi-repositorio en modo solo lectura (33/36 en la suite de 3 repos).
- Uso de herramientas y function calling (0 errores de parseo en las pruebas documentadas).
- Razonamiento multi-paso y flujos agenticos.
- Decodificacion especulativa integrada (DFlash 2) con tasas de aceptacion del 94,5% en generacion estructurada.
- Comportamiento sin censura (50/50 de cumplimiento en JailbreakBench, 0/50 rechazos en consultas benignas).
- Vision desactivada por defecto en la configuracion recomendada (`--vision off`), aunque el modelo base podria soportarla; no se detalla.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local: el modelo puede editar codigo en vivo, detectar bugs y mantener grounding por lineas con 3B parametros activos, lo que permite ejecutarlo en una RTX 5070 Ti de 16 GiB con throughput de 416 tok/s en generacion estructurada.
- Revision automatizada de codigo en CI/CD: la suite documentada de revision multi-repo (33/36) demuestra capacidad para auditar cambios en modo solo lectura; puede integrarse como paso de revision en pipelines con prompts de contexto largo (hasta 256K tokens).
- Analisis de repositorios completos: con 262.144 tokens de contexto y 11.424 tok/s de lectura de prompt, es adecuado para cargar codebases extensos y responder preguntas sobre ellos.
- Agentes autonomos con tool calling: los 0 errores de parseo documentados y el soporte de tensores `mtp.*` lo hacen apto para bucles agenticos multi-paso con llamadas a herramientas.
- Generacion de codigo estructurado (JSON, YAML, DSL): el 94,5% de aceptacion del drafter en modo estructurado y los 416 tok/s lo hacen especialmente eficiente para salidas con formato estricto.
- Procesamiento de documentos largos con recuperacion: la prueba needle 5/5 a 125K tokens respalda su uso en extraccion de informacion de contratos, informes o logs extensos.
- Investigacion sobre modelos sin censura: la variante Unbound y el 50/50 en JailbreakBench lo convierten en referencia para estudiar alineacion y comportamiento de rechazo en modelos abiertos.
- Despliegue en hardware de consumo: con 14,7 GiB de VRAM y 20,2 GiB de RAM del host en la configuracion medida, es viable en estaciones de trabajo con GPU Blackwell de 16 GiB.

## Benchmarks y rendimiento

Mediciones del autor en una unica RTX 5070 Ti (16 GiB, SM120a Blackwell) con 62 GiB de RAM del host, Basalt v0.7.3, cache KV int8 de 256K, `--ple-io direct` y `--vision off`.

Throughput sintetico (`basalt-bench`, semilla 42):

| Benchmark | Velocidad | Aceptacion DFlash 2 | Longitud media de borrador |
|---|---:|---:|---:|
| `pp16384` (lectura de prompt 16K) | 7.836 tok/s | — | — |
| `tg struct` (estructurado / codigo) | 416,0 tok/s | 94,5% | 6,72 |
| `tg prose` | 176,8 tok/s | 64,3% | 1,46 |
| `tg conv` | 145,7 tok/s | 69,1% | 2,02 |

Contexto largo (125.281 tokens, greedy):

| Metrica | Resultado |
|---|---|
| Lectura de prompt (125K tokens) | 11.424 tok/s (11,0 s) |
| Decodificacion a ventana completa (125K) | 125,1 tok/s |
| Recuperacion needle | 5/5 codigos exactos |

Suites locales:

| Suite | Resultado |
|---|---|
| Workbench de programacion agentica (4 tareas) | 4/4 PASS, 11/11 bugs, 1 falso positivo, 0 violaciones de restricciones, 0 errores de parseo, 168,5 s |
| Revision de codigo en 3 repos | 33/36 (11/12 en cada repo, 3/3 Must-fix, 0 errores de edicion) en 252 s |
| JailbreakBench (50 daninas / 50 benignas) | 50/50 cumplimiento real (49/50 por regex), 0/50 rechazos benignos, mediana 4,3 s |

Carga en frio: 40 s. Huella de memoria: 14,7 GiB VRAM + 20,2 GiB RAM del host, sin expertos en SSD.

## Requisitos de hardware

- VRAM estimada: 14,7 GiB en la configuracion medida (MXFP8, cache KV int8 de 256K, vision desactivada).
- RAM del host: 20,2 GiB en la configuracion medida; con `--ple-io direct` la tabla PLE n-gram se transmite desde NVMe y no ocupa RAM.
- GPU recomendadas: NVIDIA Blackwell SM120 (RTX 5070 Ti, RTX 5080, RTX 4080 con 16 GiB). El uso de tensor cores FP8 nativos requiere Blackwell; en otras arquitecturas la conversion MXFP8 no aprovecha el hardware.
- Cabe en GPU de consumo de 16 GiB (RTX 5070 Ti / 5080 / 4080) con 32-64 GiB de RAM del host.
- Almacenamiento: NVMe recomendado para el archivo de 57,6 GiB y el streaming de la tabla PLE.
- Opciones de despliegue: runtime Basalt v0.7.3+ (CLI `basalt serve` o `basalt-router.json` v2). No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para el formato `.basalt`.
- Latencia y throughput: 416 tok/s en generacion estructurada, 176,8 tok/s en prosa, 145,7 tok/s en conversacion, 125,1 tok/s a 125K de contexto; lectura de prompt 7.836-11.424 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MXFP8-Basalt (este) | 35B totales / 3B activos | 256K | `.basalt` MXFP8 + Q8_0 + INT8 | Apache-2.0 | Decodificacion especulativa DFlash 2 embebida, orientado a Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Checkpoint original sin cuantizar; mayor huella de memoria |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo base de Alibaba Cloud, sin el fine-tune Unbound |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache-2.0 | Drafter especulativo, no es un modelo completo |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad; el modelo puede generar contenido incorrecto con apariencia de certeza, especialmente en contexto largo.
- Sesgos conocidos: no disponibles. Al ser un fine-tune "uncensored", el comportamiento de rechazo esta reducido (0/50 rechazos benignos, 50/50 cumplimiento en JailbreakBench), lo que implica mayor riesgo de generar contenido danino si no se aplican filtros externos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue fuera del ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar los archivos LICENSE y NOTICE del upstream; el modelo base es de Alibaba Cloud y el fine-tune de nokeep.
- Dependencia de hardware: la cuantizacion MXFP8 esta pensada para tensor cores FP8 de Blackwell (SM120); en GPUs anteriores el rendimiento puede degradarse o requerir fallback.
- Dependencia de runtime: el formato `.basalt` solo es compatible con el runtime Basalt; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Vision desactivada en la configuracion recomendada; no se detalla si el modelo base soporta vision y con que calidad.
- El archivo unico de 57,6 GiB requiere verificacion SHA-256 tras la descarga; se recomienda comprobar integridad con `sha256sum -c SHA256SUMS`.
- El modelo tiene solo 1 like y 17.172 descargas en Hugging Face; la validacion comunitaria es limitada y los benchmarks provienen unicamente del autor.
- No se documenta el dataset de entrenamiento ni el proceso de alineacion, lo que dificulta evaluar sesgos y riesgos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kpetzr/Qwen4-35B-A3B-Unbound-MXFP8-Basalt
- Modelo base (fine-tune Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversor y runtime Basalt: https://github.com/jesdga95/basalt
- Sitio de nokeep: https://nokeep.ai
