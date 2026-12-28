# Lottolabs/DeepSeek-V4.1-Flash-TT-Baremetal-QB2-Experimental

## Resumen

Lottolabs/DeepSeek-V4.1-Flash-TT-Baremetal-QB2-Experimental es un artefacto experimental que no contiene pesos del modelo, sino el motor (runtime y firmware) para ejecutar DeepSeek-V4.1-Flash en modo "bare-metal" sobre hardware Tenstorrent Blackhole. Se trata de un build de ingenieria (motor C++20 con firmware para 5 RISC de Blackhole) publicado por Lottolabs para ejecutar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (referido en la model card como una variante de 671B parametros) sobre una QuietBox 2 con 2x Blackhole p300c, 4 chips, 480 nucleos Tensix, 128 GiB de GDDR6 y 249 GiB de DDR5 host.

El interes tecnico del repositorio reside en las cifras de inferencia verificadas en silicio: 45,36 tok/s en decodificacion con decodificacion especulativa "code-spec", 19,3 tok/s en modo especulativo sin perdida y 379-403 tok/s de prefill sobre 4 chips. Incluye optimizaciones de bajo nivel como AllReduce estriado en DRAM, MLA alineado a 256 con 56 filas, router de 120 nucleos, escalas Engram fijadas en DDR5 y fusion DSpark/verify.

Ahora bien, la distribucion no contiene ningun peso (tamano de repositorio 0,0 GB): el usuario debe descargar el modelo upstream por su cuenta. Es un artefacto experimental destinado al seguimiento de versiones y benchmarks de LocalMaxxing, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor bare-metal C++20 + firmware 5-RISC Blackhole (modelo base: DeepSeek-V4.1-Flash-1214) |
| Parametros totales | 671B (segun la model card, referido al modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No redistribuye pesos; muestra artefactos de runtime (libds_regen.so, test-ds-stage5-spec) y fuentes C++20 |
| Hardware objetivo | Tenstorrent QuietBox 2 (2x Blackhole p300c, 4 chips, 480 Tensix, 128 GiB GDDR6 + 249 GiB DDR5 host) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Version del motor | v0.35.0-exp-deepseek-v4.1-flash (commit bcd0080) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, pero este repositorio no documenta arquitectura, datos de entrenamiento ni proceso de RLHF/DPO. Lo que si documenta es la pila de ejecucion bare-metal para Blackhole: un runtime (`runtime/libds_regen.so`) y un binario de test (`runtime/test-ds-stage5-spec`), ademas de las fuentes (`src/`, `make.py`, `rules.py`) que compilan firmware C++20 para los 5 nucleos RISC de Blackhole con `python3 make.py _out/libds_regen.so _out/test-ds-stage5-spec`.

Las optimizaciones reportadas en la Stage-35 incluyen: AllReduce de DRAM "striped8", acceso L1-directo para `h_u`, MLA alineado a 256 con 56 filas, router de 120 nucleos, escalas Engram fijadas en DDR5 (con reduccion declarada del 50% en IOPS de NVMe), staging de Engram solapado y fusion DSpark/verify. No se describen datos de entrenamiento ni innovaciones a nivel de arquitectura del modelo, solo del motor de inferencia.

## Capacidades

- Ejecucion de inferencia de DeepSeek-V4.1-Flash en modo bare-metal sobre Blackhole, sin las capas de abstraccion habituales (driver/framework Tenstorrent).
- Decodificacion especulativa (modos `code-spec` y lossless) con fusion DSpark/verify.
- Prefill acelerado (379-403 tok/s en el log Stage-35 con 4 chips).
- Compilacion reproducible del motor a partir de fuentes (`make.py`).
- No se documentan, en la informacion disponible, capacidades de tool calling, agentes, vision, audio, multilingues u otras del modelo base.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: medir throughput real (decode/prefill) del modelo base en una QuietBox 2 y comparar contra GPU.
- Investigacion de sistemas: estudiar las tecnicas bare-metal documentadas (AllReduce striped8, MLA alineado, Engram escalado) y replicar el montaje.
- Desarrollo de motores propios: usar las fuentes C++20/firmware como referencia para escribir kernels sobre Blackhole.
- Benchmarking reproducible: reejecutar `test-ds-stage5-spec` para validar la vinculacion de versiones v0.35.0-exp.
- Uso interno con datos privados: al no redistribuir pesos, se ejecuta DeepSeek-V4.1-Flash en el cluster propio sin exponerlos a terceros.
- Seguimiento de LocalMaxxing: emplear el artefacto como compilacion de referencia en el registro de versiones y runs de benchmark del proyecto.

## Benchmarks y rendimiento

Resultados verificados en 4 chips Blackhole (Stage-35 Final), publicados en la model card:

| Metrica | Valor |
|---|---|
| Decodificacion (code-spec turbo) | 45,36 tok/s |
| Decodificacion (especulativa sin perdida) | 19,3 tok/s |
| Prefill (fast prefill) | 379-403 tok/s |
| Hardware | Tenstorrent QuietBox 2 (2x Blackhole p300c, 4 chips, 480 Tensix) |
| Memoria | 128 GiB GDDR6 + 249 GiB DDR5 host |

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo unico documentado: Tenstorrent QuietBox 2 con 2x Blackhole p300c (4 chips, 480 Tensix), 128 GiB GDDR6 y 249 GiB DDR5 host.
- No es compatible con GPU NVIDIA/AMD ni con GPUs de consumo; el runtime apunta a Blackhole.
- Pesos: no incluidos (0,0 GB en el repo); deben descargarse del modelo base upstream y almacenarse localmente, con el almacenamiento necesario para 671B parametros.
- Sistema operativo: binarios Linux `x86_64` precompilados.
- Despliegue: sin soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; solo runtime propio del proyecto (`qb2-baremetal`).
- Rendimiento esperado: 45,36 tok/s decode (turbo) / 19,3 tok/s (lossless) y 379-403 tok/s de prefill en la configuracion citada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables en la misma categoria (motores bare-metal para Tenstorrent Blackhole ejecutando DeepSeek-V4.1-Flash). Respecto al propio modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, este repositorio no es un modelo alternativo, sino un motor que lo ejecuta.

## Limitaciones y advertencias

- El repositorio no contiene pesos: el "modelo" son solo binarios y fuentes de motor; sin descargar el modelo base upstream no hay nada que ejecutar.
- Artefacto experimental (tag `experimental`, version `v0.35.0-exp`): no apto para produccion sin validacion propia.
- Dependencia total de hardware Tenstorrent Blackhole; no usable en GPU convencionales.
- No se documentan idiomas, contexto, cuantizaciones ni esquema de compatibilidad de los pesos upstream; estos datos son desconocidos.
- Al ser un build de seguimiento de benchmarks de LocalMaxxing, puede quedar obsoleto y no recibir mantenimiento.
- No se describen sesgos, riesgo de alucinacion ni caveats del modelo base; deben consultarse en la card upstream de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Licencia apache-2.0 declarada para el repositorio, sin informacion adicional sobre implicaciones para el modelo base.

## Enlaces

- Repositorio HF: https://huggingface.co/Lottolabs/DeepSeek-V4.1-Flash-TT-Baremetal-QB2-Experimental
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release GitHub: https://github.com/LottoLottoLotto/qb2-baremetal/releases/tag/v0.35.0-exp-deepseek-v4.1-flash
- LocalMaxxing: https://www.localmaxxing.com
- Log de benchmark: `benchmarks/deepseek_v4.1_flash_stage35_4chip.txt` (ruta en el repositorio GitHub).
