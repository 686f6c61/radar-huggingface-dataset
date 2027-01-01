# hanyuec8/violet-translate-model

## Resumen

`hanyuec8/violet-translate-model` es un repositorio de modelos GGUF destilados y recortados en vocabulario, pensados para traduccion de japones a coreano de manga en dispositivo dentro de la aplicacion `violet.ai` (`Violet Lite` / `translation_lab_v2`). El autor, `hanyuec8`, publica dos niveles: un Tier 1 derivado de `tencent/HY-MT1.5-1.8B` (1,64B parametros, arquitectura no especificada en la informacion disponible) y un Tier 2 derivado de `Qwen/Qwen3-0.6B` con 0,47B parametros y vocabulario reducido a 32.768 entradas.

El modelo resuelve un problema muy concreto: ejecutar traduccion de dialogos de manga con formato de bloques multilinea (`1|..8|`) en movil, con latencias de centenas de milisegundos por burbuja y consumo de RAM inferior a 500 MB en NPU. Es relevante porque demuestra que un modelo de 0,47B afinado con SFT sobre 55.000 pares reales y cuantizado con `imatrix Q4_0` puede alcanzar un 99,0 % de alineacion exacta de bloques y chrF++ de 23,35 en un conjunto de evaluacion de 300 bloques, sin fugas de instrucciones ni de hanja en la prueba de 20 paginas.

El repositorio ocupa 1,8 GB y no declara licencia ni pipeline en los metadatos del Hub. Los pesos completos suman 1.644.308.480 parametros segun los metadatos del Hub, correspondientes al Tier 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `tencent/HY-MT1.5-1.8B` en Tier 1 y de `Qwen/Qwen3-0.6B` en Tier 2) |
| Parametros totales | Tier 1: 1.644.308.480 (1,64B); Tier 2: 474.021.888 (0,47B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (Tier 2 etiquetado como `32k` en el nombre de fichero; `max_chunk_input_tokens=350` en el arnes de prueba) |
| Tipos de cuantizacion | `Q4_0` con `imatrix` (formato GGUF) |
| Idiomas soportados | `ja`, `ko`, `en`, `zh` |
| Licencia | no disponible |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El Tier 1 parte de `tencent/HY-MT1.5-1.8B` como base preentrenada con vocabulario podado a 49.152 entradas, sin SFT adicional declarado. El Tier 2 parte de `Qwen/Qwen3-0.6B`, reduce el vocabulario a 32.768 entradas y aplica un SFT de lotes multilinea `v5` sobre 55.000 pares reales con el formato `1|..8|`, seguido de cuantizacion `Q4_0` con matriz de importancia (`imatrix`).

La innovacion practica es el formato de prompt `qwen3_compact_v1`: `<|im_start|>user\n<|ja2ko|>\n1|...\n<|im_end|>\n<|im_start|>assistant\n`, sin linea de instruccion textual. Esto elimina las fugas de prompt que la version `v3` (`qwen3_compact_v2`) producia al copiar instrucciones tipo `"Transliterate person and proper names..."` en la salida coreana (6 de 111 burbujas en la prueba de 20 paginas). El checkpoint seleccionado es `ckpt_sft_v5` (99,0 % de alineacion exacta) frente a una variante DPO (95,33 %).

## Capacidades

- Traduccion directa japones coreano con etiqueta de tarea `<|ja2ko|>` y formato de bloques numerados `1|..8|`.
- Traduccion multilinea en lote (hasta 8 lineas por peticion, `max_batch_lines=8`), con recuperacion limpia de alineacion: 0 fallos de recuperacion en la prueba de 20 paginas.
- Gestion de dialogos de manga con burbujas consecutivas y contexto de pagina: `max_chunk_input_tokens=350`.
- Ejecucion en dispositivo: 28 de 28 capas en el NPU `HTP` de un Galaxy S25 (`SM_S931N`), con 111 de 112 burbujas procesadas.
- Multilingue segun metadatos (`ja`, `ko`, `en`, `zh`), aunque el entrenamiento declarado se centra en `ja` a `ko`.
- Compatible con `llama.cpp` y marcado como `endpoints_compatible` y `conversational` en los tags del Hub.
- No se declara soporte de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Lector de manga en movil con traduccion japones coreano en tiempo real: el Tier 2 (0,47B) procesa bloques de hasta 8 lineas con latencia media de 660,7 ms por traduccion y 627,7 ms hasta la primera burbuja en streaming en NPU, con 482,6 MB de RAM media.
- Aplicaciones de traduccion sin conexion: al ser GGUF `Q4_0` de 264,4 MiB (Tier 2) o 909,1 MiB (Tier 1), cabe integro en memoria y funciona sin red en dispositivos moviles con `llama.cpp`.
- Localizacion de catalogos de manga en lote: el formato `1|..8|` permite agrupar lineas por pagina y mantener alineacion exacta (99,0 % en 300 bloques de evaluacion, 20 de 1.363 lineas perdidas).
- Pipelines editoriales con revision humana: el modelo sirve de primera pasada y el editor corrige solo los casos marcados, dado que la tasa de fugas de hanja y kana es baja (0 hanja y 1 kana en la prueba de 20 paginas `v5`).
- Prototipado en CPU sin acelerador: el baseline `v3` en CPU reporta 1.172,4 ms de traduccion media y 84,9 caracteres por segundo, suficiente para traduccion por lotes no interactiva.
- Evaluacion de modelos de traduccion de bajo recurso: el repositorio publica manifiestos (`tier1/model_manifest.json`, `tier2/model_manifest.json`) y datos de evaluacion que sirven de referencia para comparar estrategias de poda de vocabulario y SFT frente a DPO.
- Integracion en arneses propios de `translation_lab_v2`: los ficheros `tier1/` y `tier2/` estan disenados para esa aplicacion y sus nombres de fichero identifican base, tamano de vocabulario y cuantizacion.

## Benchmarks y rendimiento

Evaluacion offline de bloques multilinea del Tier 2 (`sft_v5_eval.json`, 300 bloques / 1.363 lineas):

| Metrica | Valor |
|---|---|
| Alineacion exacta de bloque | 99,0 % (DPO: 95,33 %) |
| chrF++ | 23,35 (DPO: 16,09) |
| Lineas perdidas | 20 / 1.363 (1,47 %) |
| Fugas kana / hanja / bucles | 1 / 4 / 6 |

Comparativa en dispositivo de 20 paginas en Galaxy S25 (`SM_S931N`, NPU `HTP` 28/28 capas, 111/112 burbujas):

| Metrica | `v3` | `v5` | Diferencia |
|---|---|---|---|
| Fallos de recuperacion de lote | 0 | 0 | igual |
| Fugas de hanja | 3 | 0 | -3 |
| Fugas de instruccion de prompt | 6 | 0 | -6 |
| Kana / cirilico / repeticiones / vacios | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 | igual |
| Espera percibida (media / total 20 pags.) | 1.312,6 ms / 26,25 s | 1.016,5 ms / 20,33 s | inferior en `v5` |
| Latencia de traduccion (media) | 616,7 ms | 660,7 ms | +44,0 ms (+7,1 %) |
| Primera burbuja (media en streaming) | 790,6 ms | 627,7 ms | -20,6 % |
| Velocidad global (caracteres / ms de traduccion) | 156,0 c/s | 130,9 c/s | `v5` un 10,1 % mas conciso |
| Velocidad media por pagina | 122,9 c/s | 98,8 c/s | no disponible el desglose completo |
| RAM (media / max) | 408,4 MB / 418 MB | 482,6 MB / 505 MB | +74,2 MB |
| RSS (media / max) | 540,3 MB / 551 MB | 668,2 MB / 698 MB | +127,9 MB |

Baseline `v3` de referencia:

| Metrica | Valor |
|---|---|
| Holdout offline (`manga_holdout.jsonl`, 391 lineas) | chrF++ 27,15; cumplimiento de formato 391/391 |
| NPU (`HTP`, 28/28 capas) | 1.267,3 ms de espera percibida (25,35 s), 598,7 ms de traduccion media, 135,0 c/s, RAM 414 / 641 MB |
| Solo CPU | 1.691,2 ms de espera percibida (33,82 s), 1.172,4 ms de traduccion media, 84,9 c/s, RAM 751 / 928 MB |

## Requisitos de hardware

- Tier 2 (`qwen3-0.47b-jako-32k-q4_0.gguf`): 264,4 MiB en disco; en movil, RAM media de 482,6 MB y maxima de 505 MB, RSS medio de 668,2 MB y maximo de 698 MB con el arnes `translation_lab_v2`.
- Tier 1 (`hy-mt1.5-1.6b-cjk-en-base-q4_0.gguf`): 909,1 MiB en disco; no se publican mediciones de RAM ni latencia en la informacion disponible.
- NPU: Tier 2 ejecuta 28 de 28 capas en `HTP` de un Galaxy S25 (`SM_S931N`). No se especifican otros chips.
- GPU dedicadas (A100, H100, RTX 4090) y consumo de VRAM: no disponible.
- Si cabe en GPU de consumo: si por tamano (0,47B y 1,64B en `Q4_0`), pero no hay datos publicados de ejecucion en RTX u otras GPU de consumo.
- Opciones de despliegue: `llama.cpp` y GGUF compatibles; el resto de runtimes (vLLM, Ollama, TGI) no estan verificados en la informacion disponible.
- Latencia y rendimiento: en NPU, 660,7 ms de traduccion media y 627,7 ms hasta la primera burbuja para `v5`; 1.172,4 ms de traduccion media en CPU con `v3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanyuec8/violet-translate-model` Tier 2 | 0,47B | no disponible (nombre `32k`) | chrF++ 23,35; 99,0 % alineacion; 660,7 ms por traduccion en NPU | no disponible | GGUF en Hugging Face |
| `hanyuec8/violet-translate-model` Tier 1 | 1,64B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| `Qwen/Qwen3-0.6B` (base) | 0,6B | no disponible | no disponible como traductor ja-ko | no disponible | Hugging Face |
| `tencent/HY-MT1.5-1.8B` (base) | 1,8B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: el autor reconoce que las lineas de titulo sinteticas con prefijo `■` pueden alucinar; las burbujas de dialogo normales se comportan limpiamente.
- Fugas de formato: la version `v3` filtraba instrucciones del prompt en coreano (6 de 111 burbujas); `v5` lo corrige mediante el formato `qwen3_compact_v1`, pero cualquier cambio de prompt puede reintroducir el problema.
- Cobertura de idioma: el entrenamiento declarado es japones coreano; aunque los metadatos listan `en` y `zh`, no hay evaluacion publicada para esas direcciones.
- Rendimiento dependiente de la pagina: 667 ms de los 880 ms de delta entre `v5` y `v3` en 20 paginas provienen de una sola pagina densa (`P15`, 12 burbujas).
- Licencia: no disponible en el Hub. Antes de uso comercial hay que contactar con el autor y verificar las licencias de los modelos base (`tencent/HY-MT1.5-1.8B` y `Qwen/Qwen3-0.6B`).
- Validacion: solo hay 389 descargas y 0 likes, con una unica evaluacion interna de 300 bloques y 111 burbujas; conviene validar en un conjunto propio antes de produccion.
- La cuantizacion `Q4_0` con `imatrix` es agresiva; el Tier 2 no dispone de variantes de mayor precision publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanyuec8/violet-translate-model
- Manifiesto Tier 1: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/model_manifest.json
- Manifiesto Tier 2: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/model_manifest.json
- Pesos Tier 1: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/hy-mt1.5-1.6b-cjk-en-base-q4_0.gguf
- Pesos Tier 2: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/qwen3-0.47b-jako-32k-q4_0.gguf
- Modelo base Tier 1: https://huggingface.co/tencent/HY-MT1.5-1.8B
- Modelo base Tier 2: https://huggingface.co/Qwen/Qwen3-0.6B
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
