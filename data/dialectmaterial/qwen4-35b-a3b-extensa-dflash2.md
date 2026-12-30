# dialectmaterial/Qwen4-35B-A3B-Extensa-DFlash2

## Resumen

Qwen4-35B-A3B-Extensa-DFlash2 es un modelo borrador (*drafter*) de decodificacion especulativa con cuantizacion consciente (QAT) desarrollado por `dialectmaterial` como parte del sistema local Extensa v1.0.0. No es un modelo de lenguaje autonomo: su funcion es proponer bloques de hasta 7 tokens (`block_size = 8`) que el modelo objetivo `Qwen/Qwen4-35B-A3B` verifica de forma sin perdidas, acelerando la generacion sin degradar la salida.

Se trata de un finetune de `incoai/Qwen4-35B-A3B-DFlash2` orientado a *block diffusion* y decodificacion especulativa, distribuido en formato NVFP4 y pensado para ejecutarse junto al motor Extensa en GPUs NVIDIA con 8 GB o mas de VRAM. Su relevancia radica en que permite acelerar un MoE de 35B parametros totales (A3B activos) en hardware de consumo, manteniendo exactitud bit a bit respecto al modelo base.

Los metadatos del Hub indican 403.547.392 parametros en los pesos publicados (el drafter es mucho menor que el modelo objetivo) y un tamano de repositorio de 2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con block diffusion (drafter para decodificacion especulativa) |
| Parametros totales | 403.547.392 (pesos publicados en el Hub) |
| Parametros activos | No aplica (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE con A3B activos) |
| Longitud de contexto | No disponible de forma intrinseca; el stack documenta `ctx=131072` y benchmarks a `ctx=32768` |
| Tipos de cuantizacion | NVFP4 (QAT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificacion especulativa basado en block diffusion: genera propuestas en bloques de hasta 7 tokens (`block_size = 8`) que el verificador del motor Extensa valida de forma lineal y sin perdidas. La version v1.0.0 del motor desactiva el arbol de borrador multirrama (`tree=off`), salvo un desdoble sin perdidas de 2 ramas en la primera posicion del bloque, que se desactiva bajo restricciones JSON/tool, `repetition_penalty != 1.0`, aciertos de sufijo o `V < 4`.

El entrenamiento parte de `incoai/Qwen4-35B-A3B-DFlash2` como modelo base (relacion `finetune`) y aplica cuantizacion consciente (QAT) para operar en NVFP4. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de borradores especulativos de hasta 7 tokens por paso para el modelo objetivo `Qwen/Qwen4-35B-A3B`.
- Verificacion sin perdidas de los borradores por parte del motor Extensa (la salida final es identica a la del modelo base).
- Integracion con el stack Extensa v1.0.0 junto al modelo NVFP4 base (`RadixArk/Qwen4-35B-A3B-NVFP4`) y el LoRA de codigo (`dialectmaterial/Qwen4-35B-A3B-Extensa-LoRA`).
- Modo KV configurable (`--kv-mode auto`, que elige `int4` en GPUs de <=10 GB e `int8` en >=12 GB).
- Soporte de API OpenAI y Anthropic a traves del servidor `extensa serve`, con integracion documentada para Claude Code, Codex, OpenCode, Pi y Oh My Pi.
- No es un modelo de proposito general: no genera texto autonomo, no hace tool calling por si mismo ni tiene capacidades multimodales.

## Casos de uso

- Aceleracion de inferencia local de Qwen4-35B-A3B: el drafter propone bloques de 7 tokens que el verificador valida, reduciendo el numero de pasos de decodificacion en GPUs de consumo.
- Despliegue en portatiles con GPU de 8 GB: el stack completo documenta funcionamiento en RTX 5060 8 GB Laptop con NVFP4 y KV `int4`.
- Servidor local compatible con APIs OpenAI/Anthropic: `extensa serve` expone el modelo objetivo acelerado por el drafter a clientes como Claude Code o Codex.
- Flujos de generacion de codigo asistida: combinado con el LoRA de codigo de Extensa, acelera tareas de autocompletado y generacion en pipelines de desarrollo.
- Experimentacion en decodificacion especulativa: sirve como referencia reproducible para medir ganancias de `tok/s` y `tok/round` frente al drafter original de IncoAI.
- Evaluacion de tecnicas QAT en NVFP4: el modelo es un caso practico de cuantizacion consciente aplicada a borradores de decodificacion especulativa.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 5090, INT4 KV, `ctx=32768`, `max_tokens=256`, 60 prompts por celda, esquema A-B-A, `tok/s` y tokens por ronda de verificacion entre parentesis):

| Esfuerzo / Temperatura | IncoAI A-B-A mean | Extensa Drafter (QAT) | Delta tok/s | Delta tok/round (IC 95%) | p |
|---|---:|---:|---:|---:|---:|
| `effort=off`, `T=0.0` | 799.0 (3.58) | 795.5 (3.53) | -0.44% | -1.18% (-3.35 a +1.03) | 0.290 |
| `effort=off`, `T=0.7` | 748.1 (3.45) | 790.5 (3.65) | +5.67% | +5.72% (+2.60 a +8.91) | <0.001 |
| `effort=high`, `T=0.0` | 792.6 (3.54) | 813.0 (3.63) | +2.56% | +2.59% (-1.56 a +7.32) | 0.241 |
| `effort=high`, `T=0.7` | 768.0 (3.54) | 790.6 (3.66) | +2.95% | +3.45% (-1.15 a +8.10) | 0.140 |
| LoRA pooled (4 celdas) | 776.4 (3.53) | 797.3 (3.62) | +2.70% | +2.62% (+0.65 a +4.70) | 0.008 |
| Grand-pooled (8 celdas) | 775.5 (3.52) | 785.6 (3.55) | +1.30% | +0.98% (-0.37 a +2.41) | 0.160 |

La model card indica que existen resultados adicionales para el modelo base sin LoRA (4 celdas + Base pooled), pero el contenido disponible esta truncado y no incluye los valores.

## Requisitos de hardware

- VRAM: el stack completo requiere GPU NVIDIA con 8 GB o mas de VRAM; el drafter en si pesa 2,4 GB en el repositorio, pero el modelo base NVFP4 y el KV cache determinan el requisito final.
- GPU recomendadas: RTX 30 (`sm_86`) y RTX 40 (`sm_89`) con driver NVIDIA 570+ y CUDA 12.8; RTX 50 (`sm_120a`) con driver 580+ y CUDA 13.1. GPUs antiguas o de datacenter (`sm_61`-`sm_80`, `sm_90`/`sm_100`/`sm_121`) se compilan desde fuentes. Benchmark publicado en RTX 5090 y RTX 5060 8 GB Laptop.
- RAM: 16 GB minimo en Linux (32 GB recomendado); con menos de 30 GB se anade `--expert-store mmap`.
- Disco: ~56 GB libres (~75 GB en equipos con menos de 30 GB de RAM por el almacen mmap).
- SO: Linux x86_64 con glibc 2.39+, CPU con AVX2, FMA y F16C; Windows con compilacion desde fuentes (32 GB de RAM recomendados).
- Despliegue: motor propietario `extensa` v1.0.0 (`extensa serve`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: entre 785 y 813 `tok/s` en RTX 5090 segun configuracion, con 3,53-3,66 tokens por ronda de verificacion; latency y throughput en otras GPUs no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Extensa-DFlash2 | Drafter especulativo QAT (NVFP4) | 403,5 M | No disponible (stack a 131072) | Apache 2.0 | +1,30% tok/s grand-pooled frente al drafter IncoAI |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter especulativo base | No disponible | No disponible | No disponible | Baseline A-B-A de los benchmarks |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B (A3B activos) | 131072 (configurado en el stack) | No disponible en la informacion | Verificado por el drafter; salida sin perdidas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Modelo objetivo cuantizado NVFP4 | 35B (A3B activos) | 131072 | No disponible en la informacion | Modelo base ejecutado junto al drafter |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el motor Extensa y el modelo objetivo `Qwen/Qwen4-35B-A3B` no produce texto util.
- Solo ingles (`en`) en los metadatos; rendimiento en otros idiomas no disponible.
- El desdoble de 2 ramas se desactiva bajo restricciones JSON/tool, `repetition_penalty != 1.0`, aciertos de sufijo o `V < 4`, lo que puede reducir la aceleracion en esos escenarios.
- En `effort=off` y `T=0.0` el rendimiento es ligeramente inferior al drafter IncoAI (-0,44% tok/s), sin significacion estadistica.
- La ganancia grand-pooled (+1,30% tok/s) no alcanza significacion estadistica (p=0,160); la ganancia significativa se da en el subconjunto con LoRA (`T=0.7`, +5,67%).
- Requiere entorno Linux x86_64 y drivers/CUDA concretos; Windows y GPUs fuera de las arquitecturas precompiladas exigen compilacion desde fuentes.
- Riesgo de alucinacion: acotado por la verificacion sin perdidas del motor, pero depende de la implementacion correcta del verificador.
- Uso comercial permitido bajo Apache 2.0; no se documentan restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema muy reciente y con madurez limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dialectmaterial/Qwen4-35B-A3B-Extensa-DFlash2
- Repositorio del motor Extensa: https://github.com/dialectmaterial/extensa
- Releases v1.0.0: https://github.com/dialectmaterial/extensa/releases/tag/v1.0.0
- Guia de Windows: https://github.com/dialectmaterial/extensa/blob/v1.0.0/docs/WINDOWS.md
- LoRA de codigo: https://huggingface.co/dialectmaterial/Qwen4-35B-A3B-Extensa-LoRA
- Modelo base del finetune: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
