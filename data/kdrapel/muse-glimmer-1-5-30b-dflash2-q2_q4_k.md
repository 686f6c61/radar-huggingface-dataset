# kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K

## Resumen

`kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K` es una cuantización GGUF de precisión mixta (`Q2_K`/`Q4_K`) del modelo borrador especulativo **DFlash2** asociado a **Muse-Glimmer-1.5-30B**. Lo publica el usuario `kdrapel` en Hugging Face bajo licencia Apache 2.0, y su propósito no es la inferencia autónoma, sino actuar como *draft model* en decodificación especulativa junto al modelo objetivo Muse-Glimmer-1.5-30B mediante `llama-server`.

La relevancia de esta ficha radica en la estrategia de compresión: al no contener `token_embd` ni `output.weight` (compartidos con el modelo objetivo), el 71,9 % del peso del borrador reside en 15 tensores FFN densos. La receta aplicada comprime únicamente esas matrices FFN a `Q2_K` y mantiene atención, proyección `fc`, convoluciones dinámicas y selector de tokens en `Q4_K`, con normas y `conv_base` en `F32`. El resultado es un archivo de 1.042,64 MiB (3,1550 BPW) frente a los 1.488,24 MiB de una cuantización `Q4_0` uniforme, con una reducción del 29,9 % de VRAM del borrador y sin matriz de importancia (*imatrix*).

Arquitectónicamente, el borrador DFlash2 consta de 5 bloques con dimensiones de embedding y FFN de 6656 y 19968 respectivamente, 32 cabezas de atención Q y 8 KV (`head_dim = 128`, ventana deslizante de 2048) y un selector con `block_size = 16`, `selector_rank = 256` y `top_k = 16`. No puede ejecutarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `dflash` (modelo borrador especulativo, 5 bloques; capas objetivo `[2, 14, 26, 38, 50]`) |
| Parametros totales | no disponible (tamaño en disco: 1.042,64 MiB, 3,1550 BPW, frente a 5.288,14 MiB en BF16 a 16,0020 BPW) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica al borrador; la ventana deslizante de atención es de 2048 y los benchmarks se midieron con `ctx = 16384` en el modelo objetivo |
| Tipos de cuantizacion | GGUF de precisión mixta: `Q2_K` (FFN), `Q4_K` (atención, `fc`, `conv_proj`, selector), `F32` (normas, `conv_base`, `enc.output_norm`); referencia comparada: `Q4_0`, base: `BF16` |
| Idiomas soportados | no disponibles (los hereda del modelo objetivo Muse-Glimmer-1.5-30B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (81 tensores en el original BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de arquitectura `dflash` con 5 bloques que toman como referencia las capas `[2, 14, 26, 38, 50]` del modelo objetivo. Cada bloque emplea atención con 32 cabezas de consulta y 8 de clave/valor, `head_dim = 128` y ventana deslizante (`SWA`) de 2048, junto con proyecciones de convolución agrupada dinámica (`attn_conv_proj`, `ffn_conv_proj`). El mecanismo de selección de tokens usa `block_size = 16`, `selector_rank = 256` y `top_k = 16`, con tensores `selector_hidden`, `selector_predecessor` y `selector_successor`. Las dimensiones de embedding y FFN son 6656 y 19968.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni metodologías de RLHF/DPO. La innovación técnica documentada en esta ficha es la propia receta de cuantización mixta: dado que el borrador carece de `token_embd` y `output.weight` (compartidos con el objetivo), el 71,9 % de su tamaño se concentra en 15 tensores FFN densos, cada uno de los cuales aporta 41,59 MiB de ahorro al comprimirse a `Q2_K`. La cuantización se ejecutó con `llama-quantize --allow-requantize` y reglas `--tensor-type`, completándose en 25,8 segundos en CPU sin *imatrix*.

## Capacidades

- Generación de tokens candidatos (*drafts*) para decodificación especulativa junto a Muse-Glimmer-1.5-30B, con hasta 7 tokens propuestos por llamada (`--spec-draft-n-max 7`).
- Verificación cooperativa con el modelo objetivo: aceptación media (`mean_len`) de 2,56 a 1k de profundidad y 3,21 a 4k.
- Selección dinámica de tokens mediante selector con `selector_rank = 256` y `top_k = 16`.
- Proyección de estados ocultos del objetivo al espacio del borrador mediante `fc.weight`.
- Convoluciones agrupadas dinámicas por bloque para capturar dependencias locales.
- No soporta tool calling, agentes, visión ni audio por sí mismo: no es un modelo generativo autónomo.
- Capacidades multilingües y de razonamiento: no disponibles de forma independiente; dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en GPUs de 16 GiB: el borrador `mixed-Q2_K` libera 445,6 MiB frente a `Q4_0`, lo que permite sostener contextos largos (16.384 tokens) en tarjetas como la RX 9060 XT sin sacrificar la tasa de aceptación.
- Despliegue en servidores con `llama-server`: se integra con `-md` y `--spec-type draft-dflash`, de modo que el *draft* se invoca automáticamente durante la decodificación del modelo objetivo.
- Optimización de latencia en chat multi-turno: con profundidades de prefijo de 4k se obtuvieron 45,50 t/s de decodificación frente a 37,68 t/s a 1k, lo que lo hace adecuado para conversaciones con contexto moderado.
- Ajuste fino de parámetros de especulación (`--spec-draft-n-max`, `--spec-draft-n-ubatch`) para calibrar latencia de borrador (9,61–9,83 ms/call) frente a tiempo de verificación (58,54–60,80 ms).
- Evaluación comparativa de cuantizaciones de borradores especulativos: sirve como referencia reproducible (comando `llama-quantize` documentado) para medir el intercambio VRAM/aceptación en GPUs con ROCm 7.14.
- Investigación en decodificación especulativa sobre arquitecturas `dflash`: la distribución de aceptación por posición (0,657, 0,358, 0,205, 0,119, 0,082, 0,049, 0,032) permite estudiar el decaimiento de la tasa de aceptación y ajustar `top_k` o `block_size`.

## Benchmarks y rendimiento

Medidos en AMD Radeon RX 9060 XT (16 GiB, `gfx1200`) con ROCm 7.14, `llama-server`, `--spec-type draft-dflash`, `--spec-draft-n-max 7`, `--spec-draft-n-ubatch 32`, objetivo `Muse-Glimmer-1.5-30B-Ora-3.1bpw.gguf`, `ctx = 16384`.

| Draft | VRAM | Depth | Prefill (t/s) | Decode (t/s) | Draft ms | Verify ms | Mean len |
|---|---:|---|---:|---:|---:|---:|---:|
| `Q4_0` | 1.488,24 MiB | 1k | 660,3 | 39,21 | 8,81 | 59,43 | 2,67 |
| `mixed-Q2_K` | 1.042,64 MiB | 1k | 663,2 | 37,68 | 9,61 | 58,54 | 2,56 |
| `mixed-Q2_K` | 1.042,64 MiB | 4k | 751,3 | 45,50 | 9,83 | 60,80 | 3,21 |

Sesión real de 5.341 tokens con 1.602 llamadas al borrador (`truncated = 0`, objetivo `GSQ-RCO`):

- Longitud media aceptada: 2,50 (2.404 de 11.214 tokens aceptados; 1.052 de 1.602 borradores aceptados).
- Aceptación por posición (1-7): 0,657; 0,358; 0,205; 0,119; 0,082; 0,049; 0,032.
- Tiempo medio de borrador: 12,02 ms/llamada (19.258,1 ms en total).

No se han publicado resultados de benchmarks de evaluación general (MMLU, HumanEval, GSM8K) en la información disponible, ya que el borrador no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del borrador: 1.042,64 MiB (`mixed-Q2_K`) frente a 1.488,24 MiB (`Q4_0`) y 5.288,14 MiB (BF16). Debe sumarse la VRAM del modelo objetivo Muse-Glimmer-1.5-30B.
- GPU recomendadas: no hay una lista oficial; los resultados publicados corresponden a AMD Radeon RX 9060 XT (16 GiB, `gfx1200`) con ROCm 7.14, configuración orientada a GPUs con 16 GiB y contextos largos.
- Cabe en GPUs de consumo de 16 GiB si se combina con el objetivo en cuantización baja (`Ora-3.1bpw` o `IQ3_XXS` en los ejemplos documentados).
- Opciones de despliegue: `llama-server` (documentado), otras herramientas derivadas de `llama.cpp` compatibles con `-md` y `--spec-type draft-dflash`.
- Latencia: borrador de 9,61–12,02 ms/llamada; verificación de 58,54–60,80 ms; throughput de decodificación de 37,68–45,50 t/s según profundidad de prefijo.
- Nota: soporte `--allow-requantize` disponible en `llama-quantize` para reproducir la cuantización (25,8 s en CPU).

## Comparativa con modelos similares

| Modelo | Tipo | VRAM | Licencia | Notas |
|---|---|---:|---|---|
| `dflash-Muse-Glimmer-1.5-30B-Q4_0` | borrador especulativo | 1.488,24 MiB | Apache 2.0 (heredada) | Referencia; `mean_len` 2,67 a 1k |
| `dflash-Muse-Glimmer-1.5-30B-BF16` | borrador especulativo (origen) | 5.288,14 MiB | Apache 2.0 (heredada) | Precisión original, 16,0020 BPW |
| `dflash-Muse-Glimmer-1.5-30B-mixed-Q2_K` | borrador especulativo | 1.042,64 MiB | Apache 2.0 | Objeto de esta ficha |
| Otros borradores de la familia `dflash` | no disponible | no disponible | no disponible | No se dispone de datos comparativos adicionales |

No se dispone de modelos comparables externos (de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse junto al modelo objetivo mediante `-md` y `--spec-type draft-dflash`; no puede ejecutarse por separado.
- La cuantización `Q2_K` en FFN introduce una pérdida de aceptación leve: 2,50 de longitud media frente a 2,56/2,67 de referencia, con mayor latencia por llamada de borrador (9,61–12,02 ms frente a 8,81 ms en `Q4_0`).
- Los benchmarks publicados son de un solo entorno (RX 9060 XT, ROCm 7.14); su extrapolación a otras GPUs o versiones de `llama.cpp` no está garantizada.
- No se dispone de información sobre sesgos, riesgos de alucinación ni idiomas soportados de forma independiente; estos dependen íntegramente del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan sus condiciones de atribución y redistribución; debe verificarse también la licencia del modelo objetivo.
- El identificador del repositorio incluye `Q2_Q4_K`, pero el autor denomina la receta `mixed-Q2_K`; conviene referirse al archivo concreto al integrar en pipelines.
- Sin *imatrix* en la calibración: el autor no la considera necesaria para este borrador, pero no se documentan pruebas adicionales sobre calidad de la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/kdrapel/Muse-Glimmer-1.5-30B-DFlash2-Q2_Q4_K
- Modelo borrador base (`dflash-Muse-Glimmer-1.5-30B-BF16.gguf`): no disponible como enlace en la información proporcionada.
- Modelo objetivo (`Muse-Glimmer-1.5-30B`): no disponible como enlace explícito en la información proporcionada; los ejemplos citan `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf` y `Muse-Glimmer-1.5-30B-Ora-3.1bpw.gguf`.
- Documentación de `llama-quantize` y `llama-server` (llama.cpp): no disponible como enlace en la información proporcionada.
- Paper, blog y demo: no disponibles en la información proporcionada.
