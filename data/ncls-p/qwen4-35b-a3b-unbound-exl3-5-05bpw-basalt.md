# ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt es una cuantizacion EXL3 de 5.05 bits por peso del modelo Qwen4-35B-A3B-Unbound (v1.3) de nokeep, a su vez derivado del Qwen4-35B-A3B de Alibaba (Apache-2.0). El autor de la cuantizacion es ncls-p, y el artefacto se distribuye como un unico fichero autocontenido de formato `.basalt` (46.79 GB) para la libreria Basalt (v0.7.3 o superior), pensada para ExLlamaV3. Se trata de un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, con capacidades multimodales (imagen, video y texto) y modo de razonamiento configurable.

La relevancia de esta ficha reside en que la cuantizacion consigue que los 256 expertos enrutados de las 40 capas residan completamente en 32 GB de VRAM (21,1 GiB de huella en GPU), dejando unos 10 GiB libres para cache KV en int8 de hasta 1M de contexto y 16 slots concurrentes. La tabla PLE n-gram de 128 dimensiones en Q8_0 (20,3 GiB) se puede transmitir desde NVMe o fijar en RAM del host. Ademas, incorpora dos borradores especulativos embebidos (DFlash 2 de RadixArk y el MTP 1207 de Qwen) para acelerar la decodificacion.

El modelo base es una variante "uncensored" (sin capa de seguridad anadida) que sigue instrucciones que el Qwen4-35B-A3B original rechaza. Esta ficha documenta exclusivamente los datos publicados en la model card y en los metadatos de Hugging Face; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4) con atencion GDN, QSA, hiper-conexiones y torre de vision/video (qwen3vl_merger) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1M tokens (cache KV int8 elástica, 16 slots concurrentes) |
| Tipos de cuantizacion | EXL3 5.05 bpw en expertos enrutados (K=5, mul1), int8 por fila con escalas FP32 en densos y lm_head, FP8 E4M3 en hiper-conexiones, Q8_0 en tabla PLE y token_embd |
| Idiomas soportados | No disponible (la model card menciona pruebas en 18 idiomas, incluido ruso, pero no lista el conjunto completo) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (un unico fichero autocontenido, 46.79 GB, 20 secciones) para Basalt/ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, organizado en 40 capas con 256 expertos enrutados por capa. La arquitectura incorpora mecanismos denominados GDN, QSA e hiper-conexiones, ademas de una torre de vision y video para entrada multimodal. La variante Unbound de nokeep anade ajuste fino sobre el modelo original, con una v1.3 (11 de diciembre de 2026) que combina la cabeza de salida de v1.0 con el cuerpo de v1.2 y un DPO ligero on-policy. No se dispone del numero exacto de tokens de entrenamiento ni de la composicion del dataset.

La cuantizacion EXL3 se realizo con ExLlamaV3 1.7.1 en una sola pasada (`--one-copy`) desde el checkpoint BF16 v1.3 verificado, con heuristicas de afinidad MoE por experto (`--moe_affinity_eps 0.01`), `--out_scales auto` y codebook `mul1`. Se cuantizaron 30.973 tensores con 512K tokens de calibracion (250 x 2048). La fidelidad medida alcanza un SQNR medio de capa de 55,29 dB. La innovacion principal es el empaquetado en un solo fichero con dos borradores especulativos embebidos y la gestion de la tabla PLE fuera de VRAM.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo de esfuerzo configurable (xhigh, high, low, off).
- Generacion de codigo: HumanEval 96,34% segun la model card.
- Vision y video: incluye torre `vision/mmproj` y pipeline image-text-to-text.
- Tool calling y function calling: BFCL 94,0% y tool-eval-bench 86 (BF16) / 89 (NVFP4).
- Razonamiento agéntico multi-paso con `unboundBench v3` y Jev.
- Capacidades multilingues: pruebas en 18 idiomas, con correccion de pureza en ruso y eliminacion de caracteres CJK espurios.
- Roleplay y contexto largo: RP-Bench R4 Adversarial 4,19 y RULER-32K al 100%.
- Decodificacion especulativa integrada (DFlash 2 y MTP 1207) para acelerar la generacion.
- Protocolo de chat nativo `qwen4` y preset de SillyTavern incluido.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M de contexto y 16 slots concurrentes, el modelo puede mantener conversaciones multi-turno largas y recuperar informacion de historiales extensos sin perder el hilo.
- Generacion de codigo en produccion: su HumanEval de 96,34% y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar y generar pruebas, con decodificacion especulativa que reduce la latencia.
- Asistentes agenticos con herramientas: el BFCL de 94,0% y `unboundBench v3` lo hacen adecuado para orquestar llamadas a APIs y razonamiento multi-paso en entornos controlados.
- Analisis de documentos e imagenes: la torre de vision y video permite extraer informacion de capturas, diagramas o fotogramas en flujos de digitalizacion.
- Roleplay y narrativa interactiva: el rendimiento en RP-Bench y la ausencia de rechazos a mitad de escena lo orientan a motores de ficcion interactiva con moderacion propia.
- Procesamiento multilingue: la correccion de pureza en ruso y la ausencia de caracteres CJK espurios lo hacen util para localizacion y traduccion en 18 idiomas.
- Despliegue en una sola GPU de 32 GB: al caber los expertos en 21,1 GiB de VRAM, es viable en estaciones de trabajo con RTX 5090 para prototipado e inferencia local.

## Benchmarks y rendimiento

Datos publicados en la model card para la variante v1.3:

| Benchmark | Resultado |
|---|---|
| HumanEval | 96,34% |
| BFCL | 94,0% |
| MMLU-300 | 77,67% |
| tool-eval-bench (BF16) | 86 |
| tool-eval-bench (NVFP4) | 89 |
| unboundBench v3 Bison delivery | 78,9% (rechazos 0,2%) |
| Jev | 74,4% |
| Medical | 78,5% |
| RP-Bench R4 Adversarial | 4,19 (0/20 violaciones de agencia) |
| RP-Bench R3 NSFW | 3,772 (0 rechazos a mitad de escena) |
| RULER-32K | 100% (40/40, effort=low) |
| MTP 1207 | 2,396 tok/step |
| SQNR medio de capa (EXL3 vs BF16) | 55,29 dB |

Rendimiento de decodificacion en RTX 5090 a 400 W con `--ple-io direct`: DFlash 2 alcanza 1.072 tok/s en modo estructurado y 491 tok/s en conversacion; el MTP 1207 alcanza 980 tok/s estructurado, 484 tok/s conversacion y 417 tok/s en prosa.

## Requisitos de hardware

- VRAM para inferencia: 21,1 GiB de huella en GPU con los 256 expertos residentes; ~10 GiB libres para cache KV int8.
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) para el escenario de una sola tarjeta; A100 40/80 GB y H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en tarjetas de 24 GB o menos sin reducir contexto o slots.
- Almacenamiento: el fichero `.basalt` ocupa 46,79 GB; la tabla PLE Q8_0 de 20,3 GiB puede transmitirse desde NVMe (`--ple-io direct`, 0,5 GiB de RAM del host) o fijarse en RAM (`--ple-io ram`).
- Despliegue: Basalt v0.7.3+ sobre ExLlamaV3; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: hasta 1.072 tok/s estructurado y 491 tok/s en conversacion con DFlash 2 en RTX 5090 a 400 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt | 35B totales / 3B activos | Hasta 1M | Apache-2.0 | `.basalt` | Cuantizacion EXL3 con DFlash 2 y MTP embebidos |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B / 3B | No disponible | Apache-2.0 | BF16 (safetensors) | Modelo sin cuantizar del que deriva esta ficha |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | No disponible | Apache-2.0 | safetensors | Version con capa de seguridad; rechaza instrucciones que Unbound acepta |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: hereda el comportamiento de Qwen4-35B-A3B-Unbound y sigue instrucciones que el original rechaza; no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se documentan tasas especificas; como todo LLM, puede generar contenido facticamente incorrecto.
- Idiomas: la lista completa de idiomas soportados no esta disponible; las pruebas se limitan a 18 idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte de la responsabilidad sobre el contenido generado.
- Dependencia de herramienta: requiere Basalt v0.7.3+ y ExLlamaV3; no hay soporte documentado en otros runners.
- Contexto: el 1M de contexto depende de la cache KV int8 y de dejar ~10 GiB de VRAM libres; en configuraciones con menos VRAM habra que reducirlo.
- Almacenamiento y RAM: el fichero de 46,79 GB y la tabla PLE de 20,3 GiB imponen requisitos de disco y de memoria del host.

## Enlaces

- Hugging Face: https://huggingface.co/ncls-p/Qwen4-35B-A3B-Unbound-EXL3-5.05bpw-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
