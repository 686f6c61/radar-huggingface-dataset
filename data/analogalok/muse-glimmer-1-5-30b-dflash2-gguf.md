# analogalok/Muse-Glimmer-1.5-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-GGUF es una cuantización GGUF de precisión mixta del modelo borrador (*drafter*) DFlash-2 para decodificación especulativa del modelo denso Muse-Glimmer-1.5-30B. Lo publica el usuario analogalok en Hugging Face a partir del archivo oficial `dflash-Muse-Glimmer-1.5-30B-BF16.gguf` de Unsloth, derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B` (Apache 2.0).

El problema que resuelve es concreto: los borradores DFlash-2 oficiales ocupan 5,30 GB en BF16, 2,82 GB en Q8_0 y 1,80 GB en NVFP4, lo que deja poco margen en equipos con 8 GB de VRAM y 16 GB de RAM. Esta versión reduce el borrador a 1,07 GiB (1.092,9 MiB) combinando Q2_K, Q4_K, Q8_0 y F32 por grupo de tensores, manteniendo en alta precisión las capas críticas para la selección de tokens candidatos.

Es relevante porque permite ejecutar el modelo objetivo de 30B en cuantización UD-Q4_K_XL (14,61 GiB) con decodificación especulativa en GPUs de consumo de 8 GB con `llama.cpp` estándar, sin parches. Los pesos declarados en los metadatos del Hub son 2.772.159.744 parámetros, correspondientes al borrador y no al modelo objetivo de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con borrador DFlash-2 para decodificacion especulativa (selector de tokens candidatos y proyecciones de atencion/FFN); el modelo objetivo es Muse-Glimmer-1.5-30B denso |
| Parametros totales | 2.772.159.744 (borrador, segun metadatos del Hub); el modelo objetivo es de 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en las configuraciones verificadas (KV cache q4_0 en portatil, q8_0 en sobremesa); alternativa de 32.768 tokens con KV q8_0 |
| Tipos de cuantizacion | Mezcla Q2_K (FFN), Q4_K (atencion y proyeccion `fc`), Q8_0 (selectores) y F32 (norms) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), generado con `llama-quantize` e importance matrix |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo autoregresivo completo, sino el borrador DFlash-2 que acompaña al modelo objetivo Muse-Glimmer-1.5-30B. El borrador dispone de tensores `selector_hidden`, `selector_predecessor` y `selector_successor` (mantenidos en Q8_0, 106,5 MiB en 3 tensores), bloques de atención (`attn_q/k/v/output`, `attn_conv_proj`, en Q4_K, 331,3 MiB en 26 tensores), y bloques FFN (`ffn_gate/up/down`, `ffn_conv_proj`, en Q2_K, 641,2 MiB en 20 tensores). Las normalizaciones se conservan en F32 (1,3 MiB en 32 tensores). En total son 81 tensores y 1.092,9 MiB, con SHA-256 `c7936d90748605f95b6ce024b8f93310fe24c81a9cceaeeac73d3f36b3f410f7`.

No se detalla en la información disponible el proceso de entrenamiento del borrador (número de tokens, composición del dataset, RLHF/DPO). La cuantización se realizó con `llama-quantize --imatrix dflash_weight_rms_imatrix.gguf` aplicando reglas `--tensor-type` por patrón de nombre de tensor, partiendo de `dflash-Muse-Glimmer-1.5-30B-BF16.gguf`. La decodificación especulativa verifica cada token propuesto contra el modelo objetivo completo, por lo que, segun el autor, la salida final del objetivo es 100 % sin pérdida.

## Capacidades

- Decodificación especulativa: genera borradores de tokens que el modelo objetivo de 30B verifica; con `--spec-type draft-dflash2` en `llama.cpp`.
- Compatible con `llama.cpp` estándar (mainline) a partir de la versión b13852 con CUDA; no requiere forks ni parches.
- Soporta ventanas de 32K y 64K tokens con KV cache cuantizada (q4_0 o q8_0).
- Integración con `llama-server` (API compatible con endpoints) y modo conversacional con plantilla Jinja (`--jinja`).
- Modo de selección de tokens precisa gracias a los selectores en Q8_0.
- No genera texto por sí mismo: su utilidad es acelerar la generación del modelo objetivo Muse-Glimmer-1.5-30B.

## Casos de uso

- Programación asistida en un portátil con RTX 4060 de 8 GB: el borrador cabe junto al objetivo UD-Q4_K_XL en VRAM y RAM, pasando de 3,43 a 6,10 tokens/s (codigo) y de 26,5 a 58-83 tokens/s en prefill frente a la línea base sin decodificación especulativa.
- Edición de código sobre repositorios extensos: con un contexto de 64K tokens y 7.707 tokens rellenos, el sistema mantiene 5,88 tokens/s con un 55,8 % de tasa de aceptación y 111,4 tokens/s de prefill, lo que permite cargar un código base pequeño sin salir de la ventana.
- Despliegue local con `llama-server` en Windows: la configuración con `--load-mode mmap` y `--spec-draft-n-max 4 -ngld 0` evita el thrashing del pagefile de 16 GB y sirve en `127.0.0.1:8080` con API compatible con endpoints.
- Sobremesa con RTX 3060 Ti y Linux: con PCIe Gen4 x16 y `--spec-draft-n-max 15` se alcanza 11,15-11,36 tokens/s en decodificación de código (25,6 % de aceptación) y 116-171 tokens/s de prefill, con un pico de 7.744 MiB de VRAM y 9,85 GiB de RAM.
- Evaluación y experimentación con decodificación especulativa: el repositorio documenta el comando exacto de `llama-quantize` y la importance matrix, lo que permite reproducir o variar la receta de cuantización y comparar tasas de aceptación.
- Reducción de coste en inferencia local de contexto largo: el uso de KV cache q8_0 en sobremesa o q4_0 en portátil permite mantener 64K de contexto dentro de 8 GB de VRAM, algo útil para análisis de documentos largos o revisión de código.

## Benchmarks y rendimiento

Los datos publicados comparan la configuración con borrador DFlash-2 frente a la línea base sin decodificación especulativa, ambos con el objetivo `UD-Q4_K_XL` en `llama.cpp` estándar.

| Hardware | Contexto / KV | Decodificacion | Prefill | VRAM pico | RAM pico |
|---|---|---|---|---|---|
| Sobremesa RTX 3060 Ti 8 GB (Linux, PCIe Gen4 x16) | 64K, KV q8_0 | 11,15-11,36 t/s (25,6 % de aceptacion) | 116-171 t/s | 7.744 MiB | 9,85 GiB |
| Portatil RTX 4060 8 GB (Windows, PCIe Gen4 x8) | 64K, KV q4_0 | 6,10 t/s codigo, 5,74 t/s edicion | 58-83 t/s | 7.837 MiB | 8,27 GiB |
| Portatil RTX 4060 (contexto de codigo de 7.707 tokens) | 64K, KV q4_0 | 5,88 t/s (55,8 % de aceptacion) | 111,4 t/s | 7.837 MiB | 8,27 GiB |
| Portatil RTX 4060 sin DFlash-2 (linea base) | 64K, KV q4_0 | 3,43 t/s | 26,5 t/s | 7.425 MiB | 7,25 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el borrador ocupa 1,07 GiB adicionales junto al modelo objetivo de 14,61 GiB; el autor recomienda un objetivo de 8 GB de VRAM y 16 GB de RAM como mínimo.
- GPUs verificadas: RTX 3060 Ti 8 GB (Linux) y RTX 4060 8 GB (Windows). Funciona con GPU de consumo de 8 GB; el pico medido es de 7.744 y 7.837 MiB de VRAM respectivamente.
- Recomendaciones de ajuste: en PCIe Gen4 x16 conviene `--spec-draft-n-max 15`; en PCIe Gen4 x8 el cuello de botella de PCIe obliga a `--spec-draft-n-max 4 -ngld 0`, con un 36 % más de rendimiento que con `n_max=15`.
- En Windows es conveniente `--load-mode mmap` para evitar el thrashing del pagefile de 16 GB.
- Opciones de despliegue: `llama-server` / `llama.cpp` b13852 o superior con CUDA; es el único runtime documentado. No se indica soporte para vLLM, TGI o Ollama.
- Latencia y throughput: 424 ms por ronda en sobremesa con `batch=16`; en portátil, unos 850 ms con `batch >= 8` y 474 ms con la configuración de `n_max=4`. Throughput de decodificación entre 5,74 y 11,36 tokens/s según el equipo.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Uso | Licencia |
|---|---|---|---|
| dflash-Muse-Glimmer-1.5-30B-BF16 (Unsloth) | GGUF BF16, 5,30 GB | Borrador DFlash-2 para Muse-Glimmer-1.5-30B | Apache 2.0 |
| dflash de Unsloth en Q8_0 | GGUF Q8_0, 2,82 GB | Borrador DFlash-2 para Muse-Glimmer-1.5-30B | Apache 2.0 |
| dflash de Unsloth en NVFP4 | NVFP4, 1,80 GB | Borrador DFlash-2 para Muse-Glimmer-1.5-30B | Apache 2.0 |
| dflash-MG15-D7-fastmmq-Q2K (este modelo) | GGUF mixto Q2_K/Q4_K/Q8_0/F32, 1.092,9 MiB | Borrador DFlash-2 optimizado para 8 GB VRAM + 16 GB RAM | Apache 2.0 |

Frente a las versiones oficiales, la única ventaja cuantificada es el tamaño (1,07 GiB frente a 1,80-5,30 GB), que libera VRAM y RAM en el límite de 8 GB. No hay datos publicados de tasas de aceptación comparadas entre las tres variantes.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` y `llama.cpp` b13852 o superior con CUDA, no produce salida.
- Los benchmarks provienen de un único autor y de un hardware concreto; no hay evaluación independiente.
- Las tasas de aceptación medidas son modestas (25,6 % en sobremesa y 55,8 % en contexto relleno en portátil), por lo que la ganancia depende del hardware y del tipo de tarea.
- El repositorio ocupa 1,1 GB pero el listado de archivos no aparece en la información proporcionada; conviene verificar el nombre exacto del archivo GGUF antes de descargarlo.
- El borrador está cuantizado a Q2_K en las capas FFN, lo que puede degradar la tasa de aceptación frente a BF16; el autor no publica una comparación directa.
- Licencia Apache 2.0 en el repositorio y en el modelo base; el uso comercial está permitido, aunque conviene revisar la model card del objetivo `meta-models/Muse-Glimmer-1.5-30B` y la de Unsloth.
- Idiomas soportados y sesgos no están documentados en la información disponible.
- El modelo solo contiene pesos; no se indica `pipeline_tag` ni si requiere una plantilla de chat específica del objetivo.
- Riesgo de configuración incorrecta: los flags de `llama-server` difieren entre sobremesa y portátil y afectan al rendimiento en más de un 36 %.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/analogalok/Muse-Glimmer-1.5-30B-DFlash2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo objetivo y borradores oficiales de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor: https://x.com/analogalok
