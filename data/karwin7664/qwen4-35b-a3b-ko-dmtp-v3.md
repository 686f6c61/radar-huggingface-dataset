# karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

## Resumen

`Qwen4-35B-A3B-KO-DMTP-v3` es un drafter especulativo auxiliar (no un modelo generativo autonomo) publicado por el usuario karwin7664 sobre el modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un modulo de 5 capas y aproximadamente 403,5 millones de parametros (770 MiB / 807 MB en `safetensors`) que implementa el esquema DMTP (Diffusion-MTP), una variante de prediccion multiple de tokens que genera en paralelo las continuaciones T2..T7 a partir de una condicion T1 producida por la cabeza MTP embebida del modelo objetivo.

El modelo esta disenado para acelerar la decodificacion especulativa de Qwen4-35B-A3B en el ecosistema de inferencia CUDAXceed, con atencion especial a GPU Volta (V100), mediante el fork VoltaXceed. Extrae caracteristicas intermedias de las capas 20, 24, 28, 32 y 36 del modelo objetivo en modo `attn_mix` y aplica un selector de candidatos de dos etapas (248K a top-16). Incluye un vocabulario de borrador de 64K orientado a coreano (100% Hangul) con cobertura de ingles, codigo y matematicas.

Su relevancia es acotada pero tecnica: demuestra una via concreta para explotar hardware Volta con decodificacion especulativa a nivel de capa intermedia en un modelo MoE de gran tamano, con metricas verificadas de hasta 269,60 tok/s en configuracion 4+1 V100-16GB NVLink. Es un artefacto de investigacion experimental (`qwen4exp`, `dmtp`, `dflash2`) con 174 descargas y sin likes, no un modelo listo para produccion generalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DMTP (Diffusion-MTP) de 5 capas bidireccionales con condicionamiento T1 (`mtp_prefix_conditioner`) y taps `attn_mix` sobre Qwen4-35B-A3B |
| Parametros totales | 403.551.488 (770 MiB / 807 MB en safetensors) |
| Parametros activos | No aplica (el drafter es denso de 5 capas; el modelo base Qwen4-35B-A3B es MoE, pero no se detallan parametros activos) |
| Longitud de contexto | No disponible como ventana de contexto autonoma; `sliding_window = 2048` y `block_size = 8` en el drafter |
| Tipos de cuantizacion | No disponible para el drafter (pesos en `safetensors`; el modelo objetivo asociado se distribuye en FITQ 4.5bpw / Q8_0 segun la model card) |
| Idiomas soportados | `ko`, `en` (vocabulario borrador con 100% Hangul y cobertura de ingles, codigo y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El drafter DMTP-v3 es una red de 5 capas con dimension oculta `H = 2048`, `intermediate = 6144`, 16 cabezas de atencion y `sliding_window = 2048`. En lugar de generar tokens de forma autorregresiva, recibe como condicion el token T1 predicho por la cabeza MTP embebida de 1 capa del modelo objetivo (`--drafter @embedded`) y fusiona su embedding con el estado oculto post-normalizacion `h_MTP`, transmitido de forma asincrona a una V100 auxiliar mediante `VX_DMTP_P2P`. Esa fusion se pasa por `mtp_prefix_conditioner` y, en una unica pasada bidireccional de 5 capas, se generan en paralelo los tokens T2..T7. Un `CandidateSelector` de dos etapas reduce 248K candidatos a los 16 mejores.

El drafter consume caracteristicas internas del modelo objetivo mediante taps en las capas `[20, 24, 28, 32, 36]` con `tap_mode = attn_mix`, detectados automaticamente por VoltaXceed cuando `H == 2048` tanto en ventanas de decode como en prefill fragmentado S4 con Tensor Cores (`VX_DFLASH2_S4_PREFILL=1`). Se indica que fue entrenado por destilacion propia (`custom-distilled`) con telemetria incluida en `metrics_dmtp.json`, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo base declarado es `Qwen/Qwen4-35B-A3B` con relacion `base_model:finetune`.

## Capacidades

- Prediccion especulativa paralela de continuaciones T2..T7 condicionada por T1 del modelo objetivo Qwen4-35B-A3B.
- Extraccion y fusion de estados ocultos intermedios en modo `attn_mix` de las capas 20, 24, 28, 32 y 36.
- Selector de candidatos de dos etapas con reduccion de 248K a top-16.
- Vocabulario borrador de 64K (`qwen4_ko_vocab64k_ids.txt`) con cobertura 100% Hangul para coreano y soporte de ingles, codigo y matematicas.
- Transmision asincrona P2P (`VX_DMTP_P2P`) entre GPU principal y V100 auxiliar.
- Integracion con el ecosistema CUDAXceed/VoltaXceed, incluyendo buckets de CUDA-graph calibrados para Qwen4 (`6.65 / 7.55 / 10.20 / 13.90 ms`).
- Soporte de concurrencia GPU-batched hasta `N = 4` peticiones simultaneas con `R = 16` (`dmtp_batch_min_cap = 3`).
- No es un generador de texto autonomo: no incorpora chat, tool calling, agentes ni vision por si mismo; esas funciones residen en el modelo objetivo.

## Casos de uso

- Decodificacion especulativa de alta concurrencia con Qwen4-35B-A3B en servidores Volta: el drafter permite servir hasta 4 peticiones simultaneas por GPU con reduccion de latencia, alcanzando 269,60 tok/s en modo relax frente a 141,46 tok/s sin MTP.
- Inferencia en granjas de V100 de segundo uso: al estar disenado para 4x V100-16GB NVLink mas una V100 auxiliar con reloj bloqueado a 877,5 MHz, permite reutilizar hardware Volta sin migrar a GPU mas recientes.
- Servicios de generacion en coreano con bajo presupuesto de latencia: el vocabulario borrador 100% Hangul reduce el coste de verificacion en dominios coreanos respecto a un drafter generico formado solo en ingles.
- Motor de inferencia custom en investigacion sobre decodificacion especulativa: sirve como banco de pruebas reproducible con `metrics_dmtp.json` y benchmarks publicados de comparacion entre `S1`, `@embedded` y `4+1 DMTP-v3`.
- Prefill fragmentado en modelos MoE largos: la deteccion automatica de `attn_mix` con `H == 2048` y el prefill S4 con Tensor Cores permiten usar el drafter tambien durante procesamiento de prefijos largos.
- Evaluacion comparativa de drafter a nivel de capa: los taps en las capas 20, 24, 28, 32 y 36 permiten estudiar la sensibilidad del rendimiento especulativo a la seleccion de capas intermedias en un modelo MoE de 35B.
- Sustitucion como pieza en pipelines CUDAXceed: se integra en los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed, por lo que puede desplegarse en distintas generaciones de GPU con el mismo artefacto.

## Benchmarks y rendimiento

Resultados verificados proporcionados por el autor sobre 4x V100-16GB NVLink mas 1 V100 auxiliar a 877,5 MHz, con 0 fallos y sujeto a benchmark:

| Modelo objetivo | Suite de prompts | Sin MTP (S1) | `@embedded` estricto | 4+1 DMTP-v3 estricto (`--no-relax`) | 4+1 DMTP-v3 relax (`--relax 0.30`) |
|---|---|---:|---:|---:|---:|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | `bench12` (256t, `--lang-guard auto`) | 141,46 tok/s | 223,38 tok/s | 254,27 tok/s (tau 2,559; 1,80x) | 269,60 tok/s (tau 3,269; 1,91x) |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | `calib4` (256t) | datos no completos en la model card | datos no completos en la model card | datos no completos en la model card | datos no completos en la model card |

La model card menciona de forma adicional que la version v4 (`Qwen4-35B-A3B-KO-DMTP-v4`) mejora en +13,27 tok/s en el perfil `Relax chain7c0.5` frente a una referencia no detallada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el drafter ocupa aproximadamente 770 MiB / 807 MB en precision completa; debe sumarse la VRAM del modelo objetivo Qwen4-35B-A3B (no especificada en la informacion disponible, aunque se referencia la version `VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw`).
- GPU recomendadas: configuracion verificada de 4x V100-16GB con NVLink mas 1 V100 auxiliar; el ecosistema CUDAXceed cubre Volta (`sm_70`), Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_100a/120a/121a`).
- Cabe en GPU consumer: no hay datos verificados para RTX consumer; el soporte de amperes/ada/blackwell en forks sugiere compatibilidad con RTX 30, RTX 40 y RTX 50, pero no se aportan cifras de VRAM ni rendimiento para esas GPUs.
- Opciones de despliegue: CUDAXceed como hub principal y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta indicada en la informacion disponible; el esquema requiere `--drafter @embedded` y `VX_DMTP_P2P`, especificos de estas implementaciones.
- Latencia y throughput: hasta 269,60 tok/s en la configuracion 4+1 V100-16GB con `bench12` en modo relax, y 254,27 tok/s en estricto. Los costes de bucket de CUDA-graph calibrados para Qwen4 son 6,65 / 7,55 / 10,20 / 13,90 ms.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-KO-DMTP-v3 | Qwen4-35B-A3B-KO-DMTP-v4 | Cabeza MTP embebida (`@embedded`) |
|---|---|---|---|
| Rol | Drafter especulativo DMTP de 5 capas | Drafter especulativo DMTP re-destilado | Cabeza MTP de 1 capa integrada en el modelo objetivo |
| Parametros | 403.551.488 (807 MB) | No disponible | No aplica (cabeza integrada) |
| Contexto / bloque | `sliding_window = 2048`, `block_size = 8` | No disponible | No disponible |
| Rendimiento en `bench12` (256t) | 269,60 tok/s (relax); 254,27 tok/s (estricto) | +13,27 tok/s en `Relax chain7c0.5` respecto a su referencia | 223,38 tok/s |
| Licencia | Apache 2.0 | Apache 2.0 (hereda del modelo base segun metadatos) | Apache 2.0 (modelo base Qwen4-35B-A3B) |
| Disponibilidad | Publico en Hugging Face (174 descargas) | Publico en Hugging Face | Incluida en el modelo base Qwen4-35B-A3B |

No se dispone de datos sobre drafters especulativos comparables fuera del ecosistema CUDAXceed en la informacion proporcionada.

## Limitaciones y advertencias

- Es un drafter auxiliar, no un modelo autonomo: no puede generar texto por si solo y depende de la cabeza MTP embebida de Qwen4-35B-A3B y del motor VoltaXceed/CUDAXceed.
- Riesgo de divergencia especulativa: el rendimiento depende de la tasa de aceptacion de los candidatos; la configuracion estricta (`--no-relax`) es mas conservadora que la relax (`--relax 0.30`) y no se detalla el riesgo de calidad en modo relax.
- Soporte linguistico restringido: el vocabulario borrador esta disenado para coreano e ingles; otros idiomas pueden degradar la tasa de aceptacion.
- Requiere hardware especifico para alcanzar las cifras publicadas: los benchmarks se obtuvieron con 4+1 V100-16GB NVLink a 877,5 MHz; no se garantizan prestaciones equivalentes en otras configuraciones sin recalibrar.
- Documentacion incompleta: faltan detalles de entrenamiento (tokens, dataset, metodo de destilacion exacto), de cuantizacion y de despliegue fuera del ecosistema CUDAXceed.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B y los artefactos derivados (FITQ/Q8_0) mantengan la misma licencia y condiciones.
- Modelo experimental (`qwen4exp`, `dmtp`, `dflash2`) con 0 likes y documentacion parcial en ingles y coreano; el uso en produccion exige validacion propia de estabilidad y tasas de aceptacion.
- La model card redirige a la version v4 recien publicada (26 de diciembre de 2026), por lo que esta v3 puede quedar obsoleta frente a la nueva destilacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Version v4 del drafter: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo objetivo FITQ 4.5bpw referenciado: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
