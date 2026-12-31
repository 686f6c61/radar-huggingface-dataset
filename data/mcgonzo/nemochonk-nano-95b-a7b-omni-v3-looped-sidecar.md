# mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar

## Resumen

NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar es un adaptador de tipo sidecar publicado por el usuario mcgonzo sobre el modelo base NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3. Su funcion es anadir profundidad recurrente opcional en tiempo de inferencia (recurrent depth) sobre los bloques nucleares [14..29] del modelo base, sin modificar ninguno de los pesos congelados del mismo. Segun la model card, el desplazamiento de logits en `T=1` es exactamente `0.000000`, de modo que con una sola pasada el comportamiento del modelo base queda intacto.

La innovacion principal es una compuerta de sindrome de tres flujos (`WorkspaceEntry`) que, tras el entrenamiento, colapsa a un camino rapido de solo compuerta de `216 KiB` de pesos activos, con un coste total de unos `44 MiB` de VRAM adicional para `P=2` pasadas. El modelo base se describe como un MoE de 95B parametros totales y 7B activos (sufijo A7B), con arquitectura propietaria del ecosistema `strata-nemochonk` y nombre en clave `Omni`. Es relevante ahora porque demuestra una via de escalado de computo en test-time con sobrecoste de memoria minimo y sin reentrenar el modelo, aplicable a despliegues en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de profundidad recurrente (recurrent-depth loop sidecar) sobre transformer/MoE del ecosistema `strata-nemochonk`; 3 flujos con compuerta de sindrome adaptativa |
| Parametros totales | 95B (modelo base); sidecar: 28 tensores en `loop_sidecar.safetensors` (`50.8 MB`), de los cuales solo 8 son no nulos |
| Parametros activos | 7B (modelo base, sufijo A7B); sidecar activo: `216 KiB` |
| Longitud de contexto | No disponible de forma nativa; el ejemplo de inferencia usa `--ctx 4096` |
| Tipos de cuantizacion | KV cache en `Q5_0` / `INT8` (flags `--kv q5_0 --idx-kv int8`); cuantizacion de pesos del modelo base no disponible |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) |
| Formato de pesos | `safetensors` (sidecar); formato del modelo base no disponible |

## Arquitectura y entrenamiento

El sidecar implementa profundidad recurrente en test-time sobre los bloques nucleares [14..29] del modelo base mediante tres flujos (`WorkspaceEntry`) y una compuerta de sindrome con umbrales adaptativos `tau_p1 = 1.662425` y `tau_p2 = 1.728037`. Tras el entrenamiento se descubrio que, de los 28 tensores del sidecar, solo 8 son no nulos (`workspace_entry.norm_s.weight`, `g_state_base`, `g_state_pass` y proyecciones `*_a` sin uso); todos los tensores `entry_b`, `mix_b` y `g_mix_*` son exactamente `0.00000`. Por ello la inferencia se reduce algebraicamente a `GroupedOnePlusRMSNorm` + `rms_match` + `tanh(g_state)`, con `216 KiB` de VRAM activa.

El sidecar gestiona pools de estado aislados para los bloques [14..29]: `13 x GdpState` (`11.0 MiB`), `3 x DsaCache` en `Q5_0`/`INT8` a contexto 4k (`~5.5 MiB`) y scratch de `anchor`/`s_prev`/`ns` con `chunk <= 256` (`27.0 MiB`), para un total de `~44 MiB` extra con `P=2` pasadas. La implementacion nativa esta en `engine/src/nemochonk/nc_loop_sidecar.cuh`, integrada en `nc_engine.cu` y `nc_main.cpp`. Se corrigio un bug de indexacion de pesos RMSNorm por flujo (`row % hc`) en `nc_loop_sidecar.cuh`. La paridad CUDA frente a referencia FP32 es `syn_max_err = 1.627e-06`, `real_max_err = 3.629e-07` y `syndrome_err = 8.941e-08`. No se dispone de datos sobre el corpus de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva con decodificacion recurrente configurable (`--loop-passes 1|2|3|auto`).
- Razonamiento de multiples pasos incrementado por pasadas adicionales: mejoras medibles en GPQA-198, ARC-C-100 y NLL de validacion al pasar de `T=1` a `T=2`.
- Computo adaptativo: el modo `auto` decide la profundidad de pasadas por secuencia a partir del sindrome de salida en el primer prefill, con umbrales `tau_p1`/`tau_p2`.
- Evaluaciones de matematicas basicas (`GSM8K-8`: `7/8`) y tareas de generacion (`Trader-4`: `4/4`, `ARC-6`: `3/6`).
- Integracion con el motor `strata-nemochonk` y ejecucion CUDA nativa.
- Compatibilidad con la familia `Omni` del modelo base (sufijo Omni en el nombre).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento con presupuesto de computo ajustable: en tareas de pregunta-respuesta cientifica (GPQA) el modo `T=2` mejora la precision en `+0.51 pp` a cambio de `1.41x` latencia, permitiendo elegir el equilibrio precision/coste por peticion.
- Evaluacion de modelos base sin alterarlos: al mantener el drift de logits en `0.000000` con `T=1`, sirve como banco de pruebas para medir el efecto aislado de la profundidad recurrente en comparaciones A/B.
- Despliegue en GPU de consumo: el sobrecoste de `~44 MiB` de VRAM con `P=2` permite activar el mecanismo en tarjetas de gama alta consumer (RTX 3090 citada en la model card) siempre que el modelo base MoE A7B quepa en memoria.
- Decodificacion de contexto medio (4k tokens): con KV en `Q5_0` e indice `INT8`, el `DsaCache` ocupa `~5.5 MiB`, adecuado para asistentes de codigo o Q&A sobre documentos de hasta 4k tokens.
- Investigacion en computo adaptativo: los umbrales de sindrome y el modo `auto` (profundidad media 2.561 en GPQA, 2.790 en MMLU-Pro, 2.940 en ARC-C) ofrecen material para estudiar politicas de salida temprana.
- Integracion en pipelines batch de un solo flujo: el modo solo (`--batch 0|1`) y GPU unica encaja en servicios de inferencia secuencial con requisitos de VRAM estrictos.

## Benchmarks y rendimiento

Resultados de la model card (sidecar `Omni-v4`, comparados con `T=1` como referencia):

| Suite | T=1 | T=2 | T=3 | Auto (avgT / mult) |
|---|---|---|---|---|
| GPQA-198 | 86/198 (43.43%) | 87/198 (43.94%, +0.51 pp, 1.41x) | 87/198 (43.94%, 1.81x) | 87/198 (43.94%, 2.561 / 1.65x) |
| MMLU-Pro-100 | 62/100 (62.0%) | 62/100 (62.0%, 1.40x) | 62/100 (62.0%, 1.80x) | 62/100 (62.0%, 2.790 / 1.72x) |
| ARC-C-100 | 93/100 (93.0%) | 94/100 (94.0%, +1.00 pp, 1.39x) | 93/100 (93.0%, 1.79x) | 93/100 (93.0%, 2.940 / 1.76x) |
| Gen (GSM8K-8 / Trader-4 / ARC-6) | 7/8 / 4/4 / 3/6 | 7/8 / 4/4 / 3/6 | - | - |

NLL de validacion: `T=1: 0.44192`, `T=2: 0.43028` (+0.01164), `T=3: 0.43055` (+0.01137). En `Omni-v3 + Loop`, `T=1` da `0.44219` y `T=2` `0.44145` (+0.00075), de modo que la ganancia de `v4` es `15.5x` la de `v3`. Las metricas de MMLU estandar, HumanEval y GSM8K completo no se han publicado en la informacion disponible.

## Requisitos de hardware

- VRAM adicional del sidecar: `216 KiB` de pesos activos y `~44 MiB` totales con `P=2` (13 `GdpState` = `11.0 MiB`, 3 `DsaCache` = `~5.5 MiB`, scratch = `27.0 MiB`).
- VRAM total: dependiente del modelo base de 95B parametros totales / 7B activos; no se proporciona cifra en la model card. Con el MoE A7B y KV `Q5_0`/`INT8` a 4k, la model card referencia ejecucion en RTX 3090.
- GPU recomendadas: RTX 3090 (citada explicitamente); se presume compatible con A100, H100 y RTX 4090 al ser CUDA, aunque no se documenta.
- Modo de despliegue: motor `strata-nemochonk` con flags `--loop-sidecar`, `--loop-passes`, `--ctx`, `--kv`, `--idx-kv`; solo flujo unico (`--batch 0|1`) y GPU unica.
- Latencia relativa: `1.00x` (T=1), `1.39x`-`1.41x` (T=2), `1.79x`-`1.81x` (T=3), `1.65x`-`1.76x` (auto). Throughput absoluto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar | 95B totales / 7B activos base + `216 KiB` sidecar | 4k en ejemplo | GPQA 43.94%, MMLU-Pro 62.0%, ARC-C 94.0%, NLL 0.43028 | `mistral-5-ecosystem-open-weight-license` | Publicado en HF, 0 descargas, 1 like |
| NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3 (base) | 95B / 7B activos | No disponible | `Omni-v3 + Loop T=1` NLL 0.44219 | No disponible | Modelo base del adaptador |
| `Omni-v4` sidecar (referencia interna en la card) | 95B / 7B activos + sidecar | No disponible | GPQA 43.94%, ARC-C 94.0%, latencia `1.41x` con `T=2` | No disponible | Referencia de la model card, no publicada como ID separado |

No se han identificado en la informacion disponible otros modelos comparables de terceros con la misma arquitectura o el mismo mecanismo de profundidad recurrente.

## Limitaciones y advertencias

- Solo funciona en modo solo (`--batch 0|1`) y GPU unica; no soporta batching ni multiples GPU en la version documentada.
- Compatible unicamente con sidecars de solo compuerta: si `entry_b`/`mix_b` son no nulos, el motor devuelve un error explicito hasta que se implemente el despacho GEMM con cuBLAS.
- El modo `auto` fija la profundidad de pasadas por secuencia desde el primer sindrome de prefill, lo que impide cambiar la profundidad durante la decodificacion autoregresiva (necesario para no dejar huecos en KV/SSM).
- La licencia `mistral-5-ecosystem-open-weight-license` es de codigo abierto con condiciones: hay que revisar los terminos de uso comercial antes de producción.
- El ecosistema es propietario (`strata-nemochonk`, `strata-nemochonk.cuh`): sin soporte en vLLM, llama.cpp, Ollama o TGI;
- No hay datos de sesgos, tasa de alucinacion, evaluaciones multilingues ni idiomas soportados.
- Resultados de benchmarks en suites pequeñas (GPQA-198, MMLU-Pro-100, ARC-C-100, GSM8K-8): alta varianza estadistica; no extrapolar a precision de producción.
- La model card indica que la inferencia completa end-to-end de 95B en RTX 3090 con `--loop-passes 2` estaba pendiente de verificacion en el momento de publicarse.
- Repositorio con 0 descargas y 1 like: validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar
- Modelo base: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3
- Diagrama de arquitectura (en el repo): `./assets/loop_sidecar_arch.svg`
- Comparativa LoRA/sidecar (en el repo): `./assets/lora_sidecar_combos.svg`
- Otros papers, blogs, repositorios o demos: no disponible.
