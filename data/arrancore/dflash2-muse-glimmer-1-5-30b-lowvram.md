# ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM

## Resumen

DFlash2-Muse-Glimmer-1.5-30B-LowVRAM es un draft model (modelo borrador) para decodificación especulativa, empaquetado en GGUF y desarrollado por el usuario ARRANCORE sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo generativo independiente: es el asistente DFlash-2 oficial de Muse Glimmer 1.5 30B, recuantizado tensor a tensor para reducir el consumo de VRAM del borrador sin sacrificar la tasa de aceptación (tau) de la decodificación especulativa.

El proyecto aplica precisión mixta en lugar de cuantización uniforme: el FFN usa IQ2_XXS con una matriz de importancia (imatrix) generada por el propio autor (con datos on-policy), atención/fc/conv en Q3_K y las tablas selectoras en Q6_K. La tarjeta recomendada, LowVRAM-L3, ocupa 849 MiB de VRAM frente a los 1 557 MiB del Q4_K oficial, una reducción del 45,5 %, lo que libera unos 708 MiB equivalentes a aproximadamente 54 000 tokens adicionales de contexto en f16 sobre una GPU de 16 GB.

Su relevancia radica en que Muse Glimmer 1.5 30B es un modelo denso, y en GPUs de 16 GB cada megabyte cuenta: el borrador no tiene embeddings ni cabeza de salida propios (los toma prestados del modelo objetivo), por lo que el archivo GGUF constituye prácticamente todo su coste en memoria, además de unos 45 MiB de KV cache propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) DFlash-2 para decodificacion especulativa; 81 tensores, sin token embedding ni output head propios |
| Parametros totales | No disponible (modelo base: Muse-Glimmer-1.5-30B, 30B denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Depende del modelo objetivo; con -ctk f16 y 32768 como ejemplo de configuracion; hasta 524288 con KV q4_0 segun la model card |
| Tipos de cuantizacion | Precision mixta: FFN IQ2_XXS (con imatrix), atencion/fc/conv_proj Q3_K, tablas selectoras Q6_K (L3); variantes L1b (FFN Q3_K, selectores Q8_0), L1a (FFN Q3_K, selectores Q3_K), L2b (FFN Q2_K, atencion Q3_K) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador DFlash-2 destinado a decodificación especulativa con llama.cpp (`--spec-type draft-dflash`). No hay entrenamiento involucrado: se parte de los pesos publicados del asistente oficial de Muse Glimmer 1.5 30B y se recuantizan tensor a tensor con una asignación de precisión más eficiente. Para el FFN se recogió una matriz de importancia (imatrix) on-policy propia, incluida en el repositorio como `imatrix-ffn-onpolicy.dat` para reconstruir la tarjeta L3.

La innovación técnica está en la asignación de precisión mixta: los experimentos del autor mostraron que Q8_0 uniforme infla el borrador a 2 810 MiB sin ganancia medible (tau +1,0 % frente a Q4_K, dentro del ruido), mientras que el FFN tolera 2 bits con imatrix y las tablas selectoras (dos tablas sensibles) requieren Q6_K. El borrador no lleva embeddings ni cabeza de salida propios: los toma prestados del modelo objetivo en ejecución. Con el trunk IQ2_S en una tarjeta de 16 GB, todo cabe en VRAM; la KV cache del borrador crece solo en las 13 capas globales (13,3 KiB por token en f16).

## Capacidades

- Decodificación especulativa para acelerar la generación del modelo objetivo Muse Glimmer 1.5 30B: entre el 18 % (código) y el 45 % (prosa) más rápido con el perfil medido (`n_max 4` + drafting probabilístico) frente a `n_max 15`.
- Tasa de aceptación (tau) en paridad con el borrador oficial: +3,4 % sobre 12 pares (9 positivos / 3 negativos, dentro del ruido) y -1,2 % frente a la tarjeta 1.0.0 del autor.
- Ahorro de VRAM de 708 MiB (-45,5 %) frente al Q4_K oficial, equivalente a unos 54 000 tokens adicionales de contexto en f16 en una GPU de 16 GB (el doble con KV q8_0).
- Decodificación +4,9 % respecto al borrador oficial; trayectorias de tool calls de agente +1 % / +0,6 %.
- Compatible con llama.cpp estándar (`--spec-type draft-dflash`, probado en build 12345) y builds que conozcan la arquitectura `muse-glimmer` (estables desde finales de noviembre de 2026).
- Agujas (needles) 4/4 en todas las configuraciones de KV probadas (f16, q8_0, q4_0) hasta contextos de al menos 327 680 tokens (393 216 con KV q8_0, 524 288 y más con q4_0).
- No tiene capacidades generativas propias: no genera texto, código, visión ni razonamiento por sí mismo; su único rol es proponer tokens candidatos al modelo objetivo.

## Casos de uso

- Acelerar inferencia de Muse Glimmer 1.5 30B en GPUs de 16 GB: el perfil medido ofrece entre 18 % (código) y 45 % (prosa) de velocidad extra sin perder calidad, manteniendo el trunk IQ2_S y el borrador dentro de VRAM.
- Extender la ventana de contexto en tarjetas de 16 GB: los 708 MiB liberados equivalen a unos 54 000 tokens más de contexto en f16, útiles en tareas de documentos largos con KV f16.
- Despliegue con KV cache en q8_0 o q4_0: la model card documenta ventanas de al menos 327 680 tokens (f16), 393 216 (q8_0) y 524 288 o más (q4_0) con agujas 4/4.
- Servidores de chat conversacional con llama-server: la configuración de ejemplo usa `--jinja`, temperatura 1,0, top-p 0,95, top-k 64 y ubatch de 256 (-ub 256 libera 341 MiB según las mediciones del autor).
- Agentes y tool calling: las trayectorias de tool call de agente muestran +1 % / +0,6 %, con lo que la aceleración no degrada flujos multi-paso.
- Prototipado e investigación en decodificación especulativa: el repositorio incluye la asignación de tipos de los 81 tensores en `tensor-allocation/`, la imatrix del FFN y mediciones completas en `profile.md`, lo que permite reproducir y recombinar la recuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las mediciones del borrador:

| Metrica | LowVRAM-L3 | Borrador oficial Q4_K | Diferencia |
|---|---:|---:|---:|
| VRAM del borrador | 849 MiB | 1 557 MiB | -45,5 % (708 MiB) |
| tau (12 pares) | — | referencia | +3,4 % (9+/3-, ruido) |
| Decode | — | referencia | +4,9 % |
| Tool calls de agente | — | referencia | +1 % / +0,6 % |

| Metrica | LowVRAM-L1b | LowVRAM-L1a | LowVRAM-L2b |
|---|---:|---:|---:|
| VRAM del borrador | 1 285 MiB | 1 223 MiB | 986 MiB |
| Reduccion vs oficial | -17,5 % | -21,5 % | -36,6 % |
| tau vs oficial | -1,3 % (ruido, 8 pares) | -3,7 % (ruido) | -6,9 % (tendencia visible) |

Velocidad del perfil medido (`n_max 4` + drafting probabilístico) frente al citado `n_max 15`: 18 % más rápido en código y 45 % en prosa.

## Requisitos de hardware

- VRAM del borrador: 849 MiB (L3, recomendada), 986 MiB (L2b), 1 223 MiB (L1a) o 1 285 MiB (L1b), más unos 45 MiB de KV cache propia. El borrador oficial Q4_K consume 1 557 MiB; Q8_0 uniforme llegaría a 2 810 MiB.
- GPU de referencia: 16 GB con el trunk Muse Glimmer 1.5 30B en IQ2_S; todo cabe en VRAM. La model card no cita modelos concretos de GPU (A100, H100, RTX 4090): no disponible.
- GPU consumer: el diseño apunta a tarjetas de 16 GB (tag "16gb", "low-vram"); el uso concreto en RTX 4090 u otras no se detalla.
- Despliegue: llama.cpp estándar con `--spec-type draft-dflash` y `--model-draft`; llama-server con `--jinja`. Se recomienda dejar al menos 500 MiB libres tras la carga.
- Contexto ampliado: al menos 327 680 tokens con KV f16, 393 216 con `-ctk q8_0 -ctv q8_0` y 524 288 o más con q4_0, manteniendo agujas 4/4.
- Latencia y throughput: solo se documentan los porcentajes relativos del perfil medido (18 % en código, 45 % en prosa sobre `n_max 15`); valores absolutos no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | VRAM borrador | tau vs oficial | Licencia |
|---|---|---:|---:|---|
| DFlash2 LowVRAM-L3 (este) | Draft model GGUF | 849 MiB | +3,4 % (ruido) | Apache-2.0 |
| DFlash2 LowVRAM-L1b | Draft model GGUF | 1 285 MiB | -1,3 % (ruido) | Apache-2.0 |
| DFlash2 LowVRAM-L1a | Draft model GGUF | 1 223 MiB | -3,7 % (ruido) | Apache-2.0 |
| DFlash2 LowVRAM-L2b | Draft model GGUF | 986 MiB | -6,9 % (tendencia) | Apache-2.0 |
| Borrador DFlash-2 oficial (Q4_K) | Draft model GGUF | 1 557 MiB | referencia | no disponible |
| Q8_0 uniforme | Draft model GGUF | 2 810 MiB | +1,0 % vs Q4_K (ruido) | no disponible |

No se dispone de datos sobre borradores especulativos de otros proyectos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: requiere el modelo objetivo Muse Glimmer 1.5 30B y un build de llama.cpp que conozca la arquitectura `muse-glimmer` (estables desde finales de noviembre de 2026) y `--spec-type draft-dflash`.
- Las variantes L1b y L1a presentan un tau negativo dentro del ruido estadístico y L2b una tendencia visible (-6,9 %): la tarjeta recomendada y con mejor equilibrio es LowVRAM-L3.
- Las mediciones de tau proceden de 12 pares (9+/3-), una muestra pequeña dentro del ruido: las conclusiones de paridad no son estadísticamente concluyentes.
- La cuantización del FFN a IQ2_XXS depende de una imatrix on-policy recogida por el autor; sin ella, el resultado en L3 no es reproducible exactamente (se incluye el archivo para reconstruirla).
- El recuento de parámetros no ha sido verificado y el tamaño del repo (4,6 GB) no refleja el coste en VRAM del borrador.
- Las mediciones de speed-up (18 %-45 %) y de contexto (327 680+) se obtuvieron con un perfil concreto (`--spec-draft-n-max 4 --spec-draft-p-min 0 --spec-draft-sampling probabilistic -ub 256`); las banderas tras `--spec-type` no son valores por defecto.
- Dejar al menos 500 MiB libres después de la carga; `-ub 256` libera 341 MiB según las mediciones del autor.
- Sesgos y alucinaciones propios del modelo objetivo: el borrador no los mitiga ni los introduce de forma directa, pero su calidad de borrador depende de la asignación de cuantización.
- Licencia Apache-2.0 para el modelo recuantizado; la licencia y condiciones del modelo base no se detallan en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Código de build en GitHub: https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Licencia en GitHub: https://github.com/vmfu/DFlash2-Muse-Glimmer-1.5-30B-LowVRAM/blob/main/LICENSE
