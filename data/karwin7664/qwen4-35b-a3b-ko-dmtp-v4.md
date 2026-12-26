# karwin7664/Qwen4-35B-A3B-KO-DMTP-v4

## Resumen
`Qwen4-35B-A3B-KO-DMTP-v4` es un borrador especulativo (drafter) de tipo DMTP (Diffusion-MTP) condicionado por el estado `T1`, desarrollado por karwin7664 dentro del ecosistema Xceed (CUDAXceed, VoltaXceed). No es un modelo de lenguaje general: se usa acompañando al modelo objetivo Qwen/Qwen4-35B-A3B (y sus variantes cuantizadas) para paralelizar la generacion y reducir la latencia de decodificacion en tareas coreanas e inglesas.

La arquitectura es un transformer compacto de 5 capas con dimension oculta 2048, intermedio 6144, 16 cabezas de atencion y ventana deslizante de 2048, que extrae activaciones de las capas 20, 24, 28, 32 y 36 del modelo objetivo en modo `attn_mix` y genera bloques de 8 tokens candidatos. El repositorio ocupa unos 0,8 GB (807 MB), con un único `model.safetensors` BF16 de 84 tensores, y se publica bajo licencia Apache-2.0. La version v4 re-destila sobre el MTP oficial de Qwen4 del 7 de diciembre y sobre una LoRA coreana con `m=0.15`, con mejoras medidas de aceptacion y rendimiento frente a la v3.

Es relevante porque muestra una tecnica de decodificacion especulativa entrenada especificamente para GPUs Volta (V100, `sm_70`), un hardware que las pilas de inferencia modernas suelen dejar de lado, y porque公开 los datos de destilacion estricta on-policy (3.500 secuencias coreano+ingles) y las metricas de aceptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas como drafter DMTP (Diffusion-MTP) condicionado por `T1`, con `sliding_window` de 2048, 16 cabezas, `tap_mode = attn_mix`, `block_size = 8` |
| Parametros totales | 403.551.488 segun metadatos del Hub; el autor indica 807 MB en BF16 (84 tensores) |
| Parametros activos | No aplica: el drafter es denso (el modelo objetivo Qwen4-35B-A3B es MoE, pero este artefacto no) |
| Longitud de contexto | No disponible de forma explicita; ventana deslizante interna de 2048 tokens y bloque de borrador de 8 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; compatible con el formato FITQ-5.1bpw del modelo objetivo segun los benchmarks) |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (BF16, 84 tensores) |

## Arquitectura y entrenamiento
El modelo es un drafter paralelo de continuacion especulativa, no un LLM autonomo. Lee taps de atencion (`attn_mix`) de las capas 20, 24, 28, 32 y 36 del objetivo Qwen4-35B-A3B y predice un bloque de 8 tokens a partir del estado `T1`. La destilacion v4 se realizo sobre `VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw` (T5/T5, SQNR de 27,95 dB) con la LoRA coreana final `m=0.15` fusionada y parcheada con el MTP embebido oficial de `Qwen/Qwen4-35B-A3B@e45bb95` (bloque `blk.40`).

Los datos de entrenamiento consisten en 3.500 secuencias emparejadas en coreano e ingles, capturadas en modo greedy estricto (`--no-relax`, `--lang-guard auto`), con trayectorias `D2TAP02` (5 taps `attn_mix` mas `final_mixed`) y `MTPHID1` (`h_MTP` post-norm de `e45bb95`), usando `lm_head` fusionado exacto de `m=0.15`. El autor reporta `teacher lm_head t_match = 97,64 %` y `mtp_t1_acc = 78,12 %` en validacion de humo. No se describen RLHF ni DPO: el entrenamiento es destilacion supervisada on-policy.

## Capacidades
- Generacion de continuaciones especulativas en bloques de 8 tokens para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B y de su variante cuantizada FITQ-5.1bpw.
- Condicionamiento por capas intermedias del objetivo (`target_layer_ids = [20, 24, 28, 32, 36]`), lo que alinea las predicciones con la representacion interna del modelo grande.
- Cobertura bilingue coreano-ingles, con vocabulario de borrador de 64K ids (`qwen4_ko_vocab64k_ids.txt`, Hangul completo mas cobertura de ingles, codigo y matematicas).
- Soporte de politicas de relajacion (`--no-relax` en modo estricto; politicas `Relax` para mayor throughput).
- Guardia de idioma (`--lang-guard auto`) para restringir el borrador al idioma esperado.
- Diseno para GPUs Volta (V100 / Titan V) mediante VoltaXceed, con forks para Turing, Ampere, Ada y Blackwell dentro de CUDAXceed.
- No es un asistente conversacional: no se documentan tool calling, agentes, vision ni modo de razonamiento propio.

## Casos de uso
- Aceleracion de decodificacion en servidores de inferencia con V100: el drafter se acopla al objetivo Qwen4-35B-A3B en VoltaXceed y permite pasar de unos 246 a unos 279 tok/s en el conjunto `bench12` Relax, util en granjas de tarjetas Volta ya amortizadas.
- Generacion coreana de baja latencia en produccion: al estar entrenado con 3.500 secuencias `ko`+`en` y vocabulario 64K centrado en Hangul, reduce el coste por token en tareas de traduccion, resumen o redaccion coreana.
- Tareas de codigo y matematicas en coreano: los resultados de v4 frente a v3 muestran ganancias especificas de `+20,1` en `KO_Math` y `+14,4` en `KO_Code`, lo que lo hace adecuado para asistentes de codigo en ese idioma.
- Experimentacion academica en decodificacion especulativa: al incluir telemetria (`metrics_dmtp.json`), vocabulario y trayectorias, sirve para reproducir y comparar politicas de aceptacion (`Strict` frente a `Relax`).
- Integracion en pipelines de evaluacion de modelos cuantizados: el drafter se destila contra pesos FITQ-5.1bpw, asi que encaja en flujos que sirven variantes cuantizadas del objetivo sin reentrenar.
- Investigacion sobre tecnicas de borrador por difusion: la variante Diffusion-MTP con prediccion paralela de bloques de 8 tokens es directamente reutilizable como linea base frente a drafters autorregresivos.
- Despliegue mixto por arquitectura: al existir forks Volta, Turing, Ampere, Ada y Blackwell, el mismo drafter se usa en entornos heterogeneos (por ejemplo, V100 como auxiliar y A100 como principal).

## Benchmarks y rendimiento
A/B verificado en 4x V100-SXM2-16GB NVLink (GPUs 2, 3 y 5 a 877,5 MHz stock; GPU 4 a 1.053 MHz) mas una V100 auxiliar, con VoltaXceed `fe1dae9`, `--lang-guard auto` y vocabulario de borrador de 64K.

| Modelo objetivo | Suite / politica | DMTP-v3 (tau / tok/s) | DMTP-v4 (tau / tok/s) | Delta |
|---|---|---:|---:|---|
| `VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw` | `bench12` Strict (`--no-relax`, `chain7c0.5`) | 2,546 / 246,22 | 2,546 / 247,38 | +1,16 tok/s |
| `VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw` | `bench12` Relax | 2,802 / 266,18 | 2,977 / 279,45 | +13,27 tok/s (+5,0 %) |

Metricas adicionales del autor entre v3 y v4: reduccion de Soft-KL en validacion de 0,221 nats (3,3048 a 3,0838), acierto en posicion 1 de 62,83 % a 66,47 % (+3,64 puntos), aceptacion esperada de DMTP de 1,158 a 1,261 (+8,9 %), `mtp_t1_acc = 78,12 %` y `teacher lm_head t_match = 97,64 %`. En Strict, 8 de 12 prompts y 5 de 6 prompts coreanos mejoraron. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a un drafter.

## Requisitos de hardware
- VRAM estimada: el artefacto pesa 807 MB en BF16, por lo que necesita menos de 1 GB de pesos; la memoria real la domina el modelo objetivo (Qwen4-35B-A3B), del orden de 20-25 GB en su cuantizacion FITQ-5.1bpw mas el cache KV.
- GPUs de referencia de los benchmarks: 4x V100-SXM2-16GB con NVLink mas una V100 auxiliar; el ecosistema lo declara para Volta (`sm_70`) como objetivo primario.
- Forks soportados: Turing (`sm_75`: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (`sm_80/86`: A100, CMP 170HX, RTX 30), Ada (`sm_89`: RTX 40, L40S), Blackwell (`sm_100a/120a/121a`: B200, RTX PRO 6000, RTX 50) y rango general `sm_61..sm_121a` en CUDAXceed.
- Cabe en GPU consumer solo como drafter: el modelo objetivo completo no cabe en una RTX 4090 de 24 GB con holgura, pero el drafter en si cabe en cualquier GPU con 1 GB libre.
- Opciones de despliegue: VoltaXceed y CUDAXceed (motores propios del ecosistema Xceed). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 247,38 tok/s en Strict y 279,45 tok/s en Relax sobre `bench12`, con tau de 2,546 y 2,977 respectivamente, en la configuracion de 4x V100 descrita.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / bloque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-KO-DMTP-v4` | Drafter DMTP para Qwen4-35B-A3B | 403,55 M (807 MB BF16) | Ventana deslizante 2048; bloque de 8 | Apache-2.0 | Hugging Face, motores Xceed |
| `Qwen4-35B-A3B-KO-DMTP-v3` | Drafter DMTP (version anterior) | No disponible | Igual que v4 | No disponible en la informacion | Hugging Face (mismo autor) |
| MTP embebido oficial de `Qwen/Qwen4-35B-A3B@e45bb95` | Cabeza MTP nativa del objetivo | No disponible | No disponible | Licencia del modelo base | Integrado en el modelo base |
| Drafters EAGLE / EAGLE-2 para familias Qwen | Drafter especulativo autorregresivo estandar | Del orden de decenas a cientos de millones | Bloque tipico de 4-7 tokens | Segun implementacion | Repositorios de terceros |

La comparacion directa de calidad solo esta publicada frente a DMTP-v3; no se han divulgado datos de comparacion frente a MTP oficial ni frente a drafters EAGLE en este conjunto.

## Limitaciones y advertencias
- No es un modelo autonomo: sin el objetivo Qwen4-35B-A3B y un motor Xceed no genera texto util.
- Solo coreano e ingles: no hay cobertura documentada de otros idiomas, y el vocabulario de borrador de 64K esta optimizado para Hangul mas ingles, codigo y matematicas.
- Rendimiento dependiente de arquitectura y motor: los numeros (247-279 tok/s) son de 4x V100 con NVLink y VoltaXceed; en otras GPUs los valores seran distintos y no se publican.
- Al ser un modelo de destilacion, puede heredar los sesgos del objetivo y de la LoRA coreana `m=0.15`, y las aceptaciones no garantizan correccion semantica de los tokens propuestos.
- Riesgo de frustration de throughput con politicas `Relax`: mayor velocidad a costa de menor estricta coincidencia con el objetivo.
- Licencia Apache-2.0 en este repositorio, pero el uso comercial debe comprobar tambien la licencia del modelo base `Qwen/Qwen4-35B-A3B` y de los artefactos derivados (`VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw`).
- Repositorio con muy poca traccion: 248 descargas y 0 likes, mantenido por un autor individual; no hay garantia de mantenimiento ni auditorias independientes de los benchmarks declarados.
- El soporte depende del codigo de terceros Xceed (VoltaXceed, CUDAXceed), no de pilas de inferencia mainstream.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Modelo objetivo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado usado en destilacion y benchmarks: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
