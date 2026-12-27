# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt

## Resumen
Swift-Qwen4-35B-A3B-LiberShift-Basalt es un paquete de cuantizacion en formato `.basalt` publicado por el usuario akumaburn, derivado de su propio build BF16 Swift-Qwen4-35B-A3B-LiberShift, que a su vez parte de ukisai/Swift-Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, orientado a tareas de imagen-texto (pipeline `image-text-to-text`) y disenado para ejecutarse en el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120 y sm_121).

El modelo es una variante "abliterated" o "uncensored": se le ha eliminado deliberadamente la alineacion de seguridad, de modo que responde a solicitudes que el modelo base rechaza. El propio autor lo marca explicitamente como artefacto de investigacion y sin garantia. La relevancia actual radica en que ofrece dos formatos cuantizados (NVFP4 calibrado y MXFP8) con datos publicados de divergencia KL frente a BF16, perplexity y velocidad de decodificacion, ademas de integrar un borrador especulativo MTP y el draft block DFlash 2 de RadixArk dentro del mismo archivo.

El repositorio ocupa 96,3 GB en total y acumula 20.871 descargas y 6 likes. La licencia declarada es Apache 2.0, aunque las etiquetas del autor incluyen `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del linaje Qwen4; incluye torre de vision y capa borrador MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B, segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos calibrados) + tabla n-gram IQ4_NL; MXFP8 + tabla n-gram Q8_0; el repo base ofrece BF16, GGUF, MACaQ-R y SmoothQuant W8A8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiqueta adicional `research-only` en el autor) |
| Formato de pesos | `.basalt` (version de formato 2, motor Basalt v0.7.3); el repo base incluye safetensors BF16 y GGUF |

Datos adicionales de los paquetes publicados en este repositorio:

| Archivo | Expertos | Tabla n-gram | Tamano | KL vs BF16 | Perplexity vs BF16 | Mismo top-1 que BF16 |
|---|---|---|---|---|---|---|
| ...LiberShift-NVFP4.basalt | NVFP4 calibrado | IQ4_NL | 34,4 GB | 0,0673 | +1,25% (7,251) | 89,0% |
| ...LiberShift-MXFP8.basalt | MXFP8 | Q8_0 | 61,9 GB | 0,0324 | +0,69% (7,211) | 92,2% |

La medicion se realizo con `tools/ppl_gate.py` del motor Basalt sobre WikiText-2 test, 80 fragmentos de 512 tokens, tomando como referencia un fichero de divergencia KL de llama.cpp generado a partir del GGUF BF16 del mismo modelo (perplexity 7,161).

## Arquitectura y entrenamiento
El modelo es un transformador MoE con 35B de parametros totales y 3B activos, heredero del linaje Qwen4 MoE. Cada paquete `.basalt` es autocontenido e incluye pesos, tokenizador, plantilla de chat, torre de vision (vision sidecar), tabla n-gram (PLE, *probability lookup / n-gram table*), la propia capa borrador MTP del modelo y el block drafter DFlash 2 de RadixArk. La decodificacion especulativa usa por defecto MTP para el primer token y DFlash 2 para el resto del bloque; el modelo principal verifica cada token propuesto, por lo que el drafting afecta a la velocidad y no a la salida.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada para la version base. Si se documenta que se han aplicado ediciones de rechazo ("refusal-edited") sobre el modelo fuente ukisai/Swift-Qwen4-35B-A3B para producir la variante LiberShift BF16, de la que derivan estos paquetes. La revision BF16 de origen fue reajustada para modo razonamiento el 2026-12-26; los archivos descritos derivan de la revision `62e2d91`, que segun el autor es mejor con el razonamiento desactivado (6 rechazos reales por cada 100 frente a 7) y peor con el razonamiento activado (29 por cada 100 frente a 2). Todas las cifras de rechazo publicadas se midieron con el modo razonamiento desactivado.

## Capacidades
- Generacion de texto en general, con soporte de modo razonamiento (*thinking*) configurable, aunque el autor advierte que el comportamiento de rechazo empeora cuando se activa.
- Entrada de imagen (pipeline `image-text-to-text`); la torre de vision se activa con la opcion `--vision 0` del servidor Basalt.
- Capacidades de codigo y listas, con velocidades de decodificacion diferenciadas segun el tipo de contenido.
- Decodificacion especulativa integrada mediante MTP y DFlash 2, con verificacion por parte del modelo principal.
- Compatibilidad a nivel de tokenizador con el tokenizador BF16 del modelo original: la plantilla de chat renderizada con el tokenizador BF16 y enviada como texto produce los mismos identificadores de token.
- API compatible con OpenAI y Anthropic en el servidor Basalt (por defecto en 127.0.0.1:8080).
- Soporte de ejecucion con expertos divididos entre VRAM y RAM del sistema, util en GPUs de poca memoria.
- Capacidad "uncensored": el modelo aceptara solicitudes que el base rechaza, lo cual se presenta como caracteristica experimental y no como una capacidad productiva segura.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE con la alineacion eliminada y comparar tasas de rechazo con el modelo original usando el mismo protocolo (greedy, 100 tokens nuevos, sin modo razonamiento, clasificador BERT de Heretic).
- Evaluacion de cuantizacion NVFP4 frente a MXFP8: los datos de KL, perplexity y coincidencia top-1 permiten cuantificar la perdida de calidad de cada formato en WikiText-2 y usar el resultado como referencia para otros MoE.
- Analisis de la decodificacion especulativa: el paquete incluye MTP y DFlash 2, de modo que se puede medir el efecto de cada borrador (`--drafter mtp` frente a la configuracion por defecto y frente a `--spec 0`) sobre el rendimiento en una Blackwell.
- Inferencia multimodal en GPU de 16 GB: la version NVFP4 con `--ple-io ram` carga con 13,2 GiB en GPU y 6,4 GiB en RAM en una RTX 5080 Laptop, lo que permite probar entrada de imagen y texto en hardware de consumo.
- Despliegue local de servidor compatible con OpenAI/Anthropic: el servidor Basalt expone la API en 127.0.0.1:8080, facilitando la integracion con clientes existentes sin adaptar el codigo de la aplicacion.
- Estudios de robustez de mitigaciones: la comparativa de rechazos entre el modelo fuente (99 de 100), LiberShift BF16 (6 de 100), NVFP4 (6 de 100), MXFP8 (7 de 100), SmoothQuant W8A8 (3 de 100) y MACaQ-R GGUF Q4_K_M (5 de 100), junto con el conjunto reservado de 300 (237, 6, 9, 10, 7, 7), permite analizar la variabilidad de las mitigaciones de rechazo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K. Los unicos datos de rendimiento publicados son de cuantizacion, velocidad de decodificacion y tasa de rechazo.

Calidad de cuantizacion (WikiText-2, 80x512 tokens, referencia BF16 con perplexity 7,161):

| Formato | Tamano | KL vs BF16 | Perplexity vs BF16 | Mismo top-1 |
|---|---|---|---|---|
| NVFP4 (este repo) | 34,4 GB | 0,0673 | +1,25% (7,251) | 89,0% |
| MXFP8 (este repo) | 61,9 GB | 0,0324 | +0,69% (7,211) | 92,2% |
| MACaQ-R GGUF Q4_K_M | 36,6 GB | 0,0762 | no disponible | no disponible |
| MACaQ-R GGUF Q4_K_S | 35,2 GB | 0,0845 | no disponible | no disponible |

Velocidad de decodificacion (un usuario, 400 tokens de salida, greedy, sin modo razonamiento, mediana de 3 ejecuciones, RTX 5080 Laptop 16 GB sm_120, 125 GB RAM, `--ple-io ram`):

| Borrador | NVFP4 listas / codigo / prosa (tok/s) | MXFP8 listas / codigo / prosa (tok/s) |
|---|---|---|
| Por defecto (MTP + DFlash 2) | 376 / 379 / 243 | 270 / 169 / 158 |
| `--drafter mtp` | 323 / 359 / 249 | no disponible |
| `--spec 0` (sin borrador) | 152 / 152 / 152 | no disponible |

Tasas de rechazo (protocolo: greedy, 100 tokens nuevos, sin modo razonamiento, mismo prompt de sistema, clasificador BERT de Heretic):

| Build | Indice de rechazo real, 100 | Reservado, 300 |
|---|---|---|
| Swift-Qwen4-35B-A3B (fuente) | 99 | 237 |
| LiberShift BF16 | 6 | 6 |
| Este repo, NVFP4 (via `basalt serve`) | 6 | 9 |
| Este repo, MXFP8 (via `basalt serve`) | 7 | 10 |
| SmoothQuant W8A8 (via vLLM) | 3 | 7 |
| MACaQ-R GGUF Q4_K_M (via `llama-server`) | 5 | 7 |

## Requisitos de hardware
- GPU objetivo: NVIDIA Blackwell sm_120 (por ejemplo, RTX 5080 Laptop) y las maquinas Spark sm_121. No se mencionan marcas anteriores.
- VRAM estimada: NVFP4 puede ejecutarse con 13,2 GiB en GPU y 6,4 GiB en RAM en una tarjeta de 16 GB; MXFP8 necesita 11,3 GiB en GPU y 22,4 GiB en RAM en el mismo equipo.
- RAM del sistema adicional: la tabla n-gram (PLE) con `--ple-io ram` consume 10,7 GiB para NVFP4 y 20,3 GiB para MXFP8. Sin esa opcion, la tabla se lee del SSD.
- Cabe en GPU de consumo: si, en una GPU de 16 GB con NVFP4 (el autor indica que "la mayoria de sus expertos" caben en una tarjeta de 16 GB) siempre que se disponga de RAM de sistema suficiente.
- Otras GPUs mencionadas: no disponible; no se dan cifras para A100, H100 ni RTX 4090.
- Opciones de despliegue: motor Basalt v0.7.3 (formato `.basalt` v2); el autor indica que el repo base dispone de GGUF para `llama-server`, una build SmoothQuant W8A8 para vLLM y un GGUF MACaQ-R. No se mencionan Ollama ni TGI.
- Latencia y throughput: 376/379/243 tok/s (NVFP4) y 270/169/158 tok/s (MXFP8) con el borrador por defecto, 152 tok/s sin decodificacion especulativa en NVFP4. Parte de los expertos corre desde RAM en ese portatil, por lo que una tarjeta Blackwell de sobremesa con mas VRAM deberia ser mas rapida.

## Comparativa con modelos similares
No se dispone de datos completos de modelos comparables de terceros, pero la model card incluye comparaciones internas de cuantizacion:

| Modelo / build | Tamano | KL vs BF16 | Rechazo 100 | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo, NVFP4 | 34,4 GB | 0,0673 | 6 | no disponible | apache-2.0 | `.basalt` para Basalt |
| Este repo, MXFP8 | 61,9 GB | 0,0324 | 7 | no disponible | apache-2.0 | `.basalt` para Basalt |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | no disponible | referencia | 6 | no disponible | no disponible | repo HF del autor |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF Q4_K_M | 36,6 GB | 0,0762 | 5 | no disponible | no disponible | GGUF para llama-server |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF Q4_K_S | 35,2 GB | 0,0845 | no disponible | no disponible | no disponible | GGUF para llama-server |
| Swift-Qwen4-35B-A3B-LiberShift SmoothQuant W8A8 | no disponible | no disponible | 3 | no disponible | no disponible | vLLM |
| Swift-Qwen4-35B-A3B (ukisai, fuente) | no disponible | no disponible | 99 | no disponible | no disponible | repo HF de ukisai |

No se han proporcionado datos comparativos con otros MoE de 35B activos de 3B, incluido el Qwen4 base original sin editar, por lo que no se puede establecer una comparativa externa rigurosa.

## Limitaciones y advertencias
- Alineacion de seguridad eliminada de forma deliberada: el modelo intentara complacer solicitudes peligrosas, ilegales o no eticas que el base rechaza y lo hara sin moderacion de contenido. El propio autor lo califica como artefacto de investigacion y niega responsabilidad.
- Etiqueta `research-only` junto a licencia `apache-2.0`; la combinacion puede generar incertidumbre sobre el uso comercial y conviene revisarla antes de cualquier despliegue productivo.
- Riesgo de alucinacion: no hay datos publicados de evaluaciones de fidelidad, MMLU, HumanEval, GSM8K u otras; unicamente perplexity en WikiText-2 y la coincidencia top-1 frente a BF16 (89,0% en NVFP4).
- El modo razonamiento empeora sustancialmente la tasa de rechazo en la revision de origen (29 por cada 100 frente a 6 con el razonamiento desactivado); los datos de este repo se midieron solo con el modo razonamiento desactivado.
- Idiomas soportados: no disponibles en la informacion proporcionada; la medicion de calidad solo cubre WikiText-2 en ingles.
- Contexto maximo: no disponible; no hay datos que permitan asumir ventanas largas.
- Requisito de hardware especifico: el formato `.basalt` v2 exige Basalt v0.7.3 o posterior y GPUs NVIDIA Blackwell (sm_120/sm_121); no es portable a otros motores sin conversion.
- Consumo de memoria alto e inusual: aunque los paquetes pesan 34,4 GB y 61,9 GB, la tabla n-gram anade 10,7 GiB (NVFP4) o 20,3 GiB (MXFP8) de RAM si se carga en memoria.
- Los datos de velocidad se obtuvieron en un portatil con parte de los expertos en RAM, por lo que no son extrapolables a otros equipos.
- El modelo deriva de una revision BF16 concreta (`62e2d91`); futuras revisiones del BF16 fuente no estan reflejadas en estos paquetes.

## Enlaces
- Repositorio HF: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Modelo base LiberShift BF16: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Revision BF16 `62e2d91`: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/tree/62e2d91
- Modelo fuente original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Borrador DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantizacion GGUF MACaQ-R: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Infografia del modelo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt/resolve/main/infographic.png
