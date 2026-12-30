# ju1ian/Qwen4-35B-A3B-DFlash2-Strata

## Resumen

`ju1ian/Qwen4-35B-A3B-DFlash2-Strata` no es un modelo generativo independiente, sino un drafter de decodificacion especulativa DFlash2 empaquetado en formato Strata (`drafter-f2.pack`) para acelerar la inferencia de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `ju1ian`, con pesos y checksums alojados tambien en el repositorio de GitHub `Stickman803/Strata` (rama `rdna2-leap`), orientado a GPUs AMD RDNA2 mediante HIP.

El paquete ocupa 222 655 488 bytes (aproximadamente 212 MiB), contiene 81 tensores en Q4_0 con codebooks de selector Q4_0 y cinco capas causales GQA con taps en las capas `[19, 23, 27, 31, 35]`. Deriva de `RadixArk/Qwen4-35B-A3B-Dflash2` tras un entrenamiento adicional en dos etapas (`f1` con aproximadamente 198K tokens y `f2` con 464 pasos Q4_0-aware).

Su relevancia es practica: permite reducir el coste de decodificacion del modelo objetivo de 35B con 3B activos en configuraciones consumer con 2x RX 6700 XT de 12 GB, con incrementos medidos de hasta un 7,5 % en generacion de texto de razonamiento respecto al drafter publico en Arch Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 sobre transformer causal; 5 capas GQA con taps `[19, 23, 27, 31, 35]` respecto al modelo objetivo |
| Parametros totales | No disponible (81 tensores empaquetados en Q4_0; el modelo objetivo `Qwen4-35B-A3B` tiene 35B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el drafter; el objetivo se ejecuta en pruebas con `--max-context 262144` |
| Tipos de cuantizacion | Q4_0 con selector Q4_0 (empaquetado con `dflash2_pack.py --q4_0 --q4_0-selector`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata pack (`drafter-f2.pack`), 222 655 488 bytes; SHA-256 `56bd500cdf3fef47f03d898a51e226d0ec2c7323bd191db7fea77b62a5e0af18` |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash2: un modelo auxiliar pequeno (5 capas causales GQA) que consume estados intermedios del modelo objetivo en las capas `19, 23, 27, 31 y 35` (taps) y propone tokens que el motor Strata valida en paralelo, con configuracion recomendada `--spec 8 --draft-conf 0.25` en 2x RX 6700 XT o `--spec 8 --draft-conf 0.33` en Windows. Especificamente, es un refinamiento del drafter `RadixArk/Qwen4-35B-A3B-Dflash2` sobre el modelo base `Qwen/Qwen4-35B-A3B`.

El entrenamiento se realizo solo con prompts publicos y sinteticos: bucles de esquemas de herramientas para agentes de codigo sobre la libreria estandar de CPython, tareas de codigo, prosa y razonamiento breve, junto con respuestas generadas por el propio modelo objetivo. No se usaron chats privados ni datos de clientes. El proceso tuvo dos fases: `f1` con aproximadamente 198K tokens de respuestas generadas, y `f2` con 464 pasos adicionales Q4_0-aware para ajustar el drafter a la cuantizacion Q4_0 de produccion.

## Capacidades

- Generacion de propuestas de tokens especulativos para acelerar la decodificacion del modelo objetivo `Qwen/Qwen4-35B-A3B` en el motor Strata.
- Especializacion en llamadas a herramientas (tool calling): la aceptacion offline en llamadas a herramientas pasa de 1,56 a 6,10 tokens propuestos de 7 tras el ajuste `f1`.
- Especializacion en texto de razonamiento (thinking) y respuestas finales: aceptaciones offline medidas de 3,63 a 3,67 en thinking y de 3,56 a 3,69 en respuestas.
- Integracion con agentes multi-paso y bucles de tool schemas, al haber sido entrenado sobre esquemas de herramientas de CPython.
- Soporte de contexto largo conjuntamente con el motor (pruebas con `--max-context 262144` y KV en int8).
- Capacidades multilingues: no disponibles (el drafter hereda idiomas del modelo objetivo, no especificados).
- Vision y audio: no disponibles.

## Casos de uso

- Aceleracion de agentes de codigo en local: usar `drafter-f2.pack` como drafter con `Qwen4-35B-A3B` en Strata para bucles de tool calling con CPython; en las pruebas de Arch Linux con 2x RX 6700 XT, el modo de codigo pasa de 341 tok/s con el drafter publico (`RR=1 RT=0`) a 349 tok/s con `drafter-f2.pack`, lo que supone aproximadamente un 2,3 % adicional.
- Razonamiento largo en produccion: en tareas de thinking con contexto de 262144 tokens y KV en int8, la median de throughput de thinking sube de 241 a 259 tok/s (+7,5 %) en `RR=1 RT=0` en Linux, util para pipelines de analisis de codigo o revision de documentacion extensa.
- Despliegue consumer en GPUs AMD RDNA2: el empaquetado Q4_0 con selector Q4_0 esta disenado para 2x RX 6700 XT de 12 GB con HIP, lo que permite ofrecer inferencia especulativa sin GPUs de datacenter.
- Servicios de chat multi-turno con contexto largo: el motor configura KV residente de 20480 tokens en 2x 12 GB, adecuado para conversaciones con historial extenso siempre que se acepte una tasa moderada de aciertos del drafter.
- Evaluacion A/B de drafters en motores propios: el repositorio incluye checksums y resultados comparativos frente a `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` y `f1`, util como referencia reproducible en laboratorios que optimizan decodificacion especulativa.
- Fine-tuning y experimentacion en decodificacion especulativa: al ser un drafter pequeno de 81 tensores y Q4_0, sirve como base de partida para investigar aceptacion por tarea o adaptar taps y pasos de entrenamiento a nuevos dominios.

## Benchmarks y rendimiento

Resultados de aceptacion offline del autor (llamadas a herramientas, thinking y respuestas, sobre 7 propuestas y 8 propuestas segun el caso):

| Comparativa | Tool calls | Thinking | Respuestas |
|---|---:|---:|---:|
| RadixArk stock vs `f1` | 1,56 -> 6,10 | 3,63 -> 3,67 | 3,56 -> 3,69 |
| `f1` vs `f2` (de 8) | No disponible | 2,746 -> 2,769 (+2,915 -> 2,941 global) | No disponible |

Windows, RX 6700 XT + RX 6600, `--spec 8 --draft-conf 0.33` (6 trabajos de agente + prueba de needle, 6/6 aprobados):

| Drafter | Median vivo tok/s | Tokens por ventana |
|---|---:|---:|
| `f1` | 319,9; 316,8 | 3,06; 3,07 |
| `drafter-f2.pack` | 325,7; 340,5 | 3,20; 3,07 |

Arch Linux, 2x RX 6700 XT 12 GB, PCIe 3.0 x8, expertos `UD-IQ4_XS`, `--max-context 262144 --kv int8 --kv-resident 20480`, media de 2 lanzamientos por fila:

| Configuracion | Prompt (tok/s) | Thinking (tok/s) | Codigo (tok/s) |
|---|---:|---:|---:|
| Drafter publico (`RR=2 RT=1`) | 1677 | 193 | 335 |
| `drafter-f2.pack` (`RR=2 RT=1`) | 1677 | 216 | 319 |
| Drafter publico (`RR=1 RT=0`) | 1673 | 241 | 341 |
| `drafter-f2.pack` (`RR=1 RT=0`) | 1675 | 259 | 349 |

En pruebas del autor con `Riva`, el drafter publico `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` resulto aproximadamente un 2 % mas rapido una vez empaquetado con `dflash2_pack.py`, aunque `drafter-f2.pack` gano en thinking en Arch Linux (+7,5 % a `RR=1 RT=0`). No hay datos de MMLU, HumanEval o GSM8K sobre este drafter en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 212 MiB en Q4_0, mas la memoria del motor Strata y del modelo objetivo.
- Memoria del modelo objetivo en produccion: expertos `UD-IQ4_XS` con KV en int8 y 20480 tokens residentes; probado en 2x RX 6700 XT de 12 GB en PCIe 3.0 x8.
- GPUs recomendadas por el autor: AMD RX 6700 XT y RX 6600 (RDNA2) con HIP; no se documentan pruebas en NVIDIA ni en A100/H100.
- Cabe en GPU consumer: si, en la configuracion 2x RX 6700 XT; el drafter en solitario cabe en cualquier GPU con mas de 1 GB libre.
- Opciones de despliegue: motor Strata (rama `rdna2-leap`, commit `1d0191f2e`) con configuracion `draft: dflash2` y `tap: block-input`; no existe version GGUF, vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: prompt 1675 tok/s, thinking 259 tok/s, codigo 349 tok/s en 2x RX 6700 XT con `RR=1 RT=0`; 325,7–340,5 tok/s medianos en Windows con RX 6700 XT + RX 6600.

## Comparativa con modelos similares

| Drafter | Tamano/Formato | Aceptacion/tool calls | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ju1ian/Qwen4-35B-A3B-DFlash2-Strata` (`drafter-f2.pack`) | 222 655 488 bytes, pack Q4_0 Strata | 6,10 de 7 en tool calls tras `f1` | 259 tok/s thinking en 2x RX 6700 XT (`RR=1 RT=0`) | Apache 2.0 | Hugging Face y GitHub Releases (`rdna2-leap-weights`) |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Formato no disponible; 81 tensores, 5 capas GQA | 1,56 de 7 en tool calls antes de `f1` | Rendimiento base | No disponible | Hugging Face |
| `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` | Formato pack tras `dflash2_pack.py` | No disponible | Aproximadamente un 2 % mas rapido que `drafter-f2.pack` en pruebas del autor; por debajo en thinking en Arch Linux | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (modelo objetivo) | 35B totales; formato no disponible | No aplica | Motor base para el que se disena el drafter | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere `Qwen/Qwen4-35B-A3B` y el motor Strata; no produce texto utilizable por si solo.
- Especificidad de plataforma: el rendimiento documentado es exclusivamente RDNA2 con HIP y la rama `rdna2-leap`; no hay pruebas en CUDA, ROCm en gamas mas nuevas ni en otras GPUs, y el comportamiento en otros motores no esta validado.
- Dependencia de la version del motor: empaquetado para el commit `1d0191f2e` de `Stickman803/Strata`; cambios en el pipeline de Strata pueden romper la compatibilidad del pack.
- Riesgo de alucinacion: el drafter propone tokens; la validacion la hace el modelo objetivo. Un drafter mal ajustado reduce la tasa de aceptacion y degrada el throughput, aunque no deberia alterar la semantica de la salida, a diferencia de un modelo generativo que si puede alucinar texto.
- Sesgos: no documentados; al haberse entrenado con prompts publicos y sinteticos de codigo, prosa y razonamiento breve, puede tener una distribucion sesgada hacia esquemas de herramientas de CPython y codigo.
- Idiomas: no especificados en la informacion disponible; no se garantiza soporte multilingue en la aceptacion.
- Licencia Apache 2.0: permite uso comercial sin restriccion adicional relevante, pero el modelo objetivo y el drafter base pueden tener sus propias condiciones que deben verificarse.
- Caveat practico: el autor recomienda mantener tanto `drafter-f2.pack` como `dari-ai/Qwen4-35B-A3B-DFlash2-Agent` y hacer benchmark con la carga real, porque las ventajas dependen de la carga (Windows vs Linux, `RR/RT`, tipo de texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ju1ian/Qwen4-35B-A3B-DFlash2-Strata
- Repositorio Strata (motor): https://github.com/Niko1221/Strata
- Rama `rdna2-leap`: https://github.com/Stickman803/Strata/tree/rdna2-leap
- Documentacion `RDNA2_LEAP.md`: https://github.com/Stickman803/Strata/blob/rdna2-leap/docs/RDNA2_LEAP.md
- Pesos espejo en GitHub Releases: https://github.com/Stickman803/Strata/releases/tag/rdna2-leap-weights
- Discusion sobre rendimiento en Arch Linux: https://github.com/Niko1221/Strata/issues/9239
- Perfil del autor: https://github.com/Stickman803
- Drafter base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter alternativo publico: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
