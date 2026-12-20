# loom-draft/mradermacher-gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF`, en su cuantizacion `Q4_K_M`. No es un modelo nuevo: es un empaquetado optimizado para ejecutar ese GGUF sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` / `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`).

El modelo subyacente es un Gemma 4 de 26.000 millones de parametros totales con arquitectura MoE de 4.000 millones de parametros activos (de ahi el sufijo `26B-A4B`), afinado por `mradermacher` a partir de una variante "ultra-uncensored-heretic" del modelo instructivo. El interes practico del paquete Loom es el rendimiento en hardware AMD de gama integrada: el autor reporta 60,4 tok/s de decodificacion en prompt corto y 1.529,9 tok/s de prefill en documento de 1k tokens sobre un runner Strix Halo a 85 W, con margenes de entre -13 % y +8 % frente a llama.cpp ROCm.

La relevancia actual es acotada: se trata de un borrador de runtime (requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no sirven estos programas) y de un modelo afinado para eliminar restricciones de contenido, lo que limita su uso en produccion con usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, segun la nomenclatura `26B-A4B` del checkpoint base; detalles internos no disponibles |
| Parametros totales | 26 000 millones (segun el identificador del modelo) |
| Parametros activos | 4 000 millones (segun el identificador del modelo) |
| Longitud de contexto | 40 960 tokens por peticion (limite del preset Loom); el GGUF base se sirvio con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-ultra-uncensored-heretic.i1-Q4_K_M.gguf`) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un modelo Gemma 4 en configuracion MoE: 26B de parametros totales con 4B activos por token, lo que reduce el coste de inferencia frente a un denso de tamano equivalente. El sufijo `it` indica ajuste para instrucciones y `heretic`/`ultra-uncensored` corresponde a un afinado orientado a eliminar mecanismos de rechazo y censura del modelo instructivo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion en ninguna de las dos etapas de ajuste.

El paquete Loom en si no modifica los pesos: contiene programas generados por `loom-port` (commit `85a695125d`) que compilan kernels especificos para el runtime `hrx-system` (commit `cffb8e5e85`), con backports del propio `loom-port`. El despliegue usa `loom-serve` con `--pool_backing=fixed` (pool de memoria reservado de antemano) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por peticion segun el preset del paquete.
- Maximo de 4 096 tokens de salida (parametro `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Ajuste de esfuerzo de razonamiento: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).

## Casos de uso

- Servicio local de chat en AMD Strix Halo: desplegar `loom-serve` en una maquina con APU Strix Halo y exponer `/v1/chat/completions` para un asistente local, aprovechando los 60,4 tok/s de decodificacion en prompt corto medidos a 85 W.
- Procesado de documentos largos en local: con 40 960 tokens de contexto y 1.529,9 tok/s de prefill en 1k tokens (868,5 tok/s en 32k), es viable resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens sin salir de la maquina.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y datos crudos frente a llama.cpp ROCm `b1412`, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en hardware AMD.
- Generacion de codigo asistida en entornos con GPU AMD: el modelo base es un instructivo de proposito general y el paquete expone una API estandar, integrable en extensiones de editor o scripts de automatizacion.
- Investigacion sobre modelos sin censura: el ajuste `ultra-uncensored-heretic` resulta adecuado para estudiar el comportamiento de modelos sin mecanismos de rechazo en tareas de red teaming o analisis de seguridad, siempre en entornos controlados.
- Prototipado de agentes con contexto largo: la ventana de 40k tokens permite mantener historiales extensos en tareas multi-paso, aunque la concurrencia de 1 peticion limita el despliegue a un usuario o flujo secuencial.
- Desarrollo de kernels y portabilidad: los programas `.loom` generados por `loom-port` sirven de referencia para quien quiera portar otros GGUF al runtime `hrx-system` en GPUs AMD.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF, mismo runner y mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 60,4 | +0 % |
| Decodificacion tok/s, contexto 2k | 56,0 | +8 % |
| Decodificacion tok/s, contexto 32k | 43,4 | -1 % |
| Prefill tok/s, documento 1k | 1 529,9 | +7 % |
| Prefill tok/s, documento 2k | 1 556,6 | +8 % |
| Prefill tok/s, documento 8k | 1 425,3 | -3 % |
| Prefill tok/s, documento 16k | 1 163,6 | -8 % |
| Prefill tok/s, documento 32k | 868,5 | -13 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correctitud de la model card incluye una compuerta `golden` (tokens greedy y top-5 log-probs frente a llama.cpp sobre el mismo GGUF) cuyo resultado aparece truncado en la informacion proporcionada, y `kernel_tests` figura como "sin evidencia".

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo validado en las mediciones.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 26B ocupa del orden de 15-16 GB de pesos, a lo que se suman las estructuras de contexto para 40 960 tokens.
- GPU recomendadas: Strix Halo en el limite de 85 W segun el autor; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` desde `hrx-loom` 0.3.0 (con la salvedad de que las versiones publicadas no sirven estos programas y hay que compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull` una vez disponible un release compatible.
- Latencia y throughput: 60,4 tok/s de decodificacion en prompt corto y 1.529,9 tok/s de prefill en 1k tokens; a 32k de contexto, 43,4 tok/s de decodificacion y 868,5 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 26B-A4B heretic, Q4_K_M en Loom) | 26B totales / 4B activos | 40 960 tokens (preset Loom) | 60,4 tok/s decodificacion, 1.529,9 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| GGUF original `mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF` | 26B totales / 4B activos | 65 536 tokens en la comparativa (`-c 65536`) | Base de la comparativa; llama.cpp ROCm como referencia | MIT | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 26B totales / 4B activos | 65 536 tokens | Referencia: margenes de -13 % a +8 % a favor de Loom segun la fila | MIT (runtime) | Publico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- El ajuste `ultra-uncensored-heretic` elimina mecanismos de rechazo del modelo instructivo, lo que incrementa el riesgo de generar contenido danino o inapropiado; no es apto para productos expuestos a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para este checkpoint afinado; el ajuste sobre el modelo instructivo puede degradar la fidelidad factual.
- Capacidades multimodales del modelo upstream (imagen y audio) no estan disponibles en Loom.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4 096 tokens por peticion en el preset.
- Tool calling y modo de razonamiento no estan determinados en la model card, por lo que no deben asumirse en produccion.
- Correctitud: `kernel_tests` figura como "sin evidencia" y la compuerta `golden` aparece truncada; no hay garantia publicada de equivalencia numerica con llama.cpp.
- El rendimiento solo esta medido en Strix Halo a 85 W; no hay datos para otras GPUs.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingue.
- La licencia MIT del paquete no exime de las obligaciones de la licencia del modelo base, que no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-ultra-uncensored-heretic-i1-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597431676
