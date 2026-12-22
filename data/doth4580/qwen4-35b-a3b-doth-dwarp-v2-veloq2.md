# doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2

## Resumen

`doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2` es un modelo borrador (*draft model*) de 400,71 M de parámetros en BF16 sin cuantizar, diseñado para decodificación especulativa sobre el modelo objetivo `Qwen/Qwen4-35B-A3B`. Lo publica el usuario doth4580 como un ajuste fino (*fine-tune*) del borrador `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2`, alineado directamente contra las representaciones y logits de la versión cuantizada `VeloQ2` del modelo objetivo.

Su relevancia radica en que no es un modelo de propósito general, sino una pieza de infraestructura de inferencia: un borrador acoplado al objetivo (*target-matched*) que predice tokens candidatos que el modelo grande verifica en paralelo. Según la model card, al hornearse como `PQD-NVFP4` sobre `VeloQ2-4.00bpw` mejora el rendimiento de 82,9 a 88,6 tok/s (+6,9 %) y eleva la tasa de aceptación del 40,5 % al 44,9 %. La arquitectura es `Qwen4DWarpV1ForCausalLM` con 97 tensores BF16 y un token de máscara propio (ID 248077).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4DWarpV1ForCausalLM` (borrador de decodificacion especulativa, `dwarp_version: qwen4-dwarp-v1`, `dwarp_v2_trained: true`) |
| Parametros totales | 400.706.865 (~400,71 M) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo si es MoE A3B) |
| Longitud de contexto | no disponible para el borrador; el calibrado se hizo con `ctx_len = 256` |
| Tipos de cuantizacion | BF16 sin cuantizar en este repo; existe una variante horneada NVFP4 (`PQD-NVFP4`, 448 MiB) en otro repo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 764,3 MiB / 801,4 MB, 97 tensores BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador causal de 5 capas lineales que lee representaciones intermedias del objetivo en las capas `[19, 23, 27, 31, 35]` mediante *taps* de lectura mixta `HC-4` (`hc_pre`). Se inicializa desde `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2` (a su vez derivado de `RadixArk/Qwen4-35B-A3B-Dflash2`) y se ajusta con el procedimiento que el autor denomina `Direct-Leviathan P2` sobre rollouts reales del objetivo cuantizado `VeloQ2`.

El entrenamiento usó un corpus de calibración de 1,05 M de *taps* y logits reales de `VeloQ2`, con `ctx_len = 256`, 1.800 pasos, `lr = 2.5e-5`, `head_lr = 7.5e-5` y `anchor_weight = 0.20`. El objetivo es el número esperado de tokens aceptados de Leviathan (`tau`) calculado de forma diferenciable sobre todo el vocabulario (248.320 vías con `logsumexp`), anclado al profesor BF16 `DWarp-v2` congelado, más una calibración exacta de `conf_head`. En validación retenida, `val_tau_b8` pasó de 3,5440 a 3,6521 (+0,108), con `max|W| = 3,4531` en las lineales de 5 capas, un rango dinámico limpio para hornear a 4 bits NVFP4.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre `Qwen/Qwen4-35B-A3B`; no es un modelo de chat ni de instrucciones.
- Predicción de múltiples tokens por paso con verificación paralela en el objetivo (aceptación media de 2,81 tok/r en la configuración medida).
- Cabecera de confianza (`conf_head`) calibrada para estimar la probabilidad de aceptación (`a0_real = 0,703` frente a `p0_pred = 0,706`, ECE de 0,003).
- Soporte de *rescue* Branch-B, que elevó su tasa del 15,3 % al 32,2 % (2,1×).
- Idiomas: inglés y chino, heredados del modelo objetivo.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción con `Qwen4-35B-A3B`: el borrador se empareja con el objetivo cuantizado `VeloQ2-4.00bpw` para elevar el throughput de 82,9 a 88,6 tok/s con `T=1.0, top_p=0.95, top_k=20`, manteniendo la distribución de salida exacta del objetivo gracias a la verificación de Leviathan.
- Servicio de chat de baja latencia en inglés y chino: al reducir el número de pasos de decodificación del modelo grande, disminuye el tiempo hasta el primer token efectivo en cargas interactivas con contexto moderado (el calibrado se hizo a 256 tokens).
- Despliegue en hardware Blackwell: la variante horneada `PQD-NVFP4` de 448 MiB cabe junto al objetivo en GPUs con memoria limitada, lo que permite servir el modelo grande cuantizado con aceleración especulativa.
- Evaluación de pipelines de decodificación especulativa: el repo sirve como referencia reproducible para medir `tau`, tasa de aceptación y ECE de la cabecera de confianza en un objetivo MoE cuantizado.
- Integración en `velo_inference v0.9.0+`: el SHA-256 del checkpoint está registrado en la lista `KNOWN_SHA256` de la librería, lo que facilita su carga verificada en ese runtime.
- Investigación sobre alineación de borradores a objetivos cuantizados: permite estudiar cómo el ajuste contra los logits del objetivo cuantizado compensa la deriva introducida por la cuantización de 4 bits.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Throughput (`VeloQ2-4.00bpw`, `T=1.0`, `top_p=0.95`, `top_k=20`) | 82,9 tok/s | 88,6 tok/s (+6,9 %) |
| Tokens aceptados por paso | 2,62 tok/r | 2,81 tok/r |
| Tasa de aceptación | 40,5 % | 44,9 % |
| `val_tau_b8` (validacion retenida) | 3,5440 | 3,6521 (+0,108) |
| Branch-B rescue | 15,3 % | 32,2 % (2,1×) |
| Calibracion de `conf_head` | — | `a0_real = 0,703` vs. `p0_pred = 0,706` (ECE 0,003) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de decodificación especulativa, no de calidad de tarea.

## Requisitos de hardware

- VRAM para inferencia: 764,3 MiB (801,4 MB) en BF16 para el borrador; la variante `PQD-NVFP4` ocupa 448 MiB. La memoria total depende del modelo objetivo `Qwen4-35B-A3B` cuantizado, no incluido en este repo.
- GPU recomendadas: el autor menciona `veloGB10` y Blackwell para la variante NVFP4; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: el borrador en BF16 ocupa menos de 1 GB, pero el objetivo de 35B A3B cuantizado a ~4 bits exige bastante más memoria; no se dan cifras concretas.
- Opciones de despliegue: `velo_inference v0.9.0+` (con SHA-256 registrado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88,6 tok/s con `VeloQ2-4.00bpw` y la variante NVFP4 horneada; no hay datos de latencia por token ni de otros backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2` (este) | 400,71 M (borrador BF16) | no disponible | 88,6 tok/s, 44,9 % aceptacion (con NVFP4) | Apache-2.0 | Hugging Face, 76 descargas |
| `Qwen4-35B-A3B-DotH-DWarp-v2` | no disponible | no disponible | base del ajuste; `val_tau_b8` inicial 3,5440 | Apache-2.0 | Hugging Face |
| `Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4` | no disponible (448 MiB NVFP4) | no disponible | +6,9 % a `T=1.0`, 88,6 tok/s | Apache-2.0 | Hugging Face |
| `Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4` | no disponible | no disponible | para `VeloQ2-4.50bpw-bf16ple` y BF16 estándar | Apache-2.0 | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | no disponible | no disponible | origen del linaje de borradores | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo genera tokens candidatos para decodificación especulativa sobre `Qwen/Qwen4-35B-A3B`; usarlo de forma autónoma no tiene sentido.
- Está acoplado a la cuantización `VeloQ2`: el ajuste se hizo contra representaciones y logits de `VeloQ2`, por lo que su rendimiento con otras cuantizaciones o con el objetivo en BF16 no está garantizado.
- El calibrado se realizó con `ctx_len = 256`; no hay datos sobre su comportamiento con contextos largos.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación: no aplica de forma directa porque las salidas se verifican contra el objetivo, pero el borrador puede generar candidatos de baja calidad que reduzcan la tasa de aceptación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (`Qwen/Qwen4-35B-A3B`, `RadixArk/Qwen4-35B-A3B-Dflash2`) y del runtime `velo_inference`.
- Dependencia de runtime: el checkpoint está registrado en `velo_inference v0.9.0+`; otros runtimes pueden no soportar la arquitectura `Qwen4DWarpV1ForCausalLM`.
- Modelo con muy poca tracción (76 descargas, 0 likes) y creado en diciembre de 2026; no hay validación independiente de las cifras reportadas por el autor.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2
- Borrador base: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Variante NVFP4 para `VeloQ2-4.00bpw`: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4
- Variante NVFP4 para `VeloQ2-4.50bpw-bf16ple` y BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Referencia de taps HC-4: https://github.com/drowzeys/keys-TF-Qwen4-35B-NVFP4-DFlash2-DGX-Spark
- Paper de decodificación especulativa (Leviathan et al., ICML 2023): *Fast Inference from Transformers via Speculative Decoding* (no se proporciona URL en la información disponible)
