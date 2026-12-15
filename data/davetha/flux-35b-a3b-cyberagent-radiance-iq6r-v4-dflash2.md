# davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2

## Resumen
Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2 es un contenedor de cuantizacion publicado por el usuario davetha sobre el modelo base j4n4/Flux-35B-A3B-CyberAgent, que a su vez es un fine-tune de OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un modelo de arquitectura MoE (35B totales, 3B activos) orientado a ciberseguridad y sin restricciones de rechazo (uncensored), empaquetado en el formato propietario Radiance 2.5.0 con cuantizacion IQ6R-V4 y un drafter de decodificacion especulativa DFlash2 (block-diffusion) de RadixArk integrado.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un contenedor de inferencia altamente optimizado para dos GPU AMD Radeon R9700 de 32 GB (RDNA4, ROCm) con tensor-parallel 2, que reporta velocidades de decodificacion de entre 272 y 558 tok/s por stream y prefill de ~12.000 tok/s hasta 64K de contexto. El modelo difiere de su base uncensored en 250 tensores (atencion, linear-attention y shared experts), manteniendo identicos los routed experts.

Al estar publicado el 14 de diciembre de 2026 y contar con 0 descargas y 0 likes en el momento de la consulta, se trata de un artefacto muy reciente y de nicho, cuya utilidad principal es servir de referencia para despliegues de Qwen4 MoE cuantizado en hardware AMD consumer/prosumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con linear-attention y shared experts), base Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 200K (configurado en el YAML de servicio, KV en int8) |
| Tipos de cuantizacion | IQ6R-V4: trellis 6-bit GPTQ (fwht128-rotated, act order) en routed experts y entradas del tronco; int8 rotado en el resto; E4M3 en hyper-connection mixers; vision tower conservado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance 2.5.0 (`.rad`), requiere Radiance >= 2.5.0 |

## Arquitectura y entrenamiento
El modelo base es un Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y ~3B activos por token, que incorpora capas de linear-attention y shared experts. Flux-35B-A3B-CyberAgent es un fine-tune de OpenUncensored/Qwen4-35B-A3B-Uncensored que modifica 250 tensores (atencion, linear-attention y shared experts) respecto a su base, dejando los routed experts sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal de este contenedor es la integracion del drafter DFlash2 de RadixArk (Qwen4-35B-A3B-Dflash2), un block-diffusion drafter para decodificacion especulativa con ventana adaptativa, junto con la cuantizacion IQ6R-V4 (trellis 6-bit GPTQ con rotacion fwht128 y act order) que reduce el peso a unos 47,5 GiB. El contenedor esta disenado para tensor-parallel 2 sobre dos GPU de 32 GB.

## Capacidades
- Generacion de texto, razonamiento, matematicas y codigo (validado con pruebas de aritmetica, prosa, tool call y needle en contexto largo).
- Soporte de tool calling / function calling (prueba de tool call superada).
- Razonamiento multi-paso y agentes (categoria reasoning medida en benchmarks de velocidad).
- Contexto largo de hasta 200K tokens con KV en int8.
- Capacidades de vision (el vision tower se conserva en la cuantizacion).
- Modo uncensored: 0/8 rechazos en la sonda de refusal del autor.
- Decodificacion especulativa via DFlash2 con ventana adaptativa.
- Orientacion a ciberseguridad (tag `cybersecurity`).

## Casos de uso
- Analisis de seguridad ofensiva y pentesting asistido: el modelo esta orientado a ciberseguridad y no aplica rechazos (0/8 en la sonda de refusal), lo que permite generar payloads, explicar tecnicas y revisar configuraciones sin bloqueos, siempre bajo responsabilidad del operador.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y velocidades de 458 tok/s en la categoria code, puede integrarse en revisiones automatizadas o generacion de parches.
- Edicion de ficheros y refactorizacion: la categoria file_edit reporta 453 tok/s, adecuada para agentes que modifican repositorios de forma iterativa.
- Procesamiento de documentos largos: con 200K de contexto y prefill de ~12.000 tok/s hasta 64K (TTFT de 3,97 s a 64K), es apto para resumen y extraccion sobre contratos, logs o informes extensos.
- Atencion al cliente automatizada: la categoria chat rinde 283 tok/s con TTFT de 30-36 ms, suficiente para conversaciones multi-turno con baja latencia percibida.
- Razonamiento matematico y analisis tecnico: 480 tok/s en math permiten asistencia en calculo y verificacion de formulas en entornos de investigacion.
- Despliegue en hardware AMD consumer/prosumer: el contenedor esta optimizado para 2x Radeon R9700 (RDNA4, ROCm) con tensor-parallel 2, lo que lo hace relevante para laboratorios con GPU AMD en lugar de NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas de velocidad y sanity checks en 2x R9700 con tp 2:

| Metrica | Resultado |
|---|---|
| Refusal probe | 0/8 rechazos |
| BetterBench 0.6.1 quick | 40/40 tareas OK, 401,9 tok/s decode medio |
| TTFT (prompts de prueba) | 30-36 ms |

Decodificacion single-stream por categoria (mediana de 5, tok/s):

| Categoria | Flux IQ6R-V4 | Uncensored IQ6R-V4 |
|---|---:|---:|
| json | 558 | 580 |
| math | 480 | 561 |
| code | 458 | 443 |
| file_edit | 453 | 411 |
| summarization | 376 | 388 |
| reasoning | 292 | 349 |
| chat | 283 | 297 |
| prose | 272 | 270 |

Prefill (mediana de 8):

| Profundidad de prompt | tok/s | TTFT |
|---:|---:|---:|
| 2K | 12.032 | 0,13 s |
| 8K | 12.300 | 0,48 s |
| 16K | 12.090 | 0,98 s |
| 32K | 11.944 | 1,97 s |
| 64K | 11.849 | 3,97 s |

Concurrencia (48 peticiones por nivel):

| Peticiones paralelas | tok/s agregado | Decode por peticion (mediana) |
|---:|---:|---:|
| 1 | 372 | 435 |
| 2 | 537 | 304 |
| 4 | 657 | 205 |
| 8 | 868 | 132 |

## Requisitos de hardware
- VRAM estimada: ~47,5 GiB de pesos en IQ6R-V4, mas KV cache en int8 para 200K de contexto; el contenedor esta pensado para 2x GPU de 32 GB (64 GB totales) con tensor-parallel 2.
- GPU recomendadas: 2x AMD Radeon R9700 (RDNA4, 32 GB cada una) con ROCm; el autor menciona tambien CDNA2 en su comunidad.
- No cabe en una GPU consumer de 24 GB en esta configuracion; se requiere el reparto en dos tarjetas.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior mediante Docker (`stilldeadcode/radiance:2.5.0`) con el YAML `flux-35b-a3b-iq6r-df2-tp2.radiance.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor `.rad`.
- Latencia y throughput: TTFT de 30-36 ms en prompts de prueba; decode de 272-558 tok/s por stream segun categoria; agregado de 868 tok/s con 8 peticiones paralelas; prefill de ~12.000 tok/s hasta 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2 | 35B MoE (3B activos) | 200K | 401,9 tok/s medio (2x R9700, tp 2) | apache-2.0 | HF, contenedor Radiance |
| Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 | 35B MoE (3B activos) | 200K (misma receta) | 421,4 tok/s medio en el mismo rig | apache-2.0 (segun repo base) | HF, contenedor Radiance |
| j4n4/Flux-35B-A3B-CyberAgent (base sin cuantizar) | 35B MoE (3B activos) | no disponible | no disponible | apache-2.0 (heredada) | HF |
| Qwen4-35B-A3B-Uncensored (base del fine-tune) | 35B MoE (3B activos) | no disponible | no disponible | no disponible | HF |

El contenedor de Flux rinde ligeramente por debajo del contenedor Uncensored IQ6R-V4 en la mayoria de categorias (401,9 frente a 421,4 tok/s medios), diferencia que el autor atribuye a que la ejecucion compartio CPU del host con otro trabajo. En code y file_edit, Flux supera al Uncensored (458 frente a 443 y 453 frente a 411 tok/s respectivamente).

## Limitaciones y advertencias
- Modelo uncensored: el autor advierte explicitamente de que cumplira peticiones que el Qwen4 original rechaza; la responsabilidad de uso recae en el operador.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks de precision, solo sanity checks y pruebas de velocidad.
- Idiomas soportados no disponibles en la model card.
- Dependencia fuerte de Radiance 2.5.0 o superior: no es portable a vLLM, llama.cpp u otros runners sin reconversion.
- Hardware muy especifico (2x R9700, ROCm, tensor-parallel 2): no cabe en una sola GPU de 24 GB y requiere configuracion multi-GPU.
- La cuantizacion IQ6R-V4 es propietaria y con perdida (6-bit trellis + int8 rotado), por lo que la precision puede diferir del modelo base en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El rendimiento reportado se midio con la CPU del host compartida, por lo que las cifras pueden variar segun el entorno.
- Licencia apache-2.0 heredada del base, pero el fine-tune uncensored puede tener implicaciones legales segun jurisdiccion y caso de uso.

## Enlaces
- Hugging Face: https://huggingface.co/davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2
- Modelo base: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Contenedor Uncensored de referencia: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
