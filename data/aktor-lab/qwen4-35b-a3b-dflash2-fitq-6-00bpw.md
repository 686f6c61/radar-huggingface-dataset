# aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw

## Resumen

El modelo `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw` es una cuantizacion FITQ de 6.00 bits por peso (bpw) del drafter especulativo DFlash2 asociado a Qwen4-35B-A3B, un modelo MoE de la familia Qwen4. No se trata de un modelo generativo autonomo, sino de un componente auxiliar de decodificacion especulativa que acelera la inferencia del modelo objetivo Qwen4-35B-A3B cuando se ejecuta sobre el motor TensorFold. Lo desarrolla aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai, coautores a partes iguales) y se distribuye bajo licencia "other" con pesos en formato propietario `.fitq`.

La relevancia de esta publicacion es puramente de eficiencia: reduce las lecturas de pesos del drafter de 0.51 GiB (BF16) a 0.28 GiB, lo que acorta cada ronda de borrador sin alterar la tasa de aceptacion. En pruebas sobre DGX Spark con el objetivo a 4.00 bpw, la decodificacion mono-stream mejora un +7.76 % (75.17 frente a 69.58 tok/s) con paridad exacta de salida (48/48 peticiones, 6.144/6.144 IDs identicos). El repositorio ocupa 0.5 GB y contiene un unico fichero `drafter.fitq` de 455.7 MB mas el `config.json` obligatorio.

Es importante subrayar que este artefacto no es un modelo de chat ni de generacion de texto por si mismo: es un drafter de decodificacion especulativa que debe emparejarse con los objetivos Qwen4-35B-A3B cuantizados con FITQ en TensorFold. La model card no proporciona informacion sobre arquitectura del modelo base, numero de parametros, contexto ni idiomas del Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (arbol de verificacion) sobre objetivo Qwen4 MoE (`model_type=qwen4_moe`) |
| Parametros totales | no disponible (el fichero pesa 455.7 MB a 6.00 bpw) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el objetivo FITQ soporta 64K, 128K y 256K segun los receipts |
| Tipos de cuantizacion | FITQ t6 (6.00 bpw), split-trellis con bloques Hadamard de entrada <= 4.096 y escalas de fila fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (recetas y receipts Apache-2.0; pesos del drafter con licencia aparte, ver "Credits & license") |
| Formato de pesos | `.fitq` (formato propietario de TensorFold) + `config.json` obligatorio |

## Arquitectura y entrenamiento

El drafter DFlash2 es un componente de decodificacion especulativa que propone tokens candidatos en un arbol de verificacion; el modelo objetivo Qwen4-35B-A3B los valida y acepta o rechaza. La cuantizacion FITQ t6 aplicada aqui usa 47 lineales t6 con trellis partido, bloques Hadamard de entrada de hasta 4.096 elementos y escalas de fila en fp16, mas 47 vectores de signo y 34 tensores exactos de normalizacion y selectores (128 registros en total). No se uso calibracion: el proceso es round-to-trellis sin datos de calibracion, de modo que el drafter no puede alterar la salida del objetivo porque TensorFold verifica cada token borrador contra el objetivo.

El proceso de cuantizacion tardo 181 s en una DGX Spark. El fichero resultante tiene SHA-256 `47406efe770a3b00ac54301d9919763f670ae1b4f572ed1419ec26e3cd39e9b2` y deriva del BF16 `RadixArk/Qwen4-35B-A3B-Dflash2` (`model.safetensors` SHA-256 `50dd263ecee4e8e8ec26c1a7c3d3b9630450305483c35cad2f4b60cb7ad3dc9d`). La verificacion `fitq verify` reporta 128/128 payloads y 102.144 escalas sin errores ni avisos.

## Capacidades

- Aceleracion de decodificacion especulativa del objetivo Qwen4-35B-A3B en TensorFold, con arbol de verificacion DFlash2 y paridad exacta de salida.
- Reduccion de lecturas de pesos del drafter (0.51 GiB a 0.28 GiB) manteniendo la tasa de aceptacion.
- Carga directa sobre cualquier tier FITQ de Qwen4-35B-A3B sin flags adicionales (`model_type=qwen4_moe`).
- Compatibilidad con offload de expertos en frio (Phase 1/2 Cold-Expert Offload) en GPUs `sm_120`, con no regresion verificada (`KL=0.0`).
- Soporte de contexto largo en el objetivo: 64K, 128K y 256K segun los receipts de rendimiento.
- No es un modelo de generacion autonoma: no tiene capacidades propias de texto, codigo, vision ni tool calling. Todas las capacidades generativas pertenecen al objetivo Qwen4-35B-A3B.

## Casos de uso

- Servicio de inferencia de baja latencia sobre Qwen4-35B-A3B: emparejar este drafter con el objetivo FITQ a 4.00 bpw en TensorFold para mejorar el throughput mono-stream un +7.76 % en DGX Spark, sin cambiar la salida.
- Despliegue en GPU de consumo con 16 GB: el receipt de RTX 5060 Ti 16 GB reporta 126.67 tok/s en codigo y 98.96 tok/s en prosa a 128K con `L=128`, lo que permite servir el objetivo en hardware de gama media.
- Ajuste fino del presupuesto de VRAM en produccion: la reduccion de 0.28 GiB frente a 0.51 GiB libera espacio para cache KV o para el propio objetivo en GPUs con memoria ajustada.
- Inferencia multi-stream (c=4, c=8): el drafter mantiene mejoras del +2.72 % y +1.56 % respectivamente, adecuado para servidores con batching concurrente.
- Contextos largos (128K-256K): util para tareas de recuperacion y resumen de documentos extensos sobre el objetivo, con NIAH y soak PASS reportados en los receipts.
- Entornos con offload de expertos: en configuraciones de 24 GB o 16 GB con Cold-Expert Offload, el drafter mantiene paridad exacta (`KL=0.0`) y no regresion, util para servir el objetivo en GPUs por debajo de su huella completa.
- Reproducibilidad y auditoria: los receipts publicados permiten verificar bit a bit la paridad de salida y las cifras de rendimiento antes de adoptar el artefacto en un pipeline.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de decodificacion y prefill del conjunto objetivo + drafter, no de tareas generativas (MMLU, HumanEval, GSM8K no se reportan).

| Escenario | Metrica | Resultado |
|---|---|---|
| DGX Spark, objetivo 4.00 bpw, mono-stream | tok/s frente a drafter BF16 | 75.17 vs 69.58 (+7.76 %, IC 95 % +3.47 % a +9.01 %) |
| DGX Spark, c=4 | Mejora | +2.72 % |
| DGX Spark, c=8 | Mejora | +1.56 % |
| DGX Spark, paridad exacta | Peticiones / IDs | 48/48, 6.144/6.144, 0 discrepancias |
| RTX 5060 Ti 16 GB, 128K `L=128` | Codigo / prosa | 126.67 / 98.96 tok/s |
| RTX 5060 Ti 16 GB, 128K `L=136` | Codigo / prosa | 154.32 / 122.53 tok/s (+15.5 % vs DGX Spark en prosa) |
| RTX 5060 Ti 16 GB, 64K `L=144` | Codigo / prosa | 138.42 / 106.24 tok/s |
| RTX 5060 Ti 16 GB, 256K `L=96` | Codigo / prosa | 106.72 / 85.29 tok/s |
| DGX Spark, c=1 (pin `b2e11b03e`) | Codigo / prosa / conv / structured | 152.01 / 105.75 / 101.95 / 166.33 tok/s |
| DGX Spark, prefill 4K / 32K | Mejora | +9.74 % (4.566,2 tok/s) / +12.50 % (5.802,5 tok/s) |
| RTX PRO 4500 32 GB, c=8 | Codigo | 1.049,19 tok/s (+11.82 %) |
| RTX PRO 4500 32 GB, prefill 4K / 16K | Mejora | +2.39 % / +2.31 % |

## Requisitos de hardware

- VRAM del drafter: 0.28 GiB para matrices FITQ y kit, mas 0.19 GiB de scratch. El drafter BF16 equivalente ocupa 0.51 GiB.
- VRAM total: depende del objetivo Qwen4-35B-A3B; los receipts cubren configuraciones de 16 GB (RTX 5060 Ti), 24 GB, 32 GB (RTX PRO 4500) y DGX Spark GB10.
- GPUs verificadas: DGX Spark GB10 (`sm_121`, limite de reloj 2.200 MHz), RTX PRO 4500 32 GB (`sm_120`), RTX 5060 Ti 16 GB (`sm_120`, PCIe Gen 5 x8).
- Cabe en GPU de consumo: si, con el objetivo cuantizado a 4.00 bpw y offload de expertos en configuraciones de 16 GB y 24 GB.
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.fitq`.
- Latencia y throughput: ver tabla de benchmarks. El offload Phase 1 libera 6.795 MiB de VRAM en RTX PRO 4500 con `KL=0.0`.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | Drafter especulativo cuantizado | 455.7 MB (6.00 bpw) | `.fitq` | other | TensorFold |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo BF16 (origen) | 0.51 GiB | safetensors | no disponible | TensorFold |
| Qwen/Qwen4-35B-A3B | Objetivo MoE completo | no disponible | safetensors | no disponible | multiple |

No se dispone de informacion sobre otros drafters especulativos comparables (EAGLE, Medusa, Lookahead) en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B FITQ y el motor TensorFold, el fichero `.fitq` no es utilizable.
- El `config.json` es obligatorio junto a `drafter.fitq`; sin el, la carga falla con `FileNotFound`.
- El formato `.fitq` es propietario y solo lo lee TensorFold; no hay conversion a GGUF, safetensors ni integracion con ecosistemas estandar.
- La licencia es "other": las recetas y receipts son Apache-2.0, pero los pesos del drafter tienen terminos propios; verificar "Credits & license" antes de uso comercial.
- El offload de expertos en frio (`TF_FITQ_EXPERT_OFFLOAD=1`) solo esta soportado en `sm_120`; en `sm_121` (DGX Spark) se rechaza con `rc=1`.
- Las cifras de rendimiento dependen de la configuracion exacta (tier bpw, `L`, reserva de VRAM, overrides del llamante); no son extrapolables a otros objetivos o motores.
- No se publican datos de sesgos, alucinacion ni calidad multilingue del objetivo; la model card no cubre esos aspectos.
- El modelo tiene 0 likes y 1.617 descargas en el momento de la consulta, con adopcion limitada y sin validacion independiente mas alla de los receipts del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama `qwen4-fitq`): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Modelo base del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Receipt de velocidad DGX Spark: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n2-dflash2-fitq-6bpw-self-quant-20261204/README.md
- Receipt de release gate: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-rc-c2211054-qmmf-offload-p2-20261210/README.md
- Receipt de RTX 5060 Ti 16 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtx5060ti-16gb-fitq-4p00-offload-vs-gb10-20261210/README.md
